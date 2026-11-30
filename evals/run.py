"""对真实服务执行固定评测；需要已启动后端及配置模型和 Embedding。"""
import json
import time
from pathlib import Path
import requests

ROOT = Path(__file__).resolve().parent.parent
API = 'http://127.0.0.1:8000'

def main():
    cases = json.loads((ROOT/'evals/cases.json').read_text(encoding='utf-8'))
    ids = []
    try:
        for kind, name in [('documents','troubleshooting.md'),('datasets','api_logs.csv')]:
            with (ROOT/'sample_data'/name).open('rb') as f:
                r = requests.post(API+'/'+kind, files={'file':(name,f)}, timeout=120); r.raise_for_status()
            value = r.json(); ids.append((kind,value.get('id') or value.get('dataset_id')))
        dataset_id = ids[1][1]; results = []
        for case in cases:
            start = time.monotonic()
            r = requests.post(API+'/tasks',json={'question':case['question'],'dataset_id':dataset_id},timeout=15); r.raise_for_status()
            tid = r.json()['id']; item = None
            for _ in range(120):
                time.sleep(2); r = requests.get(API+'/tasks/'+tid,timeout=15); r.raise_for_status(); item = r.json()
                if item['status'] in ('COMPLETED','FAILED'): break
            trace = item['trace']; calls = [x for x in trace if x.get('step')=='tool']; names = {x['name'] for x in calls}
            search = [x for x in calls if x['name']=='search_knowledge_base' and x['status']=='success']
            found = any(y.get('filename') == case.get('expected_document') for x in search for y in x['result'].get('results',[])) if case.get('expected_document') else None
            calculations = [x for x in calls if x['name']=='analyze_metrics' and x['status']=='success']
            correct = any(any(abs(row.get('mean',-999)-case['expected_mean'])<1e-9 for row in x['result'].get('results',[]) if row.get('mean') is not None) for x in calculations) if 'expected_mean' in case else None
            citations = [x for x in trace if x.get('step')=='evidence_check']
            results.append({'id':case['id'],'status':item['status'],'required_tools_present':set(case['required_tools']) <= names,'tool_calls':len(calls),'successful_tool_calls':sum(x['status']=='success' for x in calls),'retrieved_expected_document':found,'expected_calculation_found':correct,'invalid_citations':len(citations[0]['invalid_citations']) if citations else None,'elapsed_seconds':round(time.monotonic()-start,2),'task_id':tid})
        report = {'note':'机械检查不等于人工确认任务成功；引用准确性仅检查引用 ID 存在，不能验证论断是否被支持。Token 用量当前未持久化。','cases':results}
        target = ROOT/'evals'/'latest_results.json'; target.write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf-8')
        print(json.dumps(report,ensure_ascii=False,indent=2))
    finally:
        for kind, value in ids:
            try: requests.delete(API+'/'+kind+'/'+value,timeout=30)
            except requests.RequestException: pass

if __name__ == '__main__': main()
