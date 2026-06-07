# 笔灵 (Bling) - AI驱动的网文创作助手

## 📚 项目概述

笔灵是一款专为网络文学作者打造的**AI智能创作助手**，集编辑、管理、生成于一体。通过整合OpenAI的强大语言模型，帮助作者：
- 🎯 智能生成故事大纲（起承转合框架）
- ✍️ 自动补全和续写章节
- ✨ 实时文笔优化和润色
- 🔍 逻辑一致性检测
- 💡 卡文破局（生成多个剧情分支）
- 📋 智能设定库管理

## 🏗️ 技术架构

### 前端
- **框架**: Vue 3（组合式API）
- **构建工具**: Vite
- **状态管理**: Pinia
- **HTTP客户端**: Axios
- **样式**: 原生CSS（现代化设计，响应式布局）

### 后端
- **框架**: FastAPI（Python）
- **包管理**: uv
- **AI集成**: OpenAI API（GPT-3.5-turbo）
- **存储**: 本地文件系统（JSON格式）
- **服务器**: Uvicorn

## 📁 项目结构

```
Bling/
├── backend/                      # 后端服务
│   ├── src/
│   │   ├── api/                 # API路由
│   │   │   ├── projects.py      # 项目管理接口
│   │   │   ├── chapters.py      # 章节管理接口
│   │   │   └── ai.py            # AI功能接口
│   │   ├── services/
│   │   │   └── ai_service.py    # AI服务（OpenAI集成）
│   │   ├── models/
│   │   │   └── schemas.py       # 数据模型和验证
│   │   ├── utils/
│   │   │   └── storage.py       # 本地文件存储管理
│   │   ├── config.py            # 配置管理
│   │   ├── main.py              # 应用入口
│   │   └── __init__.py
│   ├── data/                    # 项目数据存储
│   ├── pyproject.toml          # 项目依赖配置
│   ├── .env.example             # 环境变量示例
│   └── README.md
│
├── frontend/                     # 前端应用
│   ├── src/
│   │   ├── components/          # Vue组件
│   │   ├── views/              # 页面
│   │   │   ├── ProjectList.vue  # 项目列表页
│   │   │   └── ProjectEditor.vue # 编辑器页
│   │   ├── stores/             # Pinia状态管理
│   │   │   └── project.js
│   │   ├── api/
│   │   │   └── client.js        # API客户端
│   │   ├── assets/             # 静态资源
│   │   ├── App.vue             # 根组件
│   │   ├── main.js             # 入口
│   │   └── style.css           # 全局样式
│   ├── index.html
│   ├── package.json
│   ├── vite.config.js
│   └── README.md
│
├── 综合需求文档.md               # 完整功能需求
├── .env                          # 环境变量（包含OPENAI_API_KEY）
├── .gitignore
└── README.md                     # 本文件
```

## ✨ 已实现功能

### ✅ 第一阶段（MVP）
1. **项目管理**
   - 创建、查看、更新项目
   - 项目元数据管理（标题、描述、流派、字数统计）
   - 本地文件存储

2. **章节管理**
   - 创建、编辑、查看章节
   - 自动字数统计
   - 章节排序和导航

3. **富文本编辑**
   - 沉浸式编辑器
   - 实时保存
   - 清晰的章节导航

4. **AI功能**
   - 📋 **大纲生成**: 根据核心灵感生成【起】【承】【转】【合】四阶段大纲
   - ✍️ **章节生成**: 基于场景描述、人物、情感目标生成章节内容
   - ✨ **文笔优化**: 提供纠错、保守/激进修改、风格调整
   - 🔍 **一致性检查**: 检测逻辑错误和设定冲突
   - 💡 **灵感推演**: 为卡文点生成3个不同风格的剧情分支

5. **现代化UI**
   - 响应式设计
   - 三栏布局（侧边栏 + 编辑器 + 工具面板）
   - 直观的工具组织

### 🔄 待实现功能
- [ ] 版本控制系统（快照和回滚）
- [ ] 动态人物卡（自动提取和管理）
- [ ] 世界观设定库
- [ ] 伏笔追踪系统
- [ ] 高级搜索和检索
- [ ] 多格式导出（PDF、Word、TXT）
- [ ] 创作数据统计和分析
- [ ] 协作编辑（如果需要）

## 🚀 快速开始

### 前置要求
- Python 3.9+
- Node.js 16+（推荐18+）
- OpenAI API Key

### 安装和运行

#### 1. 后端设置

```bash
# 进入后端目录
cd backend

# 安装uv（如果尚未安装）
pip install uv

# 使用uv安装依赖
uv sync

# 配置环境变量
cp .env.example .env
# 编辑.env文件，填入你的OpenAI API Key
```

#### 2. 前端设置

```bash
# 进入前端目录
cd frontend

# 安装依赖
npm install

# 启动开发服务器
npm run dev
```

#### 3. 启动后端服务

```bash
# 在backend目录下
cd backend

# 方式一：使用uv运行
uv run src/main.py

# 方式二：激活虚拟环境后运行
# Windows
.\venv\Scripts\activate
python src/main.py

# Linux/Mac
source venv/bin/activate
python src/main.py
```

### 访问应用
- **前端**: http://localhost:5173
- **后端API**: http://localhost:8000
- **API文档**: http://localhost:8000/docs

## 📖 API 文档

### 项目管理
```
POST   /projects/              - 创建项目
GET    /projects/{id}          - 获取项目
PUT    /projects/{id}          - 更新项目
```

### 章节管理
```
POST   /projects/{pid}/chapters/            - 创建章节
GET    /projects/{pid}/chapters/            - 获取所有章节
GET    /projects/{pid}/chapters/{cid}       - 获取特定章节
PUT    /projects/{pid}/chapters/{cid}       - 更新章节
```

### AI功能
```
POST   /ai/outline/generate                 - 生成大纲
POST   /ai/chapter/generate                 - 生成章节
POST   /ai/text/optimize                    - 优化文本
POST   /ai/check-consistency                - 一致性检查
POST   /ai/inspiration-branches             - 灵感推演
```

## 💾 数据存储

所有数据存储在本地 `backend/data` 目录下，按项目组织：

```
data/
└── projects/
    └── {project_id}/
        ├── metadata.json          # 项目元数据
        ├── chapters.json          # 所有章节
        ├── outline.json           # 大纲
        ├── characters.json        # 人物设定
        ├── world_settings.json    # 世界观设定
        └── foreshadowing.json     # 伏笔记录
```

## ⚙️ 环境变量

在 `backend/.env` 中配置：

```env
# OpenAI配置
OPENAI_API_KEY=your_api_key_here
OPENAI_API_BASE=https://api.openai.com/v1

# 服务器配置
HOST=0.0.0.0
PORT=8000
DEBUG=False

# 数据存储
DATA_DIR=./data
```

## 🔐 OpenAI API使用

当前集成的模型：**GPT-3.5-turbo**

### 功能与Token消耗预估
- 大纲生成：~200-400 tokens
- 章节生成（1000字）：~1000-1500 tokens
- 文本优化：~50-200 tokens
- 一致性检查：~300-500 tokens
- 灵感推演：~500-800 tokens

## 🎨 前端特性

### 项目列表页
- 创建新项目
- 项目卡片展示（标题、流派、字数、更新时间）
- 直观的项目选择和导航

### 编辑器页
- **左侧栏**: 项目信息 + 章节列表 + AI工具快捷键
- **中央**: 沉浸式编辑器（章节标题 + 内容编辑 + 实时保存）
- **右侧**: AI工具面板
  - 大纲生成器
  - 章节生成器
  - 文笔优化工具
  - 一致性检查器

### 设计特点
- 现代化配色（主色：靛蓝 #5b7cfa）
- 响应式三栏布局
- 平滑的过渡动画
- 清晰的视觉层级
- 暗色/浅色模式就绪（可扩展）

## 📝 使用示例

### 示例 1: 创建项目并生成大纲
1. 打开应用，点击"新建项目"
2. 填入标题、描述、流派
3. 进入编辑器
4. 点击右侧"📋 大纲生成"
5. 输入核心灵感、流派和预期结局
6. 生成大纲并查看

### 示例 2: 生成章节内容
1. 点击"✍️ 章节生成"
2. 填入章节标题、场景描述、出场人物、情感目标
3. 系统自动生成 800-2000字的章节内容
4. 点击"插入到编辑器"一键集成

### 示例 3: 文笔优化
1. 选择优化类型（纠错/文笔优化/风格调整）
2. 粘贴要优化的文本
3. 根据需要选择"保守修改"或"激进重写"
4. 查看优化结果并复制

## 🔍 一致性检查项

系统会自动检测：
- ✓ 死掉的角色是否复活
- ✓ 距离/能力是否超纲
- ✓ 战力值是否崩坏
- ✓ 时间线是否有跳跃
- ✓ 角色外貌/性格是否突变
- ✓ 其他逻辑冲突

## 🛠️ 开发指南

### 添加新功能

1. **后端API**:
   - 在 `src/api/` 中创建新的路由文件
   - 定义模型在 `src/models/schemas.py`
   - 实现业务逻辑在 `src/services/`

2. **前端**:
   - 在 `src/api/client.js` 中添加API调用
   - 创建对应的Vue组件
   - 更新Pinia状态存储

3. **数据存储**:
   - 在 `src/utils/storage.py` 中扩展存储方法

### 本地测试

```bash
# 后端测试API
curl -X POST http://localhost:8000/projects/ \
  -H "Content-Type: application/json" \
  -d '{"title":"Test Project","description":"","genre":"爽文"}'

# 查看生成的数据
cat backend/data/projects/{project_id}/metadata.json
```

## 🐛 故障排除

### 后端无法启动
- 检查 `.env` 文件是否存在且配置正确
- 确保 OpenAI API Key 有效
- 查看 `data/` 目录是否存在写入权限

### 前端无法连接后端
- 确保后端服务运行在 `http://localhost:8000`
- 检查浏览器控制台错误
- 验证 CORS 配置

### OpenAI API 错误
- 验证 API Key 是否正确
- 检查账户额度是否充足
- 查看 API 使用限制

## 📈 性能指标

- ✅ 支持 50 万字以上的长篇小说
- ✅ 查询响应时间 < 2秒
- ✅ 自动保存无丢失
- ✅ 离线编辑支持

## 🚦 下一步计划

### Phase 2：高级功能
- 版本控制与快照管理
- 自动人物卡提取
- 世界观关系图可视化
- 伏笔管理和回收提醒

### Phase 3：生态完善
- 多格式导出（PDF/Word/TXT）
- 创作统计面板
- 社区分享功能
- 本地部署Docker支持

## 📄 许可证

MIT License - 个人使用和学习

## 🤝 贡献

欢迎提交Issue和PR！

---

**最后更新**: 2026年4月20日  
**版本**: v0.1.0 (MVP)  
**作者**: Bling Development Team
