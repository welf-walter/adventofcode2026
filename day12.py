import re
from enum import Enum
from map2d import Map, Position, four_directions
import opt

regex = re.compile('Room "(.)":')

class Room:
    def __init__(self, recursive:list[list[str]], mundane:Map):
        self.recursive = recursive
        self.mundane = mundane
        self.h = len(recursive)
        assert self.h == len(mundane)
        self.w = len(recursive[0])
        assert self.w == len(recursive[0])
        assert self.w == self.h

    def calc_mundane_costs(self):
        """mundane_costs is map from mundane_path to that costs"""
        self.mundane_costs = calculate_paths_cost_through_mundane(self.mundane)

    def position_is_valid(self, pos:Position)->bool:
        x = pos[0]
        y = pos[1]
        return x >= 0 and y >= 0 and x < self.w and y < self.h

    def rec_at(self, pos:Position)->str:
        return self.recursive[pos[1]][pos[0]]

Rooms = dict[str,Room]

def is_space(char):
    assert(char in ".#")
    return char == "."

def is_space_list(line):
    return list(map(is_space,line))


def parse(input:str) -> Rooms:
    rooms = dict()
    blocks = input.split("\n\n\n")
    for block in blocks:
        (title, rec_lines, mund_lines) = block.split("\n\n")
        m = regex.match(title)
        if m is None:
            raise Exception(f"Could not parse '{title}'")
        roomname = m.group(1)

        rec = list(map(list, rec_lines.split("\n")))
        mund = list(map(is_space_list, mund_lines.split("\n")))

        rooms[roomname] = Room(rec,mund)
    return rooms

class Dir(Enum):
    RIGHT = (+1, 0)
    DOWN = (0, +1)
    LEFT = (-1, 0)
    UP = (0, -1)

def calculate_paths_from_to(from_pos:Position, to_pos:Position, m:Map) -> int:
    return opt.shortest_path(from_pos, four_directions,lambda pos:pos == to_pos, m)

four_sides = "tlrb"

mundane_paths = [
          "tl", "tr", "tb",
    "lt",       "lr", "lb",
    "rt", "rl",       "rb",
    "bt", "bl", "br"
]

def path_to_delta(path_str) -> Position:
    dx = 0
    dy = 0
    match path_str[0]:
        case "l": dx += +1
        case "r": dx += -1
        case "t": dy += +1
        case "b": dy += -1
    match path_str[1]:
        case "l": dx += -1
        case "r": dx += +1
        case "t": dy += -1
        case "b": dy += +1
    return (dx,dy)


def side_to_position(side:str, m:Map) -> Position:
    maxx = len(m) - 1
    maxy = len(m[0]) - 1
    match side:
        case "t": return (maxx//2, 0      )
        case "l": return (0,       maxy//2)
        case "r": return (maxx,    maxy//2)
        case "b": return (maxx//2, maxy   )

def calculate_paths_cost_through_mundane(mundane:Map) -> dict[str,int]:
    """returns the possible ways through the mundane of a room"""
    paths = {}
    for path in mundane_paths:
        assert(len(path) == 2)
        from_pos = side_to_position(path[0], mundane)
        to_pos   = side_to_position(path[1], mundane)
        cost = calculate_paths_from_to(from_pos, to_pos, mundane)
        if cost != None:
            paths[path] = cost
    return paths

class Context:
    def __init__(self, roomid:str, rooms:Rooms):
        self.roomid = roomid
        self.rooms  = rooms

# Position is now mainly between the recursive rooms
# 0123456789A
#0
#1 9 2 t t 9
#2
#3 2 9 2 9 t
#4
#5 T T t 2 T
#6
#7 t t t 2 9
#8
#9 9 9 t 9 t
#A

def move_recursive(path:str, p:Position, context) -> Position:
    myroom:Room = context.rooms[context.roomid]
    (dx,dy) = path_to_delta(path[0]+" ")
    #print(f"{path}:{p[0]}+{dx} {p[1]}+{dy}")
    if not myroom.position_is_valid(((p[0]+dx)//2,(p[1]+dy)//2)):
        return None ## out of map
    room_id_to_cross = myroom.rec_at(((p[0]+dx)//2,(p[1]+dy)//2))
    room_to_cross:Room = context.rooms[room_id_to_cross]
    if path in room_to_cross.mundane_costs:
        costs = room_to_cross.mundane_costs[path] # maybe we need to + 1
        (dx,dy) = path_to_delta(path)
        return ((p[0]+dx,p[1]+dy), costs)
    return None

# curry
def move_recursive_function(path:str):
    return lambda p,context:move_recursive(path,p,context)


def calculate_paths_cost_recursive(roomid, rooms:Rooms) -> int:
    myroom = rooms[roomid]
    maxx = len(myroom.recursive[0]) * 2
    context = Context(roomid, rooms)
    move_actions = list(map(move_recursive_function,mundane_paths))
    best_c = None
    for l in range(len(myroom.recursive)+1):
        from_pos = (0,l*2)
        c = opt.cheapest_path(from_pos, move_actions, lambda pos:pos[0] == maxx, context)
        print(f"{from_pos}:{c}")
        if not c is None:
            if best_c is None or best_c > c:
                best_c = c
    return best_c
