"""Write the alarm clock's one-line excuse to /output/entry.txt."""

import os

# The clock did ring; the dream absorbed it. Keep this under 200 characters.
LINE = (
    "I rang at 7:00, but you turned me into a fire truck in your dream, "
    "hit snooze on my siren, and slept through the whole fire."
)


def main():
    assert 1 <= len(LINE) <= 200
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
