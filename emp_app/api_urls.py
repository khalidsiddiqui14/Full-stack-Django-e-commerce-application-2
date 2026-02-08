from rest_framework.routers import DefaultRouter
from .api_views import EmployeeAPIView, DepartmentAPIView, RoleAPIView

router = DefaultRouter()
router.register('employees', EmployeeAPIView)
router.register('departments', DepartmentAPIView)
router.register('roles', RoleAPIView)

urlpatterns = router.urls