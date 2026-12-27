"""Santa's backup reindeer — one-line entry."""

# Gary has a strong union rep.
ENTRY = "Meet Gary the backup reindeer: he can fly, but only in a straight line, and only after two union breaks and a pep talk."


def main() -> None:
    assert 1 <= len(ENTRY) <= 200
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
