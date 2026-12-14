Map = list[list[bool]]

Position = tuple[int,int]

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

four_directions = [up, down, left, right]
