import subprocess
import sys
from unittest import TestCase

from practice.engine import VARIANTS
from practice.topics.python_basics import SKILLS


class PythonTraceTests(TestCase):
    def test_examples_match_a_real_python_interpreter(self):
        # Examples here come solely from the checked-in generators and integer
        # counters. No answer text or request is used as source code.
        items = [s.item(n) for s in SKILLS for n in range(1, VARIANTS + 1)]
        program = "\n\n".join(q.example for q in items)
        run = subprocess.run(
            [sys.executable, "-I", "-"],
            input=program,
            capture_output=True,
            text=True,
            check=True,
            timeout=10,
        )
        self.assertEqual(
            list(map(int, run.stdout.splitlines())), [q.answer for q in items]
        )

    def test_distinct_examples(self):
        for kind in SKILLS:
            self.assertEqual(
                len({kind.item(i).example for i in range(1, VARIANTS + 1)}), VARIANTS
            )
