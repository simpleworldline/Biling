import { defineStore } from 'pinia'
import { ref, reactive, computed } from 'vue'
import { projectAPI, chapterAPI } from '../api/client'

export const useProjectStore = defineStore('project', () => {
  // 状态
  const currentProject = ref(null)
  const projects = ref([])
  const chapters = ref([])
  const loading = ref(false)
  const error = ref(null)
  const lastError = ref(null)
  const actionInProgress = ref(null)

  /**
   * 加载单个项目详情
   * @param {string} projectId - 项目ID
   */
  const loadProject = async (projectId) => {
    loading.value = true
    error.value = null
    actionInProgress.value = 'loading-project'
    
    try {
      const response = await projectAPI.get(projectId)
      currentProject.value = response.data
      
      // 加载章节
      const chaptersResponse = await chapterAPI.list(projectId)
      chapters.value = chaptersResponse.data || []
      
      console.log(`已加载项目: ${projectId}，包含 ${chapters.value.length} 个章节`)
    } catch (err) {
      error.value = `加载项目失败: ${err.message}`
      lastError.value = err
      console.error('加载项目失败:', err)
    } finally {
      loading.value = false
      actionInProgress.value = null
    }
  }

  /**
   * 创建新项目
   * @param {Object} data - 项目数据
   * @returns {Promise<string>} 项目ID
   */
  const createProject = async (data) => {
    loading.value = true
    error.value = null
    actionInProgress.value = 'creating-project'
    
    try {
      // 验证输入
      if (!data.title || data.title.trim() === '') {
        throw new Error('项目标题不能为空')
      }
      if (data.title.length > 100) {
        throw new Error('项目标题不能超过100个字符')
      }
      
      const response = await projectAPI.create(data)
      const projectId = response.data
      
      // 添加到本地列表
      const newProject = {
        id: projectId,
        ...data,
        chapters: 0,
        wordCount: 0,
        createdAt: new Date().toISOString(),
        updatedAt: new Date().toISOString()
      }
      projects.value.unshift(newProject)
      
      console.log(`成功创建项目: ${projectId}`)
      return projectId
    } catch (err) {
      error.value = `创建项目失败: ${err.message}`
      lastError.value = err
      console.error('创建项目失败:', err)
      throw err
    } finally {
      loading.value = false
      actionInProgress.value = null
    }
  }

  /**
   * 添加章节
   * @param {string} projectId - 项目ID
   * @param {Object} data - 章节数据
   */
  const addChapter = async (projectId, data) => {
    loading.value = true
    error.value = null
    actionInProgress.value = 'adding-chapter'
    
    try {
      // 验证输入
      if (!data.title || data.title.trim() === '') {
        throw new Error('章节标题不能为空')
      }
      
      await chapterAPI.create(projectId, data)
      await loadProject(projectId)
      
      console.log(`成功添加章节: ${data.title}`)
    } catch (err) {
      error.value = `添加章节失败: ${err.message}`
      lastError.value = err
      console.error('添加章节失败:', err)
      throw err
    } finally {
      loading.value = false
      actionInProgress.value = null
    }
  }

  /**
   * 更新章节
   * @param {string} projectId - 项目ID
   * @param {string} chapterId - 章节ID
   * @param {Object} data - 章节数据
   */
  const updateChapter = async (projectId, chapterId, data) => {
    error.value = null
    actionInProgress.value = 'updating-chapter'
    
    try {
      // 验证输入
      if (!data.title || data.title.trim() === '') {
        throw new Error('章节标题不能为空')
      }
      
      await chapterAPI.update(projectId, chapterId, data)
      
      // 更新本地状态
      const chapter = chapters.value.find(ch => ch.id === chapterId)
      if (chapter) {
        chapter.title = data.title
        chapter.content = data.content
        chapter.updatedAt = new Date().toISOString()
      }
      
      console.log(`成功更新章节: ${chapterId}`)
    } catch (err) {
      error.value = `更新章节失败: ${err.message}`
      lastError.value = err
      console.error('更新章节失败:', err)
      throw err
    } finally {
      actionInProgress.value = null
    }
  }

  /**
   * 更新项目信息
   * @param {string} projectId - 项目ID
   * @param {Object} data - 项目数据
   */
  const updateProject = async (projectId, data) => {
    error.value = null
    actionInProgress.value = 'updating-project'
    
    try {
      if (!data.title || data.title.trim() === '') {
        throw new Error('项目标题不能为空')
      }
      
      const response = await projectAPI.update(projectId, data)
      
      // 更新本地状态
      const project = projects.value.find(p => p.id === projectId)
      if (project) {
        Object.assign(project, data, {
          updatedAt: new Date().toISOString()
        })
      }
      
      if (currentProject.value?.id === projectId) {
        Object.assign(currentProject.value, data, {
          updatedAt: new Date().toISOString()
        })
      }
      
      console.log(`成功更新项目: ${projectId}`)
      return response.data
    } catch (err) {
      error.value = `更新项目失败: ${err.message}`
      lastError.value = err
      console.error('更新项目失败:', err)
      throw err
    } finally {
      actionInProgress.value = null
    }
  }

  /**
   * 清除错误信息
   */
  const clearError = () => {
    error.value = null
  }

  /**
   * 重置状态
   */
  const reset = () => {
    currentProject.value = null
    projects.value = []
    chapters.value = []
    loading.value = false
    error.value = null
    actionInProgress.value = null
  }

  return {
    // 状态
    currentProject,
    projects,
    chapters,
    loading,
    error,
    lastError,
    actionInProgress,
    
    // 方法
    loadProject,
    createProject,
    addChapter,
    updateChapter,
    updateProject,
    clearError,
    reset
  }
})
