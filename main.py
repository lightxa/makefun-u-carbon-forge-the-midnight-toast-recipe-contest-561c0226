import os

ENTRY = """Midnight Fire Banana Toast

1 thick slice white bread
2 tbsp peanut butter, 1/2 ripe banana, 1 tsp honey, 1 tsp chili crisp

1. Toast bread until deep golden and crisp at edges.
2. Spread peanut butter edge to edge while hot so it melts glossy.
3. Lay banana slices in one shingled row. Drizzle honey over.
4. Spoon chili crisp on top, oil and flakes both.

First bite: warm crunch, creamy peanut, soft sweet banana, then a slow chili tingle under the honey. Salty, sweet, hot, gone in four bites. No pan, no skill, just toast and a spoon."""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
