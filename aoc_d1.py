from collections import Counter
from math import prod
from pathlib import Path

# input = sys.stdin.readline

def read_input(file_path: str | Path) -> list[str]:
    """Reads non-empty stripped lines from a text file."""
    path = Path(file_path)

    if not path.is_file():
        raise FileNotFoundError(f"Input file not found: {path.resolve()}")

    with path.open("r", encoding="utf-8") as file:
        return [line.strip() for line in file if line.strip()]



def solve():
    input_file = Path(__file__).parent / "d1_input.txt"
    lines = read_input(input_file)
    arr = []

    for line in lines:
        arr.append(int(line.strip("\n")))

    ctr = Counter(arr)
    # Part 1
    print("3 Most Common Mult:", prod([num for num, _ in ctr.most_common(3)]))

    # Part 2
    print("3 Least Common Mult:", prod([num for num, _ in ctr.most_common()[-3:]]))


def main():
    solve()


if __name__ == "__main__":
    main()
