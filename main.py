from fastapi import FastAPI
from app.routers.insight_router import router as insight_router
from app.routers.saju_router import router as saju_router

app = FastAPI(title="Ungyul AI API")

app.include_router(insight_router)
app.include_router(saju_router)


@app.get("/health")
def health():
    return {"status": "ok"}
