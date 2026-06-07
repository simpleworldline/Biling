# 🚀 笔灵项目启动指南

## 概览

本文档详细说明如何快速启动笔灵项目的前后端，并进行初步测试。

---

## 📋 前置检查清单

在启动前，请确保已满足以下条件：

- [ ] Python 3.9+ 已安装
- [ ] Node.js 16+ 已安装（推荐18+）
- [ ] OpenAI API Key 已获取
- [ ] `.env` 文件已配置（位于项目根目录）

### 检查Python版本
```powershell
python --version
```

### 检查Node.js版本
```powershell
node --version
npm --version
```

---

## 🔧 第一步：配置环境变量

### 1. 检查根目录 `.env` 文件

在 `d:\study\AgentLearning\Bling\.env` 中应包含：

```env
OPENAI_API_KEY=sk-xxxxxxxxxxxx
OPENAI_API_BASE=https://api.openai.com/v1
```

> **重要**: 确保 `OPENAI_API_KEY` 的值有效且未泄露

### 2. 验证 `.env` 配置

```powershell
# 在根目录下查看 .env 文件
cat .env
```

---

## 🚀 第二步：启动后端服务

### 步骤 1: 进入后端目录

```powershell
cd backend
```

### 步骤 2: 安装uv包管理器（如果未安装）

```powershell
pip install uv
```

### 步骤 3: 使用uv同步依赖

```powershell
uv sync
```

这会创建虚拟环境并安装所有依赖。

### 步骤 4: 验证依赖安装

```powershell
uv pip list
```

应该看到以下主要包：
- fastapi
- uvicorn
- openai
- pydantic
- python-dotenv

### 步骤 5: 启动后端服务

```powershell
# 方式 A: 使用 uv 运行（推荐）
uv run -m uvicorn src.main:app --host 0.0.0.0 --port 8000 --reload

# 方式 B: 先激活虚拟环境再运行
# .venv\Scripts\activate
# python -m uvicorn src.main:app --host 0.0.0.0 --port 8000 --reload
```

### 预期输出

```
INFO:     Uvicorn running on http://0.0.0.0:8000
INFO:     Application startup complete
```

### ✅ 验证后端启动成功

在另一个终端运行：

```powershell
# 测试健康检查端点
curl http://localhost:8000/health

# 预期响应
# {"status":"ok"}
```

或访问 OpenAPI文档：
```
http://localhost:8000/docs
```

---

## 🌐 第三步：启动前端应用

### 步骤 1: 打开新的终端窗口，进入前端目录

```powershell
cd frontend
```

### 步骤 2: 安装npm依赖

```powershell
npm install
```

### 步骤 3: 启动前端开发服务器

```powershell
npm run dev
```

### 预期输出

```
  VITE v5.0.0  ready in 123 ms

  ➜  Local:   http://localhost:5173/
  ➜  press h to show help
```

### ✅ 在浏览器中打开应用

访问：**http://localhost:5173**

---

## 🎯 第四步：首次使用体验

### 1. 创建项目

1. 在项目列表页，点击 **"+ 新建项目"** 按钮
2. 填入信息：
   - 项目标题：`我的第一部网文`
   - 项目描述：`这是一个测试项目`
   - 创作流派：选择 `爽文`
3. 点击 **"创建项目"** 按钮

### 2. 进入编辑器

- 项目创建后，自动进入项目编辑界面
- 可以看到左侧的项目信息和章节列表
- 中央是编辑区
- 右侧是AI工具面板

### 3. 测试大纲生成

1. 点击右侧 **"📋 大纲生成"** 按钮
2. 输入核心灵感：
   ```
   普通高中生穿越到异世界，获得了网络文明的知识，开启了科技改造异世界的道路
   ```
3. 选择流派：`科幻`
4. 输入预期结局（可选）：
   ```
   凭借科技知识，成为异世界的新时代领袖
   ```
5. 点击 **"生成大纲"** 按钮

**预期结果**: 显示【起】【承】【转】【合】四阶段的故事大纲

### 4. 创建新章节

1. 点击左侧 **"+ 新增章节"** 按钮
2. 输入章节标题：`第一章 穿越`
3. 创建章节
4. 在编辑器中输入或生成章节内容

### 5. 测试章节生成

1. 点击右侧 **"✍️ 章节生成"** 按钮
2. 填写表单：
   - 章节标题：`第一章 穿越`
   - 场景描述：`高中生在学校突然被异世界之光笼罩，穿越到了一个中世纪风格的魔法世界`
   - 出场人物：`张三,村长,侍女`
   - 情感目标：`惊悚、新奇`
3. 点击 **"生成章节"**

**预期结果**: 生成 800-2000 字的章节内容

4. 点击 **"插入到编辑器"** 一键插入

### 6. 测试文笔优化

1. 在编辑器中输入一段文本
2. 点击右侧 **"✨ 文笔优化"**
3. 选择优化类型：`文笔优化`
4. 选择优化幅度：`保守修改`
5. 粘贴要优化的文本
6. 点击 **"开始优化"**

**预期结果**: 显示优化后的文本

### 7. 测试一致性检查

1. 选中一章节
2. 点击右侧 **"🔍 一致性检查"**
3. 点击 **"开始检查"**

**预期结果**: 显示该章节的逻辑检查报告

---

## 📊 实时监控

### 查看后端日志

在后端终端，可以看到：
- API 请求日志
- OpenAI API 调用记录
- 错误和异常

### 查看前端网络请求

1. 打开浏览器开发者工具（F12）
2. 切换到 "Network" 标签
3. 操作前端，观察API请求和响应

### 检查本地数据存储

```powershell
# 查看项目数据
dir backend/data/projects

# 查看某个项目的数据
dir backend/data/projects/{project_id}

# 查看项目元数据
cat backend/data/projects/{project_id}/metadata.json
```

---

## 🔍 常见问题排查

### ❌ 后端启动失败

**错误**: `ModuleNotFoundError: No module named 'fastapi'`

**解决方案**:
```powershell
cd backend
uv sync
```

---

### ❌ 后端无法访问 OpenAI API

**错误**: `AuthenticationError: Invalid API key`

**解决方案**:
1. 检查 `.env` 中的 OPENAI_API_KEY 是否正确
2. 验证 API Key 在 OpenAI 官网是否仍有效
3. 检查账户是否有足够的额度

```powershell
# 测试 API Key
curl https://api.openai.com/v1/models \
  -H "Authorization: Bearer your_api_key_here"
```

---

### ❌ 前端无法连接后端

**错误**: 浏览器控制台显示 "Failed to fetch" 或 CORS 错误

**解决方案**:
1. 确认后端运行在 `http://localhost:8000`
2. 检查防火墙是否阻止了 8000 端口
3. 重新启动前后端服务

```powershell
# 验证后端是否运行
curl http://localhost:8000/health
```

---

### ❌ 数据保存失败

**错误**: 创建项目或章节时失败

**解决方案**:
1. 确保 `backend/data` 目录存在
2. 检查该目录的写入权限
3. 查看后端日志获取详细错误信息

```powershell
# 确保数据目录存在
mkdir -p backend\data\projects

# 检查权限
ls -la backend/data
```

---

### ❌ 前端页面空白

**可能原因**:
1. Vite 开发服务器未启动
2. 前端代码有语法错误

**解决方案**:
1. 检查终端是否显示编译错误
2. 查看浏览器控制台的错误信息
3. 重新启动Vite开发服务器

---

## 📈 性能测试

### 测试大纲生成响应时间

```bash
# 使用 time 命令测量响应时间
time curl -X POST http://localhost:8000/ai/outline/generate \
  -H "Content-Type: application/json" \
  -d '{
    "hook": "穿越者开启科技道路",
    "genre": "科幻",
    "ending": "成为新时代领袖"
  }'
```

**预期**: 响应时间 < 10 秒

### 测试章节生成

```bash
time curl -X POST http://localhost:8000/ai/chapter/generate \
  -H "Content-Type: application/json" \
  -d '{
    "chapter_title": "第一章",
    "scene_description": "主角穿越到异世界",
    "characters": ["主角", "村长"],
    "emotional_goal": "惊悚"
  }'
```

**预期**: 响应时间 < 15 秒

---

## 🎓 学习路径

完成上述步骤后，你可以继续：

### 1. 探索API文档
访问 http://localhost:8000/docs 查看所有可用端点

### 2. 查看源代码
- 后端逻辑: `backend/src/services/ai_service.py`
- 前端状态管理: `frontend/src/stores/project.js`
- API 集成: `frontend/src/api/client.js`

### 3. 尝试修改功能
- 调整 AI 提示词（Prompt）
- 添加新的 API 端点
- 扩展前端UI

---

## 📞 获取帮助

### 检查日志文件

后端日志会输出到终端，包含：
- API 请求详情
- 错误堆栈跟踪
- OpenAI API 调用记录

### 验证系统环境

```powershell
# 检查 Python 路径
python -c "import sys; print(sys.executable)"

# 检查 Node.js 和 npm 版本
node -v
npm -v

# 检查当前工作目录
pwd
```

### 测试网络连接

```powershell
# 测试到 OpenAI API 的连接
Test-NetConnection api.openai.com -Port 443

# 测试本地端口占用
netstat -ano | findstr ":8000"  # 后端
netstat -ano | findstr ":5173"  # 前端
```

---

## ✅ 启动完成检查表

- [ ] 后端服务运行在 http://localhost:8000
- [ ] 后端 API 文档可访问 http://localhost:8000/docs
- [ ] 前端运行在 http://localhost:5173
- [ ] 可以创建项目
- [ ] 可以创建章节
- [ ] 大纲生成功能可用
- [ ] 章节生成功能可用
- [ ] 文笔优化功能可用
- [ ] 一致性检查功能可用
- [ ] 项目数据成功保存到本地

---

## 🎉 恭喜！

你已成功启动了笔灵项目！现在可以：

1. **创建你的第一个网文项目**
2. **使用AI助手辅助创作**
3. **探索各种创意功能**
4. **定制和扩展功能**

---

## 📚 下一步建议

根据前端页面的实际使用情况，后续可能需要：

1. **完善设定库管理**
   - 实现人物卡的CRUD操作
   - 添加世界观设定编辑界面

2. **增强一致性检查**
   - 集成项目的人物卡和世界观设定
   - 提供更详细的冲突检测

3. **版本控制功能**
   - 实现章节快照保存
   - 提供版本对比和回滚功能

4. **导出功能**
   - 生成PDF预览
   - Word 文档导出
   - 电子书格式支持

**需要根据实际前端使用情况调整，请在使用过程中反馈！**

---

**最后更新**: 2026年4月20日  
**文档版本**: v1.0
