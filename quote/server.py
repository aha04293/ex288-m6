import http.server
import os

QUOTE = os.environ.get("QUOTE_OF_DAY", "no quote")


def build_info():
    try:
        with open("/opt/app-root/src/build-info.txt") as f:
            return f.read().strip()
    except OSError:
        return "no build info"


class Handler(http.server.BaseHTTPRequestHandler):
    def do_GET(self):
        body = f"quote={QUOTE}\n{build_info()}\n".encode()
        self.send_response(200)
        self.send_header("Content-Type", "text/plain")
        self.end_headers()
        self.wfile.write(body)


print("quote listening on 8080", flush=True)
http.server.HTTPServer(("0.0.0.0", 8080), Handler).serve_forever()
