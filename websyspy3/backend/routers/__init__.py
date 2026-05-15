from .auth import router as auth_router
from .department import router as department_router
from .student import router as student_router
from .training_program import router as training_program_router
from .personal_plan import router as personal_plan_router
from .course import router as course_router
from .grade import router as grade_router
from .thesis import router as thesis_router
from .joint_training import router as joint_training_router
from .evaluation import router as evaluation_router

router = auth_router
router = department_router
router = student_router
router = training_program_router
router = personal_plan_router
router = course_router
router = grade_router
router = thesis_router
router = joint_training_router
router = evaluation_router
