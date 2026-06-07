import json
from pathlib import Path
from datetime import datetime
from typing import Any, Dict, List, Optional
import uuid

from src.config import get_project_dir, get_project_file

class ProjectStorage:
    """Local file-based project storage"""
    
    @staticmethod
    def _get_metadata_file(project_id: str) -> Path:
        return get_project_file(project_id, "metadata.json")
    
    @staticmethod
    def _get_chapters_file(project_id: str) -> Path:
        return get_project_file(project_id, "chapters.json")
    
    @staticmethod
    def _get_outline_file(project_id: str) -> Path:
        return get_project_file(project_id, "outline.json")
    
    @staticmethod
    def _get_characters_file(project_id: str) -> Path:
        return get_project_file(project_id, "characters.json")
    
    @staticmethod
    def _get_worldsettings_file(project_id: str) -> Path:
        return get_project_file(project_id, "world_settings.json")
    
    @staticmethod
    def _get_foreshadowing_file(project_id: str) -> Path:
        return get_project_file(project_id, "foreshadowing.json")
    
    @staticmethod
    def _read_json(file_path: Path) -> Dict[str, Any]:
        """Read JSON file, return empty dict if not exists"""
        if not file_path.exists():
            return {}
        with open(file_path, 'r', encoding='utf-8') as f:
            return json.load(f)
    
    @staticmethod
    def _write_json(file_path: Path, data: Dict[str, Any]) -> None:
        """Write JSON file"""
        with open(file_path, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
    
    # Project methods
    @staticmethod
    def create_project(title: str, description: str = "", genre: str = "") -> str:
        """Create a new project, return project_id"""
        project_id = str(uuid.uuid4())
        get_project_dir(project_id)  # Create directory
        
        metadata = {
            "id": project_id,
            "title": title,
            "description": description,
            "genre": genre,
            "created_at": datetime.now().isoformat(),
            "updated_at": datetime.now().isoformat(),
            "word_count": 0
        }
        
        ProjectStorage._write_json(
            ProjectStorage._get_metadata_file(project_id),
            metadata
        )
        
        return project_id
    
    @staticmethod
    def get_project(project_id: str) -> Optional[Dict[str, Any]]:
        """Get project metadata"""
        file_path = ProjectStorage._get_metadata_file(project_id)
        if not file_path.exists():
            return None
        return ProjectStorage._read_json(file_path)
    
    @staticmethod
    def update_project(project_id: str, **kwargs) -> None:
        """Update project metadata"""
        project = ProjectStorage.get_project(project_id)
        if project:
            project.update(kwargs)
            project["updated_at"] = datetime.now().isoformat()
            ProjectStorage._write_json(
                ProjectStorage._get_metadata_file(project_id),
                project
            )
    
    # Chapter methods
    @staticmethod
    def add_chapter(project_id: str, title: str, content: str, order: int) -> str:
        """Add a new chapter"""
        chapter_id = str(uuid.uuid4())
        chapters = ProjectStorage._read_json(ProjectStorage._get_chapters_file(project_id))
        
        chapter = {
            "id": chapter_id,
            "project_id": project_id,
            "title": title,
            "content": content,
            "order": order,
            "created_at": datetime.now().isoformat(),
            "updated_at": datetime.now().isoformat(),
            "word_count": len(content)
        }
        
        chapters[chapter_id] = chapter
        ProjectStorage._write_json(ProjectStorage._get_chapters_file(project_id), chapters)
        
        # Update project word count
        all_chapters = list(chapters.values())
        total_words = sum(ch.get("word_count", 0) for ch in all_chapters)
        ProjectStorage.update_project(project_id, word_count=total_words)
        
        return chapter_id
    
    @staticmethod
    def get_chapters(project_id: str) -> List[Dict[str, Any]]:
        """Get all chapters sorted by order"""
        chapters = ProjectStorage._read_json(ProjectStorage._get_chapters_file(project_id))
        return sorted(chapters.values(), key=lambda x: x.get("order", 0))
    
    @staticmethod
    def get_chapter(project_id: str, chapter_id: str) -> Optional[Dict[str, Any]]:
        """Get a specific chapter"""
        chapters = ProjectStorage._read_json(ProjectStorage._get_chapters_file(project_id))
        return chapters.get(chapter_id)
    
    @staticmethod
    def update_chapter(project_id: str, chapter_id: str, **kwargs) -> None:
        """Update chapter"""
        chapters = ProjectStorage._read_json(ProjectStorage._get_chapters_file(project_id))
        if chapter_id in chapters:
            chapters[chapter_id].update(kwargs)
            chapters[chapter_id]["updated_at"] = datetime.now().isoformat()
            if "content" in kwargs:
                chapters[chapter_id]["word_count"] = len(kwargs["content"])
            ProjectStorage._write_json(ProjectStorage._get_chapters_file(project_id), chapters)
            
            # Update project word count
            all_chapters = list(chapters.values())
            total_words = sum(ch.get("word_count", 0) for ch in all_chapters)
            ProjectStorage.update_project(project_id, word_count=total_words)
    
    # Outline methods
    @staticmethod
    def save_outline(project_id: str, nodes: List[Dict[str, Any]]) -> str:
        """Save or update outline"""
        outline_id = str(uuid.uuid4())
        outline = {
            "id": outline_id,
            "project_id": project_id,
            "nodes": nodes,
            "created_at": datetime.now().isoformat(),
            "updated_at": datetime.now().isoformat()
        }
        
        ProjectStorage._write_json(
            ProjectStorage._get_outline_file(project_id),
            outline
        )
        return outline_id
    
    @staticmethod
    def get_outline(project_id: str) -> Optional[Dict[str, Any]]:
        """Get project outline"""
        return ProjectStorage._read_json(ProjectStorage._get_outline_file(project_id))
    
    # Character methods
    @staticmethod
    def add_character(project_id: str, name: str, description: str = "") -> str:
        """Add a new character"""
        char_id = str(uuid.uuid4())
        characters = ProjectStorage._read_json(ProjectStorage._get_characters_file(project_id))
        
        character = {
            "id": char_id,
            "project_id": project_id,
            "name": name,
            "description": description,
            "appearance": None,
            "personality": None,
            "skills": [],
            "favorability": {},
            "important_events": [],
            "created_at": datetime.now().isoformat(),
            "updated_at": datetime.now().isoformat()
        }
        
        characters[char_id] = character
        ProjectStorage._write_json(ProjectStorage._get_characters_file(project_id), characters)
        return char_id
    
    @staticmethod
    def get_characters(project_id: str) -> List[Dict[str, Any]]:
        """Get all characters"""
        characters = ProjectStorage._read_json(ProjectStorage._get_characters_file(project_id))
        return list(characters.values())
    
    @staticmethod
    def update_character(project_id: str, char_id: str, **kwargs) -> None:
        """Update character"""
        characters = ProjectStorage._read_json(ProjectStorage._get_characters_file(project_id))
        if char_id in characters:
            characters[char_id].update(kwargs)
            characters[char_id]["updated_at"] = datetime.now().isoformat()
            ProjectStorage._write_json(ProjectStorage._get_characters_file(project_id), characters)
