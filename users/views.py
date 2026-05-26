from django.shortcuts import render
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework import filters
from rest_framework.viewsets import ModelViewSet

from users.models import Payments, User
from users.serializers import PaymentsSerializer, UserHistoryPaymentsSerializer, UserSerializer


# Create your views here.

class PaymentViewSet(ModelViewSet):

    queryset = Payments.objects.all()
    serializer_class = PaymentsSerializer

    filter_backends = [DjangoFilterBackend, filters.OrderingFilter]
    filterset_fields = ['course_paid', 'lesson_paid', 'method_payment']
    ordering_fields = ['date_payment']
    # Сортировка по умолчанию (новые первыми)
    ordering = ['-date_payment']


class UserViewSet(ModelViewSet):

    queryset = User.objects.all()
    serializer_class = UserSerializer


class UserHistoryPaymentsViewSet(ModelViewSet):


    serializer_class = UserHistoryPaymentsSerializer

    def get_queryset(self):

        return User.objects.prefetch_related('payments_set')