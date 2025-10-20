"""
Data models for the AI Personal Assistant Agent.
"""

from datetime import datetime
from enum import Enum
from typing import Optional, List
from pydantic import BaseModel, Field
import uuid


class TaskStatus(str, Enum):
    """Task status enumeration."""
    NOT_STARTED = "not_started"
    IN_PROGRESS = "in_progress"
    COMPLETED = "completed"


class TaskPriority(str, Enum):
    """Task priority enumeration."""
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"


class Task(BaseModel):
    """Task model with metadata."""
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    title: str
    description: Optional[str] = None
    status: TaskStatus = TaskStatus.NOT_STARTED
    priority: TaskPriority = TaskPriority.MEDIUM
    due_date: Optional[datetime] = None
    created_at: datetime = Field(default_factory=datetime.now)
    updated_at: datetime = Field(default_factory=datetime.now)
    tags: List[str] = Field(default_factory=list)

    def update(self, **kwargs):
        """Update task fields and set updated_at timestamp."""
        for key, value in kwargs.items():
            if hasattr(self, key):
                setattr(self, key, value)
        self.updated_at = datetime.now()


class Note(BaseModel):
    """Note model with AI analysis."""
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    content: str
    summary: Optional[str] = None
    tags: List[str] = Field(default_factory=list)
    action_items: List[str] = Field(default_factory=list)
    created_at: datetime = Field(default_factory=datetime.now)
    updated_at: datetime = Field(default_factory=datetime.now)
    related_task_ids: List[str] = Field(default_factory=list)

    def update_analysis(self, summary: str, tags: List[str], action_items: List[str]):
        """Update AI analysis of the note."""
        self.summary = summary
        self.tags = tags
        self.action_items = action_items
        self.updated_at = datetime.now()


class AssistantMemory(BaseModel):
    """Memory model for the assistant."""
    tasks: List[Task] = Field(default_factory=list)
    notes: List[Note] = Field(default_factory=list)
    last_updated: datetime = Field(default_factory=datetime.now)
