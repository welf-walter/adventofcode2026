import opt
from enum import Enum

Map = list[list[bool]]

Position = tuple[int,int]
Robots = list[Position]
Shelters = list[Position]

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

def parse(input:str) -> tuple[Map,Robots,Shelters]:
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

def move_robot_to_shelter(robot:Position, shelters: Shelters, m:map) -> int:
    been_there = {}
    todo = [(robot,0)]
    cost_per_position = dict()
    while True:
        (pos,cost) = todo.pop()
        #print(f"{pos}")
        for action in [up,down,left,right]:
            newcost = cost + 1
            next = action(pos,m)
            #print(f"  {action.__name__}: {next} {newcost}")
            if next in shelters:
                return newcost
            if next != None:
                if not next in cost_per_position or cost_per_position[next] > newcost:
                    cost_per_position[next] = newcost
                    todo.append((next,newcost))
        todo.sort(key=lambda tuple: -tuple[1])
    raise Exception(f"No solution found for {robot}")

def move_robots_to_shelter(robots:Robots, shelters: Shelters, m:map) -> int:
    product = 1
    for robot in robots:
        c = move_robot_to_shelter(robot, shelters, m)
        print(c)
        product *= c
    return product

if __name__ == '__main__':
    with open('input10.txt', 'r') as input_file:
        input = input_file.read()

    (mymap, robots,shelter) = parse(input)
    costs = move_robots_to_shelter(robots, shelter, mymap)
    print(costs)
