from fastapi import FastAPI, HTTPException
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
from researcher.agent import ConsultantResearcher
from researcher.models import ResearchTask, SynthesisReport
import uvicorn

app = FastAPI()

# Input model for the API
class ResearchRequest(BaseModel):
    objective: str

@app.post("/research")
async def perform_research(request: ResearchRequest):
    try:
        agent = ConsultantResearcher()
        task = ResearchTask(objective=request.objective)
        report = await agent.run_task(task)
        return report
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

# Serve static files for the frontend
app.mount("/", StaticFiles(directory="static", html=True), name="static")

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
