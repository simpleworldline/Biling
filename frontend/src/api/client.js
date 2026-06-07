import axios from 'axios'

const API_BASE = 'http://localhost:8000'

const api = axios.create({
  baseURL: API_BASE,
  headers: {
    'Content-Type': 'application/json'
  }
})

export const projectAPI = {
  getProjects() {
    return api.get('/projects/')
  },
  create(data) {
    return api.post('/projects/', data)
  },
  get(id) {
    return api.get(`/projects/${id}`)
  },
  update(id, data) {
    return api.put(`/projects/${id}`, data)
  },
  delete(id) {
    return api.delete(`/projects/${id}`)
  }
}

export const chapterAPI = {
  create(projectId, data) {
    return api.post(`/projects/${projectId}/chapters/`, data)
  },
  list(projectId) {
    return api.get(`/projects/${projectId}/chapters/`)
  },
  get(projectId, chapterId) {
    return api.get(`/projects/${projectId}/chapters/${chapterId}`)
  },
  update(projectId, chapterId, data) {
    return api.put(`/projects/${projectId}/chapters/${chapterId}`, data)
  }
}

export const aiAPI = {
  generateOutline(data) {
    return api.post('/ai/outline/generate', data)
  },
  generateChapter(data) {
    return api.post('/ai/chapter/generate', data)
  },
  optimizeText(data) {
    return api.post('/ai/text/optimize', data)
  },
  checkConsistency(data) {
    return api.post('/ai/check-consistency', data)
  },
  generateBranches(data) {
    return api.post('/ai/inspiration-branches', data)
  }
}

export default api
