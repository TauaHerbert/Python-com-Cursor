# Gerenciador de Tarefas — Flask

Aplicação web para gerenciar tarefas: adicionar, completar, desfazer, editar e excluir. Os dados são salvos em JSON e persistem entre reinicializações.

## Visão Geral

Sistema simples de lista de tarefas em Flask. As tarefas ficam em memória durante a execução e são gravadas em `tarefas.json` sempre que há alteração. Na inicialização, o app carrega os dados desse arquivo.

## Tecnologias

- **Python** — Linguagem
- **Flask** — Framework web
- **Jinja2** — Templates HTML (incluído no Flask)
- **JSON** — Armazenamento dos dados

## Estrutura

```
aplicacao-web-flask/
├── app.py          # Rotas e lógica
├── modelos/        # Templates HTML
│   ├── index.html  # Lista e formulário de adicionar
│   └── editar.html # Formulário de edição
├── tarefas.json    # Dados (criado automaticamente)
└── README.md
```

## Executar

```bash
# A partir da raiz do repositório:
cd aplicacao-web-flask
python app.py
```

Acesse: **http://127.0.0.1:5000**
