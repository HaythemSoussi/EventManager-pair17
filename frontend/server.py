
import os
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

BACKEND_URL = os.environ.get(
    "BACKEND_URL", "http://backend-service:8000"
).rstrip("/")

API_PREFIXES = ("/events", "/participants")


class EventManagerHandler(SimpleHTTPRequestHandler):

    def proxy_request(self):
        path = self.path.split("?", 1)[0]

        if not any(
            path == prefix or path.startswith(prefix + "/")
            for prefix in API_PREFIXES
        ):
            return False

        body = None
        if self.command in ("POST", "PUT", "PATCH"):
            length = int(self.headers.get("Content-Length", 0))
            body = self.rfile.read(length) if length else None

        headers = {
            "Accept": self.headers.get("Accept", "*/*"),
        }

        content_type = self.headers.get("Content-Type")
        if content_type:
            headers["Content-Type"] = content_type

        request = Request(
            f"{BACKEND_URL}{self.path}",
            data=body,
            headers=headers,
            method=self.command,
        )

        try:
            with urlopen(request, timeout=15) as response:
                status = response.status
                response_body = response.read()
                response_type = response.headers.get(
                    "Content-Type", "application/json"
                )
        except HTTPError as error:
            status = error.code
            response_body = error.read()
            response_type = error.headers.get(
                "Content-Type", "application/json"
            )
        except URLError as error:
            self.log_error("Backend request failed: %s", error)
            status = 502
            response_body = b'{"detail":"Backend service unavailable"}'
            response_type = "application/json"

        self.send_response(status)
        self.send_header("Content-Type", response_type)
        self.send_header("Content-Length", str(len(response_body)))
        self.end_headers()
        self.wfile.write(response_body)
        return True

    def do_GET(self):
        if not self.proxy_request():
            super().do_GET()

    def do_POST(self):
        if not self.proxy_request():
            self.send_error(404)

    def do_PUT(self):
        if not self.proxy_request():
            self.send_error(404)

    def do_PATCH(self):
        if not self.proxy_request():
            self.send_error(404)

    def do_DELETE(self):
        if not self.proxy_request():
            self.send_error(404)


if __name__ == "__main__":
    server = ThreadingHTTPServer(
        ("0.0.0.0", 8080), EventManagerHandler
    )
    server.serve_forever()
