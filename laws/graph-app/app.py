#!/usr/bin/env python3
"""Central graph as a runnable local program (LAW-GRAPH-01).

Run:  python3 app.py [--port 8765]        -> http://127.0.0.1:8765
      python3 app.py search <text>        -> search nodes (CLI)
      python3 app.py validate             -> validation report (CLI)

Stdlib only, local only, no network beyond the loopback server.
Edits are manual ops appended to GRAPH.manual.json beside GRAPH.json and
replayed by graph_build.py on every rebuild, so a rebuild never erases
them. Every save rewrites GRAPH.json and GRAPH.md (rendered by
graph_build.render_md) atomically.
"""
import argparse, importlib.util, json, os, re, sys, threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlparse, parse_qs

HERE = Path(__file__).resolve().parent
LAWS_DIR = HERE.parent

def _load_graph_build():
    spec = importlib.util.spec_from_file_location("graph_build", LAWS_DIR / "graph_build.py")
    mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
    return mod

GB = _load_graph_build()


# ---------- Persian / conceptual search ----------
SYNONYMS = {
 "آپلودر": {"uploader","upload"}, "محافظ": {"guardian"}, "ممبر": {"member"},
 "عضو": {"member"}, "عضویت": {"member","membership"}, "پرداخت": {"payment"},
 "فایل": {"file"}, "کد": {"code"}, "قفل": {"lock","guardian"}, "پشتیبان": {"backup"},
 "تبلیغات": {"ads","advertising","campaign"}, "تحویل": {"delivery","deliver"},
 "فروش": {"sales","sell","shop"}, "اشتراک": {"subscription","plan"},
 "کانال": {"channel"}, "موسیقی": {"music"}, "دانلود": {"downloader","download"},
 "دانلودر": {"downloader"}, "فروشگاه": {"shop"}, "ناشناس": {"anonymous","anonchat"},
 "دامنه": {"domain"}, "توکن": {"token"}, "دفترخانه": {"daftar","registry"},
 "گراف": {"graph"}, "قانون": {"law"}, "ربات": {"bot"}, "پنل": {"panel"},
 "سرور": {"server"}, "لبه": {"edge"}, "کش": {"cache"}, "رمزنگاری": {"encryption","aes"},
 "پشتیبانی": {"support"}, "تیکت": {"ticket"}, "کمپین": {"campaign"},
 "موجودی": {"wallet","balance"}, "برداشت": {"withdraw","debit"},
 "کیف": {"wallet"}, "قرعه": {"giveaway"}, "هوش": {"ai","aicredit"},
 "payment": {"pay","wallet"}, "pay": {"payment","wallet"},
 "upload": {"uploader"}, "lock": {"guardian"}, "locks": {"guardian","lock"},
}
PHRASES = {"کیف پول": "wallet", "قرعه کشی": "giveaway", "پیام ناشناس": "anonchat",
           "هوش مصنوعی": "aicredit", "ساخت ربات": "creator", "کد تحویل": "delivery code",
           "تبلیغات مشتری": "promo", "تبلیغات پلتفرم": "ads"}

def normalize(text):
    t = str(text or "").lower()
    t = t.translate(str.maketrans("يكؤةإأآٱٰ‌", "یکوه ااا  "))
    t = re.sub(r"[ً-ٰٟ]", "", t)
    t = t.translate(str.maketrans("۰۱۲۳۴۵۶۷۸۹٠١٢٣٤٥٦٧٨٩", "01234567890123456789"))
    return t

def _stem(tok):
    return tok[:-1] if len(tok) > 3 and tok.endswith("s") and not tok.endswith("ss") else tok

def tokens(text):
    t = normalize(text)
    out = set()
    for tok in re.findall(r"[a-z0-9]+(?:[._/-][a-z0-9]+)*|[\u0600-\u06ff]+", t):
        out.add(tok); out.add(_stem(tok))
        if any(c in tok for c in "./-"):
            for part in re.split(r"[./-]", tok):
                if part: out.add(part); out.add(_stem(part))
    return out

def _term_matches(term, node_tokens):
    if any(c in term for c in "./") and not term.startswith("law-"):
        return term in node_tokens or all(
            _term_matches(part, node_tokens) for part in re.split(r"[./]", term) if part)
    alts = {term, _stem(term)} | SYNONYMS.get(term, set())
    alts |= {_stem(a) for a in list(alts)}
    for a in alts:
        if a in node_tokens: return True
        # prefix only for longer terms / law-id prefixes; never code->code_graph
        if a.isascii() and (len(a) >= 6 or ("-" in a and len(a) >= 5)):
            if any(tok.startswith(a) and tok[len(a):] in ("er", "ing", "ed", "s")
                   or (tok.startswith(a + "-") and a.startswith("law-"))
                   for tok in node_tokens): return True
    return False

class GraphError(Exception):
    def __init__(self, message, status=400):
        super().__init__(message); self.status = status

# edge type -> (from type, to type); only these may be added/removed here
EDGE_TYPES = {
    "law_section": ("law", "section"), "law_bot": ("law", "bot"),
    "law_web": ("law", "web"), "law_reference": ("law", "reference"),
    "law_law": ("law", "law"), "law_skill": ("law", "skill"),
}
EDITABLE = {
    "law": {"title", "status"}, "section": {"title_fa", "title_en"},
    "skill": {"title"}, "court": {"title_fa"},
    "bot": {"title", "path", "note"}, "web": {"title", "path", "note"},
    "reference": {"title", "path", "note"},
}
CREATABLE = {"law", "section", "bot", "web", "reference"}
DELETABLE = {"bot", "web", "reference"}
LAW_RE = re.compile(r"^LAW-[A-Z0-9]+(?:-[A-Z0-9]+)*-\d{2}$")
SLUG_RE = re.compile(r"^[a-z0-9][a-z0-9_-]*$")

def _atomic_write(path, text):
    tmp = path.with_suffix(path.suffix + ".tmp")
    tmp.write_text(text, encoding="utf-8")
    with open(tmp, "r+b") as f: os.fsync(f.fileno())
    os.replace(tmp, path)

class GraphStore:
    def __init__(self, graph_path=None, md_path=None, manual_path=None):
        self.graph_path = Path(graph_path) if graph_path else LAWS_DIR / "GRAPH.json"
        self.md_path = Path(md_path) if md_path else self.graph_path.with_name("GRAPH.md")
        self.manual_path = (Path(manual_path) if manual_path
                            else self.graph_path.with_name("GRAPH.manual.json"))
        self.lock = threading.Lock()
        self.load()

    def load(self):
        self.graph = json.loads(self.graph_path.read_text(encoding="utf-8"))
        if self.manual_path.is_file():
            self.ops = json.loads(self.manual_path.read_text(encoding="utf-8")).get("ops", [])
        else:
            self.ops = (self.graph.get("manual") or {}).get("ops", [])
        return self.graph

    # ---------- queries ----------
    def node(self, nid):
        return next((n for n in self.graph["nodes"] if n["id"] == nid), None)

    def search(self, query="", node_type=None):
        q = normalize(query).strip()
        source_terms = re.findall(r"(?:source|path):(\S+)", q)
        q = re.sub(r"(?:source|path):\S+", " ", q).strip()
        for phrase, repl in PHRASES.items(): q = q.replace(phrase, repl)
        terms = [t for t in re.split(r"\s+", q) if t]
        if len(terms) > 1: terms = [t for t in terms if t not in ("bot","skill","law","ربات","قانون")] or terms
        scored = []
        for n in self.graph["nodes"]:
            if node_type and n["type"] != node_type: continue
            if source_terms:
                hay = normalize(" ".join((n.get("sources") or []) + [n.get("path", "")]))
                if not all(t in hay for t in source_terms): continue
            if not terms: scored.append((0, n)); continue
            fields = [
                (10, [n.get("id",""), n.get("name",""), n.get("title",""),
                      n.get("title_fa",""), n.get("title_en","")] + (n.get("aliases") or [])),
                (6, (n.get("keywords") or []) + (n.get("subjects") or []) +
                    (n.get("capabilities") or []) + (n.get("events") or []) +
                    (n.get("orders") or []) + [n.get("panel_pages",""), n.get("bot",""),
                    n.get("law_prefix","")] + (n.get("related_bots") or []) +
                    (n.get("governing_laws") or [])),
                (3, [n.get("description","")]),
                (2, [n.get("type",""), n.get("status","")]),
            ]  # sources/path deliberately excluded: no your_files/custom-skills noise
            field_tokens = [(w, tokens(" ".join(str(x) for x in vals)) -
                             ({"bot", "skill"} if w > 2 else set())) for w, vals in fields]
            score, ok = 0, True
            for term in terms:
                hits = [w for w, toks in field_tokens if _term_matches(term, toks)]
                if not hits: ok = False; break
                score += max(hits) + len(hits)  # breadth breaks ties toward the real owner
                if term in (normalize(n.get("name", "")), normalize(n.get("bot", "")),
                            normalize(n.get("title_fa", ""))): score += 5
            if not ok: continue
            if q and q in (normalize(n.get("name","")), normalize(n.get("id",""))): score += 50
            concept_prefix = {"payment": "PAY", "pay": "PAY", "پرداخت": "PAY",
                              "cache": "CACHE", "کش": "CACHE", "money": "MONEY",
                              "پول": "MONEY", "panel": "PANEL", "پنل": "PANEL",
                              "graph": "GRAPH", "گراف": "GRAPH",
                              "daftar": "DAFTAR", "دفترخانه": "DAFTAR"}
            for term in terms:
                if concept_prefix.get(term) and n.get("name", "").startswith(
                        f"LAW-{concept_prefix[term]}-"):
                    score += 6
            if n["type"] in ("bot", "law"): score += 3
            if n["type"] == "law" and not n.get("bot"): score += 2  # platform law over bot mention
            scored.append((score, n))
        scored.sort(key=lambda x: (-x[0], x[1]["type"], x[1]["id"]))
        return [n for _, n in scored]

    def related(self, nid, depth=2):
        """Directly related laws/bots without hub explosion.

        Section/skill/court nodes are hubs: they are reported as direct
        neighbours but never expanded, so 2 steps from a bot no longer
        reach the whole graph through a shared section or skill.
        """
        if not self.node(nid): raise GraphError(f"node not found: {nid}", 404)
        adj = {}
        for e in self.graph["edges"]:
            if e["type"] == "law_bot":
                adj.setdefault(e["from"], []).append((e["to"], e["type"]))
                adj.setdefault(e["to"], []).append((e["from"], e["type"]))
            elif e["type"] in ("bot_governing_law", "bot_related_law", "bot_bot"):
                # forward only: a governing law must not pull in every bot
                adj.setdefault(e["from"], []).append((e["to"], e["type"]))
            elif e["type"] == "law_law":
                # forward only: a governing law does not pull in every
                # bot law that references it
                adj.setdefault(e["from"], []).append((e["to"], e["type"]))
            elif e["type"] in ("law_section", "law_skill", "bot_section", "bot_skill"):
                adj.setdefault(e["from"], []).append((e["to"], e["type"]))
        seen, frontier, out = {nid}, {nid}, []
        for dist in range(1, max(1, min(depth, 3)) + 1):
            nxt = set()
            for cur in frontier:
                for other, etype in adj.get(cur, []):
                    if other in seen: continue
                    seen.add(other); nxt.add(other)
                    node = self.node(other)
                    out.append({"distance": dist, "edge_type": etype, "node": node})
            origin = self.node(nid)
            def expandable(x):
                n = self.node(x)
                if n["type"] == "law":
                    # own laws and platform governing laws expand;
                    # another bot's law is a leaf
                    return not n.get("bot") or n.get("bot") == origin.get("bot") \
                        or origin["type"] == "bot" and n.get("bot") == origin["name"]
                if n["type"] == "bot":
                    return origin["type"] == "law" and origin.get("bot") == n["name"]
                return n["type"] in ("web", "reference")
            frontier = {x for x in nxt if expandable(x)}
            if not frontier: break
        out.sort(key=lambda r: (r["distance"],
                                {"law": 0, "bot": 1}.get(r["node"]["type"], 2),
                                r["node"]["id"]))
        return out

    def validate(self, graph=None):
        g = graph or self.graph
        ids = [n["id"] for n in g["nodes"]]; idset = set(ids)
        errors, warnings = [], []
        if len(ids) != len(idset): errors.append("duplicate node id")
        seen_edges = set()
        for e in g["edges"]:
            for end in (e["from"], e["to"]):
                if end not in idset:
                    errors.append(f"dangling edge {e['from']} -> {e['to']} ({e['type']})")
            key = (e["from"], e["to"], e["type"])
            if key in seen_edges: errors.append(f"duplicate edge {key}")
            seen_edges.add(key)
        has = lambda kind, src=None, dst=None: any(
            e["type"] == kind and (src is None or e["from"] == src)
            and (dst is None or e["to"] == dst) for e in g["edges"])
        for n in g["nodes"]:
            if n["type"] == "law":
                if not has("law_section", src=n["id"]):
                    errors.append(f"law without section: {n['name']}")
                if not has("law_skill", src=n["id"]):
                    errors.append(f"law without skill: {n['name']}")
                if re.match(r"^\d", n.get("title", "")):
                    errors.append(f"bad law title: {n['name']} = {n.get('title')}")
                if n.get("bot"):
                    if n.get("status") == "referenced":
                        errors.append(f"bot law referenced-only: {n['name']}")
                    if not has("law_bot", src=n["id"], dst=f"bot:{n['bot']}"):
                        errors.append(f"bot law without law_bot edge: {n['name']}")
            if n["type"] == "bot":
                own = [x for x in g["nodes"] if x.get("bot") == n["name"]]
                if not own: warnings.append(f"bot without laws: {n['name']}")
                if n.get("law_count") not in (None, len(own)):
                    errors.append(f"bot law_count mismatch: {n['name']}")
                if GB.BOTS.get(n["name"], (None,)*5)[4] and not has(
                        "bot_skill", src=n["id"], dst="skill:payments_wallet_ledger"):
                    errors.append(f"money bot without payments skill: {n['name']}")
        return {"errors": errors, "warnings": warnings,
                "counts": g.get("counts", {})}

    # ---------- mutations (each appends manual ops, then saves) ----------
    def _commit(self, new_ops):
        """Apply ops to a copy, validate hard errors, then persist all 3 files."""
        import copy
        candidate = copy.deepcopy(self.graph)
        GB.apply_manual_ops(candidate, new_ops)  # only the new ops on current graph
        before = set(self.validate()["errors"])
        hard = [e for e in self.validate(candidate)["errors"] if e not in before]
        if hard: raise GraphError("validation failed: " + "; ".join(hard))
        ops = self.ops + new_ops
        candidate["manual"] = {"ops": ops}
        md = GB.render_md(candidate)  # render before writing anything
        _atomic_write(self.manual_path, json.dumps({"ops": ops}, ensure_ascii=False, indent=1) + "\n")
        _atomic_write(self.graph_path, json.dumps(candidate, ensure_ascii=False, indent=1) + "\n")
        _atomic_write(self.md_path, md)
        self.graph, self.ops = candidate, ops
        return candidate

    def edit_node(self, nid, fields):
        n = self.node(nid)
        if not n: raise GraphError(f"node not found: {nid}", 404)
        fields = {k: str(v).strip() for k, v in (fields or {}).items()
                  if k in EDITABLE.get(n["type"], set()) and str(v).strip()}
        if not fields: raise GraphError("no editable field given")
        self._commit([{"op": "edit_node", "id": nid, "fields": fields}])
        return self.node(nid)

    def add_node(self, node_type, name, title="", sections=None, path="", note="", status="registered", skills=None):
        if node_type not in CREATABLE: raise GraphError(f"cannot create type: {node_type}")
        name = (name or "").strip()
        if node_type == "law":
            if not LAW_RE.match(name): raise GraphError(f"law name must look like LAW-AREA-01: {name}")
            if not sections: raise GraphError("law without section is rejected: give at least 1 section")
        elif not SLUG_RE.match(name):
            raise GraphError(f"name must be a slug [a-z0-9_-]: {name}")
        nid = f"{node_type}:{name}"
        if self.node(nid): raise GraphError(f"node already exists: {nid}", 409)
        node = {"id": nid, "type": node_type, "name": name, "title": title.strip() or name}
        if node_type == "law": node.update(status=status, sources=[])
        if node_type == "section": node.update(title_fa=title.strip() or name, title_en=name)
        if path.strip(): node["path"] = path.strip()
        if note.strip(): node["note"] = note.strip()
        ops = [{"op": "add_node", "node": node}]
        if node_type == "law":
            for sk in (skills if skills is not None else ["platform_laws"]):
                sid = sk if sk.startswith("skill:") else f"skill:{sk}"
                if self.node(sid):
                    ops.append({"op": "add_edge", "edge": {"from": nid, "to": sid,
                                                           "type": "law_skill", "note": "graph-app"}})
        for sec in sections or []:
            sid = sec if sec.startswith("section:") else f"section:{sec}"
            if not self.node(sid): raise GraphError(f"section not found: {sid}", 404)
            ops.append({"op": "add_edge", "edge": {"from": nid, "to": sid,
                                                   "type": "law_section", "note": "graph-app"}})
        self._commit(ops)
        return self.node(nid)

    def _check_edge(self, frm, to, etype):
        if etype not in EDGE_TYPES: raise GraphError(f"edge type not editable here: {etype}")
        a, b = self.node(frm), self.node(to)
        if not a: raise GraphError(f"node not found: {frm}", 404)
        if not b: raise GraphError(f"node not found: {to} (edge to nonexistent node rejected)", 404)
        want = EDGE_TYPES[etype]
        if (a["type"], b["type"]) != want:
            raise GraphError(f"{etype} must be {want[0]} -> {want[1]}, got {a['type']} -> {b['type']}")
        return a, b

    def add_edge(self, frm, to, etype, note=""):
        self._check_edge(frm, to, etype)
        if any(e["from"] == frm and e["to"] == to and e["type"] == etype
               for e in self.graph["edges"]):
            raise GraphError(f"edge already exists: {frm} -> {to} ({etype})", 409)
        edge = {"from": frm, "to": to, "type": etype, "note": note.strip()}
        self._commit([{"op": "add_edge", "edge": edge}])
        return edge

    def remove_edge(self, frm, to, etype):
        self._check_edge(frm, to, etype)
        if not any(e["from"] == frm and e["to"] == to and e["type"] == etype
                   for e in self.graph["edges"]):
            raise GraphError(f"edge not found: {frm} -> {to} ({etype})", 404)
        if etype == "law_section":
            left = [e for e in self.graph["edges"]
                    if e["type"] == "law_section" and e["from"] == frm and e["to"] != to]
            if not left:
                raise GraphError("removing the last section of a law is rejected "
                                 "(law without section)")
        edge = {"from": frm, "to": to, "type": etype, "note": ""}
        self._commit([{"op": "remove_edge", "edge": edge}])
        return edge

    def link_law(self, law_id, target_id=None, target_type=None,
                 target_name="", target_title="", note=""):
        """Connect a law to a bot/web: existing node, or create + link atomically."""
        law = self.node(law_id)
        if not law or law["type"] != "law": raise GraphError(f"law not found: {law_id}", 404)
        ops = []
        if target_id:
            target = self.node(target_id)
            if not target: raise GraphError(f"node not found: {target_id}", 404)
            if target["type"] not in ("bot", "web"):
                raise GraphError("link target must be a bot or web node")
        else:
            if target_type not in ("bot", "web"):
                raise GraphError("target_type must be bot or web")
            name = (target_name or "").strip()
            if not SLUG_RE.match(name): raise GraphError(f"name must be a slug: {name}")
            target_id = f"{target_type}:{name}"
            if not self.node(target_id):
                ops.append({"op": "add_node", "node": {
                    "id": target_id, "type": target_type, "name": name,
                    "title": target_title.strip() or name}})
                if target_type == "bot" and GB.BOTS.get(name, (None,)*5)[4] \
                        and self.node("skill:payments_wallet_ledger"):
                    ops.append({"op": "add_edge", "edge": {
                        "from": target_id, "to": "skill:payments_wallet_ledger",
                        "type": "bot_skill", "note": "money bot"}})
            target = self.node(target_id) or ops[0]["node"]
        etype = f"law_{target['type']}"
        if any(e["from"] == law_id and e["to"] == target_id and e["type"] == etype
               for e in self.graph["edges"]):
            raise GraphError("law is already linked to that target", 409)
        ops.append({"op": "add_edge", "edge": {"from": law_id, "to": target_id,
                                               "type": etype, "note": note.strip()}})
        self._commit(ops)
        return self.node(target_id)

    def add_reference(self, law_id, label, path, note=""):
        """Reference a law to a place/file/URL as a reference node + edge."""
        law = self.node(law_id)
        if not law or law["type"] != "law": raise GraphError(f"law not found: {law_id}", 404)
        label, path = (label or "").strip(), (path or "").strip()
        if not label or not path: raise GraphError("reference needs a label and a path/URL")
        slug = re.sub(r"[^a-z0-9]+", "-", label.lower()).strip("-") or "ref"
        base, name, i = slug, slug, 2
        while self.node(f"reference:{name}"): name, i = f"{base}-{i}", i + 1
        nid = f"reference:{name}"
        ops = [{"op": "add_node", "node": {"id": nid, "type": "reference", "name": name,
                                           "title": label, "path": path,
                                           **({"note": note.strip()} if note.strip() else {})}},
               {"op": "add_edge", "edge": {"from": law_id, "to": nid,
                                           "type": "law_reference", "note": note.strip()}}]
        self._commit(ops)
        return self.node(nid)

    def delete_node(self, nid):
        n = self.node(nid)
        if not n: raise GraphError(f"node not found: {nid}", 404)
        if n["type"] not in DELETABLE:
            raise GraphError(f"only bot/web/reference nodes can be deleted, not {n['type']}")
        self._commit([{"op": "remove_node", "id": nid}])
        return {"deleted": nid}

# ---------- HTTP ----------
def make_handler(store):
    index = (HERE / "index.html").read_text(encoding="utf-8")
    class Handler(BaseHTTPRequestHandler):
        def log_message(self, *a): pass
        def _send(self, code, body, ctype="application/json; charset=utf-8"):
            data = body if isinstance(body, bytes) else body.encode("utf-8")
            self.send_response(code)
            self.send_header("Content-Type", ctype)
            self.send_header("Content-Length", str(len(data)))
            self.end_headers(); self.wfile.write(data)
        def _json(self, code, obj): self._send(code, json.dumps(obj, ensure_ascii=False))
        def do_GET(self):
            u = urlparse(self.path); q = parse_qs(u.query)
            try:
                if u.path == "/": self._send(200, index, "text/html; charset=utf-8")
                elif u.path == "/api/graph": self._json(200, store.graph)
                elif u.path == "/api/search":
                    self._json(200, {"results": store.search(
                        q.get("q", [""])[0], q.get("type", [None])[0] or None)})
                elif u.path == "/api/validate": self._json(200, store.validate())
                elif u.path == "/api/related":
                    self._json(200, {"results": store.related(
                        q.get("id", [""])[0], int(q.get("depth", ["2"])[0]))})
                else: self._json(404, {"error": "not found"})
            except GraphError as e: self._json(e.status, {"error": str(e)})
        def do_POST(self):
            u = urlparse(self.path)
            try:
                body = json.loads(self.rfile.read(int(self.headers.get("Content-Length", 0))) or b"{}")
                with store.lock:
                    if u.path == "/api/edit":
                        r = store.edit_node(body["id"], body.get("fields") or {})
                    elif u.path == "/api/nodes":
                        r = store.add_node(body["type"], body["name"], body.get("title", ""),
                                           body.get("sections"), body.get("path", ""),
                                           body.get("note", ""), skills=body.get("skills"))
                    elif u.path == "/api/edges":
                        r = store.add_edge(body["from"], body["to"], body["type"], body.get("note", ""))
                    elif u.path == "/api/edges/remove":
                        r = store.remove_edge(body["from"], body["to"], body["type"])
                    elif u.path == "/api/link":
                        r = store.link_law(body["law_id"], body.get("target_id"),
                                           body.get("target_type"), body.get("target_name", ""),
                                           body.get("target_title", ""), body.get("note", ""))
                    elif u.path == "/api/reference":
                        r = store.add_reference(body["law_id"], body.get("label", ""),
                                                body.get("path", ""), body.get("note", ""))
                    elif u.path == "/api/nodes/delete":
                        r = store.delete_node(body["id"])
                    else: return self._json(404, {"error": "not found"})
                self._json(200, {"ok": True, "result": r, "counts": store.graph["counts"]})
            except GraphError as e: self._json(e.status, {"error": str(e)})
            except (KeyError, ValueError) as e: self._json(400, {"error": f"bad request: {e}"})
    return Handler

def serve(store, host="127.0.0.1", port=8765):
    server = ThreadingHTTPServer((host, port), make_handler(store))
    print(f"graph-app: http://{host}:{server.server_address[1]}  "
          f"({store.graph['counts']['nodes']} nodes, {store.graph['counts']['edges']} edges)")
    return server

def main(argv=None):
    ap = argparse.ArgumentParser(description="Central graph app (LAW-GRAPH-01)")
    ap.add_argument("command", nargs="?", default="serve", choices=["serve", "search", "validate"])
    ap.add_argument("text", nargs="?", default="")
    ap.add_argument("--host", default="127.0.0.1"); ap.add_argument("--port", type=int, default=8765)
    ap.add_argument("--graph", default=None)
    a = ap.parse_args(argv)
    store = GraphStore(a.graph)
    if a.command == "search":
        for n in store.search(a.text): print(f"{n['id']}\t{n.get('title','')}")
        return 0
    if a.command == "validate":
        v = store.validate()
        for e in v["errors"]: print("ERROR:", e)
        for w in v["warnings"]: print("WARN:", w)
        print(f"validate: {len(v['errors'])} errors, {len(v['warnings'])} warnings")
        return 1 if v["errors"] else 0
    server = serve(store, a.host, a.port)
    try: server.serve_forever()
    except KeyboardInterrupt: pass
    finally: server.server_close()
    return 0

if __name__ == "__main__":
    sys.exit(main())
