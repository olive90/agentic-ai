from pydantic import BaseModel
from enum import Enum

class Result(str, Enum):
    HELPFUL = "helpful"
    POLITE = "polite"
    ONPOINT = "on-point"

class Quality(str, Enum):
    HIGH = 'high'
    LOW = 'low'
    MEDIUM = 'medium'

class EvaluateResponse(BaseModel):
    evaluation_result: Result
    quality: Quality