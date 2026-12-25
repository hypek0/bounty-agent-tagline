# Overnight make.fun bounty wins, fueled by coffee.
"""Pitch an agent that wins make.fun coding bounties."""
from pathlib import Path


def main():
    fragments = [
        "By sunrise, ",
        "it’s cleared three ",
        "make.fun coding bounties; ",
        "I’m out of coffee, ",
        "and my agent is employee of the month.",
    ]
    text = "".join(fragments)
    assert 1 <= len(text) <= 140, len(text)

    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"
    output_path.write_text(text + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
