"""Write the one-line grilled-cheese recipe entry."""

from pathlib import Path

TEXT = "Mayo the outside of two ½-inch sourdough slices, press 1 tbsp grated parmesan into each for a crisp crust, top one with 2 oz grated sharp cheddar-Gruyère, close, and cook over low heat 4 min a side."
OUTPUT = Path("/output/entry.txt")
ENCODING = "utf-8"


def write_entry(target: Path) -> None:
    """Create the parent directory, then write the recipe."""
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(TEXT, encoding=ENCODING)


def main() -> None:
    """Write the recipe to the task's required output path."""
    write_entry(OUTPUT)


if __name__ == "__main__":
    main()
