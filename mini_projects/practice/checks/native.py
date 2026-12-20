"""Compile only repository-defined snippets. This module has no HTTP endpoint."""

import subprocess

from practice.catalog import exercises


def source(items):
    # Each example has its own local scope, just as in an individual main().
    return "\n".join("{\n" + item.question.example + "\n}" for item in items)


def verify(command, items):
    run = subprocess.run(
        command, check=True, capture_output=True, text=True, timeout=30
    )
    compare_outputs(items, run.stdout)
    print(
        f"PASS {len(items)} output predictions for {items[0].track.title}", flush=True
    )


def compare_outputs(items, output):
    actual = output.splitlines()
    if len(actual) != len(items):
        raise RuntimeError(
            f"{items[0].track.title} expected {len(items)} outputs, received {len(actual)}"
        )
    for item, line in zip(items, actual, strict=True):
        question = item.question
        if line.strip() != str(question.answer):
            raise RuntimeError(
                f"{item.track.title} exercise {item.key} printed {line!r}, expected {question.answer}\n"
                f"{question.example}\nReplay with python -m practice --item {item.key}"
            )


def check_java(folder, compiler):
    items = list(exercises("java"))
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
    items = list(exercises("cpp"))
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
