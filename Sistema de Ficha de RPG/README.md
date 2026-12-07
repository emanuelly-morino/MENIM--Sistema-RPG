# Grimório — Fichas de RPG D&D 5e

Aplicação web full-stack para criação, gerenciamento e consulta de personagens de Dungeons & Dragons 5e.

## Arquitetura

- `backend/`: API Flask, SQLAlchemy, motor de regras D&D e testes Pytest.
- `frontend/`: interface React/TypeScript com assistente de criação e ficha em abas.
- PostgreSQL em produção; SQLite para desenvolvimento local.

As oito entidades principais são `Personagem`, `Raca`, `ClasseRPG`, `Antecedente`, `Equipamento`, `Pericia`, `Magia` e `Talento`.

## Executar localmente

### Back-end

```powershell
cd backend
py -m venv .venv
.\.venv\Scripts\Activate.ps1
py -m pip install -r requirements.txt
py run.py
```

API disponível em `http://localhost:5000/api/v1`.

### Front-end

```powershell
cd frontend
npm install
npm run dev
```

Interface disponível em `http://localhost:5173`.

### Docker Compose

Na raiz do projeto, execute:

```powershell
docker compose up --build
```

Interface disponível em `http://localhost:5173`; a API é encaminhada pelo frontend e o banco PostgreSQL fica disponível na porta `5432`.

## Testes

```powershell
cd backend
py -m pytest -q
```
