from rest_framework import generics, status
from rest_framework.response import Response
from django.db.models import F
from .models import Department, Employee, leaveApplication
from .serializers import DepartmentSerializer, EmployeeSerializer, LeaveApplicationSerializer
from rest_framework.views import APIView

# Create department view
class DepartmentCreateView(generics.CreateAPIView):
    queryset = Department.objects.all()
    serializer_class = DepartmentSerializer
    
# Create employee view
class EmployeeCreateView(generics.CreateAPIView):
    queryset = Employee.objects.all()
    serializer_class = EmployeeSerializer    

# set base salary
class SetSalaryView(APIView):
    def post(self, request, id):
        try:
            emp = Employee.objects.get(id=id)
            new_salary = request.data.get("baseSalary")

            if new_salary is None:
                return Response({"error": "baseSalary is required"}, status=400)

            emp.baseSalary = new_salary
            emp.save()
            return Response(
                {"message": f"Salary updated to {new_salary} for {emp.name}"},
                status=200
            )

        except Employee.DoesNotExist:
            return Response({"error": "Employee not found"}, status=404)

    
# update leave count 
class UpdateLeaveView(generics.UpdateAPIView):
    queryset = leaveApplication.objects.all()
    serializer_class = LeaveApplicationSerializer
    lookup_field = "id"
    
# calculate payable salary 
class CalculateSalaryView(APIView):
    def post(self, request):
        emp_id = request.data.get("employeeId")
        month = request.data.get("month")
        year = request.data.get("year")

        try:
            emp = Employee.objects.get(id =emp_id)
            leave = leaveApplication.objects.get(employee = emp, month = month, year = year)
            deduction = leave.leaves * (emp.baseSalary / 25)
            payable = emp.baseSalary - deduction
            return Response({"employee": emp.name, "payable_salary": payable})
        
        except Exception as e:
            return Response({"error": str(e)}, status=400)
        
# high earners in department
# class HighEarnerInDeptView(APIView):
    
# # high earners in specific month
# class HighEarnersInMonthView(APIView):
        