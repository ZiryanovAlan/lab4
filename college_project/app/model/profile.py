from typing import Optional
from sqlmodel import SQLModel, Field

class Profile(SQLModel, table=True):
    id_users: int = Field(default=None, primary_key=True)
    surname: Optional[str]
    name: Optional[str]
    patronymic: Optional[str]
    role_id: int = Field(foreign_key="profilerole.id_role",default=1)
    email: str = Field(max_length=30, unique=True)
    password: str = Field(max_length=30)