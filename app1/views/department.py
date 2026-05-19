from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status

from app1.models.department_model import Department
from app1.serializers.department import ( CreateDepartmentSerializer, GetDepartmentSerializer, 
                                         UpdateDepartmentSerializer)



@api_view(['GET'])
def get_departments(request):
    departments = Department.objects.all()
    serializer =GetDepartmentSerializer(departments, many=True)
    return Response(serializer.data)


@api_view(['GET'])
def get_department(request,id):
    try:
        department = Department.objects.get(id=id)
    except Department.DoesNotExist:
        return Response({"error": "Not found"}, status=404)    
    
    serializer = GetDepartmentSerializer(department)
    return Response(serializer.data)

@api_view(['POST'])
def create_department(request):
    serializer = CreateDepartmentSerializer(data=request.data)

    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=201)

    return Response(serializer.errors, status=400)

@api_view(['PATCH'])
def update_department(request,id):
    try:
        dept = Department.objects.get(id=id)
    except Department.DoesNotExist:
        return Response({"error": "Not found"}, status=404)

    serializer = UpdateDepartmentSerializer(dept, data=request.data, partial=True)

    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data)

    return Response(serializer.errors, status=400)

@api_view(['DELETE'])
def delete_department(request,id):
    try:
        dept =Department.objects.get(id=id)
    except Department.DoesNotExist:
        return Response({"error": "Not FOUND"}, status = 400)

    dept.delete()
    return Response({"msg": "Deleted successfully"}, status=204)