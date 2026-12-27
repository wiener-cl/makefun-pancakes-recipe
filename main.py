"""Entry point: emit the one-line pancake recipe."""

from pathlib import Path

RECIPE = (
    "Whisk 200g flour, 2 tsp baking powder, a pinch of salt, 300ml milk "
    "and one egg until just lumpy, rest ten minutes, then ladle into a "
    "buttered pan and flip when bubbles pop and stay open."
)


def main() -> None:
    target = Path("/output/entry.txt")
    try:
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(RECIPE + "\n", encoding="utf-8")
    except OSError:
        pass  # local run without /output: the printed line is the entry
    print(RECIPE)


if __name__ == "__main__":
    main()
