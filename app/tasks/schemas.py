from pydantic import (
    BaseModel,
    ConfigDict,
    Field,
    field_validator
)

from datetime import datetime, timezone

class TaskCreate(BaseModel):

    model_config = ConfigDict(
        extra="forbid",
        str_strip_whitespace=True
    )

    title:str = Field(
        min_length=1,
        max_length=150
    )
    
    description:str = Field(
        default=None,
        max_length=2000
    )

    status:str  = Field(
        default="Pending",
        max_lengh=20
    )
    priority: str = Field(
        default="Medium",
        max_length=10

    )

class TaskUpdate(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
        str_strip_whitespace=True
    )

    title:str = Field(
        min_length=1,
        max_length=150
    )
    
    description:str = Field(
        default=None,
        max_length=2000
    )

    
    
class TaskResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    
    id: int
    user_id: int
    title: str
    description: str
    status: str
    priority: str
    created_at: datetime
    updated_at: datetime
