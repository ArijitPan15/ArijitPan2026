"""Run the independent Python and SQL practice labs from the repository root."""
from pathlib import Path
import subprocess
import sys


ROOT = Path(__file__).resolve().parent


def run(*arguments):
    subprocess.run([sys.executable, *map(str, arguments)], cwd=ROOT, check=True)


def main():
    backend = sorted((ROOT / "backend_lab").glob("*.py"))
    if not backend:
        raise RuntimeError("No backend exercises found")
    run("-m", "doctest", *backend)
    scripts = [path for folder in ("dsa_lab", "engineering_lab")
               for path in sorted((ROOT / folder).glob("*.py"))]
    for script in scripts:
        run(script)
    run(ROOT / "sql_lab" / "check_queries.py")
    run(ROOT / "casebook" / "lab.py", "check")
    run("-B", "-m", "unittest", "casebook.test_lab", "casebook.test_examples")
    print(f"{len(backend)} backend modules and {len(scripts)} independent Python scripts passed.")


if __name__ == "__main__":
    main()
