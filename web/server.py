import json
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path

from patience_diff import executar_patience_diff

PAGINA = Path(__file__).with_name("index.html")


class DiffHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/":
            html = PAGINA.read_text(encoding="utf-8")
            self._responder(200, "text/html; charset=utf-8", html.encode("utf-8"))
        else:
            self.send_error(404)

    def do_POST(self):
        if self.path != "/api/diff":
            self.send_error(404)
            return
        try:
            tamanho = int(self.headers.get("Content-Length", 0))
            corpo = json.loads(self.rfile.read(tamanho).decode("utf-8"))
            resultado = executar_patience_diff(corpo["texto_a"], corpo["texto_b"])
        except (ValueError, KeyError, TypeError, AttributeError):
            self.send_error(400, "Envie JSON com os campos texto_a e texto_b")
            return
        dados = json.dumps(resultado, ensure_ascii=False).encode("utf-8")
        self._responder(200, "application/json; charset=utf-8", dados)

    def _responder(self, status: int, tipo: str, corpo: bytes):
        self.send_response(status)
        self.send_header("Content-Type", tipo)
        self.send_header("Content-Length", str(len(corpo)))
        self.end_headers()
        self.wfile.write(corpo)

    def log_message(self, format, *args):
        pass


def criar_servidor(porta: int = 8000) -> HTTPServer:
    return HTTPServer(("localhost", porta), DiffHandler)
