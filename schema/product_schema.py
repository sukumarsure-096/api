from typing import List, Optional
from pydantic import BaseModel, Field


class ProductResponse(BaseModel):
    id: int
    title: str
    description: Optional[str] = None
    category: Optional[str] = None
    price: float = Field(gt=0)  # Price must be greater than 0
    stock: Optional[int] = Field(default=None, ge=0)
    brand: Optional[str] = None
    tags: Optional[List[str]] = None
