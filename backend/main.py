import os
from fastapi import FastAPI

PORT = int(os.getenv("PORT", "3001"))

app = FastAPI(
    title="CyberClaw Lab Backend",
    description="Minimal FastAPI backend for CyberClaw Lab project",
    version="0.1.0"
)


@app.get("/")
async def root():
    return {"message": "Welcome to CyberClaw Lab Backend", "version": "0.1.0"}


@app.get("/health")
async def health_check():
    return {"status": "healthy", "service": "backend"}


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=PORT)
