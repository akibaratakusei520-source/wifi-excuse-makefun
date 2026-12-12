"""Write one excuse, in the Wi-Fi's own voice, for dropping.

It did not fail; it audited the household load, found the
neighbour streaming in 4K, and retired on the spot.
"""

LINE = (
    "I didn't drop you; I counted 47 devices, one microwave, and "
    "your neighbour streaming in 4K, then chose early retirement."
)


def main() -> None:
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
