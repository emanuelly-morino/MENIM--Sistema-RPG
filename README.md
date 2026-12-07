# Sistema de Ficha de RPG — Grimório

**Nomes:** Emanuelly Hanada Morino, Isabelle Kathleen Rocha do Amaral, Mayara Cristina Schweder, Milena Leticia Hornburg e Nicole dos Santos 
**Turma:** 302 - Informática

## → Clonagem do Repositório

Para baixar o projeto do GitHub, utilizamos o comando:

```bash
git clone LINK_DO_REPOSITORIO
```

Depois, entramos na pasta do projeto:

```bash
cd "Sistema de Ficha de RPG"
```

## → Execução do BACKEND

Primeiramente, abrimos um terminal e entramos na pasta do backend:

```bash
cd backend
```

Em seguida, criamos o ambiente virtual:

```bash
py -m venv .venv
```

Ativamos o ambiente virtual utilizando:

```powershell
.\.venv\Scripts\Activate.ps1
```

Depois, instalamos as dependências necessárias:

```bash
py -m pip install -r requirements.txt
```

Por fim, iniciamos o servidor com o comando:

```bash
py run.py
```

O backend ficará disponível em:

http://localhost:5000

## → Execução do FRONTEND

Com o backend funcionando, abrimos um segundo terminal e entramos na pasta do frontend:

```bash
cd frontend
```

Instalamos as dependências:

```bash
npm install
```

Depois, iniciamos o frontend utilizando:

```bash
npm run dev
```

O sistema ficará disponível no navegador pelo endereço:

http://localhost:5173

**OBS:** É necessário manter os dois terminais abertos enquanto utilizamos o sistema, pois um executa o backend e o outro o frontend.

## → Execução utilizando DOCKER (opcional)

Também é possível iniciar o sistema utilizando o Docker.

Na pasta principal do projeto, executamos:

```bash
docker compose up --build
```

Assim, o Docker inicia o banco de dados, o backend e o frontend.

Para acessar o sistema, utilizamos:

http://localhost:5173

## → Finalização

Para encerrar os servidores, basta utilizar `Ctrl + C` nos terminais que estão executando o backend e o frontend.
