<template>
  <div class="project-list-container">
    <!-- 标题和操作栏 -->
    <div class="header-section">
      <div>
        <h2>我的项目</h2>
        <p class="subtitle">创意从这里开始</p>
      </div>
      <button @click="showCreateForm = true" class="btn-primary btn-lg">
        + 新建项目
      </button>
    </div>

    <!-- 搜索栏 -->
    <div class="search-bar">
      <input 
        v-model="searchQuery" 
        type="text" 
        placeholder="搜索项目..."
        class="search-input"
      />
      <select v-model="sortBy" class="sort-select">
        <option value="recent">最近创建</option>
        <option value="updated">最近更新</option>
        <option value="name">按名称</option>
      </select>
    </div>

    <!-- 项目列表 -->
    <div v-if="filteredProjects.length > 0" class="projects-grid">
      <div v-for="project in filteredProjects" :key="project.id" class="project-card">
        <div class="card-header">
          <h3 class="project-title">{{ project.title }}</h3>
          <div class="card-actions">
            <button 
              @click="editProject(project)"
              class="action-btn edit-btn"
              title="编辑"
            >
              ✏️
            </button>
            <button 
              @click="deleteProject(project)"
              class="action-btn delete-btn"
              title="删除"
            >
              🗑️
            </button>
          </div>
        </div>
        <p class="project-description">{{ project.description }}</p>
        <div class="card-footer">
          <span class="chapter-count">{{ project.chapters || 0 }} 章节</span>
          <span class="word-count">{{ formatWords(project.wordCount || 0) }}</span>
          <span class="created-date">{{ formatDate(project.createdAt) }}</span>
        </div>
        <button @click="openProject(project.id)" class="btn-view">
          打开项目
        </button>
      </div>
    </div>

    <!-- 空状态 -->
    <div v-else class="empty-state">
      <div class="empty-icon">📚</div>
      <h3>还没有项目</h3>
      <p>开始创建你的第一个故事吧！</p>
      <button @click="showCreateForm = true" class="btn-primary">
        创建新项目
      </button>
    </div>

    <!-- 创建/编辑项目模态框 -->
    <div v-if="showCreateForm" class="modal-overlay" @click="closeForm">
      <div class="modal-content" @click.stop>
        <div class="modal-header">
          <h3>{{ editingProject ? '编辑项目' : '新建项目' }}</h3>
          <button class="close-btn" @click="closeForm">×</button>
        </div>

        <form @submit.prevent="submitForm" class="project-form">
          <div class="form-group">
            <label for="title">项目标题 *</label>
            <input
              id="title"
              v-model="formData.title"
              type="text"
              placeholder="输入项目标题"
              class="form-input"
              required
            />
            <span v-if="formErrors.title" class="error-text">{{ formErrors.title }}</span>
          </div>

          <div class="form-group">
            <label for="description">项目描述</label>
            <textarea
              id="description"
              v-model="formData.description"
              placeholder="简述这个项目的内容"
              class="form-textarea"
              rows="4"
            ></textarea>
            <span v-if="formErrors.description" class="error-text">{{ formErrors.description }}</span>
          </div>

          <div class="form-group">
            <label for="genre">小说类型</label>
            <select v-model="formData.genre" id="genre" class="form-select">
              <option value="">选择类型</option>
              <option value="fantasy">奇幻</option>
              <option value="romance">言情</option>
              <option value="sci-fi">科幻</option>
              <option value="mystery">悬疑</option>
              <option value="other">其他</option>
            </select>
          </div>

          <div class="form-actions">
            <button type="button" @click="closeForm" class="btn-secondary">
              取消
            </button>
            <button type="submit" class="btn-primary" :disabled="formSubmitting">
              {{ formSubmitting ? '提交中...' : '提交' }}
            </button>
          </div>
        </form>
      </div>
    </div>

    <!-- 删除确认模态框 -->
    <div v-if="deleteConfirm" class="modal-overlay" @click="deleteConfirm = null">
      <div class="modal-content modal-small" @click.stop>
        <h3>确认删除</h3>
        <p>确定要删除项目"<strong>{{ deleteConfirm.title }}</strong>"吗？此操作不可撤销。</p>
        <div class="form-actions">
          <button @click="deleteConfirm = null" class="btn-secondary">
            取消
          </button>
          <button @click="confirmDelete" class="btn-danger" :disabled="deleting">
            {{ deleting ? '删除中...' : '确认删除' }}
          </button>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, computed, onMounted } from 'vue'
import { useProjectStore } from '../stores/project'
import { projectAPI } from '../api/client'

const projectStore = useProjectStore()
const emit = defineEmits(['switch-to-editor'])

// 数据
const showCreateForm = ref(false)
const editingProject = ref(null)
const deleteConfirm = ref(null)
const formSubmitting = ref(false)
const deleting = ref(false)
const searchQuery = ref('')
const sortBy = ref('recent')

// 表单数据
const formData = ref({
  title: '',
  description: '',
  genre: ''
})

const formErrors = ref({})

// 计算属性
const filteredProjects = computed(() => {
  let projects = projectStore.projects || []

  // 搜索过滤
  if (searchQuery.value) {
    const query = searchQuery.value.toLowerCase()
    projects = projects.filter(p => 
      p.title.toLowerCase().includes(query) ||
      (p.description && p.description.toLowerCase().includes(query))
    )
  }

  // 排序
  const sorted = [...projects]
  switch (sortBy.value) {
    case 'updated':
      sorted.sort((a, b) => new Date(b.updatedAt) - new Date(a.updatedAt))
      break
    case 'name':
      sorted.sort((a, b) => a.title.localeCompare(b.title))
      break
    case 'recent':
    default:
      sorted.sort((a, b) => new Date(b.createdAt) - new Date(a.createdAt))
  }

  return sorted
})

// 方法
const openProject = (projectId) => {
  emit('switch-to-editor', projectId)
}

const editProject = (project) => {
  editingProject.value = project
  formData.value = {
    title: project.title,
    description: project.description || '',
    genre: project.genre || ''
  }
  showCreateForm.value = true
}

const deleteProject = (project) => {
  deleteConfirm.value = project
}

const confirmDelete = async () => {
  if (!deleteConfirm.value) return
  
  deleting.value = true
  try {
    const projectId = deleteConfirm.value.id
    projectStore.projects = projectStore.projects.filter(p => p.id !== projectId)
    projectStore.error = null
    deleteConfirm.value = null
  } catch (error) {
    projectStore.error = `删除失败: ${error.message}`
  } finally {
    deleting.value = false
  }
}

const closeForm = () => {
  showCreateForm.value = false
  editingProject.value = null
  formData.value = { title: '', description: '', genre: '' }
  formErrors.value = {}
}

const validateForm = () => {
  formErrors.value = {}

  if (!formData.value.title || formData.value.title.trim() === '') {
    formErrors.value.title = '项目标题不能为空'
  }

  if (formData.value.title && formData.value.title.length > 100) {
    formErrors.value.title = '项目标题不能超过100个字符'
  }

  if (formData.value.description && formData.value.description.length > 500) {
    formErrors.value.description = '项目描述不能超过500个字符'
  }

  return Object.keys(formErrors.value).length === 0
}

const submitForm = async () => {
  if (!validateForm()) return

  formSubmitting.value = true
  try {
    if (editingProject.value) {
      const updated = {
        ...editingProject.value,
        ...formData.value,
        updatedAt: new Date().toISOString()
      }
      const index = projectStore.projects.findIndex(p => p.id === updated.id)
      if (index !== -1) {
        projectStore.projects[index] = updated
      }
    } else {
      const newProject = {
        id: Date.now().toString(),
        ...formData.value,
        chapters: 0,
        wordCount: 0,
        createdAt: new Date().toISOString(),
        updatedAt: new Date().toISOString()
      }
      projectStore.projects.push(newProject)
    }
    
    projectStore.error = null
    closeForm()
  } catch (error) {
    projectStore.error = `${editingProject.value ? '编辑' : '创建'}失败: ${error.message}`
  } finally {
    formSubmitting.value = false
  }
}

const formatDate = (date) => {
  return new Date(date).toLocaleDateString('zh-CN', {
    year: 'numeric',
    month: 'short',
    day: 'numeric'
  })
}

const formatWords = (words) => {
  if (words > 10000) {
    return (words / 10000).toFixed(1) + '万字'
  }
  return words + '字'
}

// 加载项目
onMounted(async () => {
  if (projectStore.projects.length === 0) {
    projectStore.loading = true
    try {
      const projects = await projectAPI.getProjects()
      projectStore.projects = projects
      projectStore.error = null
    } catch (error) {
      projectStore.error = `加载项目失败: ${error.message}`
    } finally {
      projectStore.loading = false
    }
  }
})
</script>

<style scoped>
.project-list-container {
  padding: 20px 0;
}

.header-section {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 40px;
}

.header-section h2 {
  font-size: 28px;
  margin: 0;
  color: #333;
}

.subtitle {
  font-size: 14px;
  color: #999;
  margin: 8px 0 0 0;
}

.search-bar {
  display: flex;
  gap: 12px;
  margin-bottom: 30px;
}

.search-input {
  flex: 1;
  padding: 10px 16px;
  border: 1px solid var(--border);
  border-radius: 4px;
  font-size: 14px;
  transition: border-color 0.3s;
}

.search-input:focus {
  outline: none;
  border-color: var(--primary);
  box-shadow: 0 0 0 2px rgba(91, 124, 250, 0.1);
}

.sort-select {
  padding: 10px 12px;
  border: 1px solid var(--border);
  border-radius: 4px;
  font-size: 14px;
  cursor: pointer;
  background: white;
}

.projects-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(300px, 1fr));
  gap: 20px;
  margin-bottom: 40px;
}

.project-card {
  background: white;
  border: 1px solid var(--border);
  border-radius: 8px;
  padding: 20px;
  transition: all 0.3s;
  display: flex;
  flex-direction: column;
}

.project-card:hover {
  border-color: var(--primary);
  box-shadow: 0 4px 12px rgba(91, 124, 250, 0.15);
  transform: translateY(-4px);
}

.card-header {
  display: flex;
  justify-content: space-between;
  align-items: start;
  margin-bottom: 12px;
}

.project-title {
  font-size: 16px;
  font-weight: 600;
  color: #333;
  margin: 0;
  flex: 1;
  word-break: break-word;
}

.card-actions {
  display: flex;
  gap: 8px;
  margin-left: 12px;
}

.action-btn {
  background: none;
  border: none;
  font-size: 18px;
  cursor: pointer;
  padding: 4px;
  transition: transform 0.2s;
}

.action-btn:hover {
  transform: scale(1.2);
}

.delete-btn:hover {
  filter: brightness(0.8);
}

.project-description {
  color: #666;
  font-size: 13px;
  line-height: 1.5;
  margin: 0 0 16px 0;
  flex-grow: 1;
  display: -webkit-box;
  -webkit-line-clamp: 2;
  -webkit-box-orient: vertical;
  overflow: hidden;
}

.card-footer {
  display: flex;
  justify-content: space-between;
  font-size: 12px;
  color: #999;
  padding: 12px 0;
  border-top: 1px solid var(--light);
  border-bottom: 1px solid var(--light);
  margin-bottom: 12px;
}

.chapter-count, .word-count, .created-date {
  display: flex;
  align-items: center;
}

.btn-view {
  width: 100%;
  padding: 10px;
  background: linear-gradient(135deg, var(--primary) 0%, #4c63d2 100%);
  color: white;
  border: none;
  border-radius: 4px;
  cursor: pointer;
  font-weight: 500;
  transition: all 0.3s;
}

.btn-view:hover {
  transform: translateY(-2px);
  box-shadow: 0 4px 12px rgba(91, 124, 250, 0.3);
}

.empty-state {
  text-align: center;
  padding: 60px 20px;
  color: #999;
}

.empty-icon {
  font-size: 64px;
  margin-bottom: 20px;
}

.empty-state h3 {
  font-size: 18px;
  color: #666;
  margin: 0 0 8px 0;
}

.empty-state p {
  font-size: 14px;
  margin: 0 0 20px 0;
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
  padding: 20px;
}

.modal-content {
  background: white;
  border-radius: 8px;
  padding: 30px;
  max-width: 500px;
  width: 100%;
  max-height: 90vh;
  overflow-y: auto;
  box-shadow: 0 4px 20px rgba(0, 0, 0, 0.15);
}

.modal-small {
  max-width: 400px;
}

.modal-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 20px;
}

.modal-header h3 {
  font-size: 18px;
  margin: 0;
}

.close-btn {
  background: none;
  border: none;
  font-size: 28px;
  cursor: pointer;
  color: #999;
  padding: 0;
  width: 30px;
  height: 30px;
  display: flex;
  align-items: center;
  justify-content: center;
}

.close-btn:hover {
  color: #333;
}

.project-form {
  display: flex;
  flex-direction: column;
  gap: 16px;
}

.form-group {
  display: flex;
  flex-direction: column;
}

.form-group label {
  font-size: 14px;
  font-weight: 500;
  color: #333;
  margin-bottom: 6px;
}

.form-input, .form-textarea, .form-select {
  padding: 10px 12px;
  border: 1px solid var(--border);
  border-radius: 4px;
  font-family: inherit;
  font-size: 14px;
  transition: border-color 0.3s;
}

.form-input:focus, .form-textarea:focus, .form-select:focus {
  outline: none;
  border-color: var(--primary);
  box-shadow: 0 0 0 2px rgba(91, 124, 250, 0.1);
}

.error-text {
  color: var(--danger);
  font-size: 12px;
  margin-top: 4px;
}

.form-actions {
  display: flex;
  gap: 12px;
  justify-content: flex-end;
  margin-top: 20px;
}

.btn-secondary {
  padding: 10px 20px;
  background: #f0f0f0;
  color: #333;
  border: 1px solid var(--border);
  border-radius: 4px;
  cursor: pointer;
  font-weight: 500;
  transition: all 0.3s;
}

.btn-secondary:hover {
  background: #e0e0e0;
}

.btn-danger {
  padding: 10px 20px;
  background: var(--danger);
  color: white;
  border: none;
  border-radius: 4px;
  cursor: pointer;
  font-weight: 500;
  transition: all 0.3s;
}

.btn-danger:hover:not(:disabled) {
  background: #dc2626;
}

.btn-danger:disabled {
  opacity: 0.5;
  cursor: not-allowed;
}

@media (max-width: 768px) {
  .projects-grid {
    grid-template-columns: 1fr;
  }

  .header-section {
    flex-direction: column;
    align-items: flex-start;
    gap: 16px;
  }

  .search-bar {
    flex-direction: column;
  }

  .sort-select {
    width: 100%;
  }

  .modal-content {
    max-width: calc(100vw - 40px);
  }
}
</style>
