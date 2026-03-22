"""
Aplicação web de gerenciamento de tarefas.
Utiliza Flask para rotas, Jinja2 para templates e JSON para persistência.
Estrutura de tarefa: {"id": int, "texto": str, "feito": bool}
"""
import json
from flask import Flask, render_template, request, redirect

app = Flask(__name__, template_folder="modelos")

tarefas = []
proximo_id = 1

ARQUIVO_DADOS = "tarefas.json"


def carregar_dado():
    """
    Carrega tarefas e proximo_id do arquivo JSON.
    Chamado na inicialização. Em FileNotFoundError, mantém lista vazia.
    """
    global proximo_id, tarefas
    try:
        with open(ARQUIVO_DADOS, "r", encoding="utf-8") as f:
            dado = json.load(f)
            tarefas = dado["tarefas"]
            proximo_id = dado["proximo_id"]
    except FileNotFoundError:
        pass


def salvar_dado():
    """
    Persiste tarefas e proximo_id no arquivo JSON.
    Chamado após toda alteração nas tarefas.
    """
    with open(ARQUIVO_DADOS, "w", encoding="utf-8") as f:
        json.dump({"proximo_id": proximo_id, "tarefas": tarefas}, f, ensure_ascii=False, indent=2)


def adicionar_tarefa(texto):
    """
    Adiciona nova tarefa à lista com o próximo ID disponível.
    Define feito=False e chama salvar_dado().
    """
    global proximo_id
    tarefas.append({"id": proximo_id, "texto": texto, "feito": False})
    proximo_id += 1
    salvar_dado()


def completar_tarefa(id):
    """
    Marca a tarefa com o id informado como concluída (feito=True).
    """
    for tarefa in tarefas:
        if tarefa["id"] == id:
            tarefa["feito"] = True
            break
    salvar_dado()


def desfazer_tarefa(id):
    """
    Desmarca a tarefa, retornando ao estado pendente (feito=False).
    """
    for tarefa in tarefas:
        if tarefa["id"] == id:
            tarefa["feito"] = False
            break
    salvar_dado()


def excluir_tarefa(id):
    """
    Remove a tarefa da lista filtrando por id.
    """
    global tarefas
    tarefas = [t for t in tarefas if t["id"] != id]
    salvar_dado()


def editar_tarefa(id, novo_texto):
    """
    Atualiza o texto da tarefa com o id informado.
    """
    for tarefa in tarefas:
        if tarefa["id"] == id:
            tarefa["texto"] = novo_texto
            break
    salvar_dado()


carregar_dado()


@app.route("/")
def index():
    """
    Página principal. Ordena tarefas (pendentes primeiro) e renderiza index.html.
    """
    tarefas_classificadas = sorted(tarefas, key=lambda t: t["feito"])
    return render_template("index.html", tarefas=tarefas_classificadas)


@app.route("/adicionar", methods=["POST"])
def adicionar():
    """
    Processa o formulário de nova tarefa. Recebe texto_tarefa via POST.
    Redireciona para / após adicionar.
    """
    texto_tarefa = request.form.get("texto_tarefa", "").strip()
    if texto_tarefa:
        adicionar_tarefa(texto_tarefa)
    return redirect("/")


@app.route("/completar/<int:id>")
def completar(id):
    """
    Marca tarefa como concluída e redireciona para /.
    """
    completar_tarefa(id)
    return redirect("/")


@app.route("/desfazer/<int:id>")
def desfazer(id):
    """
    Desmarca tarefa e redireciona para /.
    """
    desfazer_tarefa(id)
    return redirect("/")


@app.route("/excluir/<int:id>")
def excluir(id):
    """
    Exclui a tarefa e redireciona para /.
    """
    excluir_tarefa(id)
    return redirect("/")


@app.route("/editar/<int:id>", methods=["GET", "POST"])
def editar(id):
    """
    GET: exibe formulário de edição com o texto atual.
    POST: processa a alteração e redireciona para /.
    Se tarefa não existir, redireciona para /.
    """
    tarefa = next((t for t in tarefas if t["id"] == id), None)
    if tarefa is None:
        return redirect("/")
    if request.method == "POST":
        novo_texto = request.form.get("texto_tarefa", "").strip()
        if novo_texto:
            editar_tarefa(id, novo_texto)
        return redirect("/")
    return render_template("editar.html", tarefa=tarefa)


if __name__ == "__main__":
    app.run(debug=True)
