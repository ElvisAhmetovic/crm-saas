from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(
    title="CRM SaaS API",
    version="0.1.0",
)

# Development-only origin. Move this to environment-based settings before deployment.
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
async def root() -> dict[str, str]:
    return {"message": "CRM SaaS API is running"}


@app.get("/api/v1/health")
async def health() -> dict[str, str]:
    return {"status": "ok"}
