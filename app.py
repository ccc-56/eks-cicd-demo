import json
import os
from http.server import BaseHTTPRequestHandler, HTTPServer

APP_VERSION = "bad-version"


def build_payload():
    return {
        "version": APP_VERSION,
        "commit": os.getenv("APP_COMMIT", "local"),
        "pod": os.getenv("POD_NAME", "local"),
    }


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/healthz":
            self.send_response(200)
            self.end_headers()
            self.wfile.write(b"ok\n")
            return

        body = (json.dumps(build_payload()) + "\n").encode()
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.end_headers()
        self.wfile.write(body)


if __name__ == "__main__":
    HTTPServer(("0.0.0.0", 8080), Handler).serve_forever()
