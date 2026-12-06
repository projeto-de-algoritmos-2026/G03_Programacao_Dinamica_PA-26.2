import json
import webbrowser
from http.server import HTTPServer, BaseHTTPRequestHandler
from pathlib import Path

from lis_anchors import encontrar_ancoras_lis
from dp_alignment import alinhar_bloco_dp


def executar_patience_diff(texto_a: str, texto_b: str) -> dict:
    linhas_a = texto_a.splitlines()
    linhas_b = texto_b.splitlines()

    # 1. Executa LIS para achar ancoras
    resultado_lis = encontrar_ancoras_lis(linhas_a, linhas_b)
    ancoras = resultado_lis["ancoras"]

    # Adiciona sentinelas no inicio (-1, -1) e no fim (len_a, len_b)
    pontos_corte = [{"idx_a": -1, "idx_b": -1, "texto": None}]
    pontos_corte.extend(ancoras)
    pontos_corte.append({"idx_a": len(linhas_a), "idx_b": len(linhas_b), "texto": None})

    diff_final = []
    blocos_dp = []

    # 2. Para cada intervalo entre duas ancoras consecutivas, executa Alinhamento DP
    for k in range(len(pontos_corte) - 1):
        inicio_a = pontos_corte[k]["idx_a"] + 1
        fim_a = pontos_corte[k + 1]["idx_a"]

        inicio_b = pontos_corte[k]["idx_b"] + 1
        fim_b = pontos_corte[k + 1]["idx_b"]

        sub_a = linhas_a[inicio_a:fim_a]
        sub_b = linhas_b[inicio_b:fim_b]

        if sub_a or sub_b:
            resultado_bloco = alinhar_bloco_dp(sub_a, sub_b)
            blocos_dp.append(resultado_bloco)
            diff_final.extend(resultado_bloco["operacoes"])

        ancora_atual = pontos_corte[k + 1]
        if ancora_atual["texto"] is not None:
            diff_final.append({
                "tipo": "ancora",
                "texto": ancora_atual["texto"]
            })

    return {
        "lis": resultado_lis,
        "blocos_dp": blocos_dp,
        "diff_final": diff_final
    }


class DiffHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/":
            html = Path(__file__).with_name("index.html").read_text(encoding="utf-8")
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.end_headers()
            self.wfile.write(html.encode("utf-8"))
        else:
            self.send_error(404)

    def do_POST(self):
        if self.path == "/api/diff":
            tamanho = int(self.headers.get("Content-Length", 0))
            corpo = json.loads(self.rfile.read(tamanho).decode("utf-8"))
            resultado = executar_patience_diff(corpo["texto_a"], corpo["texto_b"])

            self.send_response(200)
            self.send_header("Content-Type", "application/json; charset=utf-8")
            self.end_headers()
            self.wfile.write(json.dumps(resultado, ensure_ascii=False).encode("utf-8"))

    def log_message(self, format, *args):
        pass


if __name__ == "__main__":
    porta = 8000
    url = f"http://localhost:{porta}"
    print(f"Mini-Git Diff rodando em {url} (Ctrl+C para encerrar)")
    webbrowser.open(url)
    HTTPServer(("localhost", porta), DiffHandler).serve_forever()
    