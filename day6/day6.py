Light = int
Lights = set[Light]

Connections = list[tuple[int]]


def parse_manual(s:str) -> tuple[Lights,Connections]:
    lines = s.split("\n")
    lights = set()
    c = Connections()
    for line in lines:
        (astr,bliststr) = line.split("-")
        a = int(astr)
        blist = bliststr.split(",")
        for bstr in blist:
            b = int(bstr)
            lights.add(a)
            lights.add(b)
            c.append((a,b))
    return (lights, c)

Edge = 2 # an edge has two connections
Border = 3 # a border hast three connections
Inside = 4 # a light inside has four connections

Neighbours = dict[Light, int]
def count_neighbours(connections:Connections) -> Neighbours:
    n = dict()
    for c in connections:
        (a,b) = c
        if a in n:
            n[a] += 1
        else:
            n[a] = 1
        if b in n:
            n[b] += 1
        else:
            n[b] = 1
    return n

def get_border_lights(connections:Connections, neighbours: Neighbours) -> Lights:
    lights = Lights()
    for n in neighbours:
        match neighbours[n]:
            case 2 | 3 : lights.add(n)
            case 4: pass
            case x: raise Exception(f"Unexpected neighbourcount {x}")

    return lights

def remove_lights_from_connections(to_remove:Lights, connections:Connections) -> Connections:
    return list(filter(lambda ab: not ab[0] in to_remove and not ab[1] in to_remove, connections))

def find_single_inside(neighbours:Neighbours) -> Light:
    insides = list(filter(lambda n: neighbours[n] == Inside, neighbours))
    if len(insides) == 1:
        return insides[0]
    else:
        return None

def find_center(connections:Connections) -> Light:
    c = connections
    while len(c) > 0:
        n = count_neighbours(c)
        si = find_single_inside(n)
        if si != None:
            return si
        borders = get_border_lights(c, n)
        c = remove_lights_from_connections(borders, connections)

if __name__ == '__main__':
    with open('input6.txt', 'r') as input_file:
        input = input_file.read()

    (lights, connections) = parse_manual(input)
    center = find_center(connections)
    print(center)
