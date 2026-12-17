"""CLI + local server for ARA 1362."""
import json
import sys
from http.server import BaseHTTPRequestHandler, HTTPServer

from .core import PORTA, VERSAO, archive, demo_records, demo_text, grafico_svg, parse_records
from .web import PAGINA_HTML


def make_handler():
    class Handler(BaseHTTPRequestHandler):
        def log_message(self, *args):
            pass

        def _send(self, status, body, ctype="application/json"):
            data = body.encode("utf-8")
            self.send_response(status)
            self.send_header("Content-Type", ctype)
            self.send_header("Content-Length", str(len(data)))
            self.end_headers()
            self.wfile.write(data)

        def do_GET(self):
            if self.path == "/":
                self._send(200, PAGINA_HTML, "text/html; charset=utf-8")
            elif self.path == "/api/health":
                self._send(200, json.dumps({"ok": True, "agente": "ara1362", "porta": PORTA}))
            elif self.path == "/api/demo":
                self._send(200, json.dumps(archive(demo_records())))
            else:
                self._send(404, json.dumps({"error": "not found"}))

        def do_POST(self):
            if self.path != "/api/archive":
                self._send(404, json.dumps({"error": "not found"}))
                return
            length = min(int(self.headers.get("Content-Length", 0)), 1_000_000)
            body = self.rfile.read(length).decode("utf-8")
            try:
                self._send(200, json.dumps(archive(parse_records(body))))
            except Exception as exc:  # noqa: BLE001
                self._send(400, json.dumps({"error": str(exc)}))

    return Handler


def main(argv=None):
    args = list(sys.argv[1:] if argv is None else argv)
    cmd = args[0] if args else "demo"
    if cmd in ("--version", "version"):
        print(f"ara1362 {VERSAO}")
    elif cmd == "demo":
        print(demo_text(), end="")
    elif cmd == "grafico":
        svg = grafico_svg()
        if len(args) > 1:
            with open(args[1], "w", encoding="utf-8") as fh:
                fh.write(svg)
        else:
            print(svg, end="")
    elif cmd == "archive":
        if len(args) < 2:
            print("usage: ara1362 archive <file.json>", file=sys.stderr)
            return 2
        try:
            with open(args[1], encoding="utf-8") as fh:
                result = archive(parse_records(fh.read()))
        except Exception as exc:  # noqa: BLE001
            print(f"error: {exc}", file=sys.stderr)
            return 1
        print(f"Archive: {result['total']} records · average completeness {result['average_completeness']}% · duplicates: {', '.join(result['duplicates']) or 'none'}")
        for item in result["items"]:
            miss = f" missing {', '.join(item['missing'])}" if item["missing"] else " complete"
            print(f"- {item['id']} {item['title']} ({item['region']}, {item['year']}) {item['completeness']}%{miss}")
    elif cmd == "serve":
        print(f"ARA 1362 Regional Culinary Archive at http://127.0.0.1:{PORTA}")
        HTTPServer(("127.0.0.1", PORTA), make_handler()).serve_forever()
    else:
        print(f"unknown command: {cmd}\nusage: ara1362 [demo|archive <file.json>|grafico [path]|serve|--version] [--lang en|pt|es]", file=sys.stderr)
        return 2
    return 0
