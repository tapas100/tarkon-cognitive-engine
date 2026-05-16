from fastapi import FastAPI

app = FastAPI(title="Tarkon Cognitive Engine", version="0.1.0")


@app.get("/health")
async def health() -> dict:
    return {"status": "ok", "service": "tarkon-cognitive-engine"}
