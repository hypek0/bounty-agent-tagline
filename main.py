"""Write the make.fun bounty pitch to the output file."""
from pathlib import Path


def main():
    fragments = [
        "While you sleep, ",
        "my agent turns ",
        "make.fun bounties ",
        "into shipped repos ",
        "and payout receipts.",
    ]
    text = "".join(fragments)
    assert 1 <= len(text) <= 140, len(text)

    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(text + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
