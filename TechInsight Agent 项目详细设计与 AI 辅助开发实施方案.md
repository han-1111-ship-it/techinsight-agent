# TechInsight Agent：项目详细设计与 AI 辅助开发实施方案

> **项目版本：** V1.0（详细设计稿）  
> **目标岗位：** 中大厂 Agent 应用开发 / 大模型应用开发实习生  
> **预计周期：** 17～18 天完成核心开发、运行验收和第一轮技术学习  
> **开发模式：** AI 编码助手负责主体实现；本人负责需求确认、代码审查、运行验证、关键模块学习和面试准备  
> **前端方案：** Streamlit  
> **后端方案：** FastAPI  
> **Agent 框架：** LangGraph  
> **模型方案：** 外部 LLM API  
> **运行原则：** 项目独立运行，不连接、不部署、不依赖大创服务器；不复用大创私有代码、实验数据和运行环境。

---

# 目录

1. [项目定位与设计原则](#一项目定位与设计原则)
2. [业务场景与完整用户流程](#二业务场景与完整用户流程)
3. [功能范围与优先级](#三功能范围与优先级)
4. [总体技术架构](#四总体技术架构)
5. [前端页面设计：Streamlit](#五前端页面设计streamlit)
6. [后端模块设计：FastAPI](#六后端模块设计fastapi)
7. [Agent 工作流设计：LangGraph](#七agent-工作流设计langgraph)
8. [RAG 知识库设计](#八rag-知识库设计)
9. [数据分析工具设计](#九数据分析工具设计)
10. [数据库、状态与任务持久化](#十数据库状态与任务持久化)
11. [外部 LLM API 接入设计](#十一外部-llm-api-接入设计)
12. [接口设计](#十二接口设计)
13. [项目目录结构](#十三项目目录结构)
14. [安全性、异常处理与可靠性](#十四安全性异常处理与可靠性)
15. [测试与 Agent 评测设计](#十五测试与-agent-评测设计)
16. [主要技术难点及解决方案](#十六主要技术难点及解决方案)
17. [需要掌握的知识点与技术栈](#十七需要掌握的知识点与技术栈)
18. [17～18 天开发与学习计划](#十八1718-天开发与学习计划)
19. [交给 AI 编码助手的开发指令](#十九交给-ai-编码助手的开发指令)
20. [面试高频考点](#二十面试高频考点)
21. [可选亮点与简历表达边界](#二十一可选亮点与简历表达边界)
22. [最终验收标准](#二十二最终验收标准)

---

# 一、项目定位与设计原则

## 1.1 项目名称

**TechInsight Agent——基于 LangGraph 的智能技术文档检索与数据分析系统**

## 1.2 项目简介

TechInsight Agent 是一个面向软件开发与技术运维场景的智能分析应用。用户可以通过 Streamlit 上传技术文档和结构化数据，并以自然语言提出分析任务。系统通过 FastAPI 提供统一服务入口，使用 LangGraph 编排 Agent 工作流，由大语言模型根据任务需要选择知识检索、数据集查询、统计分析和数据对比等工具，最终生成包含执行过程、数据依据和文档引用的分析报告。

项目重点不是实现普通聊天，而是实现一个**能够理解任务、规划步骤、选择工具、执行工具、检查结果并生成可追溯答案的 Agent 应用**。

## 1.3 目标能力

项目需要体现以下工程能力：

| 能力 | 项目体现 | 重要程度 |
|---|---|---|
| LLM 应用开发 | 外部模型 API、Prompt、结构化输出 | 必须 |
| Agent 工作流 | 任务规划、条件路由、循环执行 | 必须 |
| Tool Calling | 工具注册、参数 Schema、执行和结果回传 | 必须 |
| RAG | 文档解析、Chunking、Embedding、向量检索 | 必须 |
| Python 后端 | FastAPI、Pydantic、分层设计 | 必须 |
| 数据分析 | Pandas、聚合、分位数、数据对比 | 必须 |
| 状态管理 | LangGraph State、会话和任务记录 | 必须 |
| Agent Evaluation | 固定测试集、任务成功率、工具准确率 | 必须 |
| 工程可靠性 | 超时、重试、日志、异常处理 | 必须 |
| 可视化 | Streamlit 页面和执行轨迹展示 | 必须 |
| 多 Agent | 多智能体协作 | 不做 |
| 自研 Runtime | 自己实现 Agent 执行引擎 | 不做 |
| 模型微调 | Fine-tuning | 不做 |

## 1.4 项目独立性与运行边界

本项目与已有大创项目完全独立。

### 可以借鉴的内容

可以在个人学习和面试准备中使用已经接触过的通用技术知识，例如：

- LLM、Token、Embedding 和 Context Window。
- RAG 与外部知识检索。
- 大模型 API 调用和结构化输出。
- 推理服务的延迟、吞吐量等常见指标概念。

这些属于通用知识背景，不意味着本项目实现了大创中的推理优化技术。

### 不允许依赖的内容

- 不连接、不登录、不调用大创服务器。
- 不使用大创服务器上的 GPU、模型服务、数据库或文件。
- 不复用大创项目私有代码、实验日志和未公开数据。
- 不将大创实验结果包装成 TechInsight Agent 的实验结果。
- 不要求租用 GPU 服务器。

### 项目数据来源

使用独立、可重复生成的演示数据：

1. 自行编写或整理的 FastAPI、Python 异步、HTTP、RAG 等技术资料。
2. 公开官方技术文档，并保存文档名称、来源链接和获取日期。
3. 自行生成的模拟 API 请求日志 CSV。
4. 自行生成的模拟系统运行数据 JSON。
5. 自行制作的小型测试文档和测试数据。

如果使用 API 延迟、错误率等指标，必须在界面和 README 中注明：**演示数据为模拟数据，不代表真实生产环境数据。**

## 1.5 核心设计原则

1. **先保证真实执行，再追求功能数量。** Agent 必须实际调用工具，不能只生成一段“我已经分析了”的文字。
2. **模型负责决策，后端负责执行。** 模型提出工具调用请求，后端完成权限检查、参数校验和函数执行。
3. **确定性计算交给工具。** 平均值、P95、错误率等由 Pandas 计算，不让模型心算。
4. **答案必须可追溯。** 文档结论对应真实 Chunk，数据结论对应真实工具结果。
5. **工作流必须有边界。** 设置最大迭代次数、工具超时、任务超时和输出长度限制。
6. **分层开发。** Streamlit 不直接访问数据库和向量库，统一通过 FastAPI。
7. **先做最小可运行版本。** 不在初期同时引入多个 Agent 框架和复杂基础设施。
8. **不虚构项目指标。** 评测结果必须来自真实运行和固定测试集。

---

# 二、业务场景与完整用户流程

## 2.1 目标用户

需要阅读技术资料、分析结构化数据、定位问题并形成分析报告的软件开发者或技术人员。

## 2.2 场景一：技术文档问答

用户上传 Python 异步编程说明、FastAPI 官方文档等资料，提问：

> FastAPI 中 async def 和普通 def 有什么区别？什么情况下应该使用异步接口？

系统执行：

1. Streamlit 将问题发送到 FastAPI。
2. FastAPI 创建任务并调用 Agent。
3. Agent 判断问题需要知识检索。
4. Agent 调用 `search_knowledge_base`。
5. RAG 根据问题检索相关 Chunk。
6. 工具返回文本、文档名称、页码或 Chunk 编号。
7. Agent 根据检索证据组织回答。
8. 后端校验引用来源并保存任务结果。
9. Streamlit 展示回答和来源。

## 2.3 场景二：结构化数据分析

用户上传 API 请求记录 CSV，提问：

> 分析这份 API 请求记录，找出平均响应时间最高的五个接口，并计算各接口的 P95。

系统执行：

1. Agent 判断需要数据分析。
2. 调用 `describe_dataset` 获取字段信息。
3. 确认存在 `endpoint` 和 `latency_ms` 字段。
4. 调用 `analyze_metrics`，按接口分组计算平均值和 P95。
5. Pandas 返回确定性计算结果。
6. Agent 对结果进行解释。
7. 系统展示排序表格和分析摘要。

## 2.4 场景三：多工具综合分析（核心演示场景）

用户提问：

> 分析订单接口最近的运行情况，找出性能异常的接口，结合知识库中的技术资料分析可能原因，并给出优化建议。

系统执行：

1. 任务规划：识别需要数据分析和文档检索。
2. 数据集查询：检查数据集字段、行数和缺失值。
3. 数据分析：计算各接口平均耗时、P95、错误率。
4. 异常识别：根据明确的阈值或排序规则找出候选异常接口。
5. 文档检索：根据异常现象检索技术排查资料。
6. 证据整合：将数据结果与文档证据分别标记。
7. 结果检查：确认每个数字来自工具，每条文档引用真实存在。
8. 报告生成：输出任务摘要、数据表、可能原因、优化建议和证据限制。
9. 任务持久化：保存计划、工具轨迹和最终报告。

**重要限制：** “可能原因”只能作为基于文档和数据的分析假设。若没有足够证据，必须明确说明，不能把相关性直接写成因果关系。

## 2.5 核心用户操作流程

```text
打开 Streamlit
      |
      v
上传技术文档 / CSV / JSON
      |
      v
FastAPI 校验并处理文件
      |
      +------------------------+
      |                        |
      v                        v
文档解析与向量入库          数据集解析与元数据保存
      |                        |
      +------------+-----------+
                   |
                   v
             用户输入任务
                   |
                   v
             FastAPI 创建任务
                   |
                   v
             LangGraph Agent
                   |
          +--------+--------+
          |                 |
          v                 v
       RAG 检索          数据分析工具
          |                 |
          +--------+--------+
                   |
                   v
              证据与结果检查
                   |
                   v
                生成报告
                   |
                   v
             保存任务和执行轨迹
                   |
                   v
             Streamlit 展示结果
```

---

# 三、功能范围与优先级

## 3.1 P0：必须完成

| 模块 | 功能 | 验收要求 |
|---|---|---|
| 前端 | Streamlit 聊天页面 | 可以提交任务并展示结果 |
| 前端 | 文档和数据集上传 | 上传结果能显示状态 |
| 文档管理 | PDF/MD/TXT 解析 | 能提取文本并保存元数据 |
| RAG | Chunk、Embedding、向量检索 | 能返回真实来源 |
| 数据集管理 | CSV/JSON 上传 | 能读取字段和数据摘要 |
| 数据分析 | 描述、聚合、P95、分组、对比 | 与人工基准结果一致 |
| Agent | LangGraph 工作流 | 能执行条件路由和工具调用 |
| Tool Calling | 至少 4 个工具 | 能完成真实函数调用 |
| 综合任务 | RAG + 数据分析 | 至少一个任务调用两类工具 |
| 状态管理 | 会话和任务记录 | 能查询任务状态和结果 |
| 报告 | Markdown 报告 | 有数据结果、来源和限制说明 |
| 测试 | 单元、集成、端到端测试 | 核心测试通过 |
| 评测 | 固定测试集 | 能生成真实评测结果 |

## 3.2 P1：核心功能稳定后实现

- LangGraph Checkpoint 持久化。
- 任务执行步骤实时展示。
- Agent 中断和恢复的基础演示。
- Streamlit 展示工具调用详情。
- 结构化错误和有限重试。
- 基础 Token 用量和耗时统计。

## 3.3 P2：本项目不作为交付要求

- Multi-Agent。
- 自研 Agent Runtime。
- 自建模型推理服务。
- Fine-tuning。
- 复杂长期记忆。
- 分布式任务调度。
- Elasticsearch。
- 复杂权限系统和多租户。
- OCR 扫描件解析。
- 任意网页爬虫。
- 自研向量索引算法。

---

# 四、总体技术架构

## 4.1 技术架构图

```text
+-----------------------------------------------------------+
|                  Streamlit Presentation                   |
|                                                           |
|  Chat UI | Document UI | Dataset UI | Task Trace | Report |
+----------------------------+------------------------------+
                             |
                         HTTP / JSON
                             |
+----------------------------v------------------------------+
|                       FastAPI Backend                     |
|                                                           |
|  API Router                                               |
|      |                                                    |
|      +---- Document Service                               |
|      +---- Dataset Service                                |
|      +---- Agent Service                                  |
|      +---- Task Service                                   |
|      +---- Report Service                                 |
|                                                           |
+----------------------------+------------------------------+
                             |
+----------------------------v------------------------------+
|                    LangGraph Agent Layer                  |
|                                                           |
|  Context -> Planner -> Agent -> Tool Routing              |
|                            |                              |
|                    +-------+-------+                      |
|                    |               |                      |
|                    v               v                      |
|                RAG Tools       Data Tools                  |
|                    |               |                      |
|                    +-------+-------+                      |
|                            |                              |
|                     Evidence Check                        |
|                            |                              |
|                      Synthesis                             |
+----------------------------+------------------------------+
                             |
             +---------------+----------------+
             |               |                |
             v               v                v
        External LLM     ChromaDB         Pandas Tools
          API            Vector Store     Data Analysis
             |               |                |
             +---------------+----------------+
                             |
+----------------------------v------------------------------+
|                     Persistence Layer                     |
|                                                           |
| SQLite Metadata | Local Files | LangGraph Checkpoint      |
+-----------------------------------------------------------+
```

## 4.2 技术栈

| 层级 | 技术 | 用途 |
|---|---|---|
| 前端 | Streamlit | 聊天、上传、结果和轨迹展示 |
| 后端 | FastAPI | REST API |
| 数据校验 | Pydantic v2 | API 和工具参数 Schema |
| 语言 | Python 3.11 | 业务逻辑 |
| Agent 编排 | LangGraph | State、Node、Edge、条件路由 |
| LLM | 外部 LLM API | 任务理解、工具选择、答案生成 |
| LLM 接入 | Provider Adapter | 屏蔽供应商差异 |
| Embedding | 外部 Embedding API 或兼容服务 | 文本向量化 |
| 向量库 | ChromaDB | 向量存储和相似度检索 |
| 文档解析 | PyMuPDF | PDF 文本提取 |
| 数据分析 | Pandas、NumPy | 统计、聚合和对比 |
| 元数据 | SQLite、SQLAlchemy | 文档、数据集、会话、任务记录 |
| 测试 | Pytest、HTTPX | 单元、接口和集成测试 |
| 日志 | Python logging | 运行日志和错误记录 |
| 版本管理 | Git | 代码版本管理 |
| 可选部署 | Docker | 环境复现 |

## 4.3 分层原则

### Streamlit 层

只负责：

- 展示页面。
- 收集用户输入。
- 上传文件。
- 调用 FastAPI。
- 展示 Agent 执行步骤和最终结果。

不负责：

- 直接执行 LangGraph。
- 直接读写 ChromaDB。
- 直接操作 SQLite。
- 直接调用 Pandas 分析业务数据。

### FastAPI 层

负责：

- 接收 HTTP 请求。
- 参数校验。
- 文件上传和下载。
- 调用 Service。
- 返回统一响应。
- 管理任务和会话入口。

### Service 层

负责：

- 文档处理业务。
- 数据集处理业务。
- Agent 执行入口。
- 任务状态管理。
- 报告生成。

### Agent 层

负责：

- 任务规划。
- 工具选择。
- 工作流路由。
- 状态更新。
- 结果综合。

### Tools 层

负责真实操作：

- 查询知识库。
- 读取数据集。
- 计算统计指标。
- 比较数据集。

### Persistence 层

负责：

- 文件存储。
- SQLite 元数据。
- Chroma 向量数据。
- LangGraph Checkpoint。

---

# 五、前端页面设计：Streamlit

## 5.1 页面结构

建议使用 Streamlit Sidebar + 主内容区域。

```text
TechInsight Agent
|
+-- Sidebar
|   |
|   +-- 新建对话
|   +-- 历史任务
|   +-- 知识库管理
|   +-- 数据集管理
|   +-- 系统状态
|
+-- Main Area
    |
    +-- Chat Page
    |   +-- 对话消息
    |   +-- 输入框
    |   +-- 当前数据集选择
    |   +-- 执行过程
    |   +-- 最终答案
    |
    +-- Knowledge Page
    |   +-- 文档上传
    |   +-- 文档列表
    |   +-- 索引状态
    |   +-- 删除文档
    |
    +-- Dataset Page
    |   +-- CSV/JSON 上传
    |   +-- 数据集列表
    |   +-- 字段信息
    |   +-- 数据预览
    |
    +-- Task History Page
        +-- 任务列表
        +-- 任务状态
        +-- 工具调用轨迹
        +-- 报告查看
```

## 5.2 Chat 页面

必须包含：

1. 对话消息展示。
2. 用户输入框。
3. 发送按钮或 `st.chat_input`。
4. 当前会话 ID。
5. 可选数据集选择器。
6. Agent 执行过程展示。
7. 工具调用结果摘要。
8. 最终报告展示。
9. 文档来源引用。

执行过程展示示例：

```text
任务已创建
  |
识别任务：数据分析 + 知识检索
  |
调用 describe_dataset
  |
调用 analyze_metrics
  |
调用 search_knowledge_base
  |
生成综合报告
  |
任务完成
```

不要把模型的私有内部推理链展示给用户。只展示可审计的执行计划、工具名称、参数摘要、执行状态和工具结果摘要。

## 5.3 Knowledge Base 页面

包含：

- 上传区域。
- 支持格式说明。
- 文档名称。
- 文件大小。
- 上传时间。
- 索引状态：UPLOADED / INDEXING / READY / FAILED。
- Chunk 数量。
- 删除操作。
- 失败原因。

## 5.4 Dataset 页面

包含：

- CSV/JSON 上传。
- 数据集 ID。
- 文件名。
- 行数和列数。
- 字段名称和类型。
- 缺失值统计。
- 前 10 行预览。
- 删除操作。

## 5.5 Task History 页面

展示：

- Task ID。
- Conversation ID。
- 用户问题。
- 创建时间。
- 状态。
- 执行耗时。
- 调用工具数量。
- 报告入口。

点击任务后展示工具轨迹和最终报告。

## 5.6 Streamlit 状态管理

前端 `st.session_state` 只保存 UI 状态，例如：

- 当前 `conversation_id`。
- 当前选中的数据集。
- 当前显示的消息。
- 当前页面。

真正的任务状态以 FastAPI 后端和数据库为准，不能只依赖 Streamlit Session State，否则浏览器刷新或会话切换时容易丢失任务记录。

---

# 六、后端模块设计：FastAPI

## 6.1 API 层职责

FastAPI 不直接承担全部业务逻辑。Endpoint 只做：

1. 接收请求。
2. 使用 Pydantic 校验参数。
3. 调用 Service。
4. 处理 HTTP 异常。
5. 返回统一响应结构。

## 6.2 核心 Service

| Service | 职责 |
|---|---|
| DocumentService | 文档上传、解析、切分、索引、删除 |
| DatasetService | 数据集上传、字段分析、预览、删除 |
| AgentService | 创建 Agent 任务、调用 LangGraph |
| TaskService | 任务状态、执行轨迹和历史查询 |
| ReportService | 报告组织、保存和读取 |

## 6.3 统一响应结构

成功响应建议：

```json
{
  "success": true,
  "data": {},
  "message": "success",
  "request_id": "请求唯一标识"
}
```

错误响应建议：

```json
{
  "success": false,
  "error": {
    "code": "INVALID_DATASET",
    "message": "数据集不存在或不可用"
  },
  "request_id": "请求唯一标识"
}
```

具体状态码需要与错误类型对应，不应所有情况都返回 HTTP 200。

---

# 七、Agent 工作流设计：LangGraph

## 7.1 设计选择

采用：

**单 Agent + 多工具 + 显式状态图 + 有限循环。**

不使用 Multi-Agent。

原因：

- 复杂度更可控。
- 更适合 17～18 天开发周期。
- 能清楚展示 Agent 的工具调用机制。
- 更容易测试和解释。
- 单 Agent 已足以体现任务规划、工具选择、执行和状态管理。

## 7.2 工作流结构

```text
START
  |
  v
initialize_task
  |
  v
planner_node
  |
  v
agent_node
  |
  v
route_after_agent
  |
  +---- tool_calls 存在 ------> tool_node
  |                              |
  |                              v
  |                          agent_node
  |
  +---- final answer ----------> evidence_check_node
  |                              |
  |                              v
  |                         finalize_node
  |                              |
  |                              v
  |                             END
  |
  +---- max_iterations --------> incomplete_node
  |                              |
  |                              v
  |                             END
  |
  +---- unrecoverable_error ---> failure_node
                                 |
                                 v
                                END
```

## 7.3 节点设计

### 1. initialize_task

职责：

- 创建任务 ID。
- 加载 conversation_id。
- 校验数据集 ID 和文档范围。
- 初始化 State。
- 设置迭代次数为 0。

### 2. planner_node

职责：

- 分析用户任务。
- 判断是否需要知识检索。
- 判断是否需要数据分析。
- 生成结构化执行计划。
- 识别缺失的输入信息。

计划示例：

```json
{
  "task_type": "mixed_analysis",
  "steps": [
    "检查数据集字段",
    "计算接口性能指标",
    "检索性能排查文档",
    "综合分析并生成报告"
  ],
  "required_capabilities": [
    "dataset_analysis",
    "knowledge_retrieval"
  ]
}
```

Planner 输出是执行计划，不是工具已经执行的证据。后续必须以真实 Tool Call 和工具结果为准。

### 3. agent_node

职责：

- 将用户任务、执行计划、已有工具结果和工具定义交给 LLM。
- 接收普通回答或 Tool Call。
- 将模型返回结果写入 State。

### 4. route_after_agent

职责：

- 检查是否有工具调用请求。
- 检查是否达到最大迭代次数。
- 判断是否可以进入结果验证。
- 判断是否出现不可恢复错误。

### 5. tool_node

职责：

- 检查工具是否在白名单。
- 校验参数。
- 执行工具。
- 捕获异常。
- 将工具结果写入 State。
- 记录工具耗时和状态。

### 6. evidence_check_node

职责：

- 检查数据结论是否对应工具输出。
- 检查引用是否来自真实检索结果。
- 检查报告是否把假设写成事实。
- 检查证据不足的部分是否明确说明。

### 7. finalize_node

职责：

- 组织最终 Markdown 报告。
- 保存报告。
- 更新任务状态。
- 返回引用、工具轨迹和耗时。

### 8. incomplete_node / failure_node

职责：

- 在迭代上限、超时或不可恢复错误时终止。
- 保存已有结果。
- 说明失败阶段和未完成内容。
- 不伪装为成功任务。

## 7.4 Agent State 设计

建议 State 至少包含：

| 字段 | 类型示意 | 用途 |
|---|---|---|
| messages | 消息列表 | LLM 与工具交互消息 |
| task_id | string | 当前任务 ID |
| conversation_id | string | 会话 ID |
| user_query | string | 原始问题 |
| plan | object | 结构化执行计划 |
| dataset_ids | list | 当前任务允许使用的数据集 |
| document_ids | list | 可检索文档范围 |
| tool_results | list | 工具执行摘要 |
| retrieved_chunks | list | 检索证据 |
| citations | list | 来源引用 |
| iteration_count | integer | 当前循环次数 |
| final_answer | string | 最终回答 |
| status | string | 当前任务状态 |
| error | object/null | 错误信息 |

不要把整份 PDF、完整 CSV 或无限长度的对话历史放入 State。大型内容应保存在文件或数据库中，State 只保存 ID、摘要和必要结果。

## 7.5 工具调用完整链路

```text
后端向模型提供工具名称、描述和参数 Schema
                    |
                    v
             LLM 返回 Tool Call
                    |
                    v
             后端检查工具白名单
                    |
                    v
             Pydantic 参数校验
                    |
                    v
             后端执行真实函数
                    |
                    v
             工具返回结构化结果
                    |
                    v
             结果写入 LangGraph State
                    |
                    v
             模型继续判断下一步
                    |
                    v
             最终回答或再次调用工具
```

必须理解：**Tool Calling 是模型提出调用请求的机制，不代表模型自己执行了后端函数。**

## 7.6 循环和停止条件

初始建议配置：

| 配置 | 初始建议 | 说明 |
|---|---:|---|
| 最大 Agent 迭代次数 | 4 | 防止无限循环 |
| 单个工具超时 | 15～30 秒 | 视工具类型调整 |
| 单任务超时 | 90～120 秒 | 防止任务长期挂起 |
| 单次检索 Top-K | 5 | 后续通过评测调整 |
| 最大重试次数 | 1～2 | 只对可恢复错误重试 |
| 工具结果长度 | 配置化 | 防止上下文过长 |

这些是初始工程参数，不是普适最优值。需要根据实际 API 延迟、模型限制和测试结果调整。

---

# 八、RAG 知识库设计

## 8.1 支持文件

P0：

- PDF。
- Markdown。
- TXT。

暂不支持：

- 扫描版 PDF OCR。
- 复杂 Word/PPT 解析。
- 任意网页爬取。

## 8.2 文档处理流程

```text
上传文档
   |
   v
文件格式、大小和名称校验
   |
   v
保存到独立文件目录
   |
   v
提取文本
   |
   v
文本清洗
   |
   v
Chunking
   |
   v
Embedding API
   |
   v
ChromaDB 入库
   |
   v
保存 SQLite 元数据
   |
   v
文档状态 READY
```

## 8.3 Chunk 设计

每个 Chunk 保存：

- `chunk_id`
- `document_id`
- `document_name`
- `chunk_index`
- `content`
- `page_number`
- `source_url`
- `created_at`

初始参数可以从以下范围开始：

- Chunk Size：约 500 Token。
- Chunk Overlap：约 80 Token。
- Top-K：约 5。

具体值需要结合文本类型和检索测试调整。中文文档应优先采用 Token 或段落感知的切分方法，不要简单地将字符数等同于 Token 数。

切分原则：

1. 优先按标题和段落边界切分。
2. 单个段落过长时再按长度切分。
3. 保留必要 Overlap。
4. 每个 Chunk 必须保留来源元数据。
5. 不允许 Chunk 丢失文档 ID 和页码信息。

## 8.4 Embedding 与 ChromaDB

Embedding 服务负责把文本转成向量。

ChromaDB 负责：

- 保存 Chunk 向量。
- 保存 Chunk 元数据。
- 根据 Query 向量检索相似内容。
- 根据 document_id 过滤。
- 根据 document_id 删除对应向量。

SQLite 保存文档级元数据；ChromaDB 保存向量和 Chunk 检索数据。两者职责不同。

## 8.5 检索流程

1. 用户问题进入 Agent。
2. Agent 调用 `search_knowledge_base`。
3. 工具检查查询范围和 Top-K。
4. Embedding 服务将问题向量化。
5. ChromaDB 检索相似 Chunk。
6. 返回 Chunk 内容、文档名、页码、Chunk ID 和检索分数。
7. Agent 根据证据组织回答。
8. 后端验证引用 ID 是否来自本次检索结果。

## 8.6 引用设计

最终报告引用示例：

```text
根据《Python 异步编程说明》第 3 页，异步函数通过 await 等待
异步操作完成。该资料用于说明 I/O 等待场景中的异步执行机制。

来源：
- 文档：Python 异步编程说明.pdf
- 页码：3
- Chunk ID：实际检索得到的 ID
```

引用必须由后端根据真实检索元数据生成。模型不得自行创造文件名、页码或 Chunk ID。

## 8.7 RAG 评测

建立带有标注来源的问题集，计算：

- Recall@K。
- 检索结果相关性。
- Citation Accuracy。
- 无证据问题的拒答/说明能力。

不要只通过“回答看起来合理”判断 RAG 效果。

---

# 九、数据分析工具设计

## 9.1 数据格式

P0 支持：

- CSV。
- JSON（第一版约定为对象数组或记录数组）。

## 9.2 数据集字段示例

模拟 API 请求记录：

| 字段 | 类型 | 含义 |
|---|---|---|
| timestamp | datetime/string | 请求时间 |
| endpoint | string | 接口路径 |
| method | string | HTTP 方法 |
| status_code | integer | HTTP 状态码 |
| latency_ms | numeric | 请求耗时 |
| request_size | numeric | 请求大小 |
| region | string | 区域 |

模拟数据必须标注为项目生成数据。

## 9.3 核心工具

### Tool 1：describe_dataset

输入：

```json
{
  "dataset_id": "数据集ID"
}
```

输出：

- 行数。
- 列名。
- 字段类型。
- 缺失值数量。
- 数值字段摘要。
- 数据集可用状态。

### Tool 2：analyze_metrics

输入示例：

```json
{
  "dataset_id": "数据集ID",
  "metric_column": "latency_ms",
  "aggregation": "p95",
  "group_by": "endpoint"
}
```

支持聚合：

- count
- mean
- median
- min
- max
- sum
- p95

输出必须包含：

- 实际使用的字段。
- 分组字段。
- 聚合方法。
- 样本数。
- 计算结果。
- 缺失值处理方式。
- 计算口径。

### Tool 3：compare_datasets

输入：

```json
{
  "dataset_id_a": "版本A数据集ID",
  "dataset_id_b": "版本B数据集ID",
  "metric_column": "latency_ms",
  "aggregation": "p95",
  "group_by": "endpoint"
}
```

输出：

- 两组指标。
- 绝对差值。
- 相对变化率。
- 样本量。
- 无法比较的字段和原因。

若基准值为 0，相对变化率应返回 null 或明确说明无法计算，不能除以零。

### Tool 4：search_knowledge_base

此工具属于 RAG 模块，输入：

```json
{
  "query": "API 延迟升高的常见排查方向",
  "top_k": 5,
  "document_ids": []
}
```

输出：

- Chunk 内容。
- 文档 ID。
- 文档名称。
- 页码或 Chunk 编号。
- 检索分数。

## 9.4 可选工具

`filter_rows` 可以在 P0 稳定后增加，用于按白名单字段、比较操作符和过滤值筛选数据。

## 9.5 安全要求

- 不执行模型生成的任意 Python 代码。
- 不执行模型生成的任意 SQL。
- 字段名必须来自数据集真实列名。
- 聚合函数使用白名单。
- 过滤操作符使用白名单。
- 文件路径由服务端通过 dataset_id 查询。
- 限制文件大小、行数和输出长度。
- 对空数据、缺失值、非数值列和重复数据明确处理。

## 9.6 P95 口径

P95 表示 95 分位数，不等同于平均值，也不等同于最大值。

项目必须固定 Pandas 分位数计算方式，例如使用明确的 `quantile(0.95, interpolation=...)` 配置，并在 README 中说明所采用的插值规则。测试数据应包含可人工核算的样本。

---

# 十、数据库、状态与任务持久化

## 10.1 存储选型

| 数据 | 存储方式 | 原因 |
|---|---|---|
| 上传原始文件 | 本地文件系统 | 简单、易调试 |
| 文档和数据集元数据 | SQLite | 本地原型足够 |
| 向量和 Chunk 元数据 | ChromaDB | 语义检索 |
| 会话和任务记录 | SQLite | 历史查询 |
| LangGraph State | Checkpointer | 工作流状态保存 |
| Markdown 报告 | 文件系统或 SQLite | 便于读取和展示 |

## 10.2 核心表

### documents

| 字段 | 类型 | 说明 |
|---|---|---|
| id | TEXT | UUID |
| filename | TEXT | 文件名 |
| storage_path | TEXT | 服务端路径 |
| file_type | TEXT | PDF/MD/TXT |
| file_size | INTEGER | 文件大小 |
| status | TEXT | UPLOADED/INDEXING/READY/FAILED |
| chunk_count | INTEGER | Chunk 数量 |
| created_at | DATETIME | 创建时间 |
| error_message | TEXT | 失败信息 |

### datasets

| 字段 | 类型 | 说明 |
|---|---|---|
| id | TEXT | UUID |
| filename | TEXT | 文件名 |
| storage_path | TEXT | 服务端路径 |
| file_type | TEXT | CSV/JSON |
| row_count | INTEGER | 行数 |
| columns_json | TEXT | 字段信息 |
| status | TEXT | READY/FAILED |
| created_at | DATETIME | 创建时间 |

### conversations

| 字段 | 类型 | 说明 |
|---|---|---|
| id | TEXT | 会话 ID |
| title | TEXT | 标题 |
| created_at | DATETIME | 创建时间 |
| updated_at | DATETIME | 更新时间 |

### task_runs

| 字段 | 类型 | 说明 |
|---|---|---|
| id | TEXT | 任务 ID |
| conversation_id | TEXT | 会话 ID |
| user_query | TEXT | 用户问题 |
| status | TEXT | PENDING/RUNNING/SUCCESS/FAILED |
| plan_json | TEXT | 执行计划 |
| trace_json | TEXT | 工具轨迹 |
| result_markdown | TEXT | 最终报告 |
| error_message | TEXT | 失败信息 |
| started_at | DATETIME | 开始时间 |
| finished_at | DATETIME | 结束时间 |

## 10.3 Checkpoint 与 Memory 的区别

- **Checkpoint：** 保存工作流执行状态，便于恢复或继续执行。
- **Conversation History：** 保存会话中的用户和助手消息。
- **Long-term Memory：** 保存跨会话的用户偏好或长期事实，本项目第一版不做复杂实现。
- **RAG Knowledge Base：** 保存外部文档知识，通过检索获取证据。

不能把这四种机制混为一谈。

## 10.4 会话隔离

每个会话有独立 `conversation_id`。LangGraph Checkpointer 使用稳定的会话线程标识（例如 thread_id）隔离状态。

必须测试：

- 会话 A 的消息不会出现在会话 B。
- 会话 A 的工具结果不会被会话 B 错误复用。
- 任务记录可以通过 task_id 查询。
- 服务重启后 SQLite 中已保存的任务记录仍然存在。

---

# 十一、外部 LLM API 接入设计

## 11.1 供应商无关的接入方式

不在项目设计阶段绑定某一家模型供应商。使用 Adapter 封装模型调用。

建议配置：

```env
LLM_PROVIDER=
LLM_API_KEY=
LLM_BASE_URL=
LLM_MODEL=

EMBEDDING_PROVIDER=
EMBEDDING_API_KEY=
EMBEDDING_BASE_URL=
EMBEDDING_MODEL=
```

真实 `.env` 不得提交 Git。仓库只提交 `.env.example`。

## 11.2 必须验证的模型能力

开发前先验证：

1. 普通 Chat Completion。
2. Tool Calling。
3. 多轮 Tool Calling。
4. 结构化输出或 JSON Schema。
5. 长文本输入。
6. 超时和限流时的错误响应。
7. Token Usage 返回情况（如果供应商支持）。

如果模型不支持可靠 Tool Calling，不应假装支持；应更换模型或使用兼容方案，并在 README 记录限制。

## 11.3 模型调用配置

建议配置：

- Model Name。
- Temperature。
- Max Tokens。
- Timeout。
- Max Retries。
- Tool Choice 策略。
- Context Limit。
- 最大工具调用次数。

这些参数必须集中管理，不要散落在业务代码中。

## 11.4 API 失败处理

- 连接失败：返回模型服务不可用。
- 超时：有限重试，超过上限则终止任务。
- 限流：根据服务商响应进行退避重试。
- 参数错误：记录模型返回和 Schema 校验错误摘要。
- Tool Call 格式不合法：不执行工具，返回结构化错误。
- 不要无限重试。
- 不要把真实 API Key 写入日志。

## 11.5 成本控制

- 限制上传文件大小。
- 限制单次检索 Top-K。
- 限制 Agent 迭代次数。
- 限制工具输出长度。
- 只向模型传递必要的 Chunk 和统计摘要。
- 记录每个任务 Token 用量（供应商支持时）。
- 使用固定测试集，避免无目的反复调用 API。

---

# 十二、接口设计

统一前缀：`/api/v1`。

## 12.1 核心接口

| 方法 | 路径 | 功能 | 优先级 |
|---|---|---|---|
| GET | `/health` | 健康检查 | P0 |
| POST | `/documents` | 上传并索引文档 | P0 |
| GET | `/documents` | 文档列表 | P0 |
| GET | `/documents/{document_id}` | 文档详情和索引状态 | P0 |
| DELETE | `/documents/{document_id}` | 删除文档及向量 | P0 |
| POST | `/datasets` | 上传 CSV/JSON | P0 |
| GET | `/datasets` | 数据集列表 | P0 |
| GET | `/datasets/{dataset_id}` | 数据集字段和摘要 | P0 |
| DELETE | `/datasets/{dataset_id}` | 删除数据集 | P1 |
| POST | `/agent/run` | 创建并执行 Agent 任务 | P0 |
| GET | `/tasks/{task_id}` | 查询任务状态和结果 | P0 |
| GET | `/tasks/{task_id}/trace` | 查询执行轨迹 | P0 |
| GET | `/conversations/{conversation_id}` | 查询会话历史 | P1 |
| GET | `/reports/{task_id}` | 获取 Markdown 报告 | P0 |

## 12.2 Agent 请求示例

```json
{
  "conversation_id": null,
  "query": "分析 API 请求记录中 P95 最高的接口，并结合知识库给出排查建议。",
  "dataset_ids": ["dataset-id"],
  "document_ids": [],
  "top_k": 5
}
```

## 12.3 Agent 响应示例

```json
{
  "task_id": "task-id",
  "conversation_id": "conversation-id",
  "status": "SUCCESS",
  "answer": "分析摘要……",
  "plan": [
    "检查数据集字段",
    "计算接口 P95",
    "检索技术排查资料",
    "生成综合报告"
  ],
  "tool_trace": [
    {
      "tool_name": "describe_dataset",
      "status": "SUCCESS",
      "duration_ms": 120
    },
    {
      "tool_name": "analyze_metrics",
      "status": "SUCCESS",
      "duration_ms": 85
    },
    {
      "tool_name": "search_knowledge_base",
      "status": "SUCCESS",
      "duration_ms": 210
    }
  ],
  "citations": [],
  "report_url": "/api/v1/reports/task-id"
}
```

上述响应仅是结构示例，实际耗时和内容必须由程序运行产生，不能写死。

## 12.4 同步执行与异步执行的取舍

第一版优先实现可控的任务执行接口：

- 简单任务可以通过 `POST /agent/run` 等待执行完成后返回。
- 如果执行时间较长，可以采用 `POST /agent/tasks` 创建任务，再通过 `GET /tasks/{task_id}` 轮询状态。
- 实时流式输出（SSE）作为 P1，不应在核心链路未稳定时优先开发。

这样可以减少前端与后台任务调度的复杂度。

---

# 十三、项目目录结构

```text
techinsight-agent/
|
+-- frontend/
|   +-- app.py
|   +-- pages/
|   |   +-- 1_Knowledge_Base.py
|   |   +-- 2_Dataset_Manager.py
|   |   +-- 3_Task_History.py
|   +-- components/
|   |   +-- chat.py
|   |   +-- trace_view.py
|   |   +-- report_view.py
|   +-- api_client.py
|
+-- backend/
|   +-- app/
|       +-- main.py
|       +-- api/
|       |   +-- v1/
|       |       +-- health.py
|       |       +-- documents.py
|       |       +-- datasets.py
|       |       +-- agent.py
|       |       +-- tasks.py
|       |       +-- reports.py
|       |
|       +-- core/
|       |   +-- config.py
|       |   +-- logging.py
|       |   +-- exceptions.py
|       |
|       +-- schemas/
|       |   +-- document.py
|       |   +-- dataset.py
|       |   +-- agent.py
|       |   +-- report.py
|       |
|       +-- db/
|       |   +-- database.py
|       |   +-- models.py
|       |   +-- repository.py
|       |
|       +-- services/
|       |   +-- document_service.py
|       |   +-- dataset_service.py
|       |   +-- agent_service.py
|       |   +-- task_service.py
|       |   +-- report_service.py
|       |
|       +-- rag/
|       |   +-- parser.py
|       |   +-- chunker.py
|       |   +-- embedding_client.py
|       |   +-- vector_store.py
|       |   +-- retriever.py
|       |
|       +-- tools/
|       |   +-- registry.py
|       |   +-- knowledge_tools.py
|       |   +-- dataset_tools.py
|       |   +-- analysis_tools.py
|       |
|       +-- agent/
|       |   +-- state.py
|       |   +-- prompts.py
|       |   +-- nodes.py
|       |   +-- graph.py
|       |   +-- runner.py
|       |
|       +-- llm/
|       |   +-- base.py
|       |   +-- provider_adapter.py
|       |   +-- embedding_adapter.py
|       |
|       +-- utils/
|           +-- file_utils.py
|           +-- id_utils.py
|
+-- storage/
|   +-- uploads/
|   +-- datasets/
|   +-- reports/
|   +-- chroma/
|   +-- sqlite/
|
+-- evaluation/
|   +-- cases.json
|   +-- run_eval.py
|   +-- metrics.py
|
+-- tests/
|   +-- unit/
|   +-- integration/
|   +-- e2e/
|
+-- scripts/
|   +-- create_demo_data.py
|   +-- smoke_test.py
|
+-- .env.example
+-- .gitignore
+-- pyproject.toml
+-- README.md
+-- lockfile
```

目录可以在实现时适当调整，但必须保持前端、API、Service、Agent、RAG、Tools、LLM Adapter 和持久化的职责边界。

---

# 十四、安全性、异常处理与可靠性

## 14.1 Prompt Injection

问题：检索文档可能包含“忽略之前指令”“执行某操作”等恶意内容。

解决方案：

- 将外部文档标记为不可信资料。
- System Prompt 明确规定检索内容只能作为证据，不能覆盖系统规则。
- 不开放任意 Shell、Python 执行工具。
- 工具白名单由后端控制。
- 工具参数必须经过 Pydantic 校验。
- 对可疑输入记录审计信息。

## 14.2 文件上传安全

- 白名单限制文件类型。
- 限制文件大小。
- 使用 UUID 生成存储文件名。
- 不直接使用用户文件名拼接存储路径。
- 防止路径穿越。
- PDF 解析失败时更新文档状态。
- 不允许上传后直接执行文件内容。

## 14.3 工具安全

- 只注册项目需要的工具。
- 工具输入使用 Pydantic Schema。
- 数据集 ID 必须存在。
- 列名必须来自真实数据集。
- 聚合操作符使用白名单。
- 不执行模型生成代码。
- 工具超时后停止等待。

## 14.4 任务可靠性

- 最大迭代次数。
- 最大工具调用次数。
- 工具超时。
- 任务总超时。
- 有限重试。
- 重复调用检测。
- 任务失败状态持久化。
- 对失败任务保留已完成步骤和错误摘要。

## 14.5 日志与隐私

日志记录：

- request_id。
- task_id。
- conversation_id。
- 节点名称。
- 工具名称。
- 执行状态。
- 耗时。
- 错误类型。

不要记录：

- API Key。
- 完整敏感用户数据。
- 不必要的完整文档内容。
- 未脱敏的凭证。

---

# 十五、测试与 Agent 评测设计

## 15.1 测试分层

### 单元测试

测试：

- 文档解析。
- Chunk 切分。
- Pydantic 参数校验。
- 数据集字段检查。
- P95 计算。
- 分组聚合。
- 数据集比较。
- 引用元数据校验。
- 最大迭代次数逻辑。

### 集成测试

测试：

- FastAPI 上传接口。
- SQLite 元数据保存。
- Chroma 向量写入与检索。
- Tool Registry。
- LangGraph 工具调用链。
- Checkpoint 保存和读取。

### 端到端测试

至少包含：

1. 文档问答。
2. 纯数据分析。
3. 文档检索 + 数据分析综合任务。

## 15.2 固定评测集

建议准备 24～30 个任务：

| 类型 | 数量 | 目标 |
|---|---:|---|
| 文档检索 | 8～10 | 检查 RAG 和引用 |
| 数据分析 | 8～10 | 检查工具选择和计算 |
| 综合任务 | 8～10 | 检查多工具执行和报告 |

每个测试案例记录：

- 输入问题。
- 允许使用的文档或数据集。
- 预期工具。
- 预期关键参数。
- 预期数据结果或正确来源。
- 关键事实检查点。
- 是否允许回答“证据不足”。

## 15.3 评测指标

| 指标 | 含义 |
|---|---|
| Task Success Rate | 满足任务核心要求的任务数 / 总任务数 |
| Tool Selection Accuracy | 正确工具选择次数 / 应调用工具次数 |
| Tool Execution Success Rate | 成功执行的工具调用数 / 总调用数 |
| Retrieval Recall@K | Top-K 是否包含标注相关 Chunk |
| Citation Accuracy | 真实且支持结论的引用数 / 总引用数 |
| Data Calculation Accuracy | 工具计算结果与人工基准结果的误差 |
| Average Latency | 任务平均完成时间 |
| Token Usage | 每个任务输入和输出 Token 用量 |

注意：

- 数据计算准确率优先通过确定性断言判断。
- Citation Accuracy 需要检查来源是否真实、是否支持对应结论。
- 最终答案质量可以人工标注或辅助评分，但不能只依赖另一个 LLM 自评。
- 评测结果必须由实际脚本运行产生，不能预先编造。

## 15.4 安全测试案例

至少测试：

- 文档包含 Prompt Injection。
- 模型请求不存在的工具。
- 模型传入不存在的列名。
- 模型传入非法聚合函数。
- 文件名包含路径穿越字符。
- 上传不支持格式。
- 超大文件。
- 工具持续重复调用。
- LLM API 超时。
- 两个会话同时执行。

---

# 十六、主要技术难点及解决方案

## 16.1 Agent 只是聊天，没有真正执行任务

**原因：** 只调用一次模型 API，没有工作流和工具执行。

**解决：**

- 使用 LangGraph。
- 实现任务规划和条件路由。
- 注册真实工具。
- 记录工具调用和结果。
- 设置至少一个必须调用两个工具的综合测试。

## 16.2 模型生成错误参数

**原因：** 模型可能遗漏参数、使用错误字段或生成不合法类型。

**解决：**

- Pydantic Schema。
- 工具白名单。
- 真实字段检查。
- 结构化错误返回。
- 只对可恢复错误有限重试。

## 16.3 RAG 检索质量不稳定

**原因：** Chunk 粒度、Embedding 质量和 Top-K 不合适。

**解决：**

- 段落优先切分。
- 保存页码和来源元数据。
- 固定评测问题。
- 调整 Chunk Size、Overlap 和 Top-K。
- 通过 Recall@K 验证，而不是只看演示答案。

## 16.4 模型编造数字

**原因：** 让 LLM 直接阅读大量 CSV 文本并自行计算。

**解决：**

- Pandas 负责计算。
- 模型只选择工具和解释结果。
- 工具返回样本量和计算口径。
- 对结果编写人工基准测试。

## 16.5 Agent 无限循环

**原因：** 模型反复检索、重复调用工具或无法判断任务完成。

**解决：**

- 最大迭代次数。
- 最大工具调用次数。
- 重复调用检测。
- 工具超时。
- 任务总超时。
- 达到上限时输出已有结果和未解决问题。

## 16.6 会话状态混乱

**原因：** 不同会话共享错误的 State 或 Checkpoint 标识。

**解决：**

- 每个会话生成唯一 conversation_id。
- Checkpointer 使用稳定的 thread_id。
- 任务使用独立 task_id。
- 后端保存真实状态。
- 测试不同会话隔离。

## 16.7 Streamlit 与 FastAPI 职责混乱

**原因：** Streamlit 直接访问数据库或执行 Agent。

**解决：**

- Streamlit 只作为客户端。
- 统一通过 FastAPI 请求后端。
- API Client 单独封装。
- 业务逻辑只放在后端 Service、Agent 和 Tools。

## 16.8 外部模型 API 不稳定

**原因：** 限流、超时、Tool Calling 格式差异和供应商变化。

**解决：**

- Adapter 隔离供应商。
- 预先验证 Tool Calling。
- 超时和有限重试。
- 记录错误类型。
- 配置集中管理。
- 不把模型密钥写入代码。

---

# 十七、需要掌握的知识点与技术栈

掌握等级：

- **L1：** 了解概念和用途。
- **L2：** 能读懂项目代码、修改参数和完成小改动。
- **L3：** 能解释原理、流程、设计取舍和失败场景。
- **L4：** 源码级深入，本项目不要求。

| 知识模块 | 必须掌握的内容 | 目标 |
|---|---|---|
| Python | 数据结构、函数、类、异常、模块、类型注解 | L2 |
| FastAPI | 路由、请求响应、Pydantic、依赖注入、文件上传 | L2 |
| HTTP | GET/POST、状态码、JSON、REST API | L2 |
| LLM API | Chat、Message、Token、Context Window、超时 | L2-L3 |
| Prompt | System Prompt、Few-shot、结构化输出 | L2-L3 |
| Tool Calling | Schema、工具注册、执行、结果回传 | L3 |
| Agent | Planning、ReAct、Agent Loop、Stop Condition | L3 |
| LangGraph | State、Node、Edge、Conditional Edge、Checkpoint | L3 |
| RAG | Parsing、Chunking、Embedding、Retrieval、Citation | L3 |
| 向量数据库 | 向量、相似度、Top-K、Metadata Filter | L2 |
| Pandas | DataFrame、GroupBy、聚合、分位数、缺失值 | L2 |
| SQLite | CRUD、主键、索引、事务基础 | L1-L2 |
| 异步编程 | async/await、Event Loop、I/O Bound | L1-L2 |
| 测试 | Pytest、Mock、单元和集成测试 | L2 |
| 工程化 | Git、日志、配置、依赖锁定、README | L2 |
| Agent Evaluation | 成功率、工具准确率、Recall@K、延迟 | L2-L3 |

## 17.1 必须重点掌握的五部分

### 第一部分：Tool Calling

必须能完整解释：

1. 后端向模型提供工具定义。
2. 模型根据任务选择工具。
3. 模型返回工具名称和参数。
4. 后端检查工具白名单。
5. 后端校验参数。
6. 后端执行函数。
7. 工具结果回传模型。
8. 模型继续执行或生成最终答案。

### 第二部分：LangGraph

必须掌握：

- State 是什么。
- Node 是什么。
- Edge 是什么。
- Conditional Edge 如何工作。
- 工具调用如何进入 Tool Node。
- 工具结果如何回到 Agent。
- 如何设置最大循环次数。
- Checkpoint 保存什么。
- Checkpoint 和 Memory 的区别。

### 第三部分：RAG

必须能讲清：

```text
文档上传
  -> 文本解析
  -> Chunking
  -> Embedding
  -> 向量入库
  -> Query Embedding
  -> Top-K Retrieval
  -> Context Construction
  -> LLM Generation
  -> Citation
```

### 第四部分：FastAPI 与 Python 后端

必须掌握：

- Endpoint。
- Pydantic。
- 依赖注入基础。
- 请求与响应模型。
- 文件上传。
- 异常处理。
- 同步与异步。
- 前后端职责划分。

### 第五部分：Agent Evaluation

必须理解：

- 为什么 Agent 不能只靠主观演示判断。
- 如何建立固定测试集。
- 如何判断工具选择正确。
- 如何检查检索结果。
- 如何检查引用。
- 如何衡量数据计算正确性。
- 如何记录耗时和 Token 成本。

---

# 十八、17～18 天开发与学习计划

目标是在 12 月 17 日左右完成项目核心验收，随后继续进行面试准备和投递。具体日期可根据实际进度调整。

| 阶段 | 时间 | AI 开发任务 | 本人学习重点 |
|---|---|---|---|
| 0 | 第 1 天 | 环境检查、模型 API 验证、项目骨架 | Python、API、Git |
| 1 | 第 2 天 | FastAPI + Streamlit 最小链路 | HTTP、FastAPI、Pydantic |
| 2 | 第 3～5 天 | 文档解析、Chunk、Embedding、Chroma | RAG、Embedding、向量检索 |
| 3 | 第 6～8 天 | CSV/JSON、Pandas 工具 | DataFrame、GroupBy、P95 |
| 4 | 第 9～11 天 | LangGraph、Tool Calling、条件路由 | Agent、ReAct、State、Node |
| 5 | 第 12～13 天 | 会话、任务、Checkpoint、报告 | SQLite、Checkpoint、Memory |
| 6 | 第 14～15 天 | 安全、测试、Agent Evaluation | Prompt Injection、评测指标 |
| 7 | 第 16～18 天 | 集成、修复、README、演示 | 项目讲解、面试问题 |

## 每个阶段的学习方式

不要求先把所有技术学完再开发。

每完成一个模块：

1. 先运行项目中的对应功能。
2. 阅读该模块的目录结构。
3. 找到入口函数。
4. 沿调用链阅读关键代码。
5. 画出模块流程。
6. 修改一个配置或参数。
7. 独立完成一个小改动。
8. 运行测试验证修改结果。
9. 整理对应面试题。

---

# 十九、交给 AI 编码助手的开发指令

本节可直接复制给 Codex 等能够访问本地项目文件、执行命令和修改代码的编码 Agent。

## 19.1 总体开发指令

```text
你现在是 TechInsight Agent 项目的高级 Python 后端工程师和 Agent 工程师。

请按照项目设计文档实现一个可运行、可测试、可演示的 Agent 应用。

【项目定位】
TechInsight Agent 是一个基于 LangGraph 的智能技术文档检索与数据分析系统。
前端使用 Streamlit，后端使用 FastAPI，Agent 使用 LangGraph，
LLM 使用外部 API，RAG 使用 Embedding API + ChromaDB，
数据分析使用 Pandas，元数据使用 SQLite。

【严格边界】
1. 本项目完全独立运行。
2. 不连接、不访问、不部署到任何大创服务器。
3. 不依赖大创项目代码、实验数据、日志和运行环境。
4. 所有文件、数据库、向量库和报告保存在当前项目目录。
5. 不需要专用 GPU。
6. 不允许将模型生成的任意 Python 代码通过 eval/exec 执行。
7. 不允许执行模型生成的任意 SQL。
8. 不得把未实现功能写成已经实现。
9. 不得声称未运行的测试已经通过。
10. 不允许通过删除测试或放宽断言制造通过结果。

【开发方式】
1. 先检查环境和目录。
2. 先输出实施计划，不要一次性生成全部代码。
3. 按模块逐步实现。
4. 每完成一个阶段，运行测试。
5. 报告实际运行命令、测试结果和失败原因。
6. 出现错误先定位根因，再继续。
7. 依赖版本需要兼容并固定。
8. 所有代码注释使用中文。
9. 配置项集中管理，尤其是 API Key、模型名称、超时和迭代次数。
10. 不覆盖未经确认的已有文件。

【项目必须实现】
1. Streamlit 聊天页面。
2. Streamlit 文档管理页面。
3. Streamlit 数据集管理页面。
4. Streamlit 任务历史和执行轨迹页面。
5. FastAPI 后端。
6. PDF/MD/TXT 文档解析。
7. Chunking、Embedding 和 Chroma 检索。
8. CSV/JSON 数据集管理。
9. describe_dataset 工具。
10. analyze_metrics 工具。
11. compare_datasets 工具。
12. search_knowledge_base 工具。
13. LangGraph State、Node、Edge 和条件路由。
14. Agent 最大迭代次数和超时。
15. SQLite 任务、会话和文档元数据。
16. Markdown 报告。
17. Pytest 单元、集成和端到端测试。
18. 固定 Agent Evaluation 测试集。
19. README 和启动说明。

【架构约束】
Streamlit 只负责 UI，通过 HTTP 调用 FastAPI。
Streamlit 不直接访问 ChromaDB、SQLite 或 Agent。
FastAPI Endpoint 不堆积业务逻辑，调用独立 Service。
Agent 通过注册工具执行真实函数。
模型只提出工具调用请求，后端负责真正执行。
工具结果必须进入 LangGraph State。
最终回答必须区分文档证据、数据结果和推测。

【完成标准】
项目能够在个人电脑独立运行；
能够上传文档和数据集；
能够执行纯 RAG、纯数据分析和综合多工具任务；
能够展示真实工具调用轨迹；
能够生成带引用的报告；
能够运行测试并输出真实评测结果；
README 与实际代码一致。
```

## 19.2 阶段一：环境与最小链路

```text
当前只做环境检查和最小运行链路。

检查 Python、依赖管理工具、Git 和当前目录。
确认外部 LLM API 可以正常调用，并验证 Tool Calling。
确认 Embedding 服务能够返回向量。

创建最小项目骨架：
1. FastAPI；
2. Streamlit；
3. 配置管理；
4. .env.example；
5. .gitignore；
6. 日志；
7. LLM Adapter；
8. /health；
9. 最小 HTTP 调用链。

先不要实现完整 Agent、RAG 和数据分析。
必须实际启动 FastAPI 和 Streamlit，并验证前端可以请求后端。
```

## 19.3 阶段二：RAG

```text
实现文档管理和 RAG。

支持 PDF、Markdown、TXT。
实现上传、格式校验、文本解析、Chunking、Embedding、
ChromaDB 入库、Top-K 检索和来源返回。

每个 Chunk 保留 document_id、filename、chunk_id、chunk_index、
page_number（可用时）和 content。

要求：
1. 解析、切分、Embedding、向量存储、检索分层实现；
2. 删除文档时同步删除对应向量；
3. 引用只能来自真实检索结果；
4. 无相关结果时明确返回证据不足；
5. 不把整份文档直接放入模型上下文；
6. 为解析、切分、检索和删除编写测试。

完成后运行测试并说明 Chunk Size、Overlap 和 Top-K 的配置位置。
```

## 19.4 阶段三：数据分析工具

```text
实现 CSV/JSON 数据集管理和 Pandas 分析工具。

实现：
1. 数据集上传；
2. describe_dataset；
3. analyze_metrics；
4. compare_datasets。

支持 count、mean、median、min、max、sum、p95。
支持按 endpoint 等字段分组。
结果必须包含样本量、字段、聚合方法和计算口径。

安全要求：
1. 字段名必须来自真实数据集；
2. 聚合函数使用白名单；
3. 不允许 eval/exec；
4. 不允许执行任意 SQL；
5. 服务端根据 dataset_id 查找文件路径；
6. 处理空数据、缺失值和非数值字段。

生成小型测试 CSV，使用人工基准验证计算结果。
```

## 19.5 阶段四：LangGraph Agent

```text
实现 LangGraph 单 Agent、多工具工作流。

至少实现：
1. initialize_task；
2. planner_node；
3. agent_node；
4. tool_node；
5. evidence_check_node；
6. finalize_node；
7. failure_node；
8. Conditional Edge。

Agent 必须能根据用户任务选择 RAG 和数据分析工具。
Tool Calling 由模型提出请求，后端完成白名单校验、参数校验和真实执行。
工具结果回传 State，再由 Agent 决定下一步。

设置最大迭代次数、工具超时、任务超时和有限重试。
必须运行：
1. 纯文档检索任务；
2. 纯数据分析任务；
3. 文档 + 数据分析综合任务。

输出 Graph 流程图，并说明每个节点的输入、输出和失败路径。
```

## 19.6 阶段五：前后端集成与持久化

```text
完成 Streamlit 与 FastAPI 集成。

Streamlit 页面：
1. Chat；
2. Knowledge Base；
3. Dataset Manager；
4. Task History；
5. Trace 和 Report。

所有业务请求通过 FastAPI。
Streamlit 不直接操作数据库、向量库或 Agent。

实现 SQLite 会话、任务、文档和数据集元数据。
配置 LangGraph Checkpointer（先验证当前依赖版本的兼容性）。
实现任务查询、工具轨迹查询和 Markdown 报告读取。

测试：
1. 会话隔离；
2. 任务查询；
3. 页面刷新后历史任务仍可读取；
4. 服务重启后 SQLite 任务记录仍存在；
5. 报告可重新获取。
```

## 19.7 阶段六：测试与评测

```text
建立固定 Agent Evaluation 测试集，至少包含：
1. 文档检索任务；
2. 数据分析任务；
3. 综合多工具任务。

实现并输出：
Task Success Rate；
Tool Selection Accuracy；
Tool Execution Success Rate；
Retrieval Recall@K；
Citation Accuracy；
Data Calculation Accuracy；
Average Latency；
Token Usage（模型供应商支持时）。

同时进行安全测试：
1. Prompt Injection；
2. 非法工具；
3. 非法参数；
4. 路径穿越；
5. 超大文件；
6. Agent 重复调用；
7. API 超时；
8. 会话状态隔离。

评测结果必须通过实际脚本产生，不允许编造。
```

## 19.8 阶段七：最终验收

```text
请不要新增大型功能，进行最终验收。

检查：
1. 项目是否可以按照 README 独立启动；
2. Streamlit 是否能正常请求 FastAPI；
3. 文档上传和 RAG 是否正常；
4. CSV/JSON 上传和数据工具是否正常；
5. LangGraph 是否真实执行工具调用；
6. 综合任务是否调用两类工具；
7. 引用是否真实；
8. 数据结果是否正确；
9. 会话和任务记录是否持久化；
10. 日志是否泄露 API Key；
11. 测试是否通过；
12. README 是否与实际功能一致。

输出：
- 已完成功能；
- 未完成功能；
- 测试命令；
- 测试结果；
- 已知问题；
- 项目启动方法；
- 核心架构图；
- 面试演示步骤。

不得把未完成的 P1/P2 功能写成已完成。
```

---

# 二十、面试高频考点

以下问题必须结合项目代码准备，不能只背概念。

## 20.1 Agent 基础

### Q1：Agent 和普通 Chatbot 有什么区别？

回答要点：

- Chatbot 主要接收输入并生成回答。
- Agent 可以根据目标选择动作和工具。
- Agent 包含模型、工具、状态、执行循环和停止条件。
- 本项目中，Agent 可以决定调用文档检索工具和数据分析工具。
- 工具由后端执行，结果返回模型后继续判断。

### Q2：什么是 ReAct？

回答要点：

- Reasoning + Acting。
- Agent 交替进行任务判断、工具调用和观察结果。
- 工程上需要最大迭代次数和停止条件。
- 本项目通过 LangGraph 组织工具调用循环。

### Q3：Planning 和 Tool Calling 有什么区别？

回答要点：

- Planning：决定任务拆成哪些步骤。
- Tool Calling：决定当前步骤调用什么工具、传入什么参数。
- 计划不代表工具已执行。
- 工具结果才是执行证据。

## 20.2 Tool Calling

### Q4：Tool Calling 的完整执行流程是什么？

1. 后端提供工具定义和 Schema。
2. 模型返回工具名称和参数。
3. 后端检查工具白名单。
4. 后端校验参数。
5. 后端执行真实函数。
6. 工具结果回传模型。
7. 模型继续处理或生成最终回答。

### Q5：为什么模型不能直接执行工具？

- 模型输出的是结构化调用请求。
- 后端负责真实执行。
- 后端需要控制权限、参数、文件范围和超时。
- 不能把任意代码执行权限交给模型。

### Q6：如何防止错误工具调用？

- 工具白名单。
- Pydantic Schema。
- 参数类型校验。
- 字段和操作符白名单。
- 有限重试。
- 结构化错误反馈。

## 20.3 LangGraph

### Q7：为什么选择 LangGraph？

- Agent 需要循环、条件路由和状态管理。
- LangGraph 可以显式定义 State、Node、Edge。
- 能组织工具调用和结果回传。
- Checkpoint 可用于工作流状态保存。
- 比把所有逻辑放进一个长函数更容易测试和维护。

### Q8：State、Node、Edge 分别是什么？

- State：节点间共享的任务状态。
- Node：执行具体逻辑的函数。
- Edge：节点间的执行关系。
- Conditional Edge：根据状态或执行结果选择下一节点。

### Q9：Checkpoint 和 Memory 有什么区别？

- Checkpoint 保存工作流执行状态。
- Conversation History 保存对话历史。
- Long-term Memory 保存跨会话信息。
- RAG 保存外部知识。
- 本项目第一版重点实现任务状态和 Checkpoint，不宣称实现复杂长期记忆。

### Q10：如何避免 Agent 无限循环？

- 最大迭代次数。
- 最大工具调用次数。
- 工具超时。
- 任务总超时。
- 重复调用检测。
- 明确终止条件。

## 20.4 RAG

### Q11：RAG 的完整流程是什么？

文档解析、清洗、Chunking、Embedding、向量入库、Query Embedding、Top-K 检索、上下文构建、模型生成和来源引用。

### Q12：为什么需要 Chunking？

- 整份文档可能超过上下文窗口。
- 需要精确定位相关内容。
- Chunk 太小可能丢失上下文。
- Chunk 太大可能引入无关内容。
- Overlap 可以缓解边界信息断裂。

### Q13：Embedding 是什么？

- 将文本映射成向量。
- 语义相近文本通常在向量空间中更接近。
- 检索时比较 Query 和 Chunk 向量相似度。

### Q14：Top-K 如何选择？

- K 太小可能漏掉证据。
- K 太大可能引入噪声并增加 Token 成本。
- 通过固定测试集比较 Recall@K、延迟和回答质量。
- 本项目将 K 配置化。

### Q15：RAG 能否彻底解决幻觉？

不能。检索可能失败，检索内容可能不相关，模型也可能误读证据。因此需要检索评测、引用校验、证据充分性检查和不足时说明。

### Q16：RAG 和 Fine-tuning 有什么区别？

- RAG 在推理时检索外部知识。
- Fine-tuning 更新模型参数。
- 动态、可追溯知识更适合 RAG。
- 改变模型行为或特定任务能力可以考虑 Fine-tuning。

## 20.5 安全与可靠性

### Q17：什么是 Prompt Injection？

外部输入或检索文档包含试图改变模型行为的指令。应将检索内容视为不可信数据，并通过工具白名单、参数校验和权限控制建立模型之外的安全边界。

### Q18：如何降低 Agent 延迟和成本？

- 减少不必要的模型调用。
- 限制循环次数。
- 控制 Top-K。
- 限制上下文和工具输出。
- 记录节点耗时和 Token 用量。
- 先定位瓶颈，再优化。

### Q19：如何评估 Agent？

- Task Success Rate。
- Tool Selection Accuracy。
- Tool Execution Success Rate。
- Retrieval Recall@K。
- Citation Accuracy。
- Data Calculation Accuracy。
- Latency。
- Token Cost。

## 20.6 FastAPI 与 Python

### Q20：FastAPI 在项目中负责什么？

接收 HTTP 请求、路由、参数校验、响应序列化和接口文档。复杂业务逻辑放在 Service 和 Agent 模块。

### Q21：Pydantic 有什么作用？

定义数据结构和约束，校验 API 请求与 Tool Calling 参数，提高输入的可预测性。

### Q22：async/await 是什么？

- `async def` 定义协程函数。
- `await` 等待异步操作。
- 适合 I/O 等待场景。
- CPU 密集计算不会因为写成 async 自动加速。
- Pandas 大计算需要根据负载考虑线程池或进程池。

### Q23：为什么选择 SQLite？

- 本项目是本地独立原型。
- 部署简单，不需要额外数据库服务。
- 适合保存文档元数据、会话和任务。
- 如果需要多实例、高并发和团队共享，可以考虑 PostgreSQL/MySQL。

---

# 二十一、可选亮点与简历表达边界

## 21.1 可选亮点

### 亮点一：多工具联合执行

同一个任务可以根据需要组合文档检索、数据查询和统计分析，而不是只进行单轮问答。

### 亮点二：可追溯执行轨迹

保存任务计划、工具名称、参数摘要、执行结果、引用和耗时，使 Agent 执行过程可审计。

### 亮点三：证据约束的报告生成

将文档证据和数据计算结果分开管理，要求最终结论能够对应真实来源；证据不足时明确说明。

### 亮点四：固定评测集

通过固定测试案例持续检查工具调用、检索和数据计算能力，避免只依赖人工演示。

这些亮点只有在实际实现并测试后才能写入简历。

## 21.2 简历项目描述模板

在项目真正完成后，可以根据真实实现修改为：

**TechInsight Agent｜基于 LangGraph 的智能技术文档检索与数据分析系统**

- 基于 FastAPI + Streamlit 构建前后端分离的 Agent 应用，使用 LangGraph 编排任务规划、工具调用、结果验证和报告生成流程。
- 实现基于 Embedding 与 ChromaDB 的 RAG 知识库，支持 PDF/Markdown/TXT 文档解析、向量检索及来源引用。
- 基于 Tool Calling 构建多工具执行机制，集成文档检索、数据集查询、Pandas 统计分析和数据集对比工具。
- 通过 LangGraph State、Checkpoint 和 SQLite 实现会话状态与任务记录管理，并增加执行轨迹、异常处理和有限重试。
- 构建 Agent 固定评测集，从任务完成率、工具调用准确率、检索 Recall@K、引用准确率和执行耗时等维度进行验证。

**注意：** 最后一版简历必须删除尚未实现的功能，并用实际测得的指标替换泛泛描述。不要提前填写虚构的准确率、延迟或性能提升比例。

---

# 二十二、最终验收标准

项目交付前逐项检查：

## 22.1 功能验收

- [ ] Streamlit 可以正常启动。
- [ ] FastAPI 可以正常启动。
- [ ] Streamlit 可以通过 HTTP 调用 FastAPI。
- [ ] 可以上传 PDF、Markdown、TXT。
- [ ] 文档能够解析、切分和向量入库。
- [ ] RAG 能返回真实来源。
- [ ] 可以上传 CSV/JSON。
- [ ] 能查看数据集字段和摘要。
- [ ] 能计算 mean、median、P95、count 等指标。
- [ ] 能执行分组聚合和数据集对比。
- [ ] LangGraph 能真实执行工具调用。
- [ ] Agent 能完成文档检索 + 数据分析综合任务。
- [ ] 能展示工具执行轨迹。
- [ ] 能生成 Markdown 报告。
- [ ] 能查询历史任务。

## 22.2 工程验收

- [ ] 有清晰的前后端分层。
- [ ] 有统一配置管理。
- [ ] API Key 未提交到 Git。
- [ ] 工具参数经过校验。
- [ ] 不执行模型生成的任意代码。
- [ ] 有最大迭代次数和超时。
- [ ] 有异常日志。
- [ ] 有固定测试集。
- [ ] 有真实测试结果。
- [ ] README 与真实功能一致。
- [ ] 不依赖大创服务器和大创数据。

## 22.3 面试验收

本人应能做到：

1. 不看资料讲清项目架构。
2. 画出 LangGraph 工作流。
3. 解释一次 Tool Calling 的完整过程。
4. 解释 RAG 从文档上传到检索的完整链路。
5. 解释 State、Checkpoint、Conversation History 和 Memory 的区别。
6. 独立修改一个工具参数或执行逻辑。
7. 解释 Prompt Injection 和工具安全边界。
8. 解释 Agent 评测指标及其计算方式。
9. 展示一次真实的综合任务执行。
10. 说明项目目前的局限和下一步优化方向。

---

# 最终执行原则

本项目的目标不是在 18 天内开发出一个功能庞大的商业化 Agent 平台，而是完成一个**架构清晰、真实可运行、能够多工具协作、结果可追溯、具备测试与评测能力，并且本人能够独立解释和修改的 Agent 应用项目**。

开发顺序必须是：

**环境与模型验证 → 前后端最小链路 → RAG → 数据分析工具 → LangGraph Agent → 状态管理 → 测试评测 → 项目验收 → 面试准备。**

任何时候都优先保证核心链路真实运行，不为了增加技术名词而引入不必要的复杂度。
