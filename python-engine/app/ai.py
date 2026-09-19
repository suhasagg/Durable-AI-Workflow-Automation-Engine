import json
from agents import Agent,Runner
from .config import settings
from .contracts import Plan

planner=Agent(
 name="Workflow Planner",
 model=settings.openai_model,
 output_type=Plan,
 instructions="""Convert the business request into the smallest safe sequence of actions.
Allowed actions: get_customer, create_ticket, send_email, update_customer_note.
Mark create_ticket high/critical priority and update_customer_note as requiring approval.
Never invent actions outside the allowlist."""
)

verifier=Agent(
 name="Workflow Verifier",
 model=settings.openai_model,
 instructions="""Review execution results against the original goal.
Return a concise factual verification. Never claim an action succeeded when its result says failure."""
)

async def create_plan(request:str)->dict:
    r=await Runner.run(planner,request)
    return r.final_output.model_dump()

async def verify(request:str,results:list[dict])->str:
    r=await Runner.run(verifier,f"Goal:\n{request}\nResults:\n{json.dumps(results)}")
    return str(r.final_output)
