"""Single-core scheduler with arrival times and an explicit idle trace."""

from argparse import ArgumentParser
from collections import deque
from dataclasses import dataclass
from typing import NamedTuple


@dataclass(frozen=True)
class Job:
    name: str
    arrival: int
    burst: int


class Slice(NamedTuple):
    name: str
    start: int
    end: int


class Metrics(NamedTuple):
    name: str
    finish: int
    turnaround: int
    waiting: int
    response: int


POLICIES = {
    "fcfs": "First come, first served",
    "sjf": "Shortest job first",
    "rr": "Round robin",
    "srtf": "Shortest remaining time first",
}
SAMPLE = "A 0 5\nB 1 3\nC 2 1"


def parse(text):
    jobs = []
    for line in text.splitlines():
        if not line.strip():
            continue
        fields = line.split()
        if len(fields) != 3:
            raise ValueError(
                "Each line needs a process ID, arrival time and CPU burst."
            )
        name, arrival, burst = fields
        jobs.append(Job(name, int(arrival), int(burst)))
    return jobs


def schedule(jobs, policy="rr", quantum=2):
    if policy not in POLICIES or quantum <= 0:
        raise ValueError("Choose a scheduling policy and a positive quantum.")
    if not 1 <= len(jobs) <= 50 or sum(j.burst for j in jobs) > 5000:
        raise ValueError("Use 1 to 50 jobs and at most 5000 CPU ticks in total.")
    if len({j.name for j in jobs}) != len(jobs):
        raise ValueError("Process IDs must be unique.")
    if any(
        not j.name
        or j.name.lower() == "idle"
        or len(j.name) > 20
        or j.burst <= 0
        or not 0 <= j.arrival <= 100000
        for j in jobs
    ):
        raise ValueError(
            "Use short IDs other than Idle, arrivals 0–100000 and positive bursts."
        )

    pending = deque(sorted(jobs, key=lambda j: j.arrival))
    remaining = {j.name: j.burst for j in jobs}
    ready = deque()
    first, finish = {}, {}
    time = 0
    trace = []

    def admit():
        while pending and pending[0].arrival <= time:
            ready.append(pending.popleft())

    while pending or ready:
        if not ready and pending[0].arrival > time:
            trace.append(Slice("Idle", time, pending[0].arrival))
            time = pending[0].arrival
        admit()
        if policy in ("sjf", "srtf"):
            active = min(ready, key=lambda j: (remaining[j.name], j.arrival))
            ready.remove(active)
        else:
            active = ready.popleft()
        name = active.name
        first.setdefault(name, time)
        length = remaining[name]
        if policy == "rr":
            length = min(length, quantum)
        elif policy == "srtf" and pending:
            length = min(length, pending[0].arrival - time)
        trace.append(Slice(name, time, time + length))
        remaining[name] -= length
        time += length
        # Arrivals at the exact quantum boundary join before the old runner.
        admit()
        if remaining[name]:
            ready.append(active)
        else:
            finish[name] = time
    stats = []
    for job in jobs:
        end = finish[job.name]
        elapsed = end - job.arrival
        stats.append(
            Metrics(
                job.name,
                end,
                elapsed,
                elapsed - job.burst,
                first[job.name] - job.arrival,
            )
        )
    return trace, stats


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("policy", choices=POLICIES)
    parser.add_argument("--quantum", type=int, default=2)
    parser.add_argument("--job", action="append", help='Repeat "name arrival burst"')
    args = parser.parse_args()
    try:
        jobs = parse("\n".join(args.job) if args.job else SAMPLE)
        trace, stats = schedule(jobs, args.policy, args.quantum)
    except ValueError as e:
        parser.error(str(e))
    print(" | ".join(f"{s.start}-{s.end} {s.name}" for s in trace))
    print(*Metrics._fields, sep="\t")
    for row in stats:
        print(*row, sep="\t")


if __name__ == "__main__":
    main()
