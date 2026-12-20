"""Practise offline with no packages or account required."""

import random
from argparse import ArgumentParser

from .catalog import BY_TRACK, SIZE, TRACKS, exercises, resolve


def main(argv=None):
    parser = ArgumentParser(description=__doc__)
    modes = parser.add_mutually_exclusive_group()
    modes.add_argument(
        "--list", action="store_true", help="list the available subjects"
    )
    modes.add_argument(
        "--track", choices=BY_TRACK, help="restrict practice to a subject"
    )
    modes.add_argument("--item", help="revisit a printed ID, for example slicing-01")
    parser.add_argument(
        "--count", type=int, default=5, help="questions per round (default 5)"
    )
    parser.add_argument(
        "--seed", type=int, help="repeat a round using the same integer seed"
    )
    args = parser.parse_args(argv)
    if args.list:
        print(f"{SIZE} exercises")
        for track in TRACKS:
            print(f"{track.key:<10} {track.title} ({track.size})")
        return

    if args.item is not None:
        try:
            chosen = [resolve(args.item)]
        except KeyError:
            parser.error("Unknown question ID. Try slicing-01.")
    else:
        pool = list(exercises(args.track))
        if not 1 <= args.count <= len(pool):
            parser.error(f"Choose 1 through {len(pool)} questions for this selection.")
        chosen = random.Random(args.seed).sample(pool, args.count)
    print("Enter an integer, h for a hint, s to skip or q to finish.")
    correct = answered = 0
    for index, entry in enumerate(chosen, 1):
        q = entry.question
        print(
            f"\n{index}/{len(chosen)}  {entry.track.title}  |  {entry.skill.name}  [{entry.key}]"
        )
        print(q.prompt, "\n", q.example, sep="")
        while True:
            try:
                raw = input("Your answer > ").strip().lower()
            except (EOFError, KeyboardInterrupt):
                raw = "q"
            if raw == "q":
                print(f"\nScore {correct}/{answered} attempted")
                return
            if raw == "h":
                print(entry.skill.hint)
                continue
            if raw == "s":
                print("Skipped.")
                break
            try:
                ok = q.check(raw)
            except ValueError as e:
                print(e)
                continue
            answered += 1
            correct += int(ok)
            print("Correct." if ok else "Incorrect.")
            break
        print(f"Answer {q.answer}. {q.explanation}")
    print(f"\nScore {correct}/{answered} attempted. Skipped {len(chosen) - answered}.")


if __name__ == "__main__":
    main()
