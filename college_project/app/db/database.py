from sqlmodel import SQLModel, create_engine
import os
from dotenv import load_dotenv
from app.model.profile_role import ProfileRole
from app.model.profile import Profile
from app.model.subject import Subject
from app.model.subject_teacher import Subject_teacher

load_dotenv() # Загружаем переменные окружения из .env
DATABASE_URL = os.getenv("DATABASE_URL")

engine = create_engine(DATABASE_URL, echo=True)

def init_db():
    print(DATABASE_URL)
    SQLModel.metadata.create_all(engine)