
import json, os, re, sys, threading, unittest, urllib.request, urllib.error
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from ara2038.core import DEMO, plan, grafico
from ara2038.web import PAGE
from ara2038.cli import make_server, PORT
class T(unittest.TestCase):
    def test_demo(self):
        r=plan(DEMO); self.assertEqual(r["total_demand"],4050.0); self.assertEqual(r["total_capacity"],5050.0)
        self.assertEqual(r["top_priority"],"North slope"); self.assertEqual(r["recommendation"],"expand")
    def test_status_bands(self):
        r=plan([{"name":"a","demand":96,"capacity":100,"urgency":1},{"name":"b","demand":80,"capacity":100,"urgency":1},{"name":"c","demand":10,"capacity":100,"urgency":1}])
        self.assertEqual(sorted(i["status"] for i in r["items"]),["critical","ok","watch"])
    def test_validation(self):
        for bad in ([], [{"name":"x","demand":1,"capacity":0,"urgency":1}], [{"name":"x","demand":1,"capacity":2,"urgency":9}]):
            with self.assertRaises(Exception): plan(bad)
    def test_math(self):
        r=plan([{"name":"x","demand":30,"capacity":40,"urgency":4}])
        self.assertEqual((r["items"][0]["utilization"],r["items"][0]["headroom"],r["items"][0]["score"]),(75.0,10.0,30.0))
    def test_grafico(self): self.assertEqual(grafico(),grafico()); self.assertIn("<svg",grafico())
    def test_trilingual(self):
        d=json.loads(re.search(r"const I18N=(\{.*?\});",PAGE,re.S).group(1))
        self.assertEqual(sorted(d["pt"]),sorted(d["en"])); self.assertEqual(sorted(d["es"]),sorted(d["en"]))
        self.assertIn("localStorage",PAGE); self.assertIn('data-l="pt"',PAGE); self.assertIn('data-l="es"',PAGE)
    def test_readmes(self):
        for f in ("README.md","README.pt-BR.md","README.es.md"):
            t=open(f).read(); self.assertIn("README.pt-BR.md",t); self.assertIn("README.es.md",t); self.assertIn("demo.gif",t)
    def test_api(self):
        self.assertEqual(PORT,20380); srv=make_server(0); port=srv.server_address[1]
        threading.Thread(target=srv.serve_forever,daemon=True).start()
        try:
            h=json.load(urllib.request.urlopen(f"http://127.0.0.1:{port}/api/health"))
            self.assertEqual(h,{"ok":True,"agente":"ara2038","porta":20380})
            d=json.load(urllib.request.urlopen(f"http://127.0.0.1:{port}/api/demo")); self.assertGreaterEqual(len(d["items"]),5)
            req=urllib.request.Request(f"http://127.0.0.1:{port}/api/plan",data=json.dumps({"items":[{"name":"x","demand":1,"capacity":2,"urgency":3}]}).encode(),headers={"Content-Type":"application/json"})
            self.assertEqual(json.load(urllib.request.urlopen(req))["items"][0]["utilization"],50.0)
            bad=urllib.request.Request(f"http://127.0.0.1:{port}/api/plan",data=b'{"items":[]}',headers={"Content-Type":"application/json"})
            with self.assertRaises(urllib.error.HTTPError) as cm: urllib.request.urlopen(bad)
            self.assertEqual(cm.exception.code,400)
            self.assertIn("ARA 2038",urllib.request.urlopen(f"http://127.0.0.1:{port}/").read().decode())
        finally: srv.shutdown()
if __name__=="__main__": unittest.main()
