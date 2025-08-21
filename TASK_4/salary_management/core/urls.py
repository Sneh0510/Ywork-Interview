from django.urls import path
from .views import (
    DepartmentCreateView, EmployeeCreateView, SetSalaryView, UpdateLeaveView, CalculateSalaryView
)

urlpatterns = [
    path("department/", DepartmentCreateView.as_view()),
    path("employee/", EmployeeCreateView.as_view()),
    path("employee/<int:id>/salary/", SetSalaryView.as_view()),
    path("leave/<int:id>/", UpdateLeaveView.as_view()),
    path("salary/calculate/", CalculateSalaryView.as_view()),
    # path("department/<uuid:dept_id>/high-earners/", HighEarnerInDeptView.as_view()),
    # path("high-earners/<str:month>/<str:year>/", HighEarnersInMonthView.as_view()), 
]
