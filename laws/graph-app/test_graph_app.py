#!/usr/bin/env python3
"""Tests: search/edit/add/remove/link/reference, validation, save/load, HTTP.
Run: python3 -m unittest test_graph_app -v   (in this folder)
Uses only temp copies; the real GRAPH.json is never touched.
"""
import json, sys, tempfile, threading, unittest, urllib.request, urllib.error
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import app as graph_app

FIXTURE = {
    "law": "LAW-GRAPH-01", "sources": ["fixture"],
    "counts": {"nodes": 5, "edges": 3,
               "nodes_by_type": {"law": 2, "section": 2, "skill": 1},
               "edges_by_type": {"law_section": 2, "law_skill": 1}},
    "nodes": [
        {"id": "law:LAW-PAY-01", "type": "law", "name": "LAW-PAY-01",
         "title": "One shared payment path", "status": "registered", "sources": ["LAWS.md"]},
        {"id": "law:LAW-ORPHAN-01", "type": "law", "name": "LAW-ORPHAN-01",
         "title": "No section yet", "status": "referenced", "sources": ["LAWS.md"]},
        {"id": "section:backend", "type": "section", "name": "backend",
         "title_fa": "بک‌اند", "title_en": "backend"},
        {"id": "section:bot", "type": "section", "name": "bot",
         "title_fa": "ربات", "title_en": "bot"},
        {"id": "skill:payments_wallet_ledger", "type": "skill",
         "name": "payments_wallet_ledger", "title": "Payments", "sources": ["SKILL.md"]},
    ],
    "edges": [
        {"from": "law:LAW-PAY-01", "to": "section:backend", "type": "law_section", "note": ""},
        {"from": "law:LAW-PAY-01", "to": "section:bot", "type": "law_section", "note": ""},
        {"from": "law:LAW-PAY-01", "to": "skill:payments_wallet_ledger",
         "type": "law_skill", "note": ""},
    ],
}

class StoreTest(unittest.TestCase):
    def setUp(self):
        self.td = tempfile.TemporaryDirectory()
        root = Path(self.td.name)
        self.gp, self.mp = root / "GRAPH.json", root / "GRAPH.md"
        self.gp.write_text(json.dumps(FIXTURE), encoding="utf-8")
        self.store = graph_app.GraphStore(self.gp, self.mp)

    def tearDown(self): self.td.cleanup()

    def test_search(self):
        self.assertEqual([n["name"] for n in self.store.search("payment", "law")], ["LAW-PAY-01"])
        self.assertIn("payments_wallet_ledger",
                      [n["name"] for n in self.store.search("payment")])
        self.assertEqual(len(self.store.search("", "section")), 2)
        self.assertEqual(self.store.search("no-such-thing"), [])

    def test_search_persian_and_no_substring_noise(self):
        # fixture has no Persian nodes; normalization/synonyms must not crash or substring-match
        self.assertEqual(self.store.search("پرداخت", "law")[0]["name"], "LAW-PAY-01")
        self.assertEqual(self.store.search("member"), [])
        self.assertEqual(self.store.search("locks"), [])
        self.assertEqual(self.store.search("file"), [])
        self.assertEqual(self.store.search("payment bot", "law")[0]["name"], "LAW-PAY-01")

    def test_edit_law_and_section(self):
        self.store.edit_node("law:LAW-PAY-01", {"title": "Edited title"})
        self.store.edit_node("section:backend", {"title_fa": "بک‌اند تازه"})
        self.assertEqual(self.store.node("law:LAW-PAY-01")["title"], "Edited title")
        self.assertEqual(self.store.node("section:backend")["title_fa"], "بک‌اند تازه")
        with self.assertRaises(graph_app.GraphError):
            self.store.edit_node("law:LAW-NOPE-01", {"title": "x"})

    def test_add_remove_law_section_edge(self):
        self.store.add_edge("law:LAW-ORPHAN-01", "section:bot", "law_section")
        self.assertNotIn("law without section: LAW-ORPHAN-01",
                         self.store.validate()["errors"])
        self.store.remove_edge("law:LAW-PAY-01", "section:bot", "law_section")
        # last section removal is rejected
        with self.assertRaises(graph_app.GraphError):
            self.store.remove_edge("law:LAW-PAY-01", "section:backend", "law_section")
        # duplicate edge rejected
        with self.assertRaises(graph_app.GraphError):
            self.store.add_edge("law:LAW-PAY-01", "section:backend", "law_section")

    def test_edge_to_nonexistent_rejected(self):
        with self.assertRaises(graph_app.GraphError):
            self.store.add_edge("law:LAW-PAY-01", "section:ghost", "law_section")
        with self.assertRaises(graph_app.GraphError):
            self.store.add_edge("law:LAW-PAY-01", "bot:ghost", "law_bot")
        with self.assertRaises(graph_app.GraphError):  # wrong types
            self.store.add_edge("law:LAW-PAY-01", "section:bot", "law_bot")

    def test_add_law_needs_section(self):
        with self.assertRaises(graph_app.GraphError):
            self.store.add_node("law", "LAW-NEW-01", "No section")
        node = self.store.add_node("law", "LAW-NEW-01", "With section", sections=["backend"], skills=["payments_wallet_ledger"])
        self.assertEqual(node["id"], "law:LAW-NEW-01")
        with self.assertRaises(graph_app.GraphError):  # duplicate
            self.store.add_node("law", "LAW-NEW-01", "Again", sections=["backend"])

    def test_link_bot_and_web(self):
        bot = self.store.link_law("law:LAW-PAY-01", target_type="bot",
                                  target_name="creator", target_title="Creator bot")
        self.assertEqual(bot["id"], "bot:creator")
        self.store.add_node("web", "panel", "Panel web")
        self.store.link_law("law:LAW-PAY-01", target_id="web:panel")
        types = {e["type"] for e in self.store.graph["edges"]}
        self.assertTrue({"law_bot", "law_web"} <= types)
        with self.assertRaises(graph_app.GraphError):  # already linked
            self.store.link_law("law:LAW-PAY-01", target_id="web:panel")
        self.store.remove_edge("law:LAW-PAY-01", "bot:creator", "law_bot")

    def test_reference_to_place(self):
        ref = self.store.add_reference("law:LAW-PAY-01", "wallet code",
                                       "~/workspace/src/wallet", "where it lives")
        self.assertEqual(ref["type"], "reference")
        self.assertTrue(any(e["type"] == "law_reference" and e["to"] == ref["id"]
                            for e in self.store.graph["edges"]))
        with self.assertRaises(graph_app.GraphError):
            self.store.add_reference("law:LAW-PAY-01", "", "")

    def test_validate_flags_law_without_section_and_dangling(self):
        v = self.store.validate()
        self.assertIn("law without section: LAW-ORPHAN-01", v["errors"])
        broken = json.loads(json.dumps(self.store.graph))
        broken["edges"].append({"from": "law:LAW-PAY-01", "to": "bot:ghost",
                                "type": "law_bot", "note": ""})
        self.assertTrue(any("dangling" in e for e in self.store.validate(broken)["errors"]))

    def test_save_load_roundtrip_and_md_rebuilt(self):
        self.store.link_law("law:LAW-PAY-01", target_type="bot", target_name="creator",
                            target_title="Creator bot")
        self.store.add_reference("law:LAW-PAY-01", "wallet code", "~/workspace/src/wallet")
        self.assertTrue((Path(self.td.name) / "GRAPH.manual.json").is_file())
        md = self.mp.read_text(encoding="utf-8")
        self.assertIn("Creator bot", md); self.assertIn("~/workspace/src/wallet", md)
        again = graph_app.GraphStore(self.gp, self.mp)  # reload from disk
        self.assertIsNotNone(again.node("bot:creator"))
        self.assertEqual(len(again.ops), len(self.store.ops))
        # manual ops replay onto a fresh base graph (graph_build rebuild path)
        base = json.loads(json.dumps(FIXTURE))
        graph_app.GB.apply_manual_ops(base, again.ops)
        self.assertIsNotNone(next((n for n in base["nodes"] if n["id"] == "bot:creator"), None))
        self.assertEqual(base["counts"]["nodes"], again.graph["counts"]["nodes"])

    def test_skill_audit_catches_missing_source(self):
        with tempfile.TemporaryDirectory() as td:
            custom = Path(td) / "custom"; (custom / "ghost_skill").mkdir(parents=True)
            missing, inv = graph_app.GB.audit_skill_sources(
                self.store.graph, custom, Path(td) / "none")
            self.assertEqual(inv["custom_skills"], 1)
            self.assertTrue(any("ghost_skill" in m for m in missing))

class RealGraphTest(unittest.TestCase):
    """Court 2026-12-31 invariants on the real central graph."""
    @classmethod
    def setUpClass(cls):
        cls.store = graph_app.GraphStore()

    def test_uploader_laws_all_present_admitted(self):
        laws = {n["name"]: n for n in self.store.graph["nodes"] if n["type"] == "law"}
        for i in range(1, 7):
            law = laws[f"LAW-BOT-UPLOADER-0{i}"]
            self.assertEqual(law["status"], "admitted")
            self.assertFalse(law["title"][0].isdigit(), law["title"])
        self.assertIsNotNone(self.store.node("bot:uploader"))

    def test_every_bot_has_own_laws_and_no_wrong_orders(self):
        for slug in graph_app.GB.BOTS:
            bot = self.store.node(f"bot:{slug}")
            self.assertIsNotNone(bot, slug)
            self.assertGreater(bot["law_count"], 0, slug)
            if slug != "uploader":
                self.assertNotIn("C-UPBACKUP", bot.get("orders") or [], slug)
        music = self.store.node("bot:music-bot")
        self.assertLessEqual(len(music.get("orders") or []), 10)

    def test_persian_and_concept_search(self):
        self.assertEqual(self.store.search("آپلودر")[0]["id"], "bot:uploader")
        self.assertEqual(self.store.search("LAW-BOT-UPLOADER-02")[0]["id"],
                         "law:LAW-BOT-UPLOADER-02")
        for q in ["محافظ", "پرداخت", "فایل", "کد", "قفل", "پشتیبان",
                  "delivery", "file-codes", "guardian-gate", "AES-256-GCM",
                  "C-UPBACKUP", "kit/payments", "backup", "RLS",
                  "member.check", "PriceSet", "entitlement", "uploader delivery"]:
            self.assertTrue(self.store.search(q), q)
        self.assertNotIn("skill:identify_film_from_plot",
                         [n["id"] for n in self.store.search("member")])
        self.assertEqual(self.store.search("custom-skills"), [])
        self.assertEqual(self.store.search("06, admitted"), [])

    def test_related_does_not_explode_through_hubs(self):
        rel = self.store.related("bot:uploader", depth=2)
        self.assertLess(len(rel), len(self.store.graph["nodes"]) // 2)
        ids = {r["node"]["id"] for r in rel}
        for i in range(1, 7):
            self.assertIn(f"law:LAW-BOT-UPLOADER-0{i}", ids)
        for gl in ["LAW-MONEY-01", "LAW-PAY-01", "LAW-CACHE-01",
                   "LAW-TENANT-01", "LAW-GRAPH-01", "LAW-DAFTAR-01"]:
            self.assertIn(f"law:{gl}", ids)

class HttpTest(unittest.TestCase):
    def test_server_pages_and_api(self):
        with tempfile.TemporaryDirectory() as td:
            gp = Path(td) / "GRAPH.json"
            gp.write_text(json.dumps(FIXTURE), encoding="utf-8")
            store = graph_app.GraphStore(gp, Path(td) / "GRAPH.md")
            server = graph_app.serve(store, "127.0.0.1", 0)
            port = server.server_address[1]
            t = threading.Thread(target=server.serve_forever, daemon=True); t.start()
            try:
                page = urllib.request.urlopen(f"http://127.0.0.1:{port}/", timeout=5).read().decode()
                self.assertIn("گراف مرکزی", page); self.assertIn("فهرست قوانین", page)
                found = json.loads(urllib.request.urlopen(
                    f"http://127.0.0.1:{port}/api/search?q=payment", timeout=5).read())
                self.assertEqual(found["results"][0]["name"], "LAW-PAY-01")
                req = urllib.request.Request(
                    f"http://127.0.0.1:{port}/api/link",
                    data=json.dumps({"law_id": "law:LAW-PAY-01", "target_type": "web",
                                     "target_name": "panel", "target_title": "Panel"}).encode(),
                    headers={"Content-Type": "application/json"})
                self.assertTrue(json.loads(urllib.request.urlopen(req, timeout=5).read())["ok"])
                bad = urllib.request.Request(
                    f"http://127.0.0.1:{port}/api/edges",
                    data=json.dumps({"from": "law:LAW-PAY-01", "to": "section:ghost",
                                     "type": "law_section"}).encode(),
                    headers={"Content-Type": "application/json"})
                with self.assertRaises(urllib.error.HTTPError) as cm:
                    urllib.request.urlopen(bad, timeout=5)
                self.assertEqual(cm.exception.code, 404)
            finally:
                server.shutdown(); server.server_close()

if __name__ == "__main__":
    unittest.main()
