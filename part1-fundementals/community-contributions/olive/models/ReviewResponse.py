from pydantic import BaseModel
from enum import Enum

class ResponseType(str, Enum):
    COMPANY = "company reply"
    MODERATION = "moderator reply"
    BOT = "bot response"

class ReviewResponse(BaseModel):
    response: str
    response_type: ResponseType
    resolution_time: str
