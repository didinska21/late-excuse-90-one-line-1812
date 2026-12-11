"""Write the one-line late excuse entry to /output/entry.txt."""

from pathlib import Path


def main():
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(
        "I tripped outside a yoga studio. Someone praised my form, so I held my mistake for forty minutes.\n",
        encoding="utf-8",
    )


if __name__ == "__main__":
    main()
