from datetime import datetime

from pydantic import BaseModel


class PointDeltaInstance(BaseModel):
    id: str
    user_id: str
    ref_task_instance_id: str
    delta_points: int
    created_at: datetime

    