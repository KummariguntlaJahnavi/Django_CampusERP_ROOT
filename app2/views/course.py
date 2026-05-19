from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status


from app2.models.course_model import Course
from app2.serializers.course import (CreateCourseSerializer, GetCourseSerializer,UpdateCourseSerializer )


@api_view(['GET'])
def get_courses(request):
    courses = Course.objects.all()

    serializer = GetCourseSerializer(courses,many=True)
    return Response(serializer.data)


@api_view(['GET'])
def get_course(request,id):
    try:
        course = Course.objects.get(id=id)
    except Course.DoesNotExist:
        return Response({"error":"Course Not Found"}, status = 404)
    
    serializer = GetCourseSerializer(course)
    return Response(serializer.data)

@api_view(['POST'])
def create_course(request):
    serializer = CreateCourseSerializer(data=request.data)

    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=201)

    return Response(serializer.errors, status=400)


@api_view(['PATCH'])
def update_course(request,id):
    
    try:
        course = Course.object.get(id=id)
    except Course.DoesNotExist:
        return Response({"error":"Course Not Found"}, status = 404)    
    
    serializer = UpdateCourseSerializer(course,data=request.data, patial=True)


    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data)

    return Response(serializer.errors,status=400)

@api_view(['DELETE'])
def delete_course(request):
    try:
        course = Course.object.get(id=id)
    except Course.DoesNotExist:
        return Response({"error":"Course Not Found"},status = 404)


    course.delete()
    return Response({"msg":"Deleted successfully"}, status =202)





