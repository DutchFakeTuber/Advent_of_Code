from time import time_ns
from os.path import dirname, realpath
from math import isqrt

TEST: str = open(f"{dirname(realpath(__file__))}\\test.txt").read()
DATA: str = open(f"{dirname(realpath(__file__))}\\input.txt").read()

def fetchData(data: str) -> dict:
    return {'Seed': data.splitlines()[0].split()[-1], 'Start': int(data.splitlines()[1].split()[-1]), 'Length': int(data.splitlines()[2].split()[-1])}

def partOne(data: dict) -> int:
    string: str = data['Seed']
    count: int = 1
    while len(string) < data['Start'] + data['Length']:
        string += string[count-1:count+count-1][::-1]
        count += 1
    return string[data['Start']-1:data['Start']+data['Length']-1]

def partTwo(data: dict, offset: int=100e12) -> int:
    string: str = ""
    step: function = lambda i: (1+isqrt(int(8*i-8*len(data['Seed'])+1)))//2
    for num in range(data['Length']):
        index: int = data['Start'] + offset - 1 + num
        position: int = int(index - len(data['Seed']) - (step(index)**2-step(index))/2)
        new_index: int = 2 * step(index) - 2 - position
        while new_index >= len(data['Seed']):
            index: int = new_index
            position: int = int(index - len(data['Seed']) - (step(index)**2-step(index))/2)
            new_index: int = 2 * step(index) - 2 - position
        string += data['Seed'][new_index]
    return string

if __name__ == "__main__":
    start: time_ns = time_ns()
    data: dict = fetchData(DATA)
    print(f"Part One: {str(partOne(data)):10} - Time Elapsed: {(time_ns() - start)/1e6:.3f} ms")
    print(f"Part Two: {str(partTwo(data)):10} - Time Elapsed: {(time_ns() - start)/1e6:.3f} ms")
