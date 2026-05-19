from rest_framework import serializers

from app2.models.course_model import Course


class CreateCourseSerializer(serializers.ModelSerializer):
    class Meta:
        model = Course
        fields = ["course_name","course_code"]


class GetCourseSerializer(serializers.ModelSerializer):
    class Meta:
        model = Course
        fields = ["id","course_name","course_code"]


class UpdateCourseSerializer(serializers.ModelSerializer):

    class Meta:
        model = Course
        fields = ["course_name","course_code"]