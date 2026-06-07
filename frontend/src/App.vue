<template>
  <div id="app">
    <!-- 导航栏 -->
    <nav class="navbar">
      <div class="container">
        <div class="nav-brand">
          <h1>📝 笔灵</h1>
          <p>AI驱动的网文创作助手</p>
        </div>
        <div class="nav-links">
          <button 
            v-if="projectStore.currentProject"
            @click="backToList"
            class="nav-btn"
          >
            ← 返回项目列表
          </button>
        </div>
      </div>
    </nav>

    <!-- 主内容区 -->
    <main class="container mt-3">
      <!-- 加载状态 -->
      <div v-if="projectStore.loading" class="loading-indicator">
        <div class="spinner"></div>
        <p>加载中...</p>
      </div>

      <!-- 错误提示 -->
      <div v-if="projectStore.error" class="error-banner">
        <span class="close-btn" @click="projectStore.error = null">×</span>
        <strong>错误:</strong> {{ projectStore.error }}
      </div>

      <!-- 页面内容 -->
      <component :is="currentView" @switch-to-editor="switchToEditor" />
    </main>

    <!-- 页脚 -->
    <footer class="app-footer">
      <p>&copy; 2026 笔灵 - AI网文创作助手 | <a href="#" @click="showAbout = true">关于</a></p>
    </footer>

    <!-- 关于模态框 -->
    <div v-if="showAbout" class="modal-overlay" @click="showAbout = false">
      <div class="modal-content" @click.stop>
        <h3>关于笔灵</h3>
        <p><strong>版本:</strong> v0.1.0</p>
        <p><strong>功能:</strong> AI驱动的网文创作辅助系统</p>
        <p><strong>技术栈:</strong> Vue 3 + Vite + FastAPI</p>
        <p><strong>后端API:</strong> <a href="http://localhost:8000/docs" target="_blank">查看文档</a></p>
        <button @click="showAbout = false" class="btn-primary">关闭</button>
      </div>
    </div>
  </div>
</template>

<script setup>
import { computed, ref, watch } from 'vue'
import { useProjectStore } from './stores/project'
import ProjectList from './views/ProjectList.vue'
import ProjectEditor from './views/ProjectEditor.vue'

const projectStore = useProjectStore()
const view = ref('list')
const showAbout = ref(false)

const currentView = computed(() => {
  return view.value === 'list' ? ProjectList : ProjectEditor
})

const switchToEditor = (projectId) => {
  projectStore.loadProject(projectId)
  view.value = 'editor'
}

const backToList = () => {
  projectStore.currentProject = null
  projectStore.chapters = []
  view.value = 'list'
}

// 监听存储错误
watch(() => projectStore.error, (error) => {
  if (error) {
    console.error('Store error:', error)
  }
})
</script>

<style scoped>
.navbar {
  background: linear-gradient(135deg, var(--primary) 0%, var(--primary-dark) 100%);
  color: white;
  padding: 20px 0;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.1);
  margin-bottom: 30px;
  position: sticky;
  top: 0;
  z-index: 100;
}

.navbar .container {
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.nav-brand {
  flex: 1;
}

.nav-brand h1 {
  font-size: 28px;
  margin: 0;
  font-weight: 600;
}

.nav-brand p {
  font-size: 12px;
  opacity: 0.9;
  margin: 4px 0 0 0;
}

.nav-links {
  display: flex;
  gap: 20px;
}

.nav-btn {
  background: rgba(255, 255, 255, 0.2);
  color: white;
  border: 1px solid rgba(255, 255, 255, 0.3);
  padding: 8px 16px;
  border-radius: 4px;
  cursor: pointer;
  transition: all 0.3s;
  font-size: 14px;
  font-weight: 500;
}

.nav-btn:hover {
  background: rgba(255, 255, 255, 0.3);
  border-color: rgba(255, 255, 255, 0.5);
  transform: translateY(-2px);
}

.loading-indicator {
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  padding: 60px 20px;
  color: #999;
}

.spinner {
  border: 4px solid var(--light);
  border-top-color: var(--primary);
  border-radius: 50%;
  width: 40px;
  height: 40px;
  animation: spin 0.8s linear infinite;
  margin-bottom: 20px;
}

@keyframes spin {
  to { transform: rotate(360deg); }
}

.error-banner {
  background: #fff3cd;
  border: 1px solid #ffc107;
  border-radius: 4px;
  padding: 16px 20px;
  margin-bottom: 20px;
  color: #856404;
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.close-btn {
  cursor: pointer;
  font-size: 24px;
  font-weight: bold;
  color: #856404;
  opacity: 0.7;
  transition: opacity 0.3s;
}

.close-btn:hover {
  opacity: 1;
}

.app-footer {
  text-align: center;
  padding: 30px 20px;
  color: #999;
  font-size: 12px;
  border-top: 1px solid var(--border);
  margin-top: 60px;
}

.app-footer a {
  color: var(--primary);
  text-decoration: none;
}

.app-footer a:hover {
  text-decoration: underline;
}

.modal-overlay {
  position: fixed;
  top: 0;
  left: 0;
  right: 0;
  bottom: 0;
  background: rgba(0, 0, 0, 0.5);
  display: flex;
  justify-content: center;
  align-items: center;
  z-index: 1000;
}

.modal-content {
  background: white;
  border-radius: 8px;
  padding: 30px;
  max-width: 400px;
  box-shadow: 0 4px 20px rgba(0, 0, 0, 0.15);
}

.modal-content h3 {
  margin: 0 0 16px 0;
  font-size: 18px;
}

.modal-content p {
  margin: 12px 0;
  font-size: 14px;
  line-height: 1.6;
}

.modal-content a {
  color: var(--primary);
}

.nav-links a {
  color: white;
  margin-left: 20px;
  font-weight: 500;
  transition: opacity 0.3s;
}

.nav-links a:hover {
  opacity: 0.8;
}
</style>
