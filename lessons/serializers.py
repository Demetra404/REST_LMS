from rest_framework.fields import SerializerMethodField
from rest_framework.serializers import ModelSerializer

from lessons.models import Courses, Lessons


class CourseSerializer(ModelSerializer):

    class Meta:

        model = Courses
        fields = "__all__"


class LessonSerializer(ModelSerializer):

    class Meta:
        model = Lessons
        fields = "__all__"


class CourseDetailSerializer(ModelSerializer):

    lessons = LessonSerializer(source='lesson_set', many=True, read_only=True)
    count_lessons = SerializerMethodField()

    def get_count_lessons(self, course):

        return course.lesson_set.count()

    class Meta:

        model = Courses
        fields = ("name", "lessons", "count_lessons")