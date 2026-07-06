

from pydantic import BaseModel, EmailStr, Field


class CreateUser(BaseModel):
    name : str = Field(..., min_length=5, max_length=23)
    email:EmailStr
