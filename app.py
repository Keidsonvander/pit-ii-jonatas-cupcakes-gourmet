from flask import Flask, render_template, request, jsonify
import sqlite3
from pathlib import Path

app = Flask(__name__)
DB_PATH = Path(__file__).with_name("cupcakes.db")

PRODUTOS = [
    {"id": 1, "nome": "Cupcake de Chocolate", "descricao": "Massa de chocolate com cobertura cremosa.", "preco": 8.50},
    {"id": 2, "nome": "Cupcake de Morango", "descricao": "Baunilha, creme e morango.", "preco": 9.00},
    {"id": 3, "nome": "Cupcake de Baunilha", "descricao": "Massa leve com cobertura artesanal.", "preco": 8.00},
    {"id": 4, "nome": "Cupcake Red Velvet", "descricao": "Red velvet com cream cheese.", "preco": 10.00},
]


def conexao():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    with conexao() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS pedidos (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                cliente TEXT NOT NULL,
                telefone TEXT NOT NULL,
                endereco TEXT NOT NULL,
                pagamento TEXT NOT NULL,
                entrega TEXT NOT NULL,
                itens TEXT NOT NULL,
                total REAL NOT NULL,
                status TEXT NOT NULL DEFAULT 'Pedido recebido',
                criado_em DATETIME DEFAULT CURRENT_TIMESTAMP
            )
        """)


@app.route("/")
def inicio():
    return render_template("index.html", produtos=PRODUTOS)


@app.post("/api/pedidos")
def criar_pedido():
    dados = request.get_json(silent=True) or {}
    cliente = str(dados.get("cliente", "")).strip()
    telefone = str(dados.get("telefone", "")).strip()
    endereco = str(dados.get("endereco", "")).strip()
    pagamento = str(dados.get("pagamento", "")).strip()
    entrega = str(dados.get("entrega", "")).strip()
    itens = dados.get("itens", [])

    if not all([cliente, telefone, endereco, pagamento, entrega]):
        return jsonify({"ok": False, "mensagem": "Preencha todos os campos obrigatórios."}), 400
    if not isinstance(itens, list) or not itens:
        return jsonify({"ok": False, "mensagem": "Adicione pelo menos um cupcake ao carrinho."}), 400

    mapa = {p["id"]: p for p in PRODUTOS}
    total = 0.0
    resumo = []
    for item in itens:
        try:
            pid = int(item.get("id"))
            qtd = int(item.get("quantidade", 0))
        except (TypeError, ValueError):
            continue
        if pid in mapa and qtd > 0:
            produto = mapa[pid]
            total += produto["preco"] * qtd
            resumo.append(f'{produto["nome"]} x{qtd}')

    if not resumo:
        return jsonify({"ok": False, "mensagem": "Itens inválidos no pedido."}), 400

    with conexao() as conn:
        cur = conn.execute(
            "INSERT INTO pedidos (cliente, telefone, endereco, pagamento, entrega, itens, total) VALUES (?, ?, ?, ?, ?, ?, ?)",
            (cliente, telefone, endereco, pagamento, entrega, "; ".join(resumo), round(total, 2)),
        )
        pedido_id = cur.lastrowid

    return jsonify({
        "ok": True,
        "pedido_id": pedido_id,
        "total": round(total, 2),
        "status": "Pedido recebido",
        "mensagem": "Pedido registrado com sucesso!"
    })


if __name__ == "__main__":
    init_db()
    app.run(debug=True)
