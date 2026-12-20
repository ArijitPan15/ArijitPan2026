"""Trace short workloads with the same models as the OS lab."""

from practice.engine import Question, skill
from simulations import cpu, disk, pages


@skill(
    "fcfs-wait",
    "FCFS waiting time",
    "Find when the CPU first becomes available to C and subtract C's arrival time.",
)
def fcfs(n):
    spec = f"A 0 {n + 1}\nB 2 {n % 6 + 2}\nC 5 3"
    trace, report = cpu.schedule(cpu.parse(spec), "fcfs")
    return Question(
        "How long does C wait under first come, first served scheduling?",
        "Process, arrival, burst\n" + spec,
        report[-1].waiting,
        f"C starts at tick {trace[-1].start} after arriving at tick 5. Its wait is {report[-1].waiting} ticks.",
    )


@skill(
    "sjf-finish",
    "Shortest job first",
    "Sort by burst length. Ties keep the input order.",
)
def sjf(n):
    spec = f"A 0 {n + 2}\nB 0 {n % 6 + 3}\nC 0 9\nD 0 {n % 3 + 4}"
    trace, report = cpu.schedule(cpu.parse(spec), "sjf")
    order = " → ".join(f"{s.name} ({s.end})" for s in trace)
    return Question(
        "At what time does A finish under non-preemptive SJF? All processes arrive together. Break ties by input order.",
        "Process, arrival, burst\n" + spec,
        report[0].finish,
        f"In order of completion, the processes and end times are {order}.",
    )


@skill(
    "rr-completion",
    "Round robin",
    "A goes first. Count the CPU time B uses before A's last turn.",
)
def rr(n):
    quantum = n % 4 + 1
    spec = f"A 0 {n + 2}\nB 0 {n % 8 + 3}"
    _, report = cpu.schedule(cpu.parse(spec), "rr", quantum)
    end = report[0].finish
    return Question(
        "At which tick does A finish under round robin with A first and no switching cost?",
        f"Quantum = {quantum}\nProcess, arrival, burst\n{spec}",
        end,
        f"A needs {n + 2} ticks. Before A completes, B uses {end - (n + 2)} ticks. The sum is {end}.",
    )


def references(n):
    return [n % 5, 2, (n // 5) % 5, 3, n % 3, 2, 4, n % 5, 3, 1]


@skill(
    "lru-misses",
    "LRU page faults",
    "A hit updates recency. A miss with full frames evicts the least recently used page.",
)
def lru(n):
    capacity = n % 3 + 2
    seq = references(n)
    trace = pages.simulate(seq, capacity, "lru")
    marks = " ".join("H" if s.hit else "F" for s in trace)
    misses = sum(not s.hit for s in trace)
    return Question(
        "How many page faults occur with LRU and initially empty frames?",
        f"Frames = {capacity}\nRequests = {seq}",
        misses,
        f"The hit and fault sequence is {marks}. Count the F entries to get {misses}.",
    )


@skill(
    "scan-distance",
    "SCAN head travel",
    "Move toward the highest cylinder, then reverse and stop at the last request.",
)
def scan(n):
    head = n + 38
    requests = [5 + n % 7, 103, head - 6, 180, 70 + n]
    trace = disk.schedule(requests, head, "scan", 200, "up")
    moves = sum(m.distance for m in trace)
    return Question(
        "How many cylinders does SCAN travel moving up first? Visit the upper boundary before reversing.",
        f"Cylinders 0–199\nHead = {head}\nQueue = {requests}",
        moves,
        f"The initial sweep moves {199 - head} places. The return trip moves {199 - min(requests)}. Total travel is {moves}.",
    )


SKILLS = (fcfs, sjf, rr, lru, scan)
