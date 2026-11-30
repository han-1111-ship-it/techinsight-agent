import json
import pytest
from fastapi.testclient import TestClient
from backend import services, agent
from backend.main import app

def test_split():
    chunks = services.split_text('a'*1000)
    assert len(chunks) == 2 and chunks[0][-120:] == chunks[1][:120]

def test_data_calculation_and_validation():
    d = services.upload_dataset('test.csv',b'endpoint,latency\na,10\na,20\na,30\nb,4\n')
    did = d['dataset_id']
    try:
        result = services.analyze_metrics(did,'latency','endpoint',['count','mean','p95'])['results']
        assert result[0]['count'] == 3 and result[0]['mean'] == 20 and result[0]['p95'] == 29
        with pytest.raises(ValueError): services.analyze_metrics(did,'latency',aggregations=['eval'])
        with pytest.raises(ValueError): services.analyze_metrics(did,'missing')
        assert services.compare_datasets(did,did,'latency')['mean_difference_second_minus_first'] == 0
    finally: services.delete_dataset(did)

def test_http_upload_and_path_traversal():
    c = TestClient(app)
    assert c.get('/health').status_code == 200
    response = c.post('/datasets',files={'file':('../sample.csv',b'x\n1\n2\n','text/csv')})
    assert response.status_code == 200
    did = response.json()['dataset_id']
    assert c.get('/datasets/'+did).json()['rows'] == 2
    assert c.delete('/datasets/'+did).status_code == 200
    assert c.post('/datasets',files={'file':('x.exe',b'a','application/octet-stream')}).status_code == 400

def test_tool_rejects_unknown():
    state = {'messages':[], 'trace':[], 'pending':[{'id':'1','name':'evil','arguments':'{}'}]}
    out = agent.tool_node(state)
    assert out['trace'][0]['status'] == 'error'
    assert '白名单' in out['messages'][0]['content']

def test_reference_check_removes_unknown():
    fake = 'a'*32 + '_0'
    out = agent.evidence_check_node({'answer':'错误引用 ['+fake+']','trace':[]})
    assert '['+fake+']' not in out['answer'] and fake in out['trace'][-1]['invalid_citations']

def test_graph_executes_real_data_tool_with_fake_model(monkeypatch):
    from types import SimpleNamespace
    d = services.upload_dataset('graph.csv', b'latency\n10\n20\n30\n')
    class Message:
        def __init__(self, tool_calls=None, content=None): self.tool_calls, self.content = tool_calls, content
        def model_dump(self, **kwargs):
            result = {'role':'assistant', 'content':self.content}
            if self.tool_calls:
                result['tool_calls'] = [{'id':'call1','type':'function','function':{'name':'analyze_metrics','arguments':json.dumps({'dataset_id':d['dataset_id'],'metric':'latency'})}}]
            return result
    class Completions:
        def create(self, **kwargs):
            if any(m.get('role') == 'tool' for m in kwargs['messages']): msg = Message(content='平均值为 20。')
            else: msg = Message([SimpleNamespace(id='call1',function=SimpleNamespace(name='analyze_metrics',arguments=json.dumps({'dataset_id':d['dataset_id'],'metric':'latency'})))])
            return SimpleNamespace(choices=[SimpleNamespace(message=msg)],usage=None)
    monkeypatch.setattr(services,'client',lambda: SimpleNamespace(chat=SimpleNamespace(completions=Completions())))
    try:
        result = agent.run('计算平均值',d['dataset_id'])
        call = next(x for x in result['trace'] if x.get('name') == 'analyze_metrics')
        assert call['status'] == 'success' and call['result']['results'][0]['mean'] == 20
        assert '平均值为 20' in result['answer']
    finally: services.delete_dataset(d['dataset_id'])
