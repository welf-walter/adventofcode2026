import opt
from enum import Enum
from functools import reduce

Map = list[list[bool]]

class Position(opt.State):
    def __init__(self, x, y):
        assert(isinstance(x,int))
        assert(isinstance(y,int))
        self.x = x
        self.y = y
    def __eq__(self, other):
        return self.x == other.x and self.y == other.y
    def __str__(self):
        return f"({self.x};{self.y})"

Robots = list[Position]
Shelters = list[Position]

Region = tuple[Map, Robots, Shelters]

def up(p:Position, m:Map) -> Position:
    x = p[0]
    y = p[1]
    if y == 0:
        return None
    if m[y-1][x]:
        return (x,y-1)
    return None

def down(p:Position, m:Map) -> Position:
    x = p[0]
    y = p[1]
    if y + 1 >= len(m):
        return None
    if m[y+1][x]:
        return (x,y+1)
    return None

def left(p:Position, m:Map) -> Position:
    x = p[0]
    y = p[1]
    if x == 0:
        return None
    if m[y][x-1]:
        return (x-1,y)
    return None

def right(p:Position, m:Map) -> Position:
    x = p[0]
    y = p[1]
    if x + 1 >= len(m[y]):
        return None
    if m[y][x+1]:
        return (x+1,y)
    return None

def parse_region(input:str) -> tuple[Map,Robots,Shelters]:
    mymap = Map()
    robots = Robots()
    shelters = Shelters()
    lines = input.split("\n")
    for y in range(len(lines)):
        mymap.append([])
        line = lines[y]
        for x in range(len(line)):
            is_path = True
            match line[x]:
                case "#": is_path = False
                case ".": is_path = True
                case "@": robots.append((x,y))
                case "S": shelters.append((x,y))
            mymap[y].append(is_path)

    return (mymap, robots, shelters)

def parse(input:str) -> list[Region]:
    return map(parse_region, input.split("\n\n"))

def move_robot_to_shelter(robot:Position, shelters: Shelters, m:map) -> int:
    return opt.shortest_path(robot, [up,down,left,right],lambda pos:pos in shelters, m)

def move_robots_to_shelter(robots:Robots, shelters: Shelters, m:map) -> int:
    sum = 0
    for robot in robots:
        c = move_robot_to_shelter(robot, shelters, m)
        print(c)
        sum += c
    print("---")
    return sum

def calc_region_costs(region) -> int:
    return move_robots_to_shelter(region[1], region[2], region[0])

if __name__ == '__main__':
    with open('input10.txt', 'r') as input_file:
        input = input_file.read()

    regions = parse(input)
    region_costs = map(calc_region_costs, regions)
    costs_product = reduce(lambda agg,val:agg*val, region_costs)
    print(costs_product)
