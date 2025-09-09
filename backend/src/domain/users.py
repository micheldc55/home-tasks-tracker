from datetime import datetime

from pydantic import BaseModel, model_validator


class User(BaseModel):
    id: str
    name: str
    email: str
    created_at: datetime
    updated_at: datetime

    @model_validator(mode='before')
    def check_dates(self):
        if self["created_at"] > self["updated_at"]:
            raise ValueError("Created at must be lower than updated at")
        return self
    
    