import json
import logging
import time
from concurrent.futures import ThreadPoolExecutor
from fastapi import FastAPI, File, UploadFile, HTTPException
from fastapi.responses import PlainTextResponse
from pydantic import BaseModel, Field
from . import services, agent
from .config import settings
from .storage import rows, execute, ident, now

app = FastAPI(title='TechInsight Agent')
pool = ThreadPoolExecutor(max_workers=4)
log = logging.getLogger(__name__)

@app.get('/health')
def health(): return {'status':'ok','llm_configured':bool(settings.openai_api_key)}

async def read_upload(file):
    content = await file.read(settings.max_upload_bytes + 1)
    if len(content) > settings.max_upload_bytes: raise HTTPException(413,'文件超过大小限制')
    return content

@app.post('/documents')
async def document_upload(file: UploadFile = File(...)):
    content = await read_upload(file)
    try: return services.upload_document(file.filename or '',content)
    except Exception as exc: raise HTTPException(400, str(exc)[:500]) from exc

@app.get('/documents')
def documents(): return rows('SELECT * FROM documents ORDER BY created_at DESC')
@app.delete('/documents/{did}')
def document_delete(did: str):
    try: services.delete_document(did); return {'deleted':True}
    except ValueError as exc: raise HTTPException(404,str(exc)) from exc

@app.post('/datasets')
async def dataset_upload(file: UploadFile = File(...)):
    content = await read_upload(file)
    try: return services.upload_dataset(file.filename or '',content)
    except Exception as exc: raise HTTPException(400,str(exc)[:500]) from exc
@app.get('/datasets')
def datasets(): return rows('SELECT id,filename,rows,columns_json,created_at FROM datasets ORDER BY created_at DESC')
@app.get('/datasets/{did}')
def dataset(did: str):
    try: return services.describe_dataset(did)
    except ValueError as exc: raise HTTPException(404,str(exc)) from exc
@app.delete('/datasets/{did}')
def dataset_delete(did: str):
    try: services.delete_dataset(did); return {'deleted':True}
    except ValueError as exc: raise HTTPException(404,str(exc)) from exc

class TaskRequest(BaseModel):
    question: str = Field(min_length=1,max_length=4000)
    conversation_id: str | None = None
    dataset_id: str | None = None

def work(tid, req):
    start = time.monotonic()
    execute('UPDATE tasks SET status=? WHERE id=?',('RUNNING',tid))
    try:
        result = agent.run(req.question,req.dataset_id)
        status = 'FAILED' if result.get('error') else 'COMPLETED'
        execute('UPDATE tasks SET status=?,result=?,trace=?,error=?,elapsed=? WHERE id=?', (status,result.get('answer',''),json.dumps(result.get('trace',[]),ensure_ascii=False,default=str),result.get('error'),time.monotonic()-start,tid))
    except Exception as exc:
        log.exception('任务执行失败')
        execute('UPDATE tasks SET status=?,error=?,elapsed=? WHERE id=?',('FAILED',str(exc)[:500],time.monotonic()-start,tid))

@app.post('/tasks')
def create_task(req: TaskRequest):
    cid = req.conversation_id or ident()
    if req.conversation_id and not rows('SELECT id FROM conversations WHERE id=?',(cid,)): raise HTTPException(404,'会话不存在')
    if req.dataset_id and not rows('SELECT id FROM datasets WHERE id=?',(req.dataset_id,)): raise HTTPException(404,'数据集不存在')
    execute('INSERT OR IGNORE INTO conversations VALUES (?,?)',(cid,now()))
    tid = ident()
    execute('INSERT INTO tasks VALUES (?,?,?,?,?,?,?,?,?,?,?)',(tid,cid,req.question,req.dataset_id,'PENDING',None,'[]',None,now(),None))
    pool.submit(work,tid,req)
    return {'id':tid,'conversation_id':cid,'status':'PENDING'}

@app.get('/tasks')
def tasks(conversation_id: str | None = None):
    return rows('SELECT * FROM tasks WHERE conversation_id=? ORDER BY created_at DESC',(conversation_id,)) if conversation_id else rows('SELECT * FROM tasks ORDER BY created_at DESC LIMIT 100')
@app.get('/tasks/{tid}')
def task(tid: str):
    found = rows('SELECT * FROM tasks WHERE id=?',(tid,))
    if not found: raise HTTPException(404,'任务不存在')
    result = found[0]; result['trace'] = json.loads(result['trace'] or '[]'); return result
@app.get('/tasks/{tid}/report', response_class=PlainTextResponse)
def report(tid: str):
    item = task(tid)
    if item['status'] != 'COMPLETED': raise HTTPException(409,'报告尚不可用')
    return '# TechInsight 分析报告\n\n问题：' + item['question'] + '\n\n' + item['result']
