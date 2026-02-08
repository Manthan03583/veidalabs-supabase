from pydantic import BaseModel
from typing import List, Optional

class QueryRequest(BaseModel):
    query: str

class ResourceResponse(BaseModel):
    title: str
    type: str  # ppt or video [cite: 84]
    url: str

class JijiResponse(BaseModel):
    answer: str
    resources: List[ResourceResponse]