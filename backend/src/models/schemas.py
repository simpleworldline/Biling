from pydantic import BaseModel, Field
from typing import Optional, List, Dict, Any
from datetime import datetime

# Project Models
class ProjectCreate(BaseModel):
    title: str
    description: Optional[str] = None
    genre: Optional[str] = None

class ProjectUpdate(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    genre: Optional[str] = None

class Project(BaseModel):
    id: str
    title: str
    description: Optional[str] = None
    genre: Optional[str] = None
    created_at: datetime
    updated_at: datetime
    word_count: int = 0

# Chapter Models
class ChapterCreate(BaseModel):
    title: str
    content: str
    order: int

class ChapterUpdate(BaseModel):
    title: Optional[str] = None
    content: Optional[str] = None
    order: Optional[int] = None

class Chapter(BaseModel):
    id: str
    project_id: str
    title: str
    content: str
    order: int
    created_at: datetime
    updated_at: datetime
    word_count: int

# Outline Models
class OutlineNode(BaseModel):
    stage: str  # 【起】【承】【转】【合】
    content: str
    details: Optional[List[str]] = None

class OutlineCreate(BaseModel):
    hook: str
    genre: str
    ending: Optional[str] = None

class Outline(BaseModel):
    id: str
    project_id: str
    nodes: List[OutlineNode]
    created_at: datetime
    updated_at: datetime

# Character Models
class CharacterCreate(BaseModel):
    name: str
    description: Optional[str] = None

class Character(BaseModel):
    id: str
    project_id: str
    name: str
    description: Optional[str] = None
    appearance: Optional[str] = None
    personality: Optional[str] = None
    skills: Optional[List[str]] = None
    favorability: Optional[Dict[str, float]] = None
    important_events: Optional[List[str]] = None
    created_at: datetime
    updated_at: datetime

# Worldbuilding Models
class WorldSetting(BaseModel):
    id: str
    project_id: str
    category: str  # 地理/势力/货币/战力等级/时间线等
    content: str
    created_at: datetime
    updated_at: datetime

# Foreshadowing/Clue Models
class Foreshadowing(BaseModel):
    id: str
    project_id: str
    foreshadow_id: str  # 伏笔#001
    chapter_id: str
    description: str
    resolved: bool = False
    resolved_in_chapter: Optional[str] = None
    created_at: datetime
    updated_at: datetime

# AI Generation Requests
class OutlineGenerationRequest(BaseModel):
    hook: str
    genre: str
    ending: Optional[str] = None

class ChapterGenerationRequest(BaseModel):
    chapter_title: str
    scene_description: str
    characters: List[str]
    emotional_goal: str
    previous_context: Optional[str] = None

class StyleAlignmentRequest(BaseModel):
    text: str
    style_option: str  # "conservative" 或 "aggressive"

class TextOptimizationRequest(BaseModel):
    text: str
    optimization_type: str  # "correct", "optimize", "style"
    style_hint: Optional[str] = None

# AI Responses
class AIResponse(BaseModel):
    content: str
    suggestions: Optional[List[str]] = None

class ConsistencyReport(BaseModel):
    has_errors: bool
    errors: List[Dict[str, Any]]
    warnings: List[Dict[str, Any]]

class TextSuggestion(BaseModel):
    original: str
    suggestions: List[Dict[str, str]]  # {type: "conservative"/"aggressive", content: "..."}
