from pydantic_settings import BaseSettings,SettingsConfigDict
class Settings(BaseSettings):
    openai_api_key:str
    openai_model:str="gpt-5.6-luna"
    temporal_address:str="localhost:7233"
    temporal_namespace:str="default"
    task_queue:str="ai-workflows"
    java_action_url:str="http://localhost:8081"
    model_config=SettingsConfigDict(env_file=".env",extra="ignore")
settings=Settings()
