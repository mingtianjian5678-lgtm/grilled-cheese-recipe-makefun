"""Write the one-line grilled-cheese recipe entry."""

from pathlib import Path

TEXT = "Mayo outside two 12mm sourdough slices, press 1 tbsp grated Parmesan into each, fill with 50g grated sharp cheddar and 25g Gruyère, cook lidded 150°C 3 min, flip 2 min uncovered, rest 1 min on rack."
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
