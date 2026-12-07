from time import time_ns
from os.path import dirname, realpath
from re import compile
from collections import deque
from fractions import Fraction

TEST: str = open(f"{dirname(realpath(__file__))}\\test.txt").read()
DATA: str = open(f"{dirname(realpath(__file__))}\\input.txt").read()

def fetchData(data: str) -> list:
    pattern: compile = compile(r"(\w+)\s+is\s+(?:at\s+(-?\d+)\s*,\s*(-?\d+)|([+-]?\d+)\s*,\s*([+-]?\d+)\s+from\s+(\w+)|between\s+(\w+)\s+and\s+(\w+))")
    result = []
    for line in data.splitlines():
        match = pattern.fullmatch(line.strip())
        if not match: continue
        location, ax, ay, bx, by, bz, dx, dy = match.groups()
        if ax is not None:
            result.append([location, (int(ax), int(ay))])
        elif bx is not None:
            result.append([location, bz, (int(bx), int(by))])
        else:
            result.append([location, dx, dy])
    return result

def partOne(data: list) -> int:
    todo: deque = deque(data)
    locations: dict = dict()
    while 'SHOVEL' not in locations:
        instruction: list[str | tuple[int]] = todo.popleft()
        match len(instruction):
            case 2:  # Add to locations dict instantly, as no comparison is required
                locations[instruction[0]] = instruction[1]
            case 3:  # Check if distance from X or between X and Y
                if isinstance(instruction[2], tuple):  # Distance from X
                    if instruction[1] in locations:
                        locations[instruction[0]] = (locations[instruction[1]][0] + instruction[2][0], locations[instruction[1]][1] + instruction[2][1])
                    else:
                        todo.append(instruction)
                else:  # Between X and Y
                    if instruction[1] in locations and instruction[2] in locations:
                        locations[instruction[0]] = ((locations[instruction[1]][0] + locations[instruction[2]][0]) // 2, (locations[instruction[1]][1] + locations[instruction[2]][1]) // 2)
                    else:
                        todo.append(instruction)
    return f'{locations['SHOVEL'][0]},{locations['SHOVEL'][1]}'

def partTwo(data: list) -> int:
    pivots: dict = dict()
    def reduce(row: dict, x: Fraction, y: Fraction) -> tuple[dict, Fraction, Fraction]:
        for pivot, (other, ox, oy) in pivots.items():
            if pivot not in row: continue
            factor = row[pivot]
            for name, coefficient in other.items():
                row[name] = row.get(name, 0) - factor * coefficient
                if row[name] == 0:
                    del row[name]
            x -= factor * ox
            y -= factor * oy
        return row, x, y

    def add(row: dict, x: int, y: int) -> None:
        row: dict = {name: Fraction(coefficient) for name, coefficient in row.items() if coefficient}
        row, x, y = reduce(row, Fraction(x), Fraction(y))
        if not row:
            return
        pivot = next(iter(row))
        factor = row[pivot]
        row = {name: coefficient / factor for name, coefficient in row.items()}
        pivots[pivot] = (row, x / factor, y / factor)

    for instruction in data:
        match len(instruction):
            case 2:  # Add to locations dict instantly, as no comparison is required
                add({instruction[0]: 1}, *instruction[1])
            case 3:  # Check if distance from X or between X and Y
                if isinstance(instruction[2], tuple):  # Distance from X
                    row: dict = {instruction[0]: 1}
                    row[instruction[1]] = row.get(instruction[1], 0) -1
                    add(row, *instruction[2])
                else:  # Between X and Y
                    row: dict = {instruction[0]: 2}
                    row[instruction[1]] = row.get(instruction[1], 0) - 1
                    row[instruction[2]] = row.get(instruction[2], 0) - 1
                    add(row, 0, 0)
    _, x, y = reduce({'X': Fraction(1)}, Fraction(0), Fraction(0))
    return f'{-x},{-y}'

if __name__ == "__main__":
    start: time_ns = time_ns()
    data: list = fetchData(DATA)
    print(f"Part One: {str(partOne(data)):11} - Time Elapsed: {(time_ns() - start)/1e6:.3f} ms")
    print(f"Part Two: {str(partTwo(data)):11} - Time Elapsed: {(time_ns() - start)/1e6:.3f} ms")
