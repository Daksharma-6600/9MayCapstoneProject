from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime

class ExpenseSchema(BaseModel):
    title: str = Field(..., min_length=1, json_schema_extra={"example": "Coffee"})
    amount: float = Field(..., gt=0, json_schema_extra={"example": 15.5})
    category: str = Field(..., json_schema_extra={"example": "Food"})
    date: datetime = Field(default_factory=datetime.now)

class UpdateExpenseSchema(BaseModel):
    title: Optional[str] = None
    amount: Optional[float] = None
    category: Optional[str] = None