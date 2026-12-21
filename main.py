import os
from pathlib import Path


def main() -> None:
    reply = (
        "Chicken was $0.89/lb so I bought 40 pounds. "
        "20 is in your freezer. I used the spare key. "
        "Thaw some tonight. - Dad"
    )
    if not 1 <= len(reply) <= 160:
        raise ValueError("reply must be 1 to 160 characters")
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(reply, encoding="utf-8")


if __name__ == "__main__":
    main()
