import re

Location = str
Coordinates = tuple[int, int]

class Instruction:
    def __init__(self, location:Location):
        self.location = location

    def coordinates() -> Coordinates:
        raise Exception("abstract method not implemented")

class AbsoluteInstruction(Instruction):
    pattern = re.compile("(\w+) is at (\d+),(\d+)")

    def matches(s:str) -> bool:
        return AbsoluteInstruction.pattern.fullmatch(s) != None

    def __init__(self, location, x, y):
        self.location = location
        self.x = int(x)
        self.y = int(y)

    def __eq__(self, other): 
        if not isinstance(other, AbsoluteInstruction):
            # don't attempt to compare against unrelated types
            return NotImplemented
        return self.location == other.location and self.x == other.x and self.y == other.y

    def parse(s:str):
        m = AbsoluteInstruction.pattern.fullmatch(s)
        return AbsoluteInstruction(m.group(1), m.group(2), m.group(3))

class RelativeInstruction(Instruction):
    pattern = re.compile("(\w+) is (.\d+),(.\d+) from (\w+)")

    def matches(s:str) -> bool:
        return RelativeInstruction.pattern.fullmatch(s) != None

    def __init__(self, location, dx, dy, anchor):
        self.location = location
        self.dx = int(dx)
        self.dy = int(dy)
        self.anchor = anchor

    def __eq__(self, other): 
        if not isinstance(other, RelativeInstruction):
            # don't attempt to compare against unrelated types
            return NotImplemented
        return self.location == other.location and self.dx == other.dx and self.dy == other.dy and self.anchor == other.anchor

    def parse(s:str):
        m = RelativeInstruction.pattern.fullmatch(s)
        return RelativeInstruction(m.group(1), m.group(2), m.group(3), m.group(4))

class BetweenInstruction(Instruction):
    pattern = re.compile("(\w+) is between (\w+) and (\w+)")

    def matches(s:str) -> bool:
        return BetweenInstruction.pattern.fullmatch(s) != None

    def __init__(self, location, a, b):
        self.location = location
        self.a = a
        self.b = b

    def __eq__(self, other): 
        if not isinstance(other, BetweenInstruction):
            # don't attempt to compare against unrelated types
            return NotImplemented
        return self.location == other.location and self.a == other.a and self.b == other.b

    def parse(s:str):
        m = BetweenInstruction.pattern.fullmatch(s)
        return BetweenInstruction(m.group(1), m.group(2), m.group(3))

InstructionTypes = (AbsoluteInstruction, RelativeInstruction, BetweenInstruction)

def parse(s:str) -> Instruction:
    for type in InstructionTypes:
        if type.matches(s):
            return type.parse(s)
