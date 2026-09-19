import uuid
from fastapi import FastAPI,HTTPException
from temporalio.client import Client
from prometheus_client import Counter,make_asgi_app
from .config import settings
from .contracts import WorkflowRequest,Approval
from .workflows import DurableAIWorkflow

app=FastAPI(title="Durable AI Workflow Automation Engine",version="1.0.0")
app.mount("/metrics",make_asgi_app())
STARTED=Counter("durable_ai_workflows_started_total","Workflows started")
client=None

@app.on_event("startup")
async def startup():
    global client
    client=await Client.connect(settings.temporal_address,namespace=settings.temporal_namespace)

@app.get("/health")
async def health():return {"status":"ok"}

@app.post("/v1/workflows")
async def start(req:WorkflowRequest):
    wid="aiwf-"+uuid.uuid4().hex[:12]
    await client.start_workflow(DurableAIWorkflow.run,req.model_dump(),
      id=wid,task_queue=settings.task_queue)
    STARTED.inc();return {"workflow_id":wid,"status":"STARTED"}

@app.get("/v1/workflows/{wid}")
async def status(wid:str):
    try:return await client.get_workflow_handle(wid).query(DurableAIWorkflow.state)
    except Exception as e:raise HTTPException(404,str(e))

@app.post("/v1/workflows/{wid}/approve")
async def approve(wid:str,a:Approval):
    await client.get_workflow_handle(wid).signal(DurableAIWorkflow.approve,a.model_dump())
    return {"workflow_id":wid,"signal":"approval_sent"}
