import os

ENTRY = (
    "In 200 metres, turn left for North Airport. South Airport is 40 minutes "
    "behind us, your gate closes in nine, and I have already wished you a "
    "pleasant flight."
)


def main() -> None:
    text = ENTRY.strip()
    if not (1 <= len(text) <= 200) or "\n" in text or not text.strip():
        raise SystemExit("entry fails the 1-200 character one-line gate")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
