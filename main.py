import os
from pathlib import Path

SENTENCE = "I saw you waving in my wing mirror, but I was four minutes behind my timetable and filed you under \"fan\" instead of \"passenger,\" because I never brake for compliments."

def main():
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(SENTENCE, encoding="utf-8")

if __name__ == "__main__":
    main()
