from app.model.subject_teacher import Subject_teacher
from sqlmodel import Session,text, select
import psycopg2
from app.db.database import engine


def add_subject_teacher(data:Subject_teacher)->str:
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


def update_subject_teacher(subject_teacher_id: int, id_subject: int = None, teacher_id: int = None)->str:
    """
    Изменение
    :param subject_teacher_id:
    :param id_subject:
    :param teacher_id:
    :return:
    """
    with Session(engine) as session:
        subject = session.exec(select(Subject_teacher).where(Subject_teacher.id_subject_teacher == subject_teacher_id)).first()
        if subject:
            if id_subject:
                subject.name_subject = id_subject
            if teacher_id:
                subject.id_teacher = teacher_id
            session.add(subject)
            session.commit()
            return {"message": "Добавление выполнено"}

        return {"message": "Добавление не выполнено"}