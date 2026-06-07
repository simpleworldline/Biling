# 笔灵后端 - API服务

## 简介

笔灵后端是基于 FastAPI 的高性能 API 服务，集成了 OpenAI 的强大语言模型，为网文创作提供智能辅助功能。

## 🚀 快速开始

### 环境要求

- Python 3.9+
- uv 包管理器

### 安装步骤

```bash
# 1. 安装uv（如果未安装）
pip install uv

# 2. 同步依赖
uv sync

# 3. 启动服务
uv run -m uvicorn src.main:app --host 0.0.0.0 --port 8000 --reload
```

### 验证启动

访问 http://localhost:8000/health，应该返回：
```json
{"status": "ok"}
```

查看 API 文档：http://localhost:8000/docs

## 📁 项目结构

```
backend/
├── src/
│   ├── main.py                # FastAPI 应用入口
│   ├── config.py              # 配置管理
│   ├── api/                   # API 路由
│   │   ├── projects.py        # 项目管理 API
│   │   ├── chapters.py        # 章节管理 API
│   │   └── ai.py              # AI 功能 API
│   ├── services/              # 业务逻辑
│   │   └── ai_service.py      # AI 服务集成
│   ├── models/                # 数据模型
│   │   └── schemas.py         # Pydantic 模型
│   ├── utils/                 # 工具函数
│   │   └── storage.py         # 文件存储管理
│   └── __init__.py
├── data/                      # 项目数据目录
│   └── projects/              # 项目存储
├── pyproject.toml             # 项目配置
├── .env.example               # 环境变量示例
└── README.md
```

## 🔌 API 端点

### 项目管理

#### 创建项目
```
POST /projects/
Content-Type: application/json

{
  "title": "我的网文",
  "description": "这是一个测试项目",
  "genre": "科幻"
}

Response: "project-id-uuid"
```

#### 获取项目
```
GET /projects/{project_id}

Response:
{
  "id": "...",
  "title": "...",
  "description": "...",
  "genre": "...",
  "created_at": "2026-04-20T...",
  "updated_at": "2026-04-20T...",
  "word_count": 0
}
```

#### 更新项目
```
PUT /projects/{project_id}
Content-Type: application/json

{
  "title": "新标题",
  "word_count": 5000
}

Response: {"status": "updated"}
```

### 章节管理

#### 创建章节
```
POST /projects/{project_id}/chapters/
Content-Type: application/json

{
  "title": "第一章 穿越",
  "content": "故事内容...",
  "order": 1
}

Response: "chapter-id-uuid"
```

#### 列表章节
```
GET /projects/{project_id}/chapters/

Response:
[
  {
    "id": "...",
    "title": "第一章",
    "content": "...",
    "order": 1,
    "word_count": 1500,
    "created_at": "...",
    "updated_at": "..."
  }
]
```

#### 获取单个章节
```
GET /projects/{project_id}/chapters/{chapter_id}

Response: { ... }
```

#### 更新章节
```
PUT /projects/{project_id}/chapters/{chapter_id}
Content-Type: application/json

{
  "title": "新标题",
  "content": "新内容"
}

Response: {"status": "updated"}
```

### AI 功能

#### 生成大纲
```
POST /ai/outline/generate
Content-Type: application/json

{
  "hook": "穿越者带科技知识来到异世界",
  "genre": "科幻",
  "ending": "成为新时代领袖"
}

Response:
{
  "content": "【起】...\n【承】...\n【转】...\n【合】...",
  "suggestions": ["要点1", "要点2"]
}
```

#### 生成章节
```
POST /ai/chapter/generate
Content-Type: application/json

{
  "chapter_title": "第一章 穿越",
  "scene_description": "主角在学校被异世界之光笼罩",
  "characters": ["张三", "村长", "侍女"],
  "emotional_goal": "惊悚、新奇",
  "previous_context": "前文背景..."
}

Response:
{
  "content": "生成的章节内容 (800-2000字)",
  "suggestions": ["建议1", "建议2"]
}
```

#### 优化文本
```
POST /ai/text/optimize
Content-Type: application/json

{
  "text": "要优化的文本",
  "optimization_type": "optimize",
  "style_hint": null,
  "option_type": "conservative"
}

Response:
{
  "original": "原文本",
  "optimized": "优化后的文本",
  "type": "conservative"
}
```

#### 一致性检查
```
POST /ai/check-consistency
Content-Type: application/json

{
  "project_id": "...",
  "chapter_content": "章节内容",
  "characters": [{"name": "张三", "description": "..."}],
  "world_settings": ["设定1", "设定2"],
  "previous_chapters": ["前一章内容"]
}

Response:
{
  "report": "检查报告..."
}
```

#### 灵感推演
```
POST /ai/inspiration-branches
Content-Type: application/json

{
  "stuck_content": "卡住的情节内容",
  "characters": [{"name": "张三"}],
  "previous_context": "前文背景"
}

Response:
{
  "branches": "三个不同风格的后续走向建议"
}
```

## 🗄️ 数据存储

所有数据以 JSON 格式存储在本地文件系统中，路径结构：

```
data/
└── projects/
    └── {project_uuid}/
        ├── metadata.json          # 项目元数据
        ├── chapters.json          # 所有章节
        ├── outline.json           # 大纲
        ├── characters.json        # 人物设定
        ├── world_settings.json    # 世界观设定
        └── foreshadowing.json     # 伏笔记录
```

### metadata.json 示例
```json
{
  "id": "550e8400-e29b-41d4-a716-446655440000",
  "title": "我的网文",
  "description": "这是一个测试项目",
  "genre": "科幻",
  "created_at": "2026-04-20T10:30:00.000000",
  "updated_at": "2026-04-20T10:30:00.000000",
  "word_count": 5000
}
```

## ⚙️ 配置

### 环境变量 (.env)

```env
# OpenAI API 配置
OPENAI_API_KEY=sk-xxxxxxxxxxxx
OPENAI_API_BASE=https://api.openai.com/v1

# 服务器配置
HOST=0.0.0.0
PORT=8000
DEBUG=False

# 数据存储
DATA_DIR=./data
```

### 配置优先级

1. 环境变量 (`.env` 文件)
2. 代码中的默认值

## 🤖 AI 服务集成

### OpenAI 模型配置

当前使用模型：**GPT-3.5-turbo**

可以修改 `src/services/ai_service.py` 中的 `model` 参数切换模型：

```python
response = self.client.chat.completions.create(
    model="gpt-3.5-turbo",  # 修改为其他模型
    messages=[...],
    temperature=0.7
)
```

### Token 消耗估算

| 功能 | 输入Token | 输出Token | 总计 |
|-----|----------|----------|------|
| 大纲生成 | 150 | 250 | ~400 |
| 章节生成(1000字) | 500 | 1000 | ~1500 |
| 文本优化 | 300 | 200 | ~500 |
| 一致性检查 | 400 | 200 | ~600 |
| 灵感推演 | 400 | 500 | ~900 |

### 提示词优化

每个功能的系统提示词都可以在 `ai_service.py` 中自定义：

```python
system_prompt = """你是一个专业的网文编剧。你需要根据用户提供的核心灵感（Hook）、流派和预期结局，
生成一个包含【起】【承】【转】【合】四阶段的精简大纲。
...
"""
```

## 🔍 日志和调试

### 启用调试模式

编辑 `.env` 文件：
```env
DEBUG=True
```

### 查看详细日志

后端启动时使用日志级别：
```bash
uv run -m uvicorn src.main:app --log-level debug
```

### 常见日志信息

```
INFO:     Uvicorn running on http://0.0.0.0:8000
INFO:     Application startup complete
INFO:     POST /ai/outline/generate (status_code=200)
ERROR:    AuthenticationError: Invalid API key
```

## 🧪 测试

### 使用 curl 测试

```bash
# 测试健康检查
curl http://localhost:8000/health

# 创建项目
curl -X POST http://localhost:8000/projects/ \
  -H "Content-Type: application/json" \
  -d '{
    "title": "Test Project",
    "description": "Test",
    "genre": "科幻"
  }'

# 生成大纲
curl -X POST http://localhost:8000/ai/outline/generate \
  -H "Content-Type: application/json" \
  -d '{
    "hook": "穿越者的故事",
    "genre": "科幻",
    "ending": "成为领袖"
  }'
```

### 使用 Swagger UI 测试

访问 http://localhost:8000/docs，在 Swagger 界面直接测试 API

## 🚦 错误处理

### 常见错误码

| 状态码 | 说明 | 原因 |
|-------|------|------|
| 200 | OK | 请求成功 |
| 404 | Not Found | 项目或章节不存在 |
| 500 | Server Error | AI 生成失败或其他服务错误 |

### API 错误响应示例

```json
{
  "detail": "Project not found"
}
```

## 📊 性能优化

### 考虑的优化点

1. **缓存**: 可以缓存频繁查询的项目数据
2. **异步处理**: AI 生成任务可以使用后台任务队列
3. **数据库**: 大量项目数据可以迁移到数据库
4. **文件压缩**: 定期压缩旧数据

## 🐛 故障排除

### 问题：OpenAI API 认证失败

```
AuthenticationError: Invalid API key
```

**解决方案**:
1. 检查 `.env` 中的 API Key 是否正确
2. 确保 API Key 没有过期或被撤销
3. 访问 https://platform.openai.com/account/api-keys 验证

### 问题：文件权限错误

```
PermissionError: [Errno 13] Permission denied
```

**解决方案**:
1. 确保 `data/` 目录存在
2. 检查目录写入权限
3. 在 Windows 上以管理员身份运行

### 问题：端口已被占用

```
error: Address already in use
```

**解决方案**:
```bash
# 查找占用 8000 端口的进程
lsof -i :8000  # Linux/Mac
netstat -ano | findstr :8000  # Windows

# 修改端口启动
uv run -m uvicorn src.main:app --port 8001
```

## 📈 扩展功能

### 添加新的 API 端点

1. 在 `src/api/` 中创建新文件
2. 定义路由和处理函数
3. 在 `src/main.py` 中包含路由

```python
# src/api/new_feature.py
from fastapi import APIRouter

router = APIRouter(prefix="/new", tags=["new"])

@router.post("/endpoint")
async def new_endpoint(data: SomeModel):
    return {"result": "..."}

# src/main.py
from src.api import new_feature
app.include_router(new_feature.router)
```

### 添加新的 AI 功能

1. 在 `src/services/ai_service.py` 中添加方法
2. 在 `src/api/ai.py` 中创建 API 端点
3. 定义请求/响应模型在 `src/models/schemas.py`

## 📝 依赖信息

### 主要依赖

- **fastapi**: Web 框架
- **uvicorn**: ASGI 服务器
- **openai**: OpenAI API 客户端
- **pydantic**: 数据验证
- **python-dotenv**: 环境变量管理
- **aiofiles**: 异步文件操作

### 更新依赖

```bash
uv sync --upgrade
```

## 🔐 安全建议

1. **API Key 管理**
   - 不要在代码中硬编码 API Key
   - 使用环境变量
   - 定期轮换 API Key

2. **输入验证**
   - 使用 Pydantic 模型验证输入
   - 限制文本长度

3. **CORS 配置**
   - 生产环境应限制允许的源
   - 当前为开发环境配置 (允许所有)

4. **错误信息**
   - 不要在错误响应中暴露敏感信息
   - 记录详细日志用于调试

## 📚 更多资源

- [FastAPI 官方文档](https://fastapi.tiangolo.com)
- [OpenAI API 文档](https://platform.openai.com/docs)
- [Pydantic 文档](https://docs.pydantic.dev)
- [Python 异步编程](https://docs.python.org/3/library/asyncio.html)

---

**版本**: v0.1.0  
**最后更新**: 2026年4月20日
