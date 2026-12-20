"""A session-authenticated API for the same records as the HTML tracker."""

from rest_framework.authentication import SessionAuthentication
from rest_framework.exceptions import ValidationError
from rest_framework.filters import SearchFilter
from rest_framework.pagination import PageNumberPagination
from rest_framework.permissions import IsAuthenticated
from rest_framework.routers import SimpleRouter
from rest_framework.serializers import ModelSerializer
from rest_framework.viewsets import ModelViewSet

from .models import Application


class JobSerializer(ModelSerializer):
    class Meta:
        model = Application
        fields = ("id", "company", "role", "stage", "follow_up", "notes", "updated")
        read_only_fields = ("id", "updated")


class JobPages(PageNumberPagination):
    page_size = 20


class JobViewSet(ModelViewSet):
    """Manage your applications. Use ?stage=applied and ?search=python to filter."""

    serializer_class = JobSerializer
    authentication_classes = (SessionAuthentication,)
    permission_classes = (IsAuthenticated,)
    pagination_class = JobPages
    filter_backends = (SearchFilter,)
    search_fields = ("company", "role")

    def get_queryset(self):
        jobs = Application.objects.filter(owner=self.request.user)
        stage = self.request.query_params.get("stage")
        if self.action == "list" and stage:
            if stage not in Application.Stage.values:
                raise ValidationError({"stage": "Select a valid application stage."})
            jobs = jobs.filter(stage=stage)
        return jobs

    def perform_create(self, serializer):
        serializer.save(owner=self.request.user)


app_name = "api"
router = SimpleRouter()
router.register("jobs", JobViewSet, basename="job")
urlpatterns = router.urls
