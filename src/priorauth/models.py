from typing import Literal
from pydantic import BaseModel


class Criterion(BaseModel):
    id: str
    text: str
    kind: Literal["inclusion", "exclusion"]
    source_quote: str
    page: int | None = None


class Group(BaseModel):
    id: str
    logic: Literal["all", "any"]
    criteria: list[Criterion]


class Policy(BaseModel):
    policy_id: str
    title: str
    groups: list[Group]
    exclusions: list[Criterion]
