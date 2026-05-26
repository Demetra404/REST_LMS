from rest_framework.serializers import ModelSerializer

from users.models import Payments, User


class PaymentsSerializer(ModelSerializer):


    class Meta:

        model = Payments
        fields = "__all__"


class UserSerializer(ModelSerializer):

    payments_set = PaymentsSerializer(many=True, read_only=True)

    class Meta:

        model = User
        fields = ("id", "email", "phone", "city", "avatar", "payments_set")

    def update(self, instance, validated_data):

        return super().update(instance, validated_data)


class UserHistoryPaymentsSerializer(ModelSerializer):

    payments_set = PaymentsSerializer(many=True, read_only=True)

    class Meta:

        model = User
        fields = ("id", "email", "phone", "city", "payments_set")