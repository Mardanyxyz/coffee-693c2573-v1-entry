"""Write the empty mug's 3 PM text message to /output/entry.txt."""

from pathlib import Path

# The mug has been empty since noon. By 3 PM it is reduced to
# tasting its own coffee ring, and it wants the human to know
# exactly how far things will go without a refill.
MESSAGE = (
    "3 PM. I'm not desperate, but I've started licking my own "
    "coffee ring for flavor. Refill me before I develop a "
    "taste for dish soap."
)


def main() -> None:
    # Gate check: the bounty only judges texts of 1-160 characters.
    assert 1 <= len(MESSAGE) <= 160, f"message is {len(MESSAGE)} chars"
    assert MESSAGE.strip(), "message must not be only white space"
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(MESSAGE, encoding="utf-8")
    print(f"wrote {len(MESSAGE)} characters to {output}")


if __name__ == "__main__":
    main()
