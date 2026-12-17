import json, os, sys, threading, unittest, urllib.request
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from gestor_recrutamento.core import analyze, demo, grafico_svg
from gestor_recrutamento.web import PAGE
from gestor_recrutamento import server

ROOT = os.path.join(os.path.dirname(__file__), "..")
KEYS = ['k_title', 'k_sub', 'k_hero', 'k_kpi1', 'k_kpi2', 'k_kpi3', 'k_ok', 'k_err', 'k_note', 'k_conv', 'k_days', 'k_click']

class TestCore(unittest.TestCase):
    def test_demo_numbers(self):
        d = demo()
        self.assertEqual(d["applicants"], 420)
        self.assertEqual(d["hire_rate_pct"], 2.6)
        self.assertEqual(d["bottleneck"], "Final")
        self.assertEqual(d["bottleneck_conv_pct"], 33.3)
        self.assertEqual(d["total_avg_days"], 23)
    def test_conversions(self):
        convs = [i["conv"] for i in demo()["items"]]
        self.assertEqual(convs, [100.0, 50.0, 40.0, 33.3, 50.0, 78.6])
    def test_invalid(self):
        with self.assertRaises(ValueError):
            analyze([{"name": "Only", "candidates": 1}])
        with self.assertRaises(ValueError):
            analyze([{"name": "A", "candidates": -1}, {"name": "B", "candidates": 1}])
    def test_grafico_deterministic(self):
        self.assertEqual(grafico_svg(), grafico_svg())
        self.assertIn("Applied", grafico_svg())

class TestTrilingual(unittest.TestCase):
    def test_page_keys_equivalent(self):
        for k in KEYS:
            self.assertEqual(PAGE.count(k + ":"), 3, k)
        for frag in ('data-lang="en"', 'data-lang="pt"', 'data-lang="es"', "localStorage", "ara1270-lang"):
            self.assertIn(frag, PAGE)
    def test_readmes_cross_link(self):
        for f in ("README.md", "README.pt-BR.md", "README.es.md"):
            raw = open(os.path.join(ROOT, f), encoding="utf-8").read()
            for link in ("README.md", "README.pt-BR.md", "README.es.md", "assets/demo.gif"):
                self.assertIn(link, raw, f"{f} missing {link}")

class TestServer(unittest.TestCase):
    def test_health_demo_post(self):
        srv = server.HTTPServer(("127.0.0.1", 0), server.Handler)
        port = srv.server_address[1]
        t = threading.Thread(target=srv.serve_forever, daemon=True); t.start()
        try:
            health = json.load(urllib.request.urlopen(f"http://127.0.0.1:{port}/api/health"))
            self.assertEqual(health, {"ok": True, "agente": "ara1270", "porta": 12700})
            demo_r = json.load(urllib.request.urlopen(f"http://127.0.0.1:{port}/api/demo"))
            self.assertEqual(len(demo_r["items"]), 6)
            req = urllib.request.Request(f"http://127.0.0.1:{port}/api/funil",
                data=json.dumps({"stages": [{"name": "A", "candidates": 10, "avg_days": 1},
                                             {"name": "B", "candidates": 5, "avg_days": 2}]}).encode(),
                headers={"Content-Type": "application/json"})
            post = json.load(urllib.request.urlopen(req))
            self.assertEqual(post["hire_rate_pct"], 50.0)
        finally:
            srv.shutdown()

if __name__ == "__main__":
    unittest.main()
