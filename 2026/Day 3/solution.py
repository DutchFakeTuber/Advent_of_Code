from time import time_ns
from os.path import dirname, realpath

TEST: str = open(f"{dirname(realpath(__file__))}\\test.txt").read()
DATA: str = open(f"{dirname(realpath(__file__))}\\input.txt").read()

def fetchData(data: str) -> set[tuple[int, int]]:
    return {(row, col) for row, r_val in enumerate(data.splitlines()) for col, c_val in enumerate(r_val) if c_val == "#"}

def partOne(data: set[tuple[int, int]]) -> int:
    count: int = 0
    maxRow: int = max(*data, key=lambda x: x[0])[0]
    maxCol: int = max(*data, key=lambda x: x[1])[1]
    for row, col in data:
        step: int = 1
        while row+step <= maxRow and col+step <= maxCol:
            if (row, col+step) in data and (row+step, col) in data and (row+step, col+step) in data:
                count += 1
            step += 1
    return count

def partTwo(data: set[tuple[int, int]]) -> int:
    count: int = partOne(data)
    for row, col in data:
        for r_tree, c_tree in {(r, c) for r, c in data if r>row and c>col}:
            third: tuple[int, int] = (r_tree + (c_tree-col), c_tree - (r_tree-row))
            fourth: tuple[int, int] = (third[0] - (r_tree-row), third[1] - (c_tree-col))
            if third in data and fourth in data:
                count += 1
    return count

if __name__ == "__main__":
    start: time_ns = time_ns()
    data: set[tuple[int, int]] = fetchData(DATA)
    print(f"Part One: {str(partOne(data)):10} - Time Elapsed: {(time_ns() - start)/1e6:.3f} ms")
    print(f"Part Two: {str(partTwo(data)):10} - Time Elapsed: {(time_ns() - start)/1e6:.3f} ms")
