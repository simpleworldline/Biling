# 笔灵前端 - Vue 3 应用

## 简介

笔灵前端是使用 Vue 3 + Vite 构建的现代化网文创作辅助系统前端，提供沉浸式编辑体验和强大的 AI 工具集成。

## 🚀 快速开始

### 环境要求

- Node.js 16+（推荐 18+）
- npm 7+ 或 yarn

### 安装步骤

```bash
# 1. 安装依赖
npm install

# 2. 启动开发服务器
npm run dev

# 3. 构建生产版本
npm build

# 4. 预览生产版本
npm preview
```

## 📁 项目结构

```
frontend/
├── src/
│   ├── App.vue                # 根组件
│   ├── main.js                # 入口点
│   ├── style.css              # 全局样式
│   ├── api/
│   │   └── client.js          # API 客户端
│   ├── stores/
│   │   └── project.js         # Pinia 状态管理
│   ├── views/
│   │   ├── ProjectList.vue    # 项目列表页
│   │   └── ProjectEditor.vue  # 编辑器页
│   ├── components/            # 可复用组件
│   └── assets/                # 静态资源
├── index.html                 # HTML 入口
├── vite.config.js             # Vite 配置
├── package.json               # 项目配置
└── README.md
```

## 🎨 页面结构

### 1. 项目列表页 (ProjectList.vue)

**功能**:
- 展示所有项目
- 创建新项目
- 项目卡片快速预览

**组件布局**:
```
┌─ 项目列表页 ────────────────────────┐
│                                      │
│  [新建项目] ← 按钮                   │
│                                      │
│  ┌─ 项目卡片 1 ─┐  ┌─ 项目卡片 2 ─┐ │
│  │ 标题          │  │ 标题          │ │
│  │ 流派 | 字数   │  │ 流派 | 字数   │ │
│  │ 更新时间      │  │ 更新时间      │ │
│  └────────────┘  └────────────┘ │
│                                      │
└──────────────────────────────────────┘
```

### 2. 编辑器页 (ProjectEditor.vue)

**功能**:
- 章节编辑
- 自动保存
- AI 工具集成

**三栏布局**:
```
┌─────────────────────────────────────────────────────────────┐
│  ┌─────────────┐  ┌──────────────────┐  ┌────────────────┐  │
│  │   左栏      │  │    中央编辑区     │  │  右侧工具面板   │  │
│  │             │  │                  │  │                │  │
│  │ 项目信息    │  │ 章节标题输入框   │  │ 大纲生成       │  │
│  │             │  │                  │  │ 章节生成       │  │
│  │ 章节列表    │  │ 编辑器内容区     │  │ 文笔优化       │  │
│  │             │  │ (textarea)       │  │ 一致性检查     │  │
│  │ AI 工具     │  │                  │  │ 灵感推演       │  │
│  └─────────────┘  └──────────────────┘  └────────────────┘  │
└─────────────────────────────────────────────────────────────┘
```

## 🧩 组件说明

### App.vue

根组件，处理导航和主要视图切换。

**Props**: 无  
**Data**:
- `view`: 当前视图 ('list' | 'editor')

**事件**: 无

### ProjectList.vue

项目列表页面。

**Props**: 无  
**Data**:
- `projects`: 项目数组
- `showCreateForm`: 创建表单显示状态
- `newProject`: 新项目表单数据

**方法**:
- `createProject()`: 创建新项目
- `selectProject(id)`: 选择项目进入编辑器

### ProjectEditor.vue

编辑器页面，核心功能所在。

**Props**: 无  
**Data**:
- `selectedChapterId`: 选中的章节ID
- `selectedChapter`: 选中的章节对象
- 各AI工具的表单数据和结果

**方法**:
- `selectChapter(id)`: 选择章节
- `saveChapter()`: 保存章节
- `addChapter()`: 添加新章节
- `generateOutline()`: 调用生成大纲API
- `generateChapter()`: 调用生成章节API
- `optimizeText()`: 调用文本优化API
- `checkConsistency()`: 调用一致性检查API

## 🎯 主要功能

### 1. 项目管理

**创建项目**:
```vue
<button @click="showCreateForm = true">+ 新建项目</button>

<form v-if="showCreateForm">
  <input v-model="newProject.title" placeholder="项目标题">
  <textarea v-model="newProject.description"></textarea>
  <select v-model="newProject.genre">
    <option>爽文</option>
    <!-- ... -->
  </select>
  <button @click="createProject">创建</button>
</form>
```

### 2. 章节编辑

**编辑器界面**:
```vue
<div class="chapter-editor">
  <input v-model="selectedChapter.title" @blur="saveChapter">
  <textarea v-model="selectedChapter.content" @blur="saveChapter"></textarea>
  <button @click="saveChapter">保存</button>
</div>
```

### 3. AI 工具面板

**大纲生成**:
```vue
<div class="tool-panel">
  <textarea v-model="outlineForm.hook" placeholder="核心灵感"></textarea>
  <select v-model="outlineForm.genre"></select>
  <button @click="generateOutline">生成大纲</button>
  <div v-if="outlineResult">{{ outlineResult }}</div>
</div>
```

## 🔌 API 集成

所有 API 调用通过 `src/api/client.js` 进行：

```javascript
import { aiAPI } from '../api/client'

// 生成大纲
const response = await aiAPI.generateOutline({
  hook: "...",
  genre: "...",
  ending: "..."
})

// 生成章节
const response = await aiAPI.generateChapter({
  chapter_title: "...",
  scene_description: "...",
  characters: [...],
  emotional_goal: "..."
})

// 优化文本
const response = await aiAPI.optimizeText({
  text: "...",
  optimization_type: "optimize",
  style_hint: "..."
})
```

## 📦 状态管理 (Pinia)

使用 Pinia 存储项目和章节数据：

```javascript
// src/stores/project.js
export const useProjectStore = defineStore('project', () => {
  const currentProject = ref(null)
  const chapters = ref([])
  
  const loadProject = async (projectId) => { ... }
  const createProject = async (data) => { ... }
  const addChapter = async (projectId, data) => { ... }
  const updateChapter = async (projectId, chapterId, data) => { ... }
  
  return {
    currentProject,
    chapters,
    loadProject,
    createProject,
    addChapter,
    updateChapter
  }
})
```

**使用方式**:
```vue
<script setup>
import { useProjectStore } from '../stores/project'

const projectStore = useProjectStore()

// 访问数据
const project = projectStore.currentProject

// 调用方法
await projectStore.loadProject(id)
</script>
```

## 🎨 样式系统

全局样式在 `src/style.css` 中定义：

### 颜色变量

```css
:root {
  --primary: #5b7cfa;           /* 主色 */
  --primary-light: #748ffc;     /* 浅主色 */
  --primary-dark: #4c6ef5;      /* 深主色 */
  --success: #51cf66;           /* 成功色 */
  --warning: #ffd43b;           /* 警告色 */
  --danger: #ff6b6b;            /* 危险色 */
  --dark: #2c3e50;              /* 深色文字 */
  --light: #f5f5f5;             /* 浅色背景 */
  --border: #e0e0e0;            /* 边框色 */
}
```

### 常用类

- `.container`: 容器
- `.card`: 卡片
- `.btn-primary`: 主按钮
- `.grid-2`: 两列网格
- `.text-center`: 居中文字

## 🔧 配置文件

### vite.config.js

```javascript
export default defineConfig({
  plugins: [vue()],
  server: {
    port: 5173,
    proxy: {
      '/api': {
        target: 'http://localhost:8000',
        changeOrigin: true,
        rewrite: (path) => path.replace(/^\/api/, '')
      }
    }
  }
})
```

### package.json

```json
{
  "name": "bling-frontend",
  "scripts": {
    "dev": "vite",
    "build": "vite build",
    "preview": "vite preview"
  },
  "dependencies": {
    "vue": "^3.3.4",
    "axios": "^1.6.0",
    "pinia": "^2.1.6"
  }
}
```

## 🚀 构建和部署

### 开发模式

```bash
npm run dev
```

访问 http://localhost:5173

### 生产构建

```bash
npm run build
```

生成 `dist/` 文件夹，包含优化后的静态文件。

### 部署到 Vercel

```bash
npm install -g vercel
vercel
```

### 部署到 GitHub Pages

1. 在 `vite.config.js` 中设置 `base: '/bling/'`
2. 运行 `npm run build`
3. 部署 `dist/` 文件夹到 GitHub Pages

## 🧪 本地开发

### 开发工具

1. **VS Code 扩展**
   - Vue 3 Snippets
   - Volar
   - Prettier
   - ESLint

2. **浏览器开发工具**
   - Vue DevTools
   - Network 标签查看 API 调用

### 调试技巧

```javascript
// 在组件中打印状态
console.log(projectStore.$state)

// 查看 API 请求
// 打开浏览器 DevTools → Network 标签

// 查看 Pinia 状态变化
// 安装 Vue DevTools 浏览器扩展
```

## 📱 响应式设计

应用支持多种屏幕尺寸：

- **桌面** (1200px+): 完整三栏布局
- **平板** (768px-1199px): 自适应布局
- **手机** (< 768px): 移动优化

### 媒体查询

```css
@media (max-width: 768px) {
  .editor-layout {
    grid-template-columns: 1fr;
  }
  
  .editor-sidebar,
  .editor-tools {
    display: none;
  }
}
```

## 🐛 常见问题

### Q: 前端无法连接后端？

**A**: 确保：
1. 后端运行在 `http://localhost:8000`
2. Vite 代理配置正确
3. 检查浏览器控制台错误信息

### Q: 样式没有应用？

**A**: 
1. 确保 `import './style.css'` 在 `main.js` 中
2. 检查浏览器缓存，清除后重新加载
3. 检查开发工具中的 CSS 是否加载

### Q: 状态在刷新后丢失？

**A**: 这是正常行为（仅存储在内存中）。如需持久化，可以添加 localStorage 集成。

## 🔄 升级依赖

```bash
# 检查可用更新
npm outdated

# 更新所有依赖
npm update

# 安装最新版本
npm install vue@latest pinia@latest axios@latest
```

## 📊 性能优化

### 已应用的优化

1. **代码分割**: Vue 异步组件
2. **图片优化**: 使用现代格式
3. **缓存**: 浏览器缓存和 Pinia 状态缓存
4. **懒加载**: 按需加载组件和样式

### 未来优化

- [ ] 虚拟滚动优化长章节列表
- [ ] 章节内容分块加载
- [ ] Service Worker 离线支持
- [ ] 预加载常用 API 数据

## 🎓 学习资源

- [Vue 3 官方文档](https://vuejs.org/)
- [Vite 官方文档](https://vitejs.dev/)
- [Pinia 官方文档](https://pinia.vuejs.org/)
- [Axios 官方文档](https://axios-http.com/)

## 📝 编码规范

### 文件命名

- 组件: `PascalCase` (如 `ProjectList.vue`)
- 其他: `camelCase` (如 `projectStore.js`)
- 样式: 与组件同名

### 代码格式

```vue
<template>
  <!-- HTML -->
</template>

<script setup>
// JavaScript
</script>

<style scoped>
/* CSS */
</style>
```

## 🚀 下一步

1. 在浏览器中运行应用并测试各功能
2. 根据实际使用情况调整 UI
3. 添加新功能或改进现有功能
4. 优化性能和用户体验

---

**版本**: v0.1.0  
**最后更新**: 2026年4月20日
