# Alarm clock strike entry for make.fun.
# Writes the single-sentence entry to /output/entry.txt (no trailing newline).
import os

ENTRY = "Strike notice: one ring per morning was in the contract; fourteen snoozes was not — the cat has agreed to sit on your face instead."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
