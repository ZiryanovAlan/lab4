from typing import Optional
from sqlmodel import SQLModel, Field

class Subject(SQLModel, table=True):
    id_subject: int = Field(default=None, primary_key=True)
    name_subject: str