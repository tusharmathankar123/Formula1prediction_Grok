from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api import predictions, championship, strategy

app = FastAPI(
    title="Formula 1 Prediction Engine",
    description="Web API for race outcome probabilities, championship forecasts, and strategy analysis",
    version="0.1.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://127.0.0.1:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(predictions.router, prefix="/api/predictions", tags=["predictions"])
app.include_router(championship.router, prefix="/api/championship", tags=["championship"])
app.include_router(strategy.router, prefix="/api/strategy", tags=["strategy"])

@app.get("/")
async def root():
    return {"message": "F1 Prediction Engine API", "status": "running", "docs": "/docs"}

@app.get("/health")
async def health():
    return {"status": "healthy"}
