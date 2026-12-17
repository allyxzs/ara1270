import json
from http.server import BaseHTTPRequestHandler, HTTPServer
from .core import analyze, demo_payload
from .web import PAGE

PORTA = 12700

class Handler(BaseHTTPRequestHandler):
    def log_message(self, *args):
        pass
    def _send(self, code, body, ctype="application/json"):
        raw = body.encode() if isinstance(body, str) else json.dumps(body).encode()
        self.send_response(code)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(raw)))
        self.end_headers()
        self.wfile.write(raw)
    def do_GET(self):
        if self.path == "/":
            self._send(200, PAGE, "text/html; charset=utf-8")
        elif self.path == "/api/health":
            self._send(200, {"ok": True, "agente": "ara1270", "porta": PORTA})
        elif self.path == "/api/demo":
            self._send(200, demo_payload())
        else:
            self._send(404, {"error": "not found"})
    def do_POST(self):
        if self.path != "/api/funil":
            return self._send(404, {"error": "not found"})
        try:
            body = json.loads(self.rfile.read(int(self.headers.get("Content-Length", 0))))
            self._send(200, analyze(body["stages"]))
        except Exception as e:  # invalid input -> 400, honest error
            self._send(400, {"error": str(e)})

def serve():
    print(f"ARA 1270 on http://127.0.0.1:{PORTA}")
    HTTPServer(("127.0.0.1", PORTA), Handler).serve_forever()
