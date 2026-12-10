from time import time_ns
from os.path import dirname, realpath

TEST: str = open(f"{dirname(realpath(__file__))}\\test.txt").read()
DATA: str = open(f"{dirname(realpath(__file__))}\\input.txt").read()

def fetchData(data: str) -> dict[int, tuple[int]]:
    return {int(line.split('-')[0]): tuple(map(int, line.split('-')[1].split(','))) for line in data.splitlines()}

class Lights:
    def __init__(self, lights: dict[int, tuple[int]]) -> None:
        self.lights: dict[int, tuple[int]] = lights
        self.neighbors: dict[int, list[int]] = dict()
        self.grid: list[list[int]] = list()
        self.direction: list[str] = ['>', 'v', '<', '^']
        self.currDir: int = 0
        self.position: list[int] = [0, 0]
    
    def __connection(self) -> None:
        lights: dict[int, set[int]] = dict()
        for key, vals in self.lights.items():
            for val in vals:
                lights.setdefault(key, set()).add(val)
                lights.setdefault(val, set()).add(key)
        self.lights: dict[int, set[int]] = lights
        [self.neighbors.setdefault(len(neighbors), list()).append(light) for light, neighbors in self.lights.items()]

    def __move(self) -> None:
        match self.direction[self.currDir]:
            case '>': self.position[1] += 1
            case 'v': self.position[0] += 1
            case '<': self.position[1] -= 1
            case '^': self.position[0] -= 1

    def __direction(self, inner: bool) -> None:
        position: list[int] = self.position[::]
        self.__move()
        if inner and self.grid[self.position[0]][self.position[1]] != None:
            self.position = position
            self.currDir = (self.currDir + 1) % len(self.direction)
            self.__move()
        elif (self.direction[self.currDir] in ['^', 'v']) and not (0 < self.position[0] < len(self.grid) - 1) \
                or (self.direction[self.currDir] in ['<', '>']) and not (0 < self.position[1] < len(self.grid[0]) - 1):
            self.currDir = (self.currDir + 1) % len(self.direction)

    def outer(self) -> None:
        self.__connection()
        edges: list[int] = self.neighbors[2]
        borders: list[int] = self.neighbors[3]
        self.grid = [[None for _ in range(1 + (len(edges) + len(borders)) // 4)] for _ in range(1 + (len(edges) + len(borders)) // 4)]
        check: function = lambda prev: [light for light in [*edges, *borders] if prev in self.lights[light]][0]
        self.grid[self.position[0]][self.position[1]] = edges.pop()
        while len(edges) or len(borders):
            currLight: int = check(self.grid[self.position[0]][self.position[1]])
            self.__direction(False)
            currLight: int = edges.pop(edges.index(currLight)) if len(self.lights[currLight]) == 2 else borders.pop(borders.index(currLight))
            self.grid[self.position[0]][self.position[1]] = currLight
        return self

    def inner(self) -> None:
        self.currDir: int = 0
        self.position: list[int] = [1, 1]
        inner: list[int] = self.neighbors[4]
        while True:
            if self.grid[self.position[0]][self.position[1]] is not None: break
            neighbors: set[int] = {self.grid[self.position[0]+x][self.position[1]+y] for x, y in ((0, 1), (1, 0), (0, -1), (-1, 0)) if self.grid[self.position[0]+x][self.position[1]+y] is not None}
            currLight: int = max(((x, len(self.lights[x].intersection(neighbors))) for x in inner if len(self.lights[x].intersection(neighbors)) != 0), key=lambda v: v[1])[0]
            currLight: int = inner.pop(inner.index(currLight))
            self.grid[self.position[0]][self.position[1]] = currLight
            self.__direction(True)
        return self
    
    def getLight(self, num: int) -> dict[int, tuple[int]]:
        return [(x, y) for y in range(len(self.grid[0])) for x in range(len(self.grid)) if self.grid[x][y] == num][0]
    
    def getLights(self, nums: tuple) -> dict[int, tuple[int]]:
        return {self.grid[x][y]: (x, y) for y in range(len(self.grid[0])) for x in range(len(self.grid)) if self.grid[x][y] in nums}
    
    def rotate(self) -> None:
        self.grid = [row for row in zip(*self.grid[::-1])]

    def flip(self) -> None:
        self.grid = self.grid[::-1]


def partOne(data: dict[int, tuple[int]]) -> int:
    grid: Lights = Lights(data)
    grid.outer().inner()
    return grid.grid[len(grid.grid)//2][len(grid.grid[0])//2]

def partTwo(data: dict[int, tuple[int]], coords: dict[int, tuple[int]], goal: int) -> int:
    grid: Lights = Lights(data)
    grid.outer().inner()
    distance: function = lambda c: {(x, y): (c[x][0]-c[y][0], c[x][1]-c[y][1]) for x, y in zip([1,2,3], [2,3,1])}
    manhattan: dict = distance(coords)
    # for x, y in zip(coords.keys(), list(coords.keys())[1:] + [list(coords.keys())[0]]):
    #     manhattan[(x, y)] = (coords[x][0]-coords[y][0], coords[x][1]-coords[y][1])
    count = 0
    while True:
        actual = distance(grid.getLights((1,2,3)))
        if (manhattan[(1,2)], manhattan[(2,3)], manhattan[(3,1)]) ==(actual[(1,2)], actual[(2,3)], actual[(3,1)]):
            goal: tuple[int] = grid.getLights((goal,))[goal]
            one: tuple[int] = grid.getLight(1)
            offset: tuple[int] = (coords[1][0] - one[0], coords[1][1] - one[1])
            return f"{goal[0]+offset[0]},{goal[1]+offset[1]}"
            break
        grid.rotate()
        count += 1
        if count // 4:
            grid.flip()
            count = 0
    return ...

if __name__ == "__main__":
    start: time_ns = time_ns()
    data: dict[int, tuple[int]] = fetchData(DATA)
    print(f"Part One: {str(partOne(data)):10} - Time Elapsed: {(time_ns() - start)/1e6:.3f} ms")
    # print(f"Part Two: {str(partTwo(data, {1: (11,20), 2: (10, 22), 3: (12, 20)}, 7)):10} - Time Elapsed: {(time_ns() - start)/1e6:.3f} ms")  # Example
    print(f"Part Two: {str(partTwo(data, {1: (47,30),2: (29, 59), 3: (56, 35)}, 2026)):10} - Time Elapsed: {(time_ns() - start)/1e6:.3f} ms")  # Puzzle
