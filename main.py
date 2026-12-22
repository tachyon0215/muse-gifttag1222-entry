import os

TAG = (
    "For the cat \u2014 a bell collar. Exhibit A: paw prints in the tape. "
    "Exhibit B: Dad's bow in your water bowl."
)


def main() -> None:
    # Gate: one gift tag, 1-120 characters, single line.
    assert 1 <= len(TAG) <= 120, len(TAG)
    assert "\n" not in TAG
    assert TAG.startswith("For the cat")
    assert "Exhibit A" in TAG and "Exhibit B" in TAG
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(TAG + "\n")


if __name__ == "__main__":
    main()
