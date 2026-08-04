# Windows + VS Code setup

## 1. Install prerequisites

Install:

- Visual Studio Code
- Git for Windows
- Node.js LTS
- uv
- Docker Desktop later, when you start local Supabase

Restart VS Code after installing tools.

## 2. Open the starter project

Extract this folder somewhere simple, for example:

`C:\Dev\crm-saas`

In VS Code, choose **File > Open Workspace from File** and open:

`crm-saas.code-workspace`

Open the terminal with **View > Terminal** or **Ctrl+`**.

## 3. Verify tools

Run each command separately:

```powershell
git --version
node --version
npm --version
uv --version
```

Do not continue until all four print a version.

## 4. Create the Next.js frontend

Run this from the project root:

```powershell
npx create-next-app@latest apps/web --ts --eslint --tailwind --app --src-dir --import-alias "@/*" --use-npm --yes
```

Then start it:

```powershell
npm run web:dev
```

Open `http://localhost:3000`.

Stop it with **Ctrl+C** before using the same terminal for another server.

## 5. Prepare and run the FastAPI backend

Open a second terminal in VS Code. Run:

```powershell
cd apps/api
uv sync --all-groups
uv run fastapi dev app/main.py
```

Open:

- `http://127.0.0.1:8000/api/v1/health`
- `http://127.0.0.1:8000/docs`

Expected health result:

```json
{"status":"ok"}
```

Run backend tests:

```powershell
uv run pytest
```

Expected result: two tests pass.

## 6. Select the Python interpreter in VS Code

Press **Ctrl+Shift+P**.

Choose **Python: Select Interpreter**.

Select:

`apps\api\.venv\Scripts\python.exe`

## 7. Do not set up Supabase yet

First prove that both of these run:

- Next.js at port 3000
- FastAPI at port 8000

After that, install Docker Desktop, then run from the project root:

```powershell
npm install supabase --save-dev
npx supabase init
npx supabase start
```

Do not commit `.env` files or secret keys.
