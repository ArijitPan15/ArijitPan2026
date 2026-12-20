"""Select practice items without keeping the whole catalog in the database."""

from dataclasses import dataclass

from .catalog import TRACKS, exercises
from .models import Progress


@dataclass(frozen=True)
class Summary:
    total: int
    solved: int
    retry: int
    saved: int
    attempts: int
    correct: int

    @property
    def accuracy(self):
        return round(100 * self.correct / self.attempts) if self.attempts else None

    @property
    def new(self):
        return self.total - self.solved - self.retry


class Workbook:
    """Read the current user's summary once, including on the eight-track home page."""

    def __init__(self, user):
        self.rows = {p.key: p for p in Progress.objects.filter(owner=user)}
        self.pool = tuple(exercises())

    def status(self, exercise):
        row = self.rows.get(exercise.key)
        return row.status if row else "new"

    def select(self, track=None, mode="all"):
        if mode not in {"all", "solved", "new", "saved", "retry"}:
            raise ValueError("Unknown selection")
        for item in self.pool:
            if track is not None and track != item.track.key:
                continue
            row = self.rows.get(item.key)
            if (
                mode == "all"
                or mode == self.status(item)
                or (mode == "saved" and row and row.saved)
            ):
                yield item

    def summary(self, track=None):
        items = list(self.select(track))
        rows = [self.rows[q.key] for q in items if q.key in self.rows]
        return Summary(
            len(items),
            sum(r.status == "solved" for r in rows),
            sum(r.status == "retry" for r in rows),
            sum(r.saved for r in rows),
            sum(r.attempts for r in rows),
            sum(r.correct for r in rows),
        )

    def recommend(self, track=None):
        # Revisit errors in order of the last answer, oldest first.
        retry = list(self.select(track, "retry"))
        if retry:
            return min(retry, key=lambda item: self.rows[item.key].answered_at)
        return next(self.select(track, "new"), None)

    def cards(self):
        for track in TRACKS:
            yield track, self.summary(track.key), self.recommend(track.key)
