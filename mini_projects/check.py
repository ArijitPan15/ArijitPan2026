"""Exercise CampusKit from a fresh temporary build directory."""

import argparse
import os
import shutil
import subprocess
import sys
from pathlib import Path
from tempfile import TemporaryDirectory

ROOT = Path(__file__).resolve().parent
EXE = ".exe" if os.name == "nt" else ""


def run(*args, capture=False, expected=0):
    result = subprocess.run(
        list(map(str, args)), cwd=ROOT, text=True, capture_output=capture, timeout=180
    )
    if result.returncode != expected:
        raise RuntimeError(
            f"Command {args} returned {result.returncode} instead of {expected}.\n{result.stdout or ''}{result.stderr or ''}"
        )
    return result.stdout


def smoke(command, marker, invalid):
    output = run(*command, capture=True)
    if marker not in output:
        raise RuntimeError(f"Unexpected output for {command}\n{output}")
    run(*command, *invalid, capture=True, expected=2)


def web():
    run(sys.executable, "manage.py", "check")
    run(sys.executable, "manage.py", "makemigrations", "--check", "--dry-run")
    run(sys.executable, "manage.py", "test")


def java(folder):
    cases = {
        "CoursePlanner": ("Term 3  Backend", ["A:B"]),
        "FairShare": ("INR 19.67", ["A=0.001"]),
        "MemoryPool": ("no contiguous space", ["-1"]),
        "NoteSearch": ("[day2]", ["word", "no-id"]),
        "RoomAllocator": ("Rooms needed  2", ["40-20"]),
        "WindowLimiter": ("2:a  limited", ["10", "-1", "0:a"]),
    }
    sources = sorted((ROOT / "java").glob("*.java"))
    tests = sorted((ROOT / "java" / "checks").glob("*Test.java"))
    if {p.stem for p in sources} != set(cases) or {p.stem for p in tests} != {
        key + "Test" for key in cases
    }:
        raise RuntimeError("Each Java project needs one test class and one smoke case.")
    if shutil.which("javac"):
        compiler = ["javac", "--release", "17", "-Xlint:all"]
    else:
        # Some runtimes ship the compiler module without the javac launcher.
        compiler = [
            "java",
            "-m",
            "jdk.compiler/com.sun.tools.javac.Main",
            "-source",
            "17",
            "-target",
            "17",
            "-Xlint:all,-options",
        ]
    run(*compiler, "-encoding", "UTF-8", "-Werror", "-d", folder, *sources, *tests)
    for name, (marker, invalid) in cases.items():
        run("java", "-ea", "-cp", folder, name + "Test")
        smoke(["java", "-cp", folder, name], marker, invalid)
        print(f"PASS Java   {name}", flush=True)

    from practice.checks.native import check_java

    check_java(folder, compiler)


def cpp(folder):
    compiler = os.environ.get("CXX", "g++")
    cases = {
        "median": ("median 25.0", ["1x"]),
        "shuttle": ("Fare 1  route 0 2 1 3 4", ["2", "0", "1", "0,1,3"]),
        "workshops": ("Maximum points 14", ["2,1,8"]),
        "mentors": ("Applicant 3  unmatched", ["2", "1", "0,2"]),
        "study": ("90 minutes", ["3", "set:4,60"]),
        "banker": ("Safe  completion order", ["1", "2:1"]),
    }
    if {p.stem for p in (ROOT / "cpp").glob("*.cpp")} != set(cases):
        raise RuntimeError("Each C++ program needs a smoke case.")
    for name, (marker, invalid) in cases.items():
        binary = folder / (name + EXE)
        test = folder / (name + "_test" + EXE)
        flags = [
            compiler,
            "-std=c++17",
            "-Wall",
            "-Wextra",
            "-Werror",
            "-pedantic",
            "-O2",
        ]
        run(*flags, f"cpp/{name}.cpp", "-o", binary)
        run(*flags, f"cpp/checks/{name}_test.cpp", "-o", test)
        run(test)
        smoke([binary], marker, invalid)
        print(f"PASS C++    {name}", flush=True)

    from practice.checks.native import check_cpp

    check_cpp(folder, compiler, EXE)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "suite",
        nargs="?",
        default="all",
        choices=("all", "web", "java", "cpp", "browser", "simulations"),
    )
    suite = parser.parse_args().suite
    with TemporaryDirectory(prefix="campus-") as build:
        if suite in ("all", "web"):
            web()
        if suite in ("all", "java"):
            java(Path(build))
        if suite in ("all", "cpp"):
            cpp(Path(build))
        if suite == "browser":
            run(sys.executable, "manage.py", "test", "browser_checks")
        if suite == "simulations":
            run(
                sys.executable,
                "-m",
                "unittest",
                "discover",
                "-s",
                "simulations",
                "-t",
                ".",
            )
    print(f"Passed {suite} checks.")


if __name__ == "__main__":
    main()
