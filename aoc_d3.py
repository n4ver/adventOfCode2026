from pathlib import Path

# input = sys.stdin.readline

def read_input(file_path: str | Path) -> list[list[str]]:
    """Reads non-empty stripped lines from a text file."""
    path = Path(file_path)

    if not path.is_file():
        raise FileNotFoundError(f"Input file not found: {path.resolve()}")

    with path.open("r", encoding="utf-8") as file:
        return [[c for c in line.strip()] for line in file if line.strip()]



def solve():
    input_file = Path(__file__).parent / "d3_input.txt"
    grid = read_input(input_file)
    #grid = [
    #    ["#",".","#",".","#"],
    #    [".",".",".",".","."],
    #    ["#",".","#",".","#"],
    #    [".",".",".",".","."],
    #    ["#",".","#",".","#"]
    #]

    rows, cols = len(grid), len(grid[0])
    num_squares = 0
    for row in range(rows):
        for col in range(cols):
            current = grid[row][col]
            if current == "#":
                # Now check if there are squares
                size = 0
                while (row + size < rows-1 and col + size < cols-1):
                    size += 1
                    if (grid[row+size][col] == "#" and grid[row][col+size] == "#") and grid[row+size][col+size] == "#":
                        num_squares += 1
    print(num_squares)




    


def main():
    solve()


if __name__ == "__main__":
    main()
