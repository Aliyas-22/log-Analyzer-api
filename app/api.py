from fastapi import FastAPI
from router.loganalyzer import router as log_router

app = FastAPI(
    title="Log Analyzer API",
    description="Analyze application logs by level",
    version="1.0.0"
)

@app.get("/")
def root():
    return {"message": "Log Analyzer API running"}

app.include_router(log_router)


