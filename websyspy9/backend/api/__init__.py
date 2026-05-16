from api.auth import router as auth
from api.users import router as users
from api.roles import router as roles
from api.permissions import router as permissions
from api.departments import router as departments
from api.menus import router as menus
from api.semesters import router as semesters
from api.teachers import router as teachers
from api.students import router as students
from api.classrooms import router as classrooms
from api.courses import router as courses
from api.templates import router as templates

__all__ = [
    "auth", "users", "roles", "permissions", "departments",
    "menus", "semesters", "teachers", "students", "classrooms",
    "courses", "templates"
]
