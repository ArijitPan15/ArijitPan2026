"""Stable keys keep saved progress independent of presentation order."""

from dataclasses import dataclass

from practice.engine import VARIANTS, Skill
from practice.topics import (
    cpp,
    django,
    dsa,
    java,
    networks,
    operating,
    python_basics,
    sql,
)


@dataclass(frozen=True)
class Track:
    key: str
    title: str
    skills: tuple[Skill, ...]

    @property
    def size(self):
        return len(self.skills) * VARIANTS


TRACKS = (
    Track("python", "Python", python_basics.SKILLS),
    Track("django", "Django & REST", django.SKILLS),
    Track("sql", "SQL", sql.SKILLS),
    Track("dsa", "Data structures & algorithms", dsa.SKILLS),
    Track("java", "Java", java.SKILLS),
    Track("cpp", "C++", cpp.SKILLS),
    Track("networks", "Networking", networks.SKILLS),
    Track("os", "Operating systems", operating.SKILLS),
)
BY_TRACK = {t.key: t for t in TRACKS}
BY_SKILL = {skill.key: (track, skill) for track in TRACKS for skill in track.skills}
SIZE = sum(track.size for track in TRACKS)


@dataclass(frozen=True)
class Exercise:
    track: Track
    skill: Skill
    number: int

    @property
    def key(self):
        return f"{self.skill.key}-{self.number:02d}"

    @property
    def question(self):
        return self.skill.item(self.number)


def resolve(key):
    code, _, number = key.rpartition("-")
    if (
        code not in BY_SKILL
        or len(number) != 2
        or not number.isascii()
        or not number.isdigit()
        or not 1 <= int(number) <= VARIANTS
    ):
        raise KeyError(key)
    return Exercise(*BY_SKILL[code], int(number))


def exercises(track_key=None):
    """Interleave skills so consecutive prompts use different techniques."""
    tracks = TRACKS if track_key is None else (BY_TRACK[track_key],)
    for number in range(1, VARIANTS + 1):
        for track in tracks:
            for skill in track.skills:
                yield Exercise(track, skill, number)
