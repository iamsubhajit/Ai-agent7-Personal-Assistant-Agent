"""
Storage system for the AI Personal Assistant Agent.
"""

import json
import os
from datetime import datetime
from typing import List, Optional
from models import Task, Note, AssistantMemory, TaskStatus, TaskPriority


class StorageManager:
    """Manages data persistence using JSON files."""
    
    def __init__(self, data_dir: str = "data"):
        """Initialize storage manager with data directory."""
        self.data_dir = data_dir
        self.tasks_file = os.path.join(data_dir, "tasks.json")
        self.notes_file = os.path.join(data_dir, "notes.json")
        self.memory_file = os.path.join(data_dir, "memory.json")
        
        # Create data directory if it doesn't exist
        os.makedirs(data_dir, exist_ok=True)
        
        # Initialize files if they don't exist
        self._initialize_files()
    
    def _initialize_files(self):
        """Initialize JSON files if they don't exist."""
        if not os.path.exists(self.tasks_file):
            self._save_json(self.tasks_file, [])
        if not os.path.exists(self.notes_file):
            self._save_json(self.notes_file, [])
        if not os.path.exists(self.memory_file):
            memory = AssistantMemory()
            self._save_json(self.memory_file, memory.model_dump())
    
    def _load_json(self, file_path: str) -> dict:
        """Load JSON data from file."""
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                return json.load(f)
        except (FileNotFoundError, json.JSONDecodeError):
            return {}
    
    def _save_json(self, file_path: str, data: dict):
        """Save JSON data to file."""
        with open(file_path, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=2, ensure_ascii=False, default=str)
    
    # Task Management
    def save_task(self, task: Task) -> Task:
        """Save a task to storage."""
        tasks = self.load_tasks()
        
        # Check if task already exists (update) or add new
        existing_index = next((i for i, t in enumerate(tasks) if t.id == task.id), None)
        if existing_index is not None:
            tasks[existing_index] = task
        else:
            tasks.append(task)
        
        self._save_json(self.tasks_file, [task.model_dump() for task in tasks])
        return task
    
    def load_tasks(self) -> List[Task]:
        """Load all tasks from storage."""
        data = self._load_json(self.tasks_file)
        if isinstance(data, list):
            return [Task(**task_data) for task_data in data]
        return []
    
    def get_task(self, task_id: str) -> Optional[Task]:
        """Get a specific task by ID."""
        tasks = self.load_tasks()
        return next((task for task in tasks if task.id == task_id), None)
    
    def delete_task(self, task_id: str) -> bool:
        """Delete a task by ID."""
        tasks = self.load_tasks()
        original_count = len(tasks)
        tasks = [task for task in tasks if task.id != task_id]
        
        if len(tasks) < original_count:
            self._save_json(self.tasks_file, [task.model_dump() for task in tasks])
            return True
        return False
    
    def get_tasks_by_status(self, status: TaskStatus) -> List[Task]:
        """Get tasks filtered by status."""
        tasks = self.load_tasks()
        return [task for task in tasks if task.status == status]
    
    def get_tasks_by_priority(self, priority: TaskPriority) -> List[Task]:
        """Get tasks filtered by priority."""
        tasks = self.load_tasks()
        return [task for task in tasks if task.priority == priority]
    
    def get_overdue_tasks(self) -> List[Task]:
        """Get tasks that are overdue."""
        tasks = self.load_tasks()
        now = datetime.now()
        return [task for task in tasks if task.due_date and task.due_date < now and task.status != TaskStatus.COMPLETED]
    
    # Notes Management
    def save_note(self, note: Note) -> Note:
        """Save a note to storage."""
        notes = self.load_notes()
        
        # Check if note already exists (update) or add new
        existing_index = next((i for i, n in enumerate(notes) if n.id == note.id), None)
        if existing_index is not None:
            notes[existing_index] = note
        else:
            notes.append(note)
        
        self._save_json(self.notes_file, [note.model_dump() for note in notes])
        return note
    
    def load_notes(self) -> List[Note]:
        """Load all notes from storage."""
        data = self._load_json(self.notes_file)
        if isinstance(data, list):
            return [Note(**note_data) for note_data in data]
        return []
    
    def get_note(self, note_id: str) -> Optional[Note]:
        """Get a specific note by ID."""
        notes = self.load_notes()
        return next((note for note in notes if note.id == note_id), None)
    
    def delete_note(self, note_id: str) -> bool:
        """Delete a note by ID."""
        notes = self.load_notes()
        original_count = len(notes)
        notes = [note for note in notes if note.id != note_id]
        
        if len(notes) < original_count:
            self._save_json(self.notes_file, [note.model_dump() for note in notes])
            return True
        return False
    
    def search_notes(self, query: str) -> List[Note]:
        """Search notes by content, summary, or tags."""
        notes = self.load_notes()
        query_lower = query.lower()
        
        matching_notes = []
        for note in notes:
            if (query_lower in note.content.lower() or
                (note.summary and query_lower in note.summary.lower()) or
                any(query_lower in tag.lower() for tag in note.tags)):
                matching_notes.append(note)
        
        return matching_notes
    
    # Memory Management
    def update_memory(self, memory: AssistantMemory):
        """Update assistant memory."""
        memory.last_updated = datetime.now()
        self._save_json(self.memory_file, memory.model_dump())
    
    def load_memory(self) -> AssistantMemory:
        """Load assistant memory."""
        data = self._load_json(self.memory_file)
        return AssistantMemory(**data)
    
    def get_statistics(self) -> dict:
        """Get storage statistics."""
        tasks = self.load_tasks()
        notes = self.load_notes()
        
        task_stats = {
            'total': len(tasks),
            'completed': len([t for t in tasks if t.status == TaskStatus.COMPLETED]),
            'in_progress': len([t for t in tasks if t.status == TaskStatus.IN_PROGRESS]),
            'not_started': len([t for t in tasks if t.status == TaskStatus.NOT_STARTED]),
            'high_priority': len([t for t in tasks if t.priority == TaskPriority.HIGH]),
            'overdue': len(self.get_overdue_tasks())
        }
        
        note_stats = {
            'total': len(notes),
            'with_summary': len([n for n in notes if n.summary]),
            'with_action_items': len([n for n in notes if n.action_items])
        }
        
        return {
            'tasks': task_stats,
            'notes': note_stats,
            'last_updated': datetime.now().isoformat()
        }
