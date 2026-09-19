from pydantic import BaseModel,Field
class WorkflowRequest(BaseModel):
    request:str=Field(min_length=3,max_length=20000)
    tenant_id:str=Field(min_length=1,max_length=100)
class Approval(BaseModel):
    approved:bool
    reason:str=""
class Step(BaseModel):
    id:str
    action:str
    arguments:dict
    risk:str="low"
    requires_approval:bool=False
class Plan(BaseModel):
    goal:str
    steps:list[Step]
class StepResult(BaseModel):
    step_id:str
    success:bool
    output:dict={}
    error:str=""
class WorkflowResult(BaseModel):
    status:str
    goal:str
    results:list[StepResult]
