import logging
from fastapi import APIRouter, HTTPException

from src.models.schemas import Project, ProjectCreate, ProjectUpdate
from src.utils.storage import ProjectStorage

logger = logging.getLogger(__name__)
router = APIRouter(prefix="/projects", tags=["项目管理"])

@router.post("/", response_model=str, summary="创建项目")
async def create_project(project: ProjectCreate):
    """
    创建新的网文项目
    
    **请求参数:**
    - title: 项目标题（必需）
    - description: 项目描述（可选）
    - genre: 创作流派（可选）
    
    **返回数据:**
    - 新创建项目的UUID
    
    **示例:**
    ```json
    {
      "title": "我的网文",
      "description": "这是一个关于穿越的故事",
      "genre": "科幻"
    }
    ```
    """
    try:
        if not project.title or not project.title.strip():
            raise HTTPException(status_code=400, detail="Title cannot be empty")
        
        logger.info(f"Creating project: {project.title}")
        project_id = ProjectStorage.create_project(
            title=project.title,
            description=project.description or "",
            genre=project.genre or ""
        )
        logger.info(f"Project created successfully: {project_id}")
        return project_id
    except Exception as e:
        logger.error(f"Error creating project: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/{project_id}", response_model=Project, summary="获取项目")
async def get_project(project_id: str):
    """
    获取指定项目的详细信息
    
    **路径参数:**
    - project_id: 项目UUID
    
    **返回数据:**
    - id: 项目ID
    - title: 项目标题
    - description: 项目描述
    - genre: 创作流派
    - created_at: 创建时间
    - updated_at: 最后更新时间
    - word_count: 总字数
    """
    try:
        logger.info(f"Getting project: {project_id}")
        project = ProjectStorage.get_project(project_id)
        if not project:
            logger.warning(f"Project not found: {project_id}")
            raise HTTPException(status_code=404, detail="Project not found")
        return project
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error getting project: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

@router.put("/{project_id}", summary="更新项目")
async def update_project(project_id: str, project: ProjectUpdate):
    """
    更新项目信息
    
    **路径参数:**
    - project_id: 项目UUID
    
    **请求参数:**
    - title: 新标题（可选）
    - description: 新描述（可选）
    - genre: 新流派（可选）
    
    **返回数据:**
    ```json
    {"status": "updated"}
    ```
    """
    try:
        existing = ProjectStorage.get_project(project_id)
        if not existing:
            logger.warning(f"Project not found: {project_id}")
            raise HTTPException(status_code=404, detail="Project not found")
        
        logger.info(f"Updating project: {project_id}")
        updates = project.dict(exclude_unset=True)
        ProjectStorage.update_project(project_id, **updates)
        logger.info(f"Project updated successfully: {project_id}")
        return {"status": "updated"}
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error updating project: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))
