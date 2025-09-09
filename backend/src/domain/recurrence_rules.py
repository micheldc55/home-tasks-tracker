from datetime import datetime

from pydantic import BaseModel, model_validator

from .recurrence_rules_enums import RecurrenceRuleFrequency


class RecurrenceRule(BaseModel):
    id: str
    kind: RecurrenceRuleFrequency
    description: str
    created_at: datetime
    start_date: datetime
    valid_until: datetime
    
    @model_validator(mode='before')
    def check_dates(self):
        if self["valid_until"] < self["start_date"]:
            raise ValueError("Valid until must be greater than created at")
        return self
    
    @classmethod
    def daily(cls, id: str, description: str, created_at: datetime, start_date: datetime, valid_until: datetime) -> 'RecurrenceRule':
        """Create a daily recurrence rule with kind automatically set to DAILY"""
        return cls(
            id=id,
            kind=RecurrenceRuleFrequency.DAILY,
            description=description,
            created_at=created_at,
            start_date=start_date,
            valid_until=valid_until
        )