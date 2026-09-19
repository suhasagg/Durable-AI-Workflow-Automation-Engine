import httpx
from temporalio import activity
from .ai import create_plan,verify
from .config import settings

@activity.defn
async def plan_activity(request:str)->dict:
    return await create_plan(request)

@activity.defn
async def execute_step_activity(payload:dict)->dict:
    step=payload["step"]; tenant=payload["tenant_id"]; workflow_id=payload["workflow_id"]
    headers={"X-Tenant-Id":tenant,"Idempotency-Key":f"{workflow_id}:{step['id']}"}
    async with httpx.AsyncClient(timeout=20) as client:
        r=await client.post(f"{settings.java_action_url}/api/actions/{step['action']}",
                            headers=headers,json=step["arguments"])
        r.raise_for_status()
        return {"step_id":step["id"],"success":True,"output":r.json(),"error":""}

@activity.defn
async def compensate_activity(payload:dict)->dict:
    # Demo compensation is explicit and idempotent.
    async with httpx.AsyncClient(timeout=20) as client:
        r=await client.post(f"{settings.java_action_url}/api/compensate",
          headers={"X-Tenant-Id":payload["tenant_id"],
                   "Idempotency-Key":"compensate:"+payload["workflow_id"]+":"+payload["step_id"]},
          json=payload)
        r.raise_for_status();return r.json()

@activity.defn
async def verify_activity(payload:dict)->str:
    return await verify(payload["request"],payload["results"])
