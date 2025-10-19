from fastapi import FastAPI
from app.api import routes_analyzer, routes_generator, routes_debugger

app = FastAPI(title="PipelineGPT", version="1.0")

app.include_router(routes_analyzer.router, prefix="/analyze", tags=["Analyzer"])
app.include_router(routes_generator.router, prefix="/generate", tags=["Generator"])
app.include_router(routes_debugger.router, prefix="/debug", tags=["Debugger"])

@app.get("/")
def root():
    return {"message": "PipelineGPT is running"}
