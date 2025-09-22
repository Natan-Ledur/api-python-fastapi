# API Portfólio Python (FastAPI)

Uma API completa para portfólio de desenvolvedor Python usando FastAPI, com autenticação JWT, CRUD de Projetos e Tarefas, testes automatizados e documentação automática via OpenAPI.

## Principais recursos
- Autenticação e registro de usuários (JWT)
- CRUD de Projetos
- CRUD de Tarefas vinculadas a Projetos
- Banco de dados SQLite via SQLAlchemy
- Validação com Pydantic
- Testes com pytest
- Documentação interativa em `/docs`

## Requisitos
- Python 3.10+

## Como executar (Windows PowerShell)
```powershell
# 1) (Opcional) Criar e ativar ambiente virtual
python -m venv .venv
. .\.venv\Scripts\Activate.ps1

# 2) Instalar dependências
pip install -r requirements.txt

# 3) Variáveis de ambiente (opcional: crie um .env a partir do .env.example)
Copy-Item .env.example .env

# 4) Rodar a API (hot-reload para desenvolvimento)
uvicorn app.main:app --reload
# Abra: http://127.0.0.1:8000/docs

# 5) Rodar testes
pytest -q
```

## Estrutura do projeto
```
projeto01/
  app/
    __init__.py
    main.py
    database.py
    models.py
    schemas.py
    security.py
    deps.py
    routers/
      __init__.py
      auth.py
      projects.py
      tasks.py
  tests/
    __init__.py
    test_auth.py
    test_projects.py
    test_tasks.py
  requirements.txt
  .env.example
  README.md
  .gitignore
```

## Endpoints principais
- `POST /auth/signup` — cria usuário
- `POST /auth/login` — autentica e retorna JWT
- `GET /projects` — lista projetos do usuário
- `POST /projects` — cria projeto
- `GET /projects/{id}` — obtém projeto
- `PUT /projects/{id}` — atualiza projeto
- `DELETE /projects/{id}` — remove projeto
- `GET /projects/{project_id}/tasks` — lista tarefas do projeto
- `POST /projects/{project_id}/tasks` — cria tarefa
- `PUT /tasks/{id}` — atualiza tarefa
- `DELETE /tasks/{id}` — remove tarefa

## Notas
- Este projeto foi pensado para portfolio: código limpo, testes, documentação e boas práticas.
- Fácil de evoluir para Postgres e deploy em serviços como Railway/Render.

## Licença
MIT