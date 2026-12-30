"""Local demo. Build in a temporary directory and serve this page only."""

import ctypes as c
import json
import subprocess
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path
from tempfile import TemporaryDirectory

HERE = Path(__file__).resolve().parent
SRC = HERE.parent / "src"

PORT = 8213


def build(folder):
    global lib
    target = folder / "native.so"
    subprocess.run(
        [
            "cc",
            "-std=c11",
            "-O2",
            "-shared",
            "-fPIC",
            *["s21_string.c", "s21_string_bonus.c", "s21_another_string.c"],
            "-lm",
            "-o",
            target,
        ],
        cwd=SRC,
        check=True,
    )
    lib = c.CDLL(str(target))


def run(data):
    op = data["op"]
    text = data["text"].encode()
    if (
        op not in ("to_lower", "to_upper", "trim", "insert")
        or len(text) > 8192
        or b"\0" in text
    ):
        raise ValueError
    fn = getattr(lib, "s21_" + op)
    fn.restype = c.c_void_p
    args = [text]
    if op == "trim":
        args.append(None)
    if op == "insert":
        extra = data["extra"].encode()
        if len(extra) > 512 or b"\0" in extra:
            raise ValueError
        args.extend((extra, c.c_ulong(len(text))))
    p = fn(*args)
    if not p:
        raise ValueError
    try:
        out = c.string_at(p)
        return {"text": out.decode(), "bytes": len(out), "hex": out[:24].hex(" ")}
    finally:
        c.CDLL(None).free(c.c_void_p(p))


class Page(BaseHTTPRequestHandler):
    def reply(self, data, mime, status=200):
        self.send_response(status)
        self.send_header("Content-Type", mime + "; charset=utf-8")
        self.send_header("Content-Length", str(len(data)))
        self.send_header("Cache-Control", "no-store")
        self.send_header("X-Content-Type-Options", "nosniff")
        self.send_header(
            "Content-Security-Policy",
            "default-src 'self'; frame-ancestors 'none'; base-uri 'none'",
        )
        self.end_headers()
        self.wfile.write(data)

    def do_GET(self):
        routes = {
            "/": ("index.html", "text/html"),
            "/app.js": ("app.js", "text/javascript"),
            "/style.css": ("style.css", "text/css"),
        }
        if self.path not in routes:
            return self.send_error(404)
        filename, mime = routes[self.path]
        self.reply((HERE / filename).read_bytes(), mime)

    def do_POST(self):
        host = self.headers.get("Host")
        if (
            self.path != "/run"
            or host not in (f"127.0.0.1:{PORT}", f"localhost:{PORT}")
            or self.headers.get("Origin", "http://" + host) != "http://" + host
            or self.headers.get_content_type() != "application/json"
        ):
            return self.send_error(403)
        try:
            size = int(self.headers.get("Content-Length", 0))
            if not 0 < size <= 65536:
                raise ValueError
            request = json.loads(self.rfile.read(size))
            if not isinstance(request, dict) or any(
                not isinstance(request.get(key), str) for key in ("op", "text", "extra")
            ):
                raise ValueError
            data = json.dumps(run(request), allow_nan=False)
            self.reply(data.encode(), "application/json")
        except (
            KeyError,
            ValueError,
            OverflowError,
            TypeError,
            RecursionError,
            subprocess.TimeoutExpired,
        ):
            self.reply(
                b'{"error":"Check the input and try again."}', "application/json", 400
            )


if __name__ == "__main__":
    with TemporaryDirectory() as folder:
        build(Path(folder))
        with HTTPServer(("127.0.0.1", PORT), Page) as server:
            print(f"Open http://127.0.0.1:{PORT}/", flush=True)
            server.serve_forever()
