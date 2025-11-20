from flask import Flask, request, jsonify, render_template
from datetime import datetime, timedelta
import os

app = Flask(__name__)

clientes = []
agendamentos = []

def gerar_horarios(data):
    base = datetime.strptime(data, "%Y-%m-%d")
    horarios = []
    for h in range(8, 18):
        horarios.append((base + timedelta(hours=h)).strftime("%Y-%m-%d %H:00"))
    return horarios

@app.route("/")
def home():
    return render_template("index.html", clientes=clientes, agendamentos=agendamentos)

@app.route("/cadastrar_cliente", methods=["POST"])
def cadastrar_cliente():
    nome = request.form.get("nome")
    email = request.form.get("email")
    telefone = request.form.get("telefone")

    novo = {
        "id": len(clientes) + 1,
        "nome": nome,
        "email": email,
        "telefone": telefone
    }
    clientes.append(novo)
    return render_template("index.html", msg="Cliente cadastrado com sucesso!", clientes=clientes, agendamentos=agendamentos)

@app.route("/agendar", methods=["POST"])
def agendar():
    cliente_id = int(request.form.get("cliente_id"))
    servico = request.form.get("servico")
    data = request.form.get("data")
    hora = request.form.get("hora")

    data_hora = f"{data} {hora}:00"

    novo = {
        "id": len(agendamentos) + 1,
        "cliente_id": cliente_id,
        "servico": servico,
        "data_hora": data_hora
    }
    agendamentos.append(novo)

    return render_template("index.html", msg="Agendamento realizado com sucesso!", clientes=clientes, agendamentos=agendamentos)

@app.route("/horarios")
def horarios():
    data = request.args.get("data")
    horarios_totais = gerar_horarios(data)

    reservados = [x["data_hora"] for x in agendamentos]

    livres = [h for h in horarios_totais if h not in reservados]
    return jsonify(livres)

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
