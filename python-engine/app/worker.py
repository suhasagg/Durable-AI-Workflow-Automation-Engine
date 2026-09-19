import asyncio
from temporalio.client import Client
from temporalio.worker import Worker
from .config import settings
from .workflows import DurableAIWorkflow
from .activities import plan_activity,execute_step_activity,compensate_activity,verify_activity

async def main():
    client=await Client.connect(settings.temporal_address,namespace=settings.temporal_namespace)
    worker=Worker(client,task_queue=settings.task_queue,
      workflows=[DurableAIWorkflow],
      activities=[plan_activity,execute_step_activity,compensate_activity,verify_activity])
    await worker.run()

if __name__=="__main__": asyncio.run(main())
