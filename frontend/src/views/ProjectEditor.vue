<template>
  <div class="editor-container">
    <div v-if="!projectStore.currentProject" class="loading">
      <p>加载中...</p>
    </div>

    <div v-else class="editor-layout">
      <!-- Left Sidebar -->
      <aside class="editor-sidebar">
        <div class="project-info">
          <h3>{{ projectStore.currentProject.title }}</h3>
          <p class="text-muted">{{ projectStore.currentProject.word_count }} 字</p>
        </div>

        <div class="sidebar-section">
          <h4>章节管理</h4>
          <div class="chapter-list">
            <div 
              v-for="(chapter, index) in projectStore.chapters" 
              :key="chapter.id"
              class="chapter-item"
              :class="{ active: selectedChapterId === chapter.id }"
              @click="selectChapter(chapter.id)"
            >
              <span class="chapter-number">第{{ index + 1 }}章</span>
              <span class="chapter-title">{{ chapter.title }}</span>
            </div>
          </div>
          <button class="btn-primary mt-2" @click="showNewChapterForm = true" style="width: 100%;">
            + 新增章节
          </button>
        </div>

        <div class="sidebar-section">
          <h4>AI工具</h4>
          <button class="tool-btn" @click="showOutlineGen = true">📋 大纲生成</button>
          <button class="tool-btn" @click="showChapterGen = true">✍️ 章节生成</button>
          <button class="tool-btn" @click="showTextOpt = true">✨ 文笔优化</button>
          <button class="tool-btn" @click="showConsistency = true">🔍 一致性检查</button>
        </div>
      </aside>

      <!-- Main Editor -->
      <section class="editor-main">
        <div v-if="selectedChapter" class="chapter-editor">
          <div class="editor-header">
            <input 
              v-model="selectedChapter.title"
              class="chapter-title-input"
              @blur="saveChapter"
            >
            <span class="chapter-meta">{{ selectedChapter.word_count }} 字</span>
          </div>

          <div class="editor-content">
            <textarea 
              v-model="selectedChapter.content"
              placeholder="开始写作..."
              @blur="saveChapter"
              class="editor-textarea"
            ></textarea>
          </div>

          <div class="editor-footer">
            <button class="btn-primary" @click="saveChapter">保存章节</button>
            <button class="btn-secondary ml-1" @click="deleteChapter">删除章节</button>
          </div>
        </div>

        <div v-else class="empty-editor">
          <p>选择一个章节开始编辑，或创建新章节</p>
        </div>
      </section>

      <!-- Right Panel - AI Tools -->
      <aside class="editor-tools">
        <div class="tool-panel" v-if="showOutlineGen">
          <h4>📋 大纲生成</h4>
          <div class="form-group mt-2">
            <label>核心灵感</label>
            <textarea 
              v-model="outlineForm.hook"
              placeholder="输入你的核心灵感或剧情框架"
              rows="3"
            ></textarea>
          </div>
          <div class="form-group mt-2">
            <label>创作流派</label>
            <select v-model="outlineForm.genre">
              <option value="">选择流派</option>
              <option value="爽文">爽文</option>
              <option value="悬疑">悬疑</option>
              <option value="言情">言情</option>
            </select>
          </div>
          <div class="form-group mt-2">
            <label>预期结局（可选）</label>
            <textarea 
              v-model="outlineForm.ending"
              placeholder="描述你期望的结局"
              rows="2"
            ></textarea>
          </div>
          <button 
            class="btn-primary mt-2" 
            @click="generateOutline"
            :disabled="aiLoading"
            style="width: 100%;"
          >
            {{ aiLoading ? '生成中...' : '生成大纲' }}
          </button>
          <div v-if="outlineResult" class="result-box mt-2">
            <p class="result-content">{{ outlineResult }}</p>
          </div>
        </div>

        <div class="tool-panel" v-if="showChapterGen">
          <h4>✍️ 章节生成</h4>
          <div class="form-group mt-2">
            <label>章节标题</label>
            <input v-model="chapterGenForm.title" placeholder="输入章节标题">
          </div>
          <div class="form-group mt-2">
            <label>场景描述</label>
            <textarea 
              v-model="chapterGenForm.scene"
              placeholder="描述场景和发生的事件"
              rows="3"
            ></textarea>
          </div>
          <div class="form-group mt-2">
            <label>出场人物</label>
            <input 
              v-model="chapterGenForm.characters"
              placeholder="用逗号分隔，如：张三,李四"
            >
          </div>
          <div class="form-group mt-2">
            <label>情感目标</label>
            <input v-model="chapterGenForm.emotional" placeholder="如：紧张刺激、温暖治愈等">
          </div>
          <button 
            class="btn-primary mt-2"
            @click="generateChapter"
            :disabled="aiLoading"
            style="width: 100%;"
          >
            {{ aiLoading ? '生成中...' : '生成章节' }}
          </button>
          <div v-if="chapterResult" class="result-box mt-2">
            <p class="result-content">{{ chapterResult }}</p>
            <button class="btn-success mt-1" @click="insertGeneratedContent" style="width: 100%;">
              插入到编辑器
            </button>
          </div>
        </div>

        <div class="tool-panel" v-if="showTextOpt">
          <h4>✨ 文笔优化</h4>
          <div class="form-group mt-2">
            <label>选择优化类型</label>
            <select v-model="textOptForm.type">
              <option value="correct">纠错</option>
              <option value="optimize">文笔优化</option>
              <option value="style">风格调整</option>
            </select>
          </div>
          <div v-if="textOptForm.type === 'optimize'" class="form-group mt-2">
            <label>优化幅度</label>
            <select v-model="textOptForm.option">
              <option value="conservative">保守修改</option>
              <option value="aggressive">激进重写</option>
            </select>
          </div>
          <div v-if="textOptForm.type === 'style'" class="form-group mt-2">
            <label>目标风格</label>
            <select v-model="textOptForm.style">
              <option value="">选择风格</option>
              <option value="更有网感">更有网感</option>
              <option value="更严肃文学">更严肃文学</option>
              <option value="更古风古韵">更古风古韵</option>
              <option value="更幽默吐槽">更幽默吐槽</option>
            </select>
          </div>
          <div class="form-group mt-2">
            <label>要优化的文本</label>
            <textarea 
              v-model="textOptForm.text"
              placeholder="粘贴要优化的文本"
              rows="4"
            ></textarea>
          </div>
          <button 
            class="btn-primary mt-2"
            @click="optimizeText"
            :disabled="aiLoading || !textOptForm.text"
            style="width: 100%;"
          >
            {{ aiLoading ? '处理中...' : '开始优化' }}
          </button>
          <div v-if="textOptResult" class="result-box mt-2">
            <p class="result-label">优化结果：</p>
            <p class="result-content">{{ textOptResult }}</p>
            <button class="btn-success mt-1" @click="copyResult" style="width: 100%;">
              复制结果
            </button>
          </div>
        </div>

        <div class="tool-panel" v-if="showConsistency">
          <h4>🔍 一致性检查</h4>
          <p class="text-muted" style="font-size: 12px;">检查当前章节是否存在逻辑错误</p>
          <button 
            class="btn-primary mt-2"
            @click="checkConsistency"
            :disabled="aiLoading || !selectedChapter"
            style="width: 100%;"
          >
            {{ aiLoading ? '检查中...' : '开始检查' }}
          </button>
          <div v-if="consistencyResult" class="result-box mt-2">
            <p class="result-label">检查报告：</p>
            <p class="result-content">{{ consistencyResult }}</p>
          </div>
        </div>
      </aside>
    </div>

    <!-- New Chapter Modal -->
    <div v-if="showNewChapterForm" class="modal-overlay" @click="showNewChapterForm = false">
      <div class="modal-content" @click.stop>
        <h3>新增章节</h3>
        <div class="form-group mt-2">
          <label>章节标题</label>
          <input v-model="newChapter.title" placeholder="输入章节标题">
        </div>
        <div class="form-actions mt-3">
          <button class="btn-primary" @click="addChapter">创建章节</button>
          <button class="btn-secondary" @click="showNewChapterForm = false">取消</button>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, computed } from 'vue'
import { useProjectStore } from '../stores/project'
import { aiAPI } from '../api/client'

const projectStore = useProjectStore()
const selectedChapterId = ref(null)
const showNewChapterForm = ref(false)
const aiLoading = ref(false)

// UI State
const showOutlineGen = ref(false)
const showChapterGen = ref(false)
const showTextOpt = ref(false)
const showConsistency = ref(false)

// Form Data
const newChapter = ref({ title: '' })
const outlineForm = ref({ hook: '', genre: '', ending: '' })
const chapterGenForm = ref({ title: '', scene: '', characters: '', emotional: '' })
const textOptForm = ref({ type: 'correct', option: 'conservative', style: '', text: '' })

// Results
const outlineResult = ref(null)
const chapterResult = ref(null)
const textOptResult = ref(null)
const consistencyResult = ref(null)

const selectedChapter = computed(() => {
  if (!selectedChapterId.value) return null
  return projectStore.chapters.find(ch => ch.id === selectedChapterId.value)
})

// 字数统计
const currentWordCount = computed(() => {
  return selectedChapter.value?.content?.length || 0
})

const selectChapter = (chapterId) => {
  selectedChapterId.value = chapterId
}

const addChapter = async () => {
  if (!newChapter.value.title.trim()) {
    projectStore.error = '章节标题不能为空'
    return
  }
  
  try {
    aiLoading.value = true
    await projectStore.addChapter(projectStore.currentProject.id, {
      title: newChapter.value.title,
      content: '',
      order: projectStore.chapters.length + 1
    })
    
    showNewChapterForm.value = false
    newChapter.value = { title: '' }
    projectStore.error = null
  } catch (err) {
    projectStore.error = `创建章节失败: ${err.message}`
  } finally {
    aiLoading.value = false
  }
}

const saveChapter = async () => {
  if (!selectedChapter.value) return
  
  try {
    await projectStore.updateChapter(
      projectStore.currentProject.id,
      selectedChapter.value.id,
      {
        title: selectedChapter.value.title,
        content: selectedChapter.value.content
      }
    )
    projectStore.error = null
  } catch (err) {
    projectStore.error = `保存失败: ${err.message}`
  }
}

const deleteChapter = async () => {
  if (!selectedChapter.value) return
  if (!confirm(`确定要删除"${selectedChapter.value.title}"吗？`)) return
  
  try {
    aiLoading.value = true
    // TODO: 实现删除接口
    projectStore.chapters = projectStore.chapters.filter(
      ch => ch.id !== selectedChapter.value.id
    )
    selectedChapterId.value = null
    projectStore.error = null
  } catch (err) {
    projectStore.error = `删除失败: ${err.message}`
  } finally {
    aiLoading.value = false
  }
}

const generateOutline = async () => {
  if (!outlineForm.value.hook.trim()) {
    projectStore.error = '请输入核心灵感'
    return
  }
  
  aiLoading.value = true
  outlineResult.value = null
  try {
    const response = await aiAPI.generateOutline({
      hook: outlineForm.value.hook,
      genre: outlineForm.value.genre,
      ending: outlineForm.value.ending
    })
    outlineResult.value = response.data.content || response.data.result
    projectStore.error = null
  } catch (err) {
    projectStore.error = `大纲生成失败: ${err.message}`
    outlineResult.value = null
  } finally {
    aiLoading.value = false
  }
}

const generateChapter = async () => {
  if (!chapterGenForm.value.title.trim()) {
    projectStore.error = '请输入章节标题'
    return
  }
  if (!chapterGenForm.value.scene.trim()) {
    projectStore.error = '请输入场景描述'
    return
  }
  
  aiLoading.value = true
  chapterResult.value = null
  try {
    const response = await aiAPI.generateChapter({
      chapter_title: chapterGenForm.value.title,
      scene_description: chapterGenForm.value.scene,
      characters: chapterGenForm.value.characters.split(',').map(c => c.trim()).filter(c => c),
      emotional_goal: chapterGenForm.value.emotional,
      previous_context: selectedChapter.value?.content || ''
    })
    chapterResult.value = response.data.content || response.data.result
    projectStore.error = null
  } catch (err) {
    projectStore.error = `章节生成失败: ${err.message}`
    chapterResult.value = null
  } finally {
    aiLoading.value = false
  }
}

const insertGeneratedContent = () => {
  if (!selectedChapter.value || !chapterResult.value) return
  
  selectedChapter.value.content = (selectedChapter.value.content || '') + '\n\n' + chapterResult.value
  saveChapter()
  chapterResult.value = null
  projectStore.error = null
}

const optimizeText = async () => {
  if (!textOptForm.value.text.trim()) {
    projectStore.error = '请输入要优化的文本'
    return
  }
  
  aiLoading.value = true
  textOptResult.value = null
  try {
    const response = await aiAPI.optimizeText({
      text: textOptForm.value.text,
      optimization_type: textOptForm.value.type,
      style_hint: textOptForm.value.style,
      option: textOptForm.value.option
    })
    textOptResult.value = response.data.optimized || response.data.result
    projectStore.error = null
  } catch (err) {
    projectStore.error = `文本优化失败: ${err.message}`
    textOptResult.value = null
  } finally {
    aiLoading.value = false
  }
}

const checkConsistency = async () => {
  if (!selectedChapter.value?.content) {
    projectStore.error = '请先编写章节内容'
    return
  }
  
  aiLoading.value = true
  consistencyResult.value = null
  try {
    const response = await aiAPI.checkConsistency({
      project_id: projectStore.currentProject.id,
      chapter_content: selectedChapter.value.content,
      characters: [],
      world_settings: []
    })
    consistencyResult.value = response.data.report || response.data.result
    projectStore.error = null
  } catch (err) {
    projectStore.error = `一致性检查失败: ${err.message}`
    consistencyResult.value = null
  } finally {
    aiLoading.value = false
  }
}

const copyResult = () => {
  if (!textOptResult.value) return
  navigator.clipboard.writeText(textOptResult.value)
  projectStore.error = null
  alert('已复制到剪贴板')
}
</script>

<style scoped>
.editor-container {
  display: flex;
  gap: 20px;
  height: calc(100vh - 200px);
}

.loading {
  display: flex;
  justify-content: center;
  align-items: center;
  height: 100%;
  font-size: 18px;
}

.editor-layout {
  display: grid;
  grid-template-columns: 250px 1fr 300px;
  gap: 20px;
  height: 100%;
}

.editor-sidebar,
.editor-tools {
  background: white;
  border-radius: 8px;
  padding: 20px;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.05);
  overflow-y: auto;
}

.project-info {
  margin-bottom: 20px;
  padding-bottom: 20px;
  border-bottom: 1px solid var(--border);
}

.project-info h3 {
  font-size: 14px;
  font-weight: 600;
  margin: 0;
}

.sidebar-section {
  margin-bottom: 24px;
}

.sidebar-section h4 {
  font-size: 12px;
  font-weight: 600;
  text-transform: uppercase;
  color: #999;
  margin-bottom: 12px;
}

.chapter-list {
  max-height: 300px;
  overflow-y: auto;
  margin-bottom: 12px;
}

.chapter-item {
  padding: 8px 12px;
  margin-bottom: 4px;
  border-radius: 4px;
  cursor: pointer;
  transition: all 0.2s;
  display: flex;
  gap: 8px;
  font-size: 12px;
}

.chapter-item:hover {
  background: var(--light);
}

.chapter-item.active {
  background: var(--primary);
  color: white;
}

.chapter-number {
  font-weight: 600;
  white-space: nowrap;
}

.chapter-title {
  flex: 1;
  overflow: hidden;
  text-overflow: ellipsis;
  white-space: nowrap;
}

.tool-btn {
  display: block;
  width: 100%;
  background: var(--light);
  border: none;
  border-radius: 4px;
  padding: 8px 12px;
  margin-bottom: 8px;
  cursor: pointer;
  font-size: 12px;
  transition: all 0.2s;
  text-align: left;
}

.tool-btn:hover {
  background: #e0e0e0;
}

.editor-main {
  background: white;
  border-radius: 8px;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.05);
  display: flex;
  flex-direction: column;
}

.chapter-editor {
  display: flex;
  flex-direction: column;
  height: 100%;
  padding: 20px;
}

.editor-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 20px;
  padding-bottom: 12px;
  border-bottom: 1px solid var(--border);
}

.chapter-title-input {
  font-size: 18px;
  font-weight: 600;
  border: none;
  padding: 0;
  flex: 1;
}

.chapter-title-input:focus {
  outline: none;
  box-shadow: none;
}

.chapter-meta {
  color: #999;
  font-size: 12px;
  margin-left: 20px;
}

.editor-content {
  flex: 1;
  margin-bottom: 20px;
}

.editor-textarea {
  width: 100%;
  height: 100%;
  border: 1px solid var(--border);
  border-radius: 4px;
  padding: 12px;
  font-size: 14px;
  font-family: 'Courier New', monospace;
  resize: none;
  line-height: 1.8;
}

.editor-textarea:focus {
  border-color: var(--primary);
}

.editor-footer {
  display: flex;
  gap: 10px;
}

.empty-editor {
  display: flex;
  justify-content: center;
  align-items: center;
  height: 100%;
  color: #999;
}

.tool-panel {
  background: #f9f9f9;
  border: 1px solid var(--border);
  border-radius: 4px;
  padding: 12px;
  margin-bottom: 12px;
}

.tool-panel h4 {
  font-size: 13px;
  font-weight: 600;
  margin: 0 0 12px 0;
}

.form-group {
  margin-bottom: 12px;
}

.form-group label {
  display: block;
  font-size: 12px;
  font-weight: 600;
  margin-bottom: 4px;
}

.form-group input,
.form-group textarea,
.form-group select {
  width: 100%;
  padding: 6px 8px;
  font-size: 12px;
  border: 1px solid var(--border);
  border-radius: 4px;
}

.result-box {
  background: white;
  border: 1px solid var(--border);
  border-radius: 4px;
  padding: 10px;
  font-size: 12px;
}

.result-label {
  font-weight: 600;
  margin-bottom: 6px;
}

.result-content {
  line-height: 1.6;
  color: #333;
  max-height: 200px;
  overflow-y: auto;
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
  padding: 24px;
  min-width: 400px;
  box-shadow: 0 4px 20px rgba(0, 0, 0, 0.15);
}

.modal-content h3 {
  margin: 0 0 16px 0;
  font-size: 18px;
}

.form-actions {
  display: flex;
  gap: 10px;
}
</style>
