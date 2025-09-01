from fastapi import FastAPI
from pydantic import BaseModel
import uvicorn

from l1_simple_processor import simple_processor
from l2_router import router_agent
from l3_tool_calling import tool_calling_agent
from l4_multi_step_agent import MultiStepAgent
from l5 import AutonomousAgent


app = FastAPI(title="Task 2")

class QueryRequest(BaseModel):
    user_query: str

# Root Route
@app.get("/")
async def root():
    return {"message": "Welcome to the Task 2 API!"}

# Level 1 - Simple Processing
@app.post("/l1")
async def process_l1(request: QueryRequest):
    result = simple_processor(request.user_query)
    return {"response": result}

# Level 2 - Router Agent
@app.post("/l2")
async def process_l2(request: QueryRequest):
    result = router_agent(request.user_query)
    return {"response": result}

# Level 3 - Tool Calling Agent
@app.post("/l3")
async def process_l3(request: QueryRequest):
    result = tool_calling_agent(request.user_query)
    return {"response": result}

# Level 4 - Multi Step Agent
@app.post("/l4")
async def process_l4(request: QueryRequest):
    agent = MultiStepAgent()
    result = agent.run(request.user_query)
    return {"response": result}

# Level 5 - Autonomous Agent
@app.post("/l5")
async def process_l5(request: QueryRequest):
    agent = AutonomousAgent()
    result = agent.run(request.user_query)
    return {"response": result}

if __name__ == "__main__":
    uvicorn.run(app, port=8080)
