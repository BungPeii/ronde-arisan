#!/usr/bin/env python3
"""Local plain-HTTP reverse proxy to the Onyx testnet RPC.

gnokey's tm2 client ignores the VM egress CONNECT proxy, so direct TLS
to rpc.onyx.testnets.gno.land fails. This proxy listens on
127.0.0.1:26657 and forwards requests through the https_proxy from the
environment. Usage: python3 scripts/gno-rpc-proxy.py &
Then: gnokey query ... -remote 127.0.0.1:26657
"""
import os
import urllib.request
from http.server import BaseHTTPRequestHandler, HTTPServer

TARGET = "https://rpc.onyx.testnets.gno.land:443"


class Handler(BaseHTTPRequestHandler):
    def _forward(self, method):
        length = int(self.headers.get("Content-Length") or 0)
        body = self.rfile.read(length) if length else None
        req = urllib.request.Request(
            TARGET + self.path,
            data=body,
            method=method,
            headers={"Content-Type": self.headers.get("Content-Type", "application/json")},
        )
        try:
            with urllib.request.urlopen(req, timeout=30) as resp:
                data = resp.read()
                self.send_response(resp.status)
                self.send_header("Content-Type", resp.headers.get("Content-Type", "application/json"))
                self.send_header("Content-Length", str(len(data)))
                self.end_headers()
                self.wfile.write(data)
        except Exception as e:  # noqa: BLE001 - report upstream failure plainly
            msg = f"proxy error: {e}".encode()
            self.send_response(502)
            self.send_header("Content-Length", str(len(msg)))
            self.end_headers()
            self.wfile.write(msg)

    def do_GET(self):
        self._forward("GET")

    def do_POST(self):
        self._forward("POST")

    def log_message(self, *args):
        pass


if __name__ == "__main__":
    print("proxy 127.0.0.1:26657 ->", TARGET, "via", os.environ.get("https_proxy", "(direct)"))
    HTTPServer(("127.0.0.1", 26657), Handler).serve_forever()
