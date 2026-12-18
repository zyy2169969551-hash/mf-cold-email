"""Cold-email subject line formula plus filled example."""

ENTRY = (
    "Formula: [Their result] + [timeframe] + [without their pain]? "
    "Example: '40 booked calls in 30 days, without another hire?'"
)


WORD_LIMIT = 40


def validate(entry: str) -> str:
    if len(entry.split()) >= WORD_LIMIT:
        raise SystemExit(f"must stay under {WORD_LIMIT} words")
    if "Formula:" not in entry or "Example:" not in entry:
        raise SystemExit("needs both formula and filled example")
    return entry


def main() -> None:
    import os
    from pathlib import Path

    out = Path(os.getenv("OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(validate(ENTRY) + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
