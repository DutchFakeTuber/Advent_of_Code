from time import time_ns
from os.path import dirname, realpath
from collections import Counter
from math import prod

TEST: str = open(f"{dirname(realpath(__file__))}\\test.txt").read()
DATA: str = open(f"{dirname(realpath(__file__))}\\input.txt").read()

def fetchData(data: str) -> list[int]:
    return [int(d) for d in data.splitlines()]

def partOne(data: list[int]) -> int:
    return prod(num for num, _ in Counter(data).most_common(3))

def partTwo(data: list[int]) -> int:
    return prod(num for num, _ in sorted(Counter(data).items(), key=lambda x: x[1])[0:3])

if __name__ == "__main__":
    start: time_ns = time_ns()
    data: list[int] = fetchData(DATA)
    print(f"Part One: {str(partOne(data)):10} - Time Elapsed: {(time_ns() - start)/1e6:.3f} ms")
    print(f"Part Two: {str(partTwo(data)):10} - Time Elapsed: {(time_ns() - start)/1e6:.3f} ms")
