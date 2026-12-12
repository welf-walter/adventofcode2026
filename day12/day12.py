import re

regex = re.compile('Room "(.)":')

class Room:
    def __init__(self, recursive:list[list[str]], mundane:list[list[bool]]):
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
