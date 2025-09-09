import uuid
from datetime import datetime
from typing import Optional, List

from pydantic import BaseModel

from .recurrence_rules import RecurrenceRule


class TaskInstance(BaseModel):
    id: str
    task_id: str
    created_at: datetime
    assignee_id: str
    status: str


class Task(BaseModel):
    id: str
    title: str
    description: str
    points: int
    created_at: datetime
    last_updated_at: datetime
    is_active: bool
    is_completed: bool
    recurrence: Optional[RecurrenceRule] = None
    spawns: Optional[List[TaskInstance]] = None


    def create_instance(self, assignee_id: str, created_date: Optional[datetime]) -> TaskInstance:
        if created_date is None:
            created_date = datetime.now()
        
        return TaskInstance(
            id=str(uuid.uuid4()),
            task_id=self.id,
            created_at=created_date,
            assignee_id=assignee_id,
            status="pending",
        )

