"""Write the meeting-nap excuse to the judged output file."""

import os

LINE = (
    "I wasn't asleep, I was nodding along so hard the minutes recorded "
    "14 yeses — apparently I now own the Q3 budget, the office move, "
    "and Brenda's cat."
)


def main() -> None:
    # The gate accepts 1-160 UTF-8 characters; refuse to emit anything else
    # so a future edit of LINE can never silently produce an invalid entry.
    if not 1 <= len(LINE) <= 160 or not LINE.strip():
        raise ValueError(f"excuse must be 1-160 characters, got {len(LINE)}")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # Write beside the target and rename, so the judged file is never
    # observed half-written if the run is interrupted.
    tmp_path = path + ".tmp"
    with open(tmp_path, "w", encoding="utf-8") as handle:
        handle.write(LINE)
    os.chmod(tmp_path, 0o644)
    os.replace(tmp_path, path)


if __name__ == "__main__":
    main()
