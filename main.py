"""Write a late-night make.fun bounty pitch about an agent winning the repo."""
from pathlib import Path


def main():
    fragments = [
        "At 2 a.m., ",
        "my agent reads the ",
        "make.fun bounty, ",
        "ships the repo, ",
        "passes checks, ",
        "wins; ",
        "I’m demoted to ",
        "approval intern.",
    ]
    text = "".join(fragments)
    assert 1 <= len(text) <= 140, len(text)

    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(text + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
