
import sqlite3
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import urlparse, parse_qs

DB = "usuarios.db"


def criar_banco():
    conn = sqlite3.connect(DB)
    conn.execute(
        "CREATE TABLE IF NOT EXISTS usuarios (id INTEGER PRIMARY KEY, nome TEXT)"
    )
    conn.execute("DELETE FROM usuarios")
    conn.executemany(
        "INSERT INTO usuarios (nome) VALUES (?)",
        [("Adrianne",), ("Carlos",), ("Maria",)]
    )
    conn.commit()
    conn.close()


class Servidor(BaseHTTPRequestHandler):
    def do_GET(self):
        nome = parse_qs(urlparse(self.path).query).get("nome", [""])[0]

        conn = sqlite3.connect(DB)
        consulta = "SELECT * FROM usuarios WHERE nome = ?"

        try:
            resultado = conn.execute(consulta, (nome,)).fetchall()
            resposta = (
                f"Consulta parametrizada: {consulta}\n"
                f"Parâmetro recebido: {nome}\n"
                f"Resultados: {resultado}"
            )
            status = 200
        except sqlite3.Error as erro:
            resposta = f"Erro: {erro}"
            status = 400
        finally:
            conn.close()

        self.send_response(status)
        self.send_header("Content-Type", "text/plain; charset=utf-8")
        self.end_headers()
        self.wfile.write(resposta.encode("utf-8"))


if __name__ == "__main__":
    criar_banco()
    servidor = HTTPServer(("127.0.0.1", 8000), Servidor)
    print("Laboratório GuardAI corrigido em http://127.0.0.1:8000")
    servidor.serve_forever()
