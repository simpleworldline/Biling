# 🔌 笔灵 API 接口完整文档

## 📋 目录
1. [概述](#概述)
2. [基础信息](#基础信息)
3. [项目管理接口](#项目管理接口)
4. [章节管理接口](#章节管理接口)
5. [AI功能接口](#ai功能接口)
6. [错误处理](#错误处理)
7. [示例代码](#示例代码)

---

## 概述

笔灵 API 是一个 RESTful 风格的网文创作辅助系统后端接口，基于 **FastAPI** 框架构建，集成了 **OpenAI** 的强大语言模型。

### 核心特性

- ✅ **9个REST API 端点**
- ✅ **5个AI核心功能**
- ✅ **完整的错误处理和日志**
- ✅ **自动化API文档** (Swagger UI)
- ✅ **异步处理支持**

---

## 基础信息

### 服务地址

```
主服务: http://localhost:8000
API文档: http://localhost:8000/docs
ReDoc文档: http://localhost:8000/redoc
```

### 请求格式

所有请求使用 `application/json` 格式：

```bash
curl -X POST http://localhost:8000/projects/ \
  -H "Content-Type: application/json" \
  -d '{
    "title": "我的网文",
    "description": "这是描述",
    "genre": "科幻"
  }'
```

### 响应格式

#### 成功响应 (200 OK)

```json
{
  "id": "550e8400-e29b-41d4-a716-446655440000",
  "title": "我的网文",
  "description": "项目描述",
  "genre": "科幻",
  "created_at": "2026-04-20T10:30:00",
  "updated_at": "2026-04-20T10:30:00",
  "word_count": 0
}
```

#### 错误响应 (400/404/500)

```json
{
  "detail": "Project not found"
}
```

---

## 项目管理接口

### 1. 创建项目

**端点**: `POST /projects/`

**功能**: 创建一个新的网文项目

**请求示例**:

```bash
curl -X POST http://localhost:8000/projects/ \
  -H "Content-Type: application/json" \
  -d '{
    "title": "穿越异世界的冒险",
    "description": "主角穿越到异世界，凭借科技知识改造世界的故事",
    "genre": "科幻"
  }'
```

**请求参数**:

| 参数 | 类型 | 必需 | 说明 |
|-----|------|------|------|
| title | string | ✅ | 项目标题 |
| description | string | ❌ | 项目描述 |
| genre | string | ❌ | 创作流派（爽文/悬疑/言情/科幻等） |

**成功响应** (200):

```json
"550e8400-e29b-41d4-a716-446655440000"
```

**错误响应**:

- `400 Bad Request`: 标题为空
- `500 Internal Server Error`: 服务器错误

---

### 2. 获取项目

**端点**: `GET /projects/{project_id}`

**功能**: 获取指定项目的详细信息

**请求示例**:

```bash
curl -X GET http://localhost:8000/projects/550e8400-e29b-41d4-a716-446655440000
```

**路径参数**:

| 参数 | 类型 | 说明 |
|-----|------|------|
| project_id | string | 项目UUID |

**成功响应** (200):

```json
{
  "id": "550e8400-e29b-41d4-a716-446655440000",
  "title": "穿越异世界的冒险",
  "description": "主角穿越到异世界...",
  "genre": "科幻",
  "created_at": "2026-04-20T10:30:00",
  "updated_at": "2026-04-20T10:30:00",
  "word_count": 5000
}
```

**错误响应**:

- `404 Not Found`: 项目不存在

---

### 3. 更新项目

**端点**: `PUT /projects/{project_id}`

**功能**: 更新项目信息

**请求示例**:

```bash
curl -X PUT http://localhost:8000/projects/550e8400-e29b-41d4-a716-446655440000 \
  -H "Content-Type: application/json" \
  -d '{
    "title": "新的项目标题",
    "genre": "奇幻"
  }'
```

**请求参数**:

| 参数 | 类型 | 必需 | 说明 |
|-----|------|------|------|
| title | string | ❌ | 新标题 |
| description | string | ❌ | 新描述 |
| genre | string | ❌ | 新流派 |

**成功响应** (200):

```json
{
  "status": "updated"
}
```

**错误响应**:

- `404 Not Found`: 项目不存在
- `500 Internal Server Error`: 更新失败

---

## 章节管理接口

### 4. 创建章节

**端点**: `POST /projects/{project_id}/chapters/`

**功能**: 在项目中创建新章节

**请求示例**:

```bash
curl -X POST http://localhost:8000/projects/550e8400-e29b-41d4-a716-446655440000/chapters/ \
  -H "Content-Type: application/json" \
  -d '{
    "title": "第一章 穿越",
    "content": "故事开始...",
    "order": 1
  }'
```

**请求参数**:

| 参数 | 类型 | 必需 | 说明 |
|-----|------|------|------|
| title | string | ✅ | 章节标题 |
| content | string | ✅ | 章节内容 |
| order | integer | ✅ | 章节顺序 |

**成功响应** (200):

```json
"chapter-uuid-12345"
```

**错误响应**:

- `400 Bad Request`: 标题或内容为空
- `404 Not Found`: 项目不存在
- `500 Internal Server Error`: 创建失败

---

### 5. 获取所有章节

**端点**: `GET /projects/{project_id}/chapters/`

**功能**: 获取项目的所有章节列表

**请求示例**:

```bash
curl -X GET http://localhost:8000/projects/550e8400-e29b-41d4-a716-446655440000/chapters/
```

**成功响应** (200):

```json
[
  {
    "id": "chapter-1",
    "project_id": "550e8400-e29b-41d4-a716-446655440000",
    "title": "第一章 穿越",
    "content": "故事开始...",
    "order": 1,
    "word_count": 1500,
    "created_at": "2026-04-20T10:30:00",
    "updated_at": "2026-04-20T10:30:00"
  },
  {
    "id": "chapter-2",
    "project_id": "550e8400-e29b-41d4-a716-446655440000",
    "title": "第二章 新世界",
    "content": "继续故事...",
    "order": 2,
    "word_count": 2000,
    "created_at": "2026-04-20T11:00:00",
    "updated_at": "2026-04-20T11:00:00"
  }
]
```

**错误响应**:

- `404 Not Found`: 项目不存在

---

### 6. 获取单个章节

**端点**: `GET /projects/{project_id}/chapters/{chapter_id}`

**功能**: 获取指定章节的详细内容

**请求示例**:

```bash
curl -X GET http://localhost:8000/projects/550e8400-e29b-41d4-a716-446655440000/chapters/chapter-1
```

**路径参数**:

| 参数 | 类型 | 说明 |
|-----|------|------|
| project_id | string | 项目UUID |
| chapter_id | string | 章节UUID |

**成功响应** (200):

```json
{
  "id": "chapter-1",
  "project_id": "550e8400-e29b-41d4-a716-446655440000",
  "title": "第一章 穿越",
  "content": "故事开始...",
  "order": 1,
  "word_count": 1500,
  "created_at": "2026-04-20T10:30:00",
  "updated_at": "2026-04-20T10:30:00"
}
```

**错误响应**:

- `404 Not Found`: 章节不存在

---

### 7. 更新章节

**端点**: `PUT /projects/{project_id}/chapters/{chapter_id}`

**功能**: 更新章节内容

**请求示例**:

```bash
curl -X PUT http://localhost:8000/projects/550e8400-e29b-41d4-a716-446655440000/chapters/chapter-1 \
  -H "Content-Type: application/json" \
  -d '{
    "title": "第一章 穿越（修改版）",
    "content": "修改后的故事内容..."
  }'
```

**请求参数**:

| 参数 | 类型 | 必需 | 说明 |
|-----|------|------|------|
| title | string | ❌ | 新标题 |
| content | string | ❌ | 新内容 |
| order | integer | ❌ | 新顺序 |

**成功响应** (200):

```json
{
  "status": "updated"
}
```

**错误响应**:

- `404 Not Found`: 章节不存在
- `500 Internal Server Error`: 更新失败

---

## AI功能接口

### 8. 生成大纲

**端点**: `POST /ai/outline/generate`

**功能**: 根据核心灵感生成【起】【承】【转】【合】四阶段大纲

**请求示例**:

```bash
curl -X POST http://localhost:8000/ai/outline/generate \
  -H "Content-Type: application/json" \
  -d '{
    "hook": "主角穿越到异世界，凭借科技知识改造世界",
    "genre": "科幻",
    "ending": "成为新时代的领袖"
  }'
```

**请求参数**:

| 参数 | 类型 | 必需 | 说明 |
|-----|------|------|------|
| hook | string | ✅ | 核心灵感 |
| genre | string | ✅ | 创作流派 |
| ending | string | ❌ | 预期结局 |

**成功响应** (200):

```json
{
  "content": "【起】主角在学校突然被异世界之光笼罩，穿越到了一个中世纪风格的魔法世界...\n【承】主角凭借21世纪的知识开始改造这个世界...\n【转】主角的改革遭到势力的反对...\n【合】主角最终成为新时代的领袖...",
  "suggestions": [
    "可以增加配角的故事线",
    "考虑添加爱情元素"
  ]
}
```

**错误响应**:

- `400 Bad Request`: Hook为空
- `500 Internal Server Error`: AI生成失败

---

### 9. 生成章节

**端点**: `POST /ai/chapter/generate`

**功能**: 根据场景描述生成 800-2000字的完整章节内容

**请求示例**:

```bash
curl -X POST http://localhost:8000/ai/chapter/generate \
  -H "Content-Type: application/json" \
  -d '{
    "chapter_title": "第一章 穿越",
    "scene_description": "主角在学校突然被异世界之光笼罩，穿越到了一个陌生的世界",
    "characters": ["张三", "村长", "侍女"],
    "emotional_goal": "惊悚、新奇",
    "previous_context": "前一章的内容..."
  }'
```

**请求参数**:

| 参数 | 类型 | 必需 | 说明 |
|-----|------|------|------|
| chapter_title | string | ✅ | 章节标题 |
| scene_description | string | ✅ | 场景描述 |
| characters | array | ✅ | 出场人物列表 |
| emotional_goal | string | ✅ | 情感目标 |
| previous_context | string | ❌ | 前文背景 |

**成功响应** (200):

```json
{
  "content": "张三从学校的教室里醒来，却发现周围的一切都改变了。头顶是一轮陌生的月亮，空气中弥漫着陌生的气息...",
  "suggestions": []
}
```

**错误响应**:

- `400 Bad Request`: 标题或场景描述为空
- `500 Internal Server Error`: 生成失败

---

### 10. 文本优化

**端点**: `POST /ai/text/optimize`

**功能**: 优化文本（纠错、文笔优化、风格调整）

**请求示例**:

```bash
curl -X POST http://localhost:8000/ai/text/optimize \
  -H "Content-Type: application/json" \
  -d '{
    "text": "天很亮，太阳很热，我很累。",
    "optimization_type": "optimize",
    "style_hint": null
  }'
```

**请求参数**:

| 参数 | 类型 | 必需 | 说明 |
|-----|------|------|------|
| text | string | ✅ | 要优化的文本 |
| optimization_type | string | ✅ | 优化类型：correct/optimize/style |
| style_hint | string | ❌ | 目标风格（当type为style时需要） |

**优化类型说明**:

- `correct`: 纠错（修正错别字、语病）
- `optimize`: 文笔优化（增强画面感、逻辑流畅度）
- `style`: 风格调整（可选风格：更有网感、更严肃文学、更古风古韵、更幽默吐槽）

**成功响应** (200):

```json
{
  "original": "天很亮，太阳很热，我很累。",
  "optimized": "烈日骄阳，汗水浸湿了衣衫，我的双腿早已酸软无力。",
  "type": "conservative"
}
```

**错误响应**:

- `400 Bad Request`: 文本为空
- `500 Internal Server Error`: 优化失败

---

### 11. 一致性检查

**端点**: `POST /ai/check-consistency`

**功能**: 检查章节内容的逻辑一致性

**检查项目**:

- ✓ 死掉的角色是否复活
- ✓ 距离/能力是否超纲
- ✓ 战力值是否崩坏
- ✓ 时间线是否有跳跃
- ✓ 角色外貌/性格是否突变

**请求示例**:

```bash
curl -X POST http://localhost:8000/ai/check-consistency \
  -H "Content-Type: application/json" \
  -d '{
    "project_id": "550e8400-e29b-41d4-a716-446655440000",
    "chapter_content": "主角突然飞到了千里之外...",
    "characters": [
      {
        "name": "张三",
        "description": "普通高中生，没有超能力"
      }
    ],
    "world_settings": [
      "这是一个现实世界，没有魔法"
    ],
    "previous_chapters": ["第一章的内容..."]
  }'
```

**请求参数**:

| 参数 | 类型 | 必需 | 说明 |
|-----|------|------|------|
| project_id | string | ✅ | 项目ID |
| chapter_content | string | ✅ | 章节内容 |
| characters | array | ❌ | 人物设定列表 |
| world_settings | array | ❌ | 世界观设定列表 |
| previous_chapters | array | ❌ | 前文内容 |

**成功响应** (200):

```json
{
  "report": "检查发现以下问题：\n1. 主角是普通高中生，不应该能飞到千里之外\n2. 建议检查能力设定是否合理"
}
```

**错误响应**:

- `400 Bad Request`: 章节内容为空
- `500 Internal Server Error`: 检查失败

---

### 12. 灵感推演

**端点**: `POST /ai/inspiration-branches`

**功能**: 为卡住的情节提供3个不同风格的后续走向

**三个风格**:

1. **爽文打脸流** - 主角反击、逆转局面
2. **悬疑反转流** - 剧情反转、真相大白
3. **情感爆发流** - 情感高潮、角色成长

**请求示例**:

```bash
curl -X POST http://localhost:8000/ai/inspiration-branches \
  -H "Content-Type: application/json" \
  -d '{
    "stuck_content": "主角被逼到了绝境，不知道该如何继续...",
    "characters": [
      {
        "name": "主角",
        "description": "普通高中生，突然穿越"
      }
    ],
    "previous_context": "主角前面的遭遇..."
  }'
```

**请求参数**:

| 参数 | 类型 | 必需 | 说明 |
|-----|------|------|------|
| stuck_content | string | ✅ | 卡住的情节内容 |
| characters | array | ❌ | 相关人物设定 |
| previous_context | string | ❌ | 前文背景 |

**成功响应** (200):

```json
{
  "branches": "【爽文打脸流】\n主角突然想起了...\n\n【悬疑反转流】\n原来这一切都是...\n\n【情感爆发流】\n主角终于忍不住..."
}
```

**错误响应**:

- `400 Bad Request`: 卡住内容为空
- `500 Internal Server Error`: 生成失败

---

## 错误处理

### 常见错误码

| 状态码 | 说明 | 示例 |
|-------|------|------|
| 200 | 成功 | 请求处理成功 |
| 400 | 请求错误 | 参数不合法 |
| 404 | 未找到 | 项目/章节不存在 |
| 500 | 服务器错误 | AI API调用失败 |

### 错误响应示例

```json
{
  "detail": "Project not found"
}
```

---

## 示例代码

### Python 示例

```python
import requests

BASE_URL = "http://localhost:8000"

# 1. 创建项目
response = requests.post(f"{BASE_URL}/projects/", json={
    "title": "我的网文",
    "description": "这是描述",
    "genre": "科幻"
})
project_id = response.json()
print(f"项目ID: {project_id}")

# 2. 创建章节
response = requests.post(
    f"{BASE_URL}/projects/{project_id}/chapters/",
    json={
        "title": "第一章",
        "content": "故事内容...",
        "order": 1
    }
)
print(f"章节创建成功")

# 3. 生成大纲
response = requests.post(f"{BASE_URL}/ai/outline/generate", json={
    "hook": "穿越者的故事",
    "genre": "科幻"
})
outline = response.json()["content"]
print(f"大纲:\n{outline}")

# 4. 生成章节
response = requests.post(f"{BASE_URL}/ai/chapter/generate", json={
    "chapter_title": "第一章",
    "scene_description": "主角穿越了",
    "characters": ["主角", "村长"],
    "emotional_goal": "惊奇"
})
chapter_content = response.json()["content"]
print(f"生成的章节内容:\n{chapter_content}")
```

### JavaScript 示例

```javascript
const BASE_URL = "http://localhost:8000";

// 1. 创建项目
const createProject = async () => {
  const response = await fetch(`${BASE_URL}/projects/`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({
      title: "我的网文",
      description: "这是描述",
      genre: "科幻"
    })
  });
  const projectId = await response.json();
  return projectId;
};

// 2. 生成大纲
const generateOutline = async () => {
  const response = await fetch(`${BASE_URL}/ai/outline/generate`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({
      hook: "穿越者的故事",
      genre: "科幻"
    })
  });
  const data = await response.json();
  return data.content;
};

// 3. 生成章节
const generateChapter = async () => {
  const response = await fetch(`${BASE_URL}/ai/chapter/generate`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({
      chapter_title: "第一章",
      scene_description: "主角穿越了",
      characters: ["主角", "村长"],
      emotional_goal: "惊奇"
    })
  });
  const data = await response.json();
  return data.content;
};

// 使用
(async () => {
  const projectId = await createProject();
  console.log(`项目ID: ${projectId}`);
  
  const outline = await generateOutline();
  console.log(`大纲:\n${outline}`);
})();
```

### cURL 示例

```bash
#!/bin/bash

BASE_URL="http://localhost:8000"

# 1. 创建项目
PROJECT_ID=$(curl -s -X POST $BASE_URL/projects/ \
  -H "Content-Type: application/json" \
  -d '{
    "title": "我的网文",
    "description": "这是描述",
    "genre": "科幻"
  }')

echo "项目ID: $PROJECT_ID"

# 2. 生成大纲
curl -s -X POST $BASE_URL/ai/outline/generate \
  -H "Content-Type: application/json" \
  -d '{
    "hook": "穿越者的故事",
    "genre": "科幻"
  }' | jq '.content'

# 3. 生成章节
curl -s -X POST $BASE_URL/ai/chapter/generate \
  -H "Content-Type: application/json" \
  -d '{
    "chapter_title": "第一章",
    "scene_description": "主角穿越了",
    "characters": ["主角", "村长"],
    "emotional_goal": "惊奇"
  }' | jq '.content'
```

---

## 快速参考

### API 端点总览

| 方法 | 端点 | 功能 |
|-----|------|------|
| POST | `/projects/` | 创建项目 |
| GET | `/projects/{id}` | 获取项目 |
| PUT | `/projects/{id}` | 更新项目 |
| POST | `/projects/{id}/chapters/` | 创建章节 |
| GET | `/projects/{id}/chapters/` | 获取所有章节 |
| GET | `/projects/{id}/chapters/{cid}` | 获取单个章节 |
| PUT | `/projects/{id}/chapters/{cid}` | 更新章节 |
| POST | `/ai/outline/generate` | 生成大纲 |
| POST | `/ai/chapter/generate` | 生成章节 |
| POST | `/ai/text/optimize` | 文本优化 |
| POST | `/ai/check-consistency` | 一致性检查 |
| POST | `/ai/inspiration-branches` | 灵感推演 |

### 流派类型

- 爽文
- 悬疑
- 言情
- 科幻
- 奇幻
- 都市
- 其他

### 优化类型

- `correct` - 纠错
- `optimize` - 文笔优化
- `style` - 风格调整

### 目标风格

- 更有网感
- 更严肃文学
- 更古风古韵
- 更幽默吐槽

---

**API 文档版本**: v0.1.0  
**最后更新**: 2026年4月20日  
**维护者**: Bling Development Team
