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

def calculate_paths_cost_through_mundane(mundane:list[list[bool]]) -> dict[tuple[Dir]]:
    # ...
    return {(Dir.LEFT,Dir.RIGHT):12}
