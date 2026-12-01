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
    data: list[int] = fetchData(DATA)
    print(partOne(data))
    print(partTwo(data))
