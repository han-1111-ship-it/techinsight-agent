# TechInsight Agent

本地单用户技术文档检索与数据分析原型。Streamlit 通过 HTTP 调用 FastAPI；LangGraph 调用外部 OpenAI 兼容模型，模型提出工具请求，后端进行参数校验并执行 Pandas 或 Chroma 检索。示例数据是模拟数据，不代表真实生产环境。项目不连接任何大创环境。

## 启动

本次环境使用 Windows、Python 3.13；`requirements.lock.txt` 是本机安装后冻结的版本。打开 PowerShell，在项目目录执行：

```powershell
python -m venv .venv
.\.venv\Scripts\python -m pip install -r requirements.lock.txt
Copy-Item .env.example .env
```

在 `.env` 填写可用的 `OPENAI_API_KEY`、兼容服务地址、支持 tool calling 的 `LLM_MODEL` 和可用的 `EMBEDDING_MODEL`。不要提交 `.env`。两个模型都必须由所配置的服务提供；本机尚未配置密钥，真实模型和向量服务尚未验证。更换 embedding 模型或维度前应删除旧索引并重新上传文档，避免向量空间不一致。

两个终端分别运行：

```powershell
.\.venv\Scripts\python -m uvicorn backend.main:app --host 127.0.0.1 --port 8000
.\.venv\Scripts\python -m streamlit run frontend/app.py
```

访问 Streamlit 显示的本地地址；后端接口文档为 `http://127.0.0.1:8000/docs`。依次上传 `sample_data/troubleshooting.md` 和 `sample_data/api_logs.csv`，选择数据集后提问：“按 endpoint 分析 latency_ms 均值和 P95，结合知识库给出可能原因”。在任务历史中查看工具轨迹和下载报告。修改 `.env` 后重启后端。

## 架构与证据

```mermaid
flowchart LR
 UI[Streamlit] --> API[FastAPI]
 API --> G[LangGraph: 初始化 / 计划 / 模型]
 G --> T[白名单工具与参数校验]
 T --> G
 T --> R[Embedding + Chroma]
 T --> P[Pandas]
 G --> E[引用 ID 检查 / 报告]
 API --> DB[SQLite / 本地文件]
```

文件和数据库保存在 `data/`；上传文档以 chunk 向量形式存储。`CHUNK_SIZE`、`CHUNK_OVERLAP`、`TOP_K`、模型和超时配置见 `.env.example`。P95 采用 Pandas 线性插值，缺失值不参加聚合。工具结果记录在任务轨迹；文档引用使用 `[chunk_id]`。模型提供的原因是待验证假设，不代表因果关系。引用检查仅能验证 ID 在检索结果中，不能证明回答准确或数字确实受证据支持。

## 测试和评测

```powershell
.\.venv\Scripts\python -m pytest -q
.\.venv\Scripts\python -m evals.run
```

评测需要已配置外部服务并启动后端，会上传示例文件、运行三个真实任务并删除本次上传的示例文件，输出 `evals/latest_results.json`。结果为工具选择、检索和计算的有限机械检查，不能替代人工判断任务成功率和论断是否受引用支持；没有真实结果前不应声称评测通过。

## 当前边界

- 任务及轨迹持久化在 SQLite；工作流没有持久化 checkpointer、中断恢复、实时步骤推送或跨轮模型历史，历史对话仅供展示。
- 超时包括模型 API 请求超时和每轮检查的任务时间上限；同步本地工具没有强制中断机制，因此不是严格的任务总超时。进程重启时运行中任务不会自动恢复。
- 使用单进程本地任务线程池，无身份认证或多租户隔离；仅绑定本机，不能直接用于公网。上传和索引为同步处理。
- 检索距离阈值是启发式规则，未经真实评测；不能保证召回或消除提示注入。引用只校验 chunk ID，不自动核验每个数字或引用语义。
- Token 用量仅在运行状态中累加，尚未写入数据库；评测脚本未计算完整的任务成功率、引用准确率和 token 成本。没有实时流式展示、OCR、可恢复任务或严格工具超时。
