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
    input_file = Path(__file__).parent / "d2_input.txt"
    program = read_input(input_file)[0]
    #program = "roygbvroygbvroygbv"
    pattern = "roygbv"

    # Part 2: Rearrange the program to maximise distance
    program_arr = list(program)
    pattern_rank = {char: idx for idx, char in enumerate("rvbgyo")}
    program = "".join(sorted(program_arr, key=lambda p: [pattern_rank[c] for c in p]))
    print(program)


    # Part 1: Find distance
    n = len(program)
    left, right = 0, 1
    distance = pattern.index(program[left]) if program[left] != "r" else 6
    while right < n:
        if pattern.index(program[right]) > pattern.index(program[left]): #If right index is greater than left, we just add to distance
            distance += pattern.index(program[right]) - pattern.index(program[left])
        else: # Otherwise, need to add the additional distance to end of pattern of left index
            distance += (len(pattern) - pattern.index(program[left])) + pattern.index(program[right])
        right += 1
        left += 1
    print(distance)


def main():
    solve()


if __name__ == "__main__":
    main()
