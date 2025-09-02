from datetime import datetime

from pydantic import BaseModel

from domain.event_exceptions_enums import EventExceptionType


class EventException(BaseModel):
    id: str
    user_id: str
    exception_type: EventExceptionType
    start_date: datetime
    end_date: datetime
    created_at: datetime
    updated_at: datetime