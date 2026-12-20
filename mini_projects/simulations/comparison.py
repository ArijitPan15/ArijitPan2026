"""Evaluate alternative OS policies using the exact same workload."""

from statistics import mean
from typing import NamedTuple

from . import cpu, disk, pages


class Timings(NamedTuple):
    policy: str
    waiting: float
    turnaround: float
    response: float


class Paging(NamedTuple):
    policy: str
    faults: int
    hits: int
    hit_percent: float


class Travel(NamedTuple):
    policy: str
    distance: int
    largest_move: int


def processors(jobs, quantum):
    result = []
    for mode in cpu.POLICIES:
        _, stats = cpu.schedule(jobs, mode, quantum)
        result.append(
            Timings(
                mode.upper(),
                mean(s.waiting for s in stats),
                mean(s.turnaround for s in stats),
                mean(s.response for s in stats),
            )
        )
    return result


def memory(sequence, capacity):
    result = []
    for mode in pages.POLICIES:
        trace = pages.simulate(sequence, capacity, mode)
        hits = sum(s.hit for s in trace)
        result.append(
            Paging(mode.upper(), len(sequence) - hits, hits, 100 * hits / len(sequence))
        )
    return result


def drives(requests, head, cylinders, direction):
    result = []
    for mode in disk.POLICIES:
        trace = disk.schedule(requests, head, mode, cylinders, direction)
        result.append(
            Travel(
                mode.upper(),
                sum(t.distance for t in trace),
                max(t.distance for t in trace),
            )
        )
    return result
