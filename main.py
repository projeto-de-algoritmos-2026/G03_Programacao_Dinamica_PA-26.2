import argparse
import webbrowser

from web.server import criar_servidor


def main():
    parser = argparse.ArgumentParser(description="Mini-Git Diff (Patience Diff com Programacao Dinamica)")
    parser.add_argument("--porta", type=int, default=8000, help="porta do servidor local (padrao: 8000)")
    parser.add_argument("--sem-navegador", action="store_true", help="nao abre o navegador automaticamente")
    args = parser.parse_args()

    servidor = criar_servidor(args.porta)
    url = f"http://localhost:{args.porta}"
    print(f"Mini-Git Diff rodando em {url} (Ctrl+C para encerrar)")
    if not args.sem_navegador:
        webbrowser.open(url)
    try:
        servidor.serve_forever()
    except KeyboardInterrupt:
        print("\nEncerrado.")
    finally:
        servidor.server_close()


if __name__ == "__main__":
    main()
