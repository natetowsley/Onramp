from fastapi import FastAPI, Response
from fastapi.middleware.cors import CORSMiddleware

from backend.db import check_db
from backend.routers import imports

app = FastAPI(title="Onramp API")
app.include_router(imports.router)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:4200"],
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/api/health")
def health(response: Response):
    db_ok = check_db()
    if not db_ok:
        response.status_code = 503
    return {
        "status": "ok" if db_ok else "degraded",
        "database": "ok" if db_ok else "unreachable",
    }
