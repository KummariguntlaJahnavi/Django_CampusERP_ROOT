from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status

from app1.models.student_model import Student
from app1.serializers.student import (CreateStudentSerializer, GetStudentSerializer, UpdateStudentSerializer)

@api_view(['GET'])
def get_students(request):
    students = Student.objects.all()
    
    serializer = GetStudentSerializer(students, many=True)
    return Response(serializer.data)

@api_view(['GET'])
def get_student(request,id):
    try:
        student=Student.objects.get(id=id)

    except Student.DoesNotExist:
        return Response({"error":"Student not found"}, status = 404)


    serializer = GetStudentSerializer(student)
    return Response(serializer.data)

@api_view(['POST'])
def create_student(request):

    serializer = CreateStudentSerializer(data=request.data)
    
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=201)

    return Response(serializer.errors, status=400)


@api_view(['PATCH'])
def update_student(request, id):

    try:
        student = Student.objects.get(id=id)
    except Student.DoesNotExist:
        return Response({"error": "Student not found"}, status=404)

    serializer = UpdateStudentSerializer(student,data=request.data,partial=True)

    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data)

    return Response(serializer.errors,status=400)

@api_view(['DELETE'])
def delete_student(request, id):

    try:
        student = Student.objects.get(id=id)

    except Student.DoesNotExist:

        return Response({"error": "Student not found"},status=404)

    student.delete()

    return Response({"msg": "Deleted successfully"},status=204)