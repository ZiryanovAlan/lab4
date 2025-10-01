from app.model.profile_role import ProfileRole
from sqlmodel import Session, select
import psycopg2
from app.db.database import engine

def add_role(data:ProfileRole)-> str:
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


def update_role(role_id: int, role_name: str)->str:
    """
    Изменение
    :param role_id:
    :param role_name:
    :return:
    """
    with Session(engine) as session:
        profilerole = session.exec(select(ProfileRole).where(ProfileRole.id_role == role_id)).first()
        if profilerole:
            profilerole.name_role = role_name
            session.add(profilerole)
            session.commit()
            return {"message": "Добавление выполнено"}

        return {"message": "Добавление не выполнено"}