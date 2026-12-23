<<<<<<< HEAD
from pathlib import Path
from dotenv import load_dotenv
import os
from functools import lru_cache
from langchain_openai import ChatOpenAI


ROOT = Path(__file__).resolve().parents[1]
load_dotenv(ROOT / '.env')


@lru_cache(maxsize=1)
def get_llm():
    return ChatOpenAI(model=os.getenv('OPENAI_MODEL', 'gpt-4o-mini'), temperature=0, timeout=60, max_retries=1)
=======
from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    aws_access_key_id: str = ''
    aws_secret_access_key: str = ''
    aws_session_token: str = ''
    aws_region: str = 'us-east-1'
    bedrock_chat_model: str = 'amazon.nova-lite-v1:0'
    bedrock_embed_model: str = 'amazon.titan-embed-text-v2:0'
    pinecone_api_key: str = ''
    pinecone_index: str = 'enterprise-multi-agent'
    pinecone_cloud: str = 'aws'
    pinecone_region: str = 'us-east-1'
    database_url: str = ''
    rius_api_key: str = ''
    rius_service_name: str = 'enterprise-multi-agent'
    rius_capture_content: bool = False
    enable_nemo: bool = True
    model_config = SettingsConfigDict(env_file='.env', extra='ignore')

    
settings=Settings()
>>>>>>> 4e8619e6b77487b112e7b1a1e8dba40170085955
