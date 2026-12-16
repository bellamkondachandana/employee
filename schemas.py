from pydantic import BaseModel, Field

class StudentCreate(BaseModel):
    name: str
    html: int = Field(ge=0, le=100)
    css: int = Field(ge=0, le=100)
    javascript: int = Field(ge=0, le=100)
    python: int = Field(ge=0, le=100)
    react: int = Field(ge=0, le=100)