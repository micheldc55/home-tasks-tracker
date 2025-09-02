from datetime import datetime

from pydantic import BaseModel


class AuthCredentials(BaseModel):
    user_id: str
    username: str
    password_hash: str


class SessionToken(BaseModel):
    user_id: str
    token: str
    expires_at: datetime