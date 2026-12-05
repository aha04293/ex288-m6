import http.server
import os
import socket


class Handler(http.server.BaseHTTPRequestHandler):
    def send(self, code, body):
        self.send_response(code)
        self.send_header("Content-Type", "text/plain")
        self.end_headers()
        self.wfile.write((body + "\n").encode())

    def do_GET(self):
        if self.path == "/db":
            host = os.environ.get("DB_HOST")
            if not host:
                return self.send(500, "db ng no DB_HOST")
            if not os.environ.get("DB_PASSWORD"):
                return self.send(500, "db ng no DB_PASSWORD")
            try:
                socket.create_connection((host, 5432), timeout=2).close()
                return self.send(200, f"db ok {host}")
            except OSError as e:
                return self.send(500, f"db ng {e}")
        self.send(200, "catalog ok")


print("catalog listening on 8080", flush=True)
http.server.HTTPServer(("0.0.0.0", 8080), Handler).serve_forever()
