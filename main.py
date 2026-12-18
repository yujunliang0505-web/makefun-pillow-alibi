"""The pillow's alibi for making its owner late, in its own voice.

Its defence is jurisdictional: it only provided the venue, and
the dreams did the booking. One line, inside the 160-character
gate, written to /output/entry.txt with a local fallback folder.
"""

from pathlib import Path

ALIBI = (
    "I didn't make you late; I just provided the venue, and your "
    "dreams booked it for an extra hour without asking me."
)
GATE = 160


def main():
    length = len(ALIBI)
    if not 1 <= length <= GATE:
        raise SystemExit(f"alibi is {length} chars, gate is 1..{GATE}")
    spots = [Path("/output"), Path(__file__).resolve().parent / "output"]
    for spot in spots:
        try:
            spot.mkdir(parents=True, exist_ok=True)
            filed = spot / "entry.txt"
            filed.write_text(ALIBI + "\n", encoding="utf-8")
        except OSError:
            continue
        print(f"{filed} ({length} chars): {ALIBI}")
        return
    raise SystemExit("no folder would take the pillow's statement")


if __name__ == "__main__":
    main()
