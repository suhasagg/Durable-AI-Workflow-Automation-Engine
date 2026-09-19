from datetime import timedelta
from temporalio import workflow
from temporalio.common import RetryPolicy
from .contracts import Approval

with workflow.unsafe.imports_passed_through():
    from .activities import plan_activity,execute_step_activity,compensate_activity,verify_activity

@workflow.defn
class DurableAIWorkflow:
    def __init__(self):
        self.status="CREATED"
        self.current_step=None
        self.approval:Approval|None=None
        self.results=[]
        self.verification=""

    @workflow.run
    async def run(self,input:dict)->dict:
        self.status="PLANNING"
        retry=RetryPolicy(maximum_attempts=3)
        plan=await workflow.execute_activity(
            plan_activity,input["request"],
            start_to_close_timeout=timedelta(seconds=90),retry_policy=retry)

        self.status="RUNNING"
        completed=[]
        for step in plan["steps"]:
            self.current_step=step["id"]
            if step.get("requires_approval"):
                self.status="WAITING_APPROVAL";self.approval=None
                await workflow.wait_condition(lambda:self.approval is not None)
                if not self.approval.approved:
                    self.status="REJECTED"
                    return self.snapshot(plan["goal"])

            try:
                result=await workflow.execute_activity(
                    execute_step_activity,
                    {"step":step,"tenant_id":input["tenant_id"],"workflow_id":workflow.info().workflow_id},
                    start_to_close_timeout=timedelta(seconds=30),retry_policy=retry)
                self.results.append(result);completed.append(step)
            except Exception as e:
                self.results.append({"step_id":step["id"],"success":False,"output":{},"error":str(e)})
                self.status="COMPENSATING"
                for done in reversed(completed):
                    await workflow.execute_activity(
                      compensate_activity,
                      {"tenant_id":input["tenant_id"],"workflow_id":workflow.info().workflow_id,
                       "step_id":done["id"],"action":done["action"]},
                      start_to_close_timeout=timedelta(seconds=30),retry_policy=retry)
                self.status="FAILED"
                return self.snapshot(plan["goal"])

        self.status="VERIFYING"
        self.verification=await workflow.execute_activity(
          verify_activity,{"request":input["request"],"results":self.results},
          start_to_close_timeout=timedelta(seconds=90),retry_policy=retry)
        self.status="COMPLETED"
        return self.snapshot(plan["goal"])

    @workflow.signal
    async def approve(self,approval:dict):
        self.approval=Approval(**approval)

    @workflow.query
    def state(self)->dict:
        return {"status":self.status,"current_step":self.current_step,
                "results":self.results,"verification":self.verification}

    def snapshot(self,goal):
        return {"status":self.status,"goal":goal,"results":self.results,
                "verification":self.verification}
