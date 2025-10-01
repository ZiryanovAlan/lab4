from typing import Optional
from sqlmodel import SQLModel, Field

class Subject_teacher(SQLModel, table=True):
    id_subject_teacher: int = Field(default=None, primary_key=True)
    subject_id: int = Field(foreign_key="subject.id_subject")
    id_teacher: int = Field(foreign_key="profile.id_users")