from pathlib import Path

TEXT = (
    "Mayo the outside of two ½-inch sourdough slices, press 1 tbsp grated parmesan "
    "into each for a crisp crust, top one with 2 oz grated sharp cheddar-Gruyère, "
    "close, and cook over low heat 4 min a side."
)

OUTPUT = Path("/output/entry.txt")


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
