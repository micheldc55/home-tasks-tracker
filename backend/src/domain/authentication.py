from datetime import datetime
from typing import Optional

from pydantic import BaseModel


class AuthCredentials(BaseModel):
    user_id: str
    username: str
    password_hash: str


class SessionToken(BaseModel):
    user_id: str
    token: str
    expires_at: datetime

    def is_valid(self, ref_date: Optional[datetime] = None) -> bool:
        if ref_date is None:
            ref_date = datetime.now()
        return ref_date < self.expires_at

    def is_expired(self, ref_date: Optional[datetime] = None) -> bool:
        if ref_date is None:
            ref_date = datetime.now()
        
        return ref_date >= self.expires_at
    