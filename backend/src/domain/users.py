from datetime import datetime
from uuid import UUID

from pydantic import BaseModel


class User(BaseModel):
    id: str
    name: str
    email: str
    created_at: datetime
    updated_at: datetime