from contextlib import asynccontextmanager
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from app.db import init_db, create_ticket, add_message, get_ticket, add_approval
from app.agent import answer_request
from app.tools import run_diagnostic, request_action

@asynccontextmanager
async def lifespan(app: FastAPI):
    init_db()
    yield

app=FastAPI(title="AI Agentic IT Support Assistant",version="1.0.0",
            description="Safety-first support assistant with retrieval and human approval.",lifespan=lifespan)

class TicketRequest(BaseModel):
    user: str = Field(min_length=1,max_length=80)
    message: str = Field(min_length=3,max_length=4000)

class ActionRequest(BaseModel):
    action: str

@app.get("/health")
def health():
    return {"status":"ok","service":"AI Agentic IT Support Assistant"}

@app.post("/tickets")
def create_support_ticket(payload: TicketRequest):
    ticket_id=create_ticket(payload.user,payload.message)
    result=answer_request(payload.message)
    add_message(ticket_id,"assistant",result["answer"])
    return {"ticket_id":ticket_id,**result}

@app.get("/tickets/{ticket_id}")
def read_ticket(ticket_id: int):
    data=get_ticket(ticket_id)
    if data is None: raise HTTPException(status_code=404,detail="Ticket not found")
    return data

@app.post("/tickets/{ticket_id}/diagnostics/{kind}")
def diagnostics(ticket_id: int,kind: str):
    if get_ticket(ticket_id) is None: raise HTTPException(status_code=404,detail="Ticket not found")
    return run_diagnostic(kind)

@app.post("/tickets/{ticket_id}/actions")
def propose_action(ticket_id: int,payload: ActionRequest):
    if get_ticket(ticket_id) is None: raise HTTPException(status_code=404,detail="Ticket not found")
    result=request_action(payload.action,ticket_id)
    if result["status"]=="pending_approval":
        result["approval_id"]=add_approval(ticket_id,payload.action)
    return result
