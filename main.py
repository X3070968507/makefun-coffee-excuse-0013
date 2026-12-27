"""Write the coffee machine's one-line Monday excuse to /output/entry.txt."""

import os

LINE = (
    "I'm dripping slowly: my beans saw Monday coming "
    "and entered witness protection inside the grinder."
)

assert "\n" not in LINE and 1 <= len(LINE) <= 160


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")
    # The grader reads /output as a different user, so keep it world-readable.
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
