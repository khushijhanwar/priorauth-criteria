from typing import Literal
from pydantic import BaseModel


class Criterion(BaseModel):
    id: str
    text: str
    kind: Literal["inclusion", "exclusion"]
    source_quote: str
    page: int | None = None
