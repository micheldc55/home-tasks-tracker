from ssl import create_default_context
from token import OP
from typing import Optional, List

from datetime import datetime

from pydantic import BaseModel


class Task(BaseModel):
    id: str
    title: str
    description: str
    points: int
    created_at: datetime
    last_updated_at: datetime
    is_active: bool
    is_completed: bool
    recurrence: Optional[str] = None
    spawns: Optional[List[str]] = None


class TaskInstance(BaseModel):
    id: str
    task_id: str
    created_at: datetime
    assignee_id: str
    status: str

