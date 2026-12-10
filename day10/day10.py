from enum import Enum

Map = list[list[bool]]

Position = tuple[int,int]
Robots = list[Position]
Shelters = list[Position]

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