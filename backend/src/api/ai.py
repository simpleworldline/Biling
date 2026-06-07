import logging
from fastapi import APIRouter, HTTPException, Query
from typing import Optional

from src.models.schemas import (
    OutlineGenerationRequest, ChapterGenerationRequest,
    TextOptimizationRequest, AIResponse
)
from src.services.ai_service import AIService

logger = logging.getLogger(__name__)
router = APIRouter(prefix="/ai", tags=["AI功能"])
ai_service = AIService()

@router.post("/outline/generate", response_model=AIResponse, summary="生成大纲")
async def generate_outline(request: OutlineGenerationRequest):
    """
    生成网文大纲
    
    根据核心灵感、流派和预期结局，生成【起】【承】【转】【合】四阶段的完整大纲。
    
    **请求参数:**
    - hook: 核心灵感（必需）
    - genre: 创作流派（必需）
    - ending: 预期结局（可选）
    
    **返回数据:**
    - content: 生成的大纲文本
    - suggestions: 相关建议列表
    """
    try:
        if not request.hook.strip():
            raise HTTPException(status_code=400, detail="Hook cannot be empty")
        
        logger.info(f"Generating outline: {request.hook[:50]}...")
        content = await ai_service.generate_outline(
            hook=request.hook,
            genre=request.genre,
            ending=request.ending
        )
        return AIResponse(content=content)
    except ValueError as e:
        logger.warning(f"Validation error: {str(e)}")
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        logger.error(f"Error generating outline: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Failed to generate outline: {str(e)}")

@router.post("/chapter/generate", response_model=AIResponse, summary="生成章节")
async def generate_chapter(request: ChapterGenerationRequest):
    """
    生成网文章节
    
    根据场景描述、出场人物和情感目标，生成 800-2000字的完整章节内容。
    
    **请求参数:**
    - chapter_title: 章节标题（必需）
    - scene_description: 场景描述（必需）
    - characters: 出场人物列表（必需）
    - emotional_goal: 情感目标（必需）
    - previous_context: 前文背景（可选）
    
    **返回数据:**
    - content: 生成的章节内容
    - suggestions: 相关建议
    """
    try:
        if not request.chapter_title.strip():
            raise HTTPException(status_code=400, detail="Chapter title cannot be empty")
        if not request.scene_description.strip():
            raise HTTPException(status_code=400, detail="Scene description cannot be empty")
        
        logger.info(f"Generating chapter: {request.chapter_title}")
        content = await ai_service.generate_chapter(
            title=request.chapter_title,
            scene_desc=request.scene_description,
            characters=request.characters,
            emotional_goal=request.emotional_goal,
            previous_context=request.previous_context
        )
        return AIResponse(content=content)
    except ValueError as e:
        logger.warning(f"Validation error: {str(e)}")
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        logger.error(f"Error generating chapter: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Failed to generate chapter: {str(e)}")

@router.post("/text/optimize", summary="文本优化")
async def optimize_text(request: TextOptimizationRequest):
    """
    优化文本
    
    支持三种优化类型：
    - correct: 纠错（修正错别字、语病）
    - optimize: 文笔优化（增强画面感和逻辑流畅度）
    - style: 风格调整（调整为特定风格）
    
    **请求参数:**
    - text: 要优化的文本（必需）
    - optimization_type: 优化类型（必需）
    - style_hint: 目标风格（可选）
    
    **返回数据:**
    - original: 原文本
    - optimized: 优化后的文本
    - type: 优化类型
    """
    try:
        if not request.text.strip():
            raise HTTPException(status_code=400, detail="Text cannot be empty")
        
        logger.info(f"Optimizing text ({request.optimization_type})")
        result = await ai_service.optimize_text(
            text=request.text,
            optimization_type=request.optimization_type,
            style_hint=request.style_hint
        )
        return result
    except ValueError as e:
        logger.warning(f"Validation error: {str(e)}")
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        logger.error(f"Error optimizing text: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Failed to optimize text: {str(e)}")

@router.post("/check-consistency", summary="一致性检查")
async def check_consistency(
    project_id: str = Query(..., description="项目ID"),
    chapter_content: str = Query(..., description="章节内容"),
    characters: list = Query([], description="人物设定列表"),
    world_settings: list = Query([], description="世界观设定列表"),
    previous_chapters: Optional[list] = Query(None, description="前文内容")
):
    """
    检查内容一致性
    
    检测以下问题：
    - 死掉的角色是否复活
    - 距离/能力是否超纲
    - 战力值是否崩坏
    - 时间线是否有跳跃
    - 角色外貌/性格是否突变
    
    **请求参数:**
    - project_id: 项目ID（必需）
    - chapter_content: 章节内容（必需）
    - characters: 人物设定（可选）
    - world_settings: 世界观设定（可选）
    - previous_chapters: 前文内容（可选）
    
    **返回数据:**
    - report: 检查报告文本
    """
    try:
        if not chapter_content.strip():
            raise HTTPException(status_code=400, detail="Chapter content cannot be empty")
        
        logger.info(f"Checking consistency for project: {project_id}")
        result = await ai_service.check_consistency(
            chapter_content=chapter_content,
            characters=characters,
            world_settings=world_settings,
            previous_chapters=previous_chapters
        )
        return result
    except Exception as e:
        logger.error(f"Error checking consistency: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Failed to check consistency: {str(e)}")

@router.post("/inspiration-branches", summary="灵感推演")
async def generate_branches(
    stuck_content: str = Query(..., description="卡住的情节"),
    characters: list = Query([], description="相关人物"),
    previous_context: str = Query("", description="前文背景")
):
    """
    生成灵感分支
    
    为卡住的情节提供 3 个不同风格的后续走向：
    1. 爽文打脸流
    2. 悬疑反转流
    3. 情感爆发流
    
    **请求参数:**
    - stuck_content: 卡住的情节内容（必需）
    - characters: 相关人物设定（可选）
    - previous_context: 前文背景（可选）
    
    **返回数据:**
    - branches: 三个剧情分支的详细建议
    """
    try:
        if not stuck_content.strip():
            raise HTTPException(status_code=400, detail="Stuck content cannot be empty")
        
        logger.info("Generating inspiration branches")
        result = await ai_service.generate_inspiration_branches(
            stuck_content=stuck_content,
            characters=characters,
            previous_context=previous_context
        )
        return result
    except Exception as e:
        logger.error(f"Error generating branches: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Failed to generate branches: {str(e)}")
