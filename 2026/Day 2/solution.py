from time import time_ns
from os.path import dirname, realpath

TEST: str = open(f"{dirname(realpath(__file__))}\\test.txt").read()
DATA: str = open(f"{dirname(realpath(__file__))}\\input.txt").read()

def fetchData(data: list[str]) -> str:
    return list(char for char in data.splitlines()[0])

def partOne(data: list[str]) -> int:
    distance: int = 0
    instructions: str = "roygbv"
    while len(data):
        if instructions[0] == data[0]:
            data.pop(0)
        instructions = instructions[1:] + instructions[0]
        distance += bool(len(data))
    return distance

def partTwo(data: list[str]) -> int:
    waypoints: function = lambda d: {char: len([pos for pos, c in enumerate(d) if char == c]) for char in tuple(d)}
    instructions: str = "roygbv"
    distance: int = 0
    while len(data):
        _waypoints: dict[str, int] = waypoints(data)
        if wp:=_waypoints.get(instructions[0], False):
            distance += wp * len(instructions)
            data = ''.join(char for char in data if char != instructions[0])
            if not len(data): continue
        _waypoints.pop(instructions[0], False)
        move: int = max(instructions.index(x) for x in _waypoints.keys())
        instructions = instructions[move:] + instructions[0:move]
        data = data[0:data.index(instructions[0])] + data[data.index(instructions[0])+1:]
        distance += move
    return distance

if __name__ == "__main__":
    start: time_ns = time_ns()
    print(f"Part One: {str(partOne(fetchData(TEST))):10} - Time Elapsed: {(time_ns() - start)/1e6:.3f} ms")
    print(f"Part Two: {str(partTwo(fetchData(TEST))):10} - Time Elapsed: {(time_ns() - start)/1e6:.3f} ms")
