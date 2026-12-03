import os
from http.server import BaseHTTPRequestHandler, HTTPServer


HOME_BANNER = (
    "Ministry Administrative Services Portal | "
    "Portail des services administratifs du Ministère"
)


class PortalHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/health":
            self.send_response(200)
            self.send_header("Content-Type", "text/plain")
            self.end_headers()
            self.wfile.write(b"OK")
            return

        if self.path == "/":
            self.send_response(200)
            self.send_header("Content-Type", "text/plain; charset=utf-8")
            self.end_headers()
            self.wfile.write(HOME_BANNER.encode("utf-8"))
            return

        self.send_response(404)
        self.end_headers()


if __name__ == "__main__":
    port = int(os.environ.get("PORT", "8000"))
    server = HTTPServer(
        ("0.0.0.0", port),
        PortalHandler
    )
    print(f"Portal listening on port {port}", flush=True)
    server.serve_forever()
