# CRM SaaS API

From this directory:

```powershell
uv sync --all-groups
uv run fastapi dev app/main.py
```

Open:

- API: `http://127.0.0.1:8000`
- Health check: `http://127.0.0.1:8000/api/v1/health`
- Interactive API docs: `http://127.0.0.1:8000/docs`

Run tests:

```powershell
uv run pytest
```
