import re
from enum import Enum
from map2d import Map, Position, four_directions
import opt

regex = re.compile('Room "(.)":')

class Room:
    def __init__(self, recursive:list[list[str]], mundane:Map):
        self.recursive = recursive
        self.mundane = mundane

def is_space(char):
    assert(char in ".#")
    return char == "."

def is_space_list(line):
    return list(map(is_space,line))
    

def parse(input:str) -> dict[str,Room]:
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

def side_to_position(side:str, m:Map) -> Position:
    maxx = len(m) - 1
    maxy = len(m[0]) - 1
    match side:
        case "t": return (maxx//2, 0      )
        case "l": return (0,       maxy//2)
        case "r": return (maxx,    maxy//2)
        case "b": return (maxx//2, maxy   )

def calculate_paths_cost_through_mundane(mundane:Map) -> list[tuple[str,int]]:
    """returns the possible ways through the mundane of a room"""
    paths = []
    for path in mundane_paths:
        assert(len(path) == 2)
        from_pos = side_to_position(path[0], mundane)
        to_pos   = side_to_position(path[1], mundane)
        cost = calculate_paths_from_to(from_pos, to_pos, mundane)
        if cost != None:
            paths.append((path, cost))
    return paths
