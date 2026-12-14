import opt
from enum import Enum
from functools import reduce
from map2d import Map, Position, four_directions

Robots = list[Position]
Shelters = list[Position]

Region = tuple[Map, Robots, Shelters]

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
    return opt.shortest_path(robot, four_directions,lambda pos:pos in shelters, m)

def move_robots_to_shelter(robots:Robots, shelters: Shelters, m:map) -> int:
    sum = 0
    for robot in robots:
        c = move_robot_to_shelter(robot, shelters, m)
        #print(c)
        sum += c
    #print("---")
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
