from rest_framework.generics import CreateAPIView, DestroyAPIView, ListAPIView, RetrieveAPIView, UpdateAPIView
from rest_framework.viewsets import ModelViewSet

from lessons.models import Courses, Lessons
from lessons.serializers import CourseDetailSerializer, CourseSerializer, LessonSerializer

# Create your views here.

class CourseViewSet(ModelViewSet):

    queryset = Courses.objects.all()
    def get_serializer_class(self):
        if self.action == "retrieve":
            return CourseDetailSerializer
        return CourseSerializer


class LessonCreateApiView(CreateAPIView):

    queryset = Lessons.objects.all()
    serializer_class = LessonSerializer


class LessonListApiView(ListAPIView):

    queryset = Lessons.objects.all()
    serializer_class = LessonSerializer


class LessonRetrieveApiView(RetrieveAPIView):

    queryset = Lessons.objects.all()
    serializer_class = LessonSerializer


class LessonUpdateApiView(UpdateAPIView):

    queryset = Lessons.objects.all()
    serializer_class = LessonSerializer


class LessonDestroyApiView(DestroyAPIView):

    queryset = Lessons.objects.all()
    serializer_class = LessonSerializer