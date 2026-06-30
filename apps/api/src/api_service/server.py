from __future__ import annotations

import json
import os
from http import HTTPStatus
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlparse


def build_health_payload() -> dict[str, str]:
    return {
        "status": "ok",
        "service": "api",
        "version": os.getenv("APP_VERSION", "dev"),
    }


def build_message_payload() -> dict[str, str]:
    return {
        "message": os.getenv("API_MESSAGE", "hello from the api"),
        "service": "api",
    }


class ApiHandler(BaseHTTPRequestHandler):
    server_version = "ci-lab-api/1.0"

    def do_GET(self) -> None:
        path = urlparse(self.path).path
        if path == "/healthz":
            self._send_json(HTTPStatus.OK, build_health_payload())
            return
        if path == "/api/message":
            self._send_json(HTTPStatus.OK, build_message_payload())
            return
        self._send_json(HTTPStatus.NOT_FOUND, {"error": "not_found", "path": path})

    def log_message(self, format: str, *args: object) -> None:
        if os.getenv("QUIET_HTTP_LOGS", "false").lower() != "true":
            super().log_message(format, *args)

    def _send_json(self, status: HTTPStatus, payload: dict[str, str]) -> None:
        body = json.dumps(payload, sort_keys=True).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)


def run() -> None:
    port = int(os.getenv("PORT", "8080"))
    server = ThreadingHTTPServer(("0.0.0.0", port), ApiHandler)
    print(f"api listening on :{port}")
    server.serve_forever()
