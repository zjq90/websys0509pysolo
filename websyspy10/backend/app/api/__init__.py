
from app.api.auth import router as auth_router
from app.api.students import router as students_router
from app.api.users import router as users_router
from app.api.operation_logs import router as operation_logs_router

auth = auth_router
students = students_router
users = users_router
operation_logs = operation_logs_router
