<<<<<<< HEAD
import os
from functools import lru_cache
from uuid import uuid4
from datetime import datetime, timezone
from pinecone import Pinecone, ServerlessSpec
from pinecone.exceptions import PineconeApiException
import time
import logging
from langchain_openai import OpenAIEmbeddings



def initialize_index(pc, timeout=180):
    name = os.getenv('PINECONE_INDEX_NAME', 'travel-support-memory')
    if name not in pc.list_indexes().names():
        try:
            pc.create_index(name=name, dimension=1536, metric='cosine',
                            spec=ServerlessSpec(cloud=os.getenv('PINECONE_CLOUD', 'aws'),
                                                region=os.getenv('PINECONE_REGION', 'us-east-1')),
                            timeout=timeout)
        except PineconeApiException as exc:
            if exc.status != 409:
                raise
    deadline = time.monotonic() + timeout
    while True:
        info = pc.describe_index(name)
        if info.dimension != 1536 or info.metric != 'cosine' or info.vector_type != 'dense':
            raise RuntimeError(f'Index {name} must be dense, 1536-dimensional and cosine. Choose another PINECONE_INDEX_NAME.')
        if info.status['ready']:
            logging.info('Pinecone index %s is ready', name)
            return pc.Index(host=info.host)
        if time.monotonic() >= deadline:
            raise TimeoutError(f'Pinecone index {name} is not ready yet. Restart to retry.')
        time.sleep(2)




@lru_cache(maxsize=1)
def clients():
    pc = Pinecone(api_key=os.environ['PINECONE_API_KEY'])
    return initialize_index(pc), OpenAIEmbeddings(model='text-embedding-3-small')




def recall(session, question):
    index, embed = clients()
    matches = index.query(namespace=session, vector=embed.embed_query(question), top_k=4, include_metadata=True).matches
    return '\n'.join(m.metadata.get('text','') for m in matches if m.metadata)


def remember(session, question, answer):
    index, embed = clients()
    text = f'User: {question}\nAssistant: {answer}'[:6000]
    index.upsert(namespace=session, vectors=[{'id':str(uuid4()), 'values':embed.embed_query(text), 'metadata':{'text':text,'created_at':datetime.now(timezone.utc).isoformat()}}])
=======
"""Pinecone policy retrieval and thread-isolated semantic memory. No offline fallback."""
import hashlib, json, time
from functools import lru_cache
from app.config import settings
DIM = 1024

@lru_cache(maxsize=1)
def client():
    from pinecone import Pinecone
    if not settings.pinecone_api_key:
        raise RuntimeError('PINECONE_API_KEY is required')
    return Pinecone(api_key=settings.pinecone_api_key)

def ensure_index():
    from pinecone import ServerlessSpec
    pc = client()
    if settings.pinecone_index not in pc.list_indexes().names():
        pc.create_index(name=settings.pinecone_index, dimension=DIM, metric='cosine',
                        spec=ServerlessSpec(cloud=settings.pinecone_cloud, region=settings.pinecone_region))
    for _ in range(60):
        info = pc.describe_index(settings.pinecone_index)
        if info.dimension != DIM:
            raise RuntimeError(f'Pinecone index has dimension {info.dimension}; expected {DIM}')
        if info.status.get('ready'):
            return pc.Index(settings.pinecone_index)
        time.sleep(2)
    raise RuntimeError('Pinecone index not ready within 120 seconds')

@lru_cache(maxsize=1)
def index():
    return ensure_index()

def embedding(text):
    from app.services.aws_client import bedrock_runtime_client
    body = json.dumps({'inputText': text, 'dimensions': DIM, 'normalize': True})
    r = bedrock_runtime_client().invoke_model(modelId=settings.bedrock_embed_model, body=body,
                                               contentType='application/json', accept='application/json')
    vector = json.loads(r['body'].read())['embedding']
    if len(vector) != DIM:
        raise RuntimeError('Embedding dimension mismatch')
    return vector

def seed_policies(docs):
    idx = index()
    for doc in docs:
        content = f"{doc['title']}\n{doc['body']}"
        idx.upsert(vectors=[{'id': str(doc['id']), 'values': embedding(content),
                             'metadata': {'text': content, 'title': doc['title']}}], namespace='company-policy')
    return {'indexed': len(docs), 'namespace': 'company-policy'}

def search_policies(question, top_k=4):
    result = index().query(vector=embedding(question), top_k=top_k, include_metadata=True,
                           namespace='company-policy')
    return [m.metadata['text'] for m in result.matches if m.metadata and m.metadata.get('text')]

def upsert_fact(thread_id, key, value):
    """Stable vector ID overwrites old preference when updated; scoped by thread."""
    text = f'{key}: {value}'
    vector_id = hashlib.sha256(f'{thread_id}:{key}'.encode()).hexdigest()
    index().upsert(vectors=[{'id': vector_id, 'values': embedding(text),
                             'metadata': {'text': text, 'thread_id': thread_id, 'key': key}}],
                   namespace='customer-memory')

def search_memories(thread_id, question, top_k=5):
    result = index().query(vector=embedding(question), top_k=top_k, include_metadata=True,
                           namespace='customer-memory', filter={'thread_id': {'$eq': thread_id}})
    return [m.metadata['text'] for m in result.matches if m.metadata and m.metadata.get('text')]
>>>>>>> 4e8619e6b77487b112e7b1a1e8dba40170085955
