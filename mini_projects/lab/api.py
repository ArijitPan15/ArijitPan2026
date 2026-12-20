"""Create and replay private experiment records through Django REST Framework."""

from django.core.exceptions import ValidationError as DjangoValidationError
from django.utils.decorators import method_decorator
from django.views.decorators.cache import never_cache
from rest_framework import mixins, serializers
from rest_framework.authentication import SessionAuthentication
from rest_framework.decorators import action
from rest_framework.pagination import PageNumberPagination
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.routers import SimpleRouter
from rest_framework.viewsets import GenericViewSet

from .catalog import TOOLS, evaluate
from .forms import SearchForm
from .models import Entry


class ExperimentSerializer(serializers.ModelSerializer):
    tool = serializers.ChoiceField(choices=[(k, v.name) for k, v in TOOLS.items()])

    class Meta:
        model = Entry
        fields = ("id", "tool", "title", "notes", "inputs", "summary", "created")
        read_only_fields = ("id", "summary", "created")

    def validate(self, data):
        raw = data.pop("inputs")
        fields = TOOLS[data["tool"]].base_fields
        if not isinstance(raw, dict) or set(raw) - set(fields):
            raise serializers.ValidationError(
                {
                    "inputs": "Use a JSON object containing only fields for this simulator."
                }
            )
        for key, value in raw.items():
            if type(value) not in (str, int, bool) or len(str(value)) > 4096:
                raise serializers.ValidationError(
                    {"inputs": {key: "Supply one short string, integer or boolean."}}
                )
            if key == "dont_fragment" and str(value).lower() not in (
                "true",
                "false",
                "on",
                "",
            ):
                raise serializers.ValidationError(
                    {"inputs": {key: "Use true or false."}}
                )
        run = evaluate(
            data.pop("tool"), {key: str(value) for key, value in raw.items()}
        )
        if run.form.errors:
            raise serializers.ValidationError({"inputs": dict(run.form.errors)})
        return {**data, "run": run}

    def create(self, validated_data):
        try:
            return Entry.record(self.context["request"].user, **validated_data)
        except DjangoValidationError as exc:
            detail = exc.message_dict if hasattr(exc, "message_dict") else exc.messages
            raise serializers.ValidationError(detail) from exc


class EntryPages(PageNumberPagination):
    page_size = 10


@method_decorator(never_cache, name="dispatch")
class NotebookViewSet(
    mixins.ListModelMixin,
    mixins.RetrieveModelMixin,
    mixins.CreateModelMixin,
    mixins.DestroyModelMixin,
    GenericViewSet,
):
    """Save a simulation, filter by tool or q, or replay a saved run."""

    authentication_classes = (SessionAuthentication,)
    permission_classes = (IsAuthenticated,)
    serializer_class = ExperimentSerializer
    pagination_class = EntryPages
    lookup_value_regex = r"[0-9]{1,19}"

    def get_queryset(self):
        entries = Entry.objects.for_user(self.request.user)
        if self.action == "list":
            query = SearchForm(self.request.query_params)
            if not query.is_valid():
                raise serializers.ValidationError(query.errors)
            return query.results(entries)
        return entries

    @action(detail=True, methods=["get"])
    def replay(self, request, pk=None):
        entry = self.get_object()
        try:
            run = entry.replay()
        except DjangoValidationError as exc:
            raise serializers.ValidationError(exc.messages) from exc
        if not run.summary:
            raise serializers.ValidationError(dict(run.form.errors))
        return Response(
            {
                "id": entry.pk,
                "summary": run.summary,
                "metrics": run.metrics,
                "saved_summary": entry.summary,
                "summary_changed": entry.summary != run.summary,
            }
        )


app_name = "notebook-api"
router = SimpleRouter()
router.register("notebook", NotebookViewSet, basename="entry")
urlpatterns = router.urls
