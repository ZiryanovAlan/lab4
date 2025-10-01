from db.database import init_db
from app.model.profile import Profile
from app.controller.profile_controller import add_profile, update_profile
from app.model.profile_role import ProfileRole
from  app.controller.profile_role_controller import add_role, update_role
from app.model.subject import Subject
from app.controller.subject_controller import add_subject, update_subject
from app.model.subject_teacher import Subject_teacher
from app.controller.subject_teacher_controller import add_subject_teacher, update_subject_teacher
init_db()
p = Subject(name_subject="Русский")
print(add_subject(p))
