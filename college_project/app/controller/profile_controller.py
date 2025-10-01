from app.model.profile import Profile
from sqlmodel import Session,text, select
import psycopg2
from app.db.database import engine


def add_profile(data:Profile)->str:
    """
    Добавление данных в профиль
    :return: сообщение о выполнении операции
    """
    try:
        with Session(engine) as session:
            sql = f"SELECT * FROM public.profile WHERE email = :param"
            result = session.execute(text(sql), {"param": data.email})
            user_row = result.first()
            if user_row:
                return {"message": "Пользователь с указанной почтой существует"}
            else:
                session.add(data)
                session.commit()
                return {"message": "Добавление выполнено"}
    except psycopg2.Error:
        session.rollback()
        return {"message": "Добавление не выполнено"}


def check_profile():
    with Session(engine) as session:
        sql = f"SELECT surname name public.profilerole.name_role FROM public.profile as p LEFT JOIN public.profilerole ON public.profile.id_role = public.profilerole.id"
        result = session.exec(text(sql))
        return result


def update_profile(id_user: int, n_surname: str = None, n_name: str = None, n_patronymic: str = None, n_role_id: int = None, n_email: str = None, n_password: str = None)->str:
    """
    Изменение
    :param id_user:
    :param n_surname:
    :param n_name:
    :param n_patronymic:
    :param n_role_id:
    :param n_email:
    :param n_password:
    :return:
    """
    with Session(engine) as session:
        profile = session.exec(select(Profile).where(Profile.id_users == id_user)).first()
        if profile:
            if n_surname:
                profile.surname = n_surname
            if n_name:
                profile.name = n_name
            if n_patronymic:
                profile.patronymic = n_patronymic
            if n_role_id:
                profile.role_id = n_role_id
            if n_email:
                profile.email = n_email
            if n_password:
                profile.password = n_password


            session.add(profile)
            session.commit()
            return {"message": "Добавление выполнено"}

        return {"message": "Добавление не выполнено"}