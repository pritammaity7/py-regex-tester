#!/usr/bin/env python3
"""Interactive regex tester for the terminal."""
import re

BANNER = """
Interactive regex tester
Pattern example:  \\b[A-Za-z]+@[A-Za-z]+\\.[a-z]{2,}\\b
Type 'q' as the pattern to quit.
"""


def run():
    print(BANNER)
    while True:
        pattern = input("pattern> ").strip()
        if pattern.lower() == "q":
            break
        try:
            rx = re.compile(pattern)
        except re.error as exc:
            print(f"  invalid regex: {exc}\n")
            continue
        text = input("text>    ")
        matches = list(rx.finditer(text))
        if not matches:
            print("  no matches\n")
            continue
        for m in matches:
            print(f"  match {m.group()!r} at {m.start()}-{m.end()}")
            if m.groups():
                print(f"  groups: {m.groups()}")
        print()


if __name__ == "__main__":
    run()