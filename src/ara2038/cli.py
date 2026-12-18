
import json, sys
from http.server import BaseHTTPRequestHandler, HTTPServer
from .core import DEMO, plan, grafico
from .web import PAGE
PORT=20380
def demo_text():
    r=plan(DEMO); lines=["ARA 2038 — Wildfire Detection Drone Planner (demo, 2026-12-18)"]
    for i in r["items"]:
        lines.append(f"- {i['name']:<22} {i['demand']}/{i['capacity']} ha  {i['utilization']}%  headroom {i['headroom']}  score {i['score']}  {i['status']}")
    lines.append(f"total {r['total_demand']}/{r['total_capacity']} ha · utilization {r['utilization']}% · {r['alerts']} alerts · top {r['top_priority']} · {r['recommendation']}")
    return "\n".join(lines)
class H(BaseHTTPRequestHandler):
    def log_message(self,*a): pass
    def _send(self,code,ctype,body):
        b=body.encode(); self.send_response(code); self.send_header("Content-Type",ctype); self.send_header("Content-Length",str(len(b))); self.end_headers(); self.wfile.write(b)
    def do_GET(self):
        if self.path=="/": self._send(200,"text/html; charset=utf-8",PAGE)
        elif self.path=="/api/health": self._send(200,"application/json",json.dumps({"ok":True,"agente":"ara2038","porta":PORT}))
        elif self.path=="/api/demo": self._send(200,"application/json",json.dumps(plan(DEMO)))
        else: self._send(404,"application/json",json.dumps({"error":"not found"}))
    def do_POST(self):
        if self.path!="/api/plan": return self._send(404,"application/json",json.dumps({"error":"not found"}))
        try:
            body=json.loads(self.rfile.read(int(self.headers.get("Content-Length",0))))
            self._send(200,"application/json",json.dumps(plan(body["items"])))
        except Exception as e: self._send(400,"application/json",json.dumps({"error":str(e)}))
def make_server(port=PORT): return HTTPServer(("127.0.0.1",port),H)
def main(argv=None):
    args=[x for x in (argv if argv is not None else sys.argv[1:]) if not x.startswith("--lang")]
    cmd=args[0] if args else "demo"
    try:
        if cmd in ("--version","version"): print("ara2038 1.0.0")
        elif cmd=="demo": print(demo_text())
        elif cmd=="plan": print(json.dumps(plan(json.load(open(args[1]))["items"]),indent=2))
        elif cmd=="grafico":
            if len(args)>1: open(args[1],"w").write(grafico())
            else: sys.stdout.write(grafico())
        elif cmd=="serve":
            print(f"http://127.0.0.1:{PORT}"); make_server().serve_forever()
        else:
            print("usage: demo | plan <file.json> | grafico [out.svg] | serve | --version [--lang en|pt|es]",file=sys.stderr); return 2
    except Exception as e:
        print("error:",e,file=sys.stderr); return 2
    return 0
