from datetime import datetime

from pydantic import BaseModel, model_validator

from domain.event_exceptions_enums import EventExceptionType


class EventException(BaseModel):
    id: str
    user_id: str
    exception_type: EventExceptionType
    start_date: datetime
    end_date: datetime
    created_at: datetime
    updated_at: datetime

    @model_validator(mode='before')
    def check_dates(self):
        if self["start_date"] > self["end_date"]:
            raise ValueError("Start date must be lower than end date")
        return self