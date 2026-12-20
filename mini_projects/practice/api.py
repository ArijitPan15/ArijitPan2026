"""Session-authenticated practice. Reads omit answers and explanations."""

from dataclasses import asdict

from django.urls import path
from django.utils.decorators import method_decorator
from django.views.decorators.cache import never_cache
from rest_framework import serializers
from rest_framework.authentication import SessionAuthentication
from rest_framework.exceptions import NotFound, ValidationError
from rest_framework.generics import GenericAPIView
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.reverse import reverse
from rest_framework.views import APIView

from .catalog import BY_TRACK, resolve
from .models import Progress, grade
from .study import Workbook


@method_decorator(never_cache, name="dispatch")
class SessionOnly(APIView):
    authentication_classes = (SessionAuthentication,)
    permission_classes = (IsAuthenticated,)


class PracticeOverview(SessionOnly):
    """Your progress and suggested exercise. Use ?track=java to narrow it down."""

    def get(self, request):
        track = request.query_params.get("track") or None
        if track is not None and track not in BY_TRACK:
            raise ValidationError({"track": "Pick a listed subject."})
        book = Workbook(request.user)
        stats = book.summary(track)
        candidate = book.recommend(track)
        link = (
            reverse("practice-api:item", args=[candidate.key], request=request)
            if candidate
            else None
        )
        return Response(
            {
                "track": track,
                "available_tracks": list(BY_TRACK),
                "progress": {
                    **asdict(stats),
                    "new": stats.new,
                    "accuracy": stats.accuracy,
                },
                "next_question": link,
            }
        )


class Submission(serializers.Serializer):
    version = serializers.IntegerField(min_value=0, max_value=2147483647)
    answer = serializers.RegexField(r"^[+-]?[0-9]{1,12}$", max_length=13)


class PracticeQuestion(SessionOnly, GenericAPIView):
    """Read the prompt, then POST an integer answer with the current version."""

    serializer_class = Submission

    def exercise(self):
        try:
            return resolve(self.kwargs["key"])
        except KeyError:
            raise NotFound("Unknown exercise.") from None

    def get(self, request, key):
        item = self.exercise()
        problem = item.question
        row = Progress.objects.filter(owner=request.user, key=key).first()
        return Response(
            {
                "key": key,
                "track": item.track.key,
                "concept": item.skill.name,
                "prompt": problem.prompt,
                "example": problem.example,
                "hint": item.skill.hint,
                "saved": bool(row and row.saved),
                "version": row.attempts if row else 0,
            }
        )

    def post(self, request, key):
        item = self.exercise()
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        data = serializer.validated_data
        if not grade(request.user, key, data["answer"], data["version"]):
            return Response(
                {"detail": "Reload the question for the current version."}, status=409
            )
        problem = item.question
        return Response(
            {
                "key": key,
                "version": data["version"] + 1,
                "correct": problem.check(data["answer"]),
                "answer": problem.answer,
                "explanation": problem.explanation,
            }
        )


app_name = "practice-api"
urlpatterns = [
    path("", PracticeOverview.as_view(), name="overview"),
    path("<slug:key>/", PracticeQuestion.as_view(), name="item"),
]
