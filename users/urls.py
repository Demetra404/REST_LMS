from rest_framework.routers import DefaultRouter

from users.apps import UsersConfig
from users.views import PaymentViewSet, UserViewSet

app_name = UsersConfig.name

router = DefaultRouter()


router.register("payments", PaymentViewSet, basename="payments")


router.register("", UserViewSet, basename="users")

urlpatterns = router.urls