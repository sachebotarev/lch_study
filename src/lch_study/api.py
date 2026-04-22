from __future__ import annotations

from fastapi import FastAPI

from lch_study.app import run


app = FastAPI(title="lch-study")


@app.get("/")
async def root() -> dict[str, str]:
    return {
        "message": "Service is running. Use GET /test to call the LLM endpoint."
    }


@app.get("/test")
@app.get("/test/")
async def test() -> dict[str, str]:
    return {"response": run()}

