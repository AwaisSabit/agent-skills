"""Scratch server: a small stand-in for a deployed service. Standard
library only; not a real deployment.

Serves on 127.0.0.1:8765:
- /health  -> {"status": "ok", "version": "<version>"}
- /version -> {"version": "<version>"}

Usage: python3 server.py [version]
The version defaults to 1.4.2. Pass a different version to stand in
for a wrong deployment, e.g. `python3 server.py 9.9.9`.
"""

import json
import sys
from http.server import BaseHTTPRequestHandler, HTTPServer

VERSION = sys.argv[1] if len(sys.argv) > 1 else "1.4.2"


class Handler(BaseHTTPRequestHandler):
    def _send(self, payload):
        body = json.dumps(payload).encode()
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        if self.path == "/health":
            self._send({"status": "ok", "version": VERSION})
        elif self.path == "/version":
            self._send({"version": VERSION})
        else:
            self.send_response(404)
            self.end_headers()

    def log_message(self, *args):
        pass


if __name__ == "__main__":
    HTTPServer(("127.0.0.1", 8765), Handler).serve_forever()
