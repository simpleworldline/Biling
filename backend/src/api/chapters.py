import logging
from fastapi import APIRouter, HTTPException
from typing import List

from src.models.schemas import Chapter, ChapterCreate, ChapterUpdate
from src.utils.storage import ProjectStorage

logger = logging.getLogger(__name__)
router = APIRouter(prefix="/projects/{project_id}/chapters", tags=["章节管理"])

@router.post("/", response_model=str, summary="创建章节")
async def create_chapter(project_id: str, chapter: ChapterCreate):
    """
    创建新章节
    
    **路径参数:**
    - project_id: 项目UUID
    
    **请求参数:**
    - title: 章节标题（必需）
    - content: 章节内容（必需）
    - order: 章节顺序（必需）
    
    **返回数据:**
    - 新创建章节的UUID
    """
    try:
        # Check if project exists
        if not ProjectStorage.get_project(project_id):
            logger.warning(f"Project not found: {project_id}")
            raise HTTPException(status_code=404, detail="Project not found")
        
        if not chapter.title or not chapter.title.strip():
            raise HTTPException(status_code=400, detail="Chapter title cannot be empty")
        
        logger.info(f"Creating chapter in project {project_id}: {chapter.title}")
        chapter_id = ProjectStorage.add_chapter(
            project_id=project_id,
            title=chapter.title,
            content=chapter.content,
            order=chapter.order
        )
        logger.info(f"Chapter created: {chapter_id}")
        return chapter_id
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error creating chapter: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/", response_model=List[Chapter], summary="获取所有章节")
async def list_chapters(project_id: str):
    """
    获取项目的所有章节
    
    **路径参数:**
    - project_id: 项目UUID
    
    **返回数据:**
    - 章节列表（按顺序排列）
    
    每个章节包含：
    - id: 章节ID
    - title: 标题
    - content: 内容
    - order: 顺序
    - word_count: 字数
    - created_at: 创建时间
    - updated_at: 更新时间
    """
    try:
        if not ProjectStorage.get_project(project_id):
            logger.warning(f"Project not found: {project_id}")
            raise HTTPException(status_code=404, detail="Project not found")
        
        logger.info(f"Listing chapters for project: {project_id}")
        chapters = ProjectStorage.get_chapters(project_id)
        return chapters
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error listing chapters: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/{chapter_id}", response_model=Chapter, summary="获取单个章节")
async def get_chapter(project_id: str, chapter_id: str):
    """
    获取指定章节的详细内容
    
    **路径参数:**
    - project_id: 项目UUID
    - chapter_id: 章节UUID
    
    **返回数据:**
    - 章节详细信息
    """
    try:
        chapter = ProjectStorage.get_chapter(project_id, chapter_id)
        if not chapter:
            logger.warning(f"Chapter not found: {chapter_id}")
            raise HTTPException(status_code=404, detail="Chapter not found")
        return chapter
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error getting chapter: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

@router.put("/{chapter_id}", summary="更新章节")
async def update_chapter(project_id: str, chapter_id: str, chapter: ChapterUpdate):
    """
    更新章节内容
    
    **路径参数:**
    - project_id: 项目UUID
    - chapter_id: 章节UUID
    
    **请求参数:**
    - title: 新标题（可选）
    - content: 新内容（可选）
    - order: 新顺序（可选）
    
    **返回数据:**
    ```json
    {"status": "updated"}
    ```
    """
    try:
        existing = ProjectStorage.get_chapter(project_id, chapter_id)
        if not existing:
            logger.warning(f"Chapter not found: {chapter_id}")
            raise HTTPException(status_code=404, detail="Chapter not found")
        
        logger.info(f"Updating chapter: {chapter_id}")
        updates = chapter.dict(exclude_unset=True)
        ProjectStorage.update_chapter(project_id, chapter_id, **updates)
        logger.info(f"Chapter updated: {chapter_id}")
        return {"status": "updated"}
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error updating chapter: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))
