from app.model.subject import Subject
from sqlmodel import Session,text, select
import psycopg2
from app.db.database import engine

def add_subject(data:Subject)->str:
    """
    Добавление данных в профиль
    :return: сообщение о выполнении операции
    """
    try:
        with Session(engine) as session:
            session.add(data)
            session.commit()
            return {"message": "Добавление выполнено"}
    except psycopg2.Error:
        session.rollback()
        return {"message": "Добавление не выполнено"}


def update_subject(subject_id: int, subject_name: str)->str:
    """
    Изменение
    :param subject_id:
    :param subject_name:
    :return:
    """
    with Session(engine) as session:
        subject = session.exec(select(Subject).where(Subject.id_subject == subject_id)).first()
        if subject:
            subject.name_subject = subject_name
            session.add(subject)
            session.commit()
            return {"message": "Добавление выполнено"}

        return {"message": "Добавление не выполнено"}
