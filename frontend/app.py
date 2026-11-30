import os
import time
import requests
import streamlit as st

API = os.environ.get('TECHINSIGHT_API_URL','http://127.0.0.1:8000')
st.set_page_config(page_title='TechInsight Agent',layout='wide')
st.title('TechInsight Agent')
st.caption('演示数据为模拟数据，不代表真实生产环境。')

def call(method, path, **kwargs):
    try:
        response = requests.request(method, API + path, timeout=45, **kwargs)
        response.raise_for_status()
        return response.json()
    except Exception as exc:
        st.error(f'请求失败：{exc}'); return None

page = st.sidebar.radio('功能',['聊天','知识库','数据集','任务历史'])
health = call('GET','/health')
st.sidebar.caption('后端：' + ('在线' if health else '不可用'))
if health and not health['llm_configured']: st.sidebar.warning('请配置模型 API Key')
if 'conversation_id' not in st.session_state: st.session_state.conversation_id = None
if st.sidebar.button('新建对话'): st.session_state.conversation_id = None

if page == '知识库':
    file = st.file_uploader('上传 PDF / Markdown / TXT',type=['pdf','md','txt'])
    if file and st.button('上传并索引'):
        with st.spinner('正在解析并建立索引…'):
            if call('POST','/documents',files={'file':(file.name,file.getvalue(),file.type)}): st.success('索引完成')
    for item in call('GET','/documents') or []:
        with st.expander(f"{item['filename']} · {item['status']} · {item['chunks']} chunks"):
            st.json(item)
            if st.button('删除文档',key='doc'+item['id']):
                call('DELETE','/documents/'+item['id']); st.rerun()
elif page == '数据集':
    file = st.file_uploader('上传 CSV / JSON',type=['csv','json'])
    if file and st.button('上传数据集'):
        if call('POST','/datasets',files={'file':(file.name,file.getvalue(),file.type)}): st.success('上传成功')
    for item in call('GET','/datasets') or []:
        with st.expander(f"{item['filename']} · {item['rows']} 行"):
            detail = call('GET','/datasets/'+item['id'])
            if detail: st.json(detail)
            if st.button('删除数据集',key='ds'+item['id']):
                call('DELETE','/datasets/'+item['id']); st.rerun()
elif page == '聊天':
    datasets = call('GET','/datasets') or []
    options = {'不选择数据集':None} | {f"{d['filename']} ({d['id'][:8]})":d['id'] for d in datasets}
    selection = st.selectbox('当前数据集',list(options))
    st.caption('会话 ID：' + (st.session_state.conversation_id or '新会话'))
    if st.session_state.conversation_id:
        for item in reversed(call('GET','/tasks',params={'conversation_id':st.session_state.conversation_id}) or []):
            with st.chat_message('user'): st.write(item['question'])
            with st.chat_message('assistant'): st.markdown(item['result'] or item['error'] or item['status'])
    question = st.chat_input('输入技术问题或数据分析任务')
    if question:
        result = call('POST','/tasks',json={'question':question,'dataset_id':options[selection], 'conversation_id':st.session_state.conversation_id})
        if result:
            st.session_state.conversation_id = result['conversation_id']
            with st.spinner('任务执行中…'):
                for _ in range(100):
                    item = call('GET','/tasks/'+result['id'])
                    if not item or item['status'] in ('COMPLETED','FAILED'): break
                    time.sleep(2)
            st.rerun()
else:
    for item in call('GET','/tasks') or []:
        with st.expander(f"{item['status']} · {item['question'][:80]} · {item['created_at']}"):
            detail = call('GET','/tasks/'+item['id'])
            if detail:
                st.markdown(detail['result'] or detail['error'] or '等待执行')
                st.json(detail['trace'])
                if detail['status'] == 'COMPLETED': st.download_button('下载 Markdown 报告',detail['result'],file_name=detail['id']+'.md',key='report'+detail['id'])
