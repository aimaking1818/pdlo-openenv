from pydantic import BaseModel
from typing import List

class Observation(BaseModel):
    time: str
    energy: int
    tasks: List[str]
    focus: int

class Action(BaseModel):
    action: str
    duration: int
    break_taken: bool

class Reward(BaseModel):
    score: float
    feedback: str