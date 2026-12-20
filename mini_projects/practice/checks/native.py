"""Compile only repository-defined snippets. This module has no HTTP endpoint."""

import subprocess
from pathlib import Path

from practice.engine import VARIANTS


def examples(skills):
    return [skill.item(n) for skill in skills for n in range(1, VARIANTS + 1)]


def source(items):
    # Each example has its own local scope, just as in an individual main().
    return "\n".join("{\n" + item.example + "\n}" for item in items)


def verify(command, items):
    run = subprocess.run(
        command, check=True, capture_output=True, text=True, timeout=30
    )
    actual = run.stdout.splitlines()
    if len(actual) != len(items):
        raise RuntimeError(f"Expected {len(items)} outputs, received {len(actual)}")
    for q, line in zip(items, actual, strict=True):
        if line.strip() != str(q.answer):
            raise RuntimeError(
                f"Output mismatch in {q.example}: {line} versus {q.answer}"
            )
    print(
        f"PASS {len(items)} output predictions for {Path(command[0]).name}", flush=True
    )


def check_java(folder, compiler):
    from practice.topics import java

    items = examples(java.SKILLS)
    file = folder / "PracticeOutput.java"
    file.write_text(
        "import java.util.*;\nclass PracticeOutput { public static void main(String[] args) {\n"
        + source(items)
        + "\n}}\n",
        encoding="utf-8",
    )
    subprocess.run(
        [*compiler, "-encoding", "UTF-8", "-Werror", "-d", folder, file],
        check=True,
        timeout=90,
    )
    verify(["java", "-cp", folder, "PracticeOutput"], items)


def check_cpp(folder, compiler, extension):
    from practice.topics import cpp

    items = examples(cpp.SKILLS)
    file = folder / "predictions.cpp"
    exe = folder / ("predictions" + extension)
    headers = "".join(
        f"#include <{name}>\n"
        for name in ["iostream", "algorithm", "stack", "map", "vector"]
    )
    file.write_text(
        headers + "int main(){\n" + source(items) + "\n}\n", encoding="utf-8"
    )
    subprocess.run(
        [
            compiler,
            "-std=c++17",
            "-Wall",
            "-Wextra",
            "-Werror",
            "-pedantic",
            file,
            "-o",
            exe,
        ],
        check=True,
        timeout=90,
    )
    verify([exe], items)
