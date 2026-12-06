from time import time_ns
from os.path import dirname, realpath
from dataclasses import dataclass, field
from itertools import product
from collections import deque

TEST: str = open(f"{dirname(realpath(__file__))}\\test.txt").read()
DATA: str = open(f"{dirname(realpath(__file__))}\\input.txt").read()

def fetchData(data: str) -> list[str]:
    string: list[str] = []
    for d in [d.strip('[]') for d in data.split()]:
        if '*' in d: string.append(f'self.mult({int(d[1:])})')
        elif '/' in d: string.append(f'self.div({int(d[1:])})')
        elif '->' in d: string.append(f'self.rep{tuple(map(int, d.split('->')))}')
        elif 'oct' in d: string.append(f'self.oct()')
        elif 'bksp' in d: string.append(f'self.bksp()')
        else: string.append(f'self.shift({int(d)})')
    return string

@dataclass(kw_only=True)
class Button:
    sequence: tuple = field(default_factory=tuple)
    value: int = field(default_factory=int)

    def __post_init__(self) -> None:
        for seq in [seq for seq in self.sequence if seq is not None]:
            exec(seq)

    def shift(self, A: int) -> None:
        if len(str(self.value)) < 4:
            self.value = int(f'{self.value}{A}')

    def mult(self, A: int) -> None:
        value: int = self.value * A
        self.value = self.value if value >= 10_000 else value

    def div(self, A: int) -> None:
        if self.value:
            self.value //= A

    def rep(self, A: int, B: int) -> None:
        self.value = int(str(self.value).replace(str(A), str(B)))

    def oct(self) -> None:
        value: int = int(f'{self.value:o}')
        self.value = self.value if value >= 10_000 else value

    def bksp(self) -> None:
        self.value = 0 if len(str(self.value)) == 1 else int(str(self.value)[0:-1])


def partOne(data: list[str]) -> int:
    return sum(set(Button(sequence=c, value=0).value for c in product([None, *data], repeat=3)))

def partTwo(data: list[str]) -> int:
    queue: deque = deque()
    found: set = {0}
    queue.append(0)
    
    while queue:
        value: int = queue.popleft()
        
        for execute in data:
            newValue: int = Button(sequence=tuple([execute]), value=value).value
            if newValue not in found:
                found.add(newValue)
                queue.append(newValue)
    return sum(found)

if __name__ == "__main__":
    start: time_ns = time_ns()
    data: list[str] = fetchData(DATA)
    print(f"Part One: {str(partOne(data)):10} - Time Elapsed: {(time_ns() - start)/1e6:.3f} ms")
    print(f"Part Two: {str(partTwo(data)):10} - Time Elapsed: {(time_ns() - start)/1e6:.3f} ms")
