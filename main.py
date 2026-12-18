"""One line: the worst advice I ever actually followed.

The mechanic is a bargain taken literally: advice meant for shopping gets
applied to a wedding, and the damage is the second wife the sale included.
"""
import os

LINE = (
    "'Never pay full price for a wedding,' Dad said, so I proposed at a "
    "buy-one-get-one sale; now I have two wives and one shared anniversary."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
