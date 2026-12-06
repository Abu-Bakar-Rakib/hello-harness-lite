import json
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import urlparse, parse_qs

class Handler(BaseHTTPRequestHandler):
    def _send(self, data):
        body = json.dumps(data).encode()
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        parsed = urlparse(self.path)
        path = parsed.path
        query = parse_qs(parsed.query)
        if path == "/":
            self._send({"message": "Hello from Harness Lite!", "status": "ok"})
        elif path == "/health":
            self._send({"status": "healthy"})
        elif path.startswith("/hello/"):
            name = path.split("/hello/")[1] or "friend"
            self._send({"message": f"Hello, {name}!"})
        elif path == "/add":
            a = int(query.get("a", ["0"])[0])
            b = int(query.get("b", ["0"])[0])
            self._send({"a": a, "b": b, "result": a + b})
        else:
            self.send_response(404)
            self.end_headers()

    def log_message(self, format, *args):
        pass

if __name__ == "__main__":
    server = HTTPServer(("0.0.0.0", 8000), Handler)
    print("Running on http://localhost:8000")
    server.serve_forever()