from time import time_ns
from os.path import dirname, realpath

TEST: str = open(f"{dirname(realpath(__file__))}\\test.txt").read()
DATA: str = open(f"{dirname(realpath(__file__))}\\input.txt").read()

def fetchData(data: str) -> list[list[str]]:
    return [tuple([char for char in line]) for line in data.splitlines()]

def barcode(data: tuple, size: int=1) -> int:
    found: bool = True
    code: list = ['?']*size
    for chunk in [data[n:n+size] for n in range(0, len(data), size)]:
        for num in range(len(chunk)):
            if (code[num] == '?' and chunk[num] == '?') or (code[num] != '?' and chunk[num] == '?'): pass
            elif code[num] == '?' and chunk[num] != '?': code[num] = chunk[num]
            elif code[num] != chunk[num]: found = False
    return size if found else barcode(data, size=size+1)

def partOne(data: list[list[str]]) -> int:
    return sum(barcode(line) for line in data)

def partTwo(data: list[list[str]]) -> int:
    bc: tuple = tuple(element for barcode in data for element in barcode)
    for size in range(1, len(bc) + 1):
        code: list = ['?']*size
        for i, char in enumerate(bc):
            if char == '?': continue
            pos = i % size
            if code[pos] == '?': code[pos] = char
            elif code[pos] != char: break
        else: return size
    return len(bc)

if __name__ == "__main__":
    start: time_ns = time_ns()
    data: list[list[str]] = fetchData(DATA)
    print(f"Part One: {str(partOne(data)):10} - Time Elapsed: {(time_ns() - start)/1e6:.3f} ms")
    print(f"Part Two: {str(partTwo(data)):10} - Time Elapsed: {(time_ns() - start)/1e6:.3f} ms")
