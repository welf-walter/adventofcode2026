import re

Location = str
Coordinates = tuple[int, int]
Memory = dict[Location, Coordinates]
Instructions = dict[Location, Coordinates]

class Instruction:
    def __init__(self, location:Location):
        self.location = location

    def coordinates(self, mem:Memory, instructions:Instructions) -> Coordinates:
        raise Exception("abstract method not implemented")
    def add_to_instructions(self, instructions:Instructions):
        instructions[self.location] = self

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

    def coordinates(self, mem:Memory, instructions:Instructions) -> Coordinates:
        return (self.x,self.y)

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

    def coordinates(self, mem:Memory, instructions:Instructions) -> Coordinates:
        if not self.anchor in mem:
            if not self.anchor in instructions:
                raise Exception(f"Undefined instruction {self.anchor} for {self.location}")
            mem[self.anchor] = instructions[self.anchor].coordinates(mem, instructions)
        a = mem[self.anchor]
        return (a[0] + self.dx,a[1] + self.dy)

    def add_to_instructions(self, instructions:Instructions):
        instructions[self.location] = self
        instructions[self.anchor] = RelativeInstruction(self.anchor, -self.dx, -self.dy, self.location)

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

    def coordinates(self, mem:Memory, instructions:Instructions) -> Coordinates:
        if not self.a in mem:
            if not self.a in instructions:
                raise Exception(f"Undefined instruction {self.a} for {self.location}")
            mem[self.a] = instructions[self.a].coordinates(mem, instructions)
        if not self.b in mem:
            if not self.b in instructions:
                raise Exception(f"Undefined instruction {self.b} for {self.location}")
            mem[self.b] = instructions[self.b].coordinates(mem, instructions)
        a = mem[self.a]
        b = mem[self.b]
        return ((a[0] + b[0])//2, (a[1] + b[1])//2)

    def add_to_instructions(self, instructions:Instructions):
        instructions[self.location] = self
        instructions[self.a] = BeyondInstruction(self.a, self.location, self.b)
        instructions[self.b] = BeyondInstruction(self.b, self.location, self.a)

class BeyondInstruction(Instruction):
    #pattern = re.compile("(\w+) is beyond (\w+) from (\w+)")

    def __init__(self, location, a, b):
        self.location = location
        self.a = a
        self.b = b

    def __eq__(self, other): 
        if not isinstance(other, BetweenInstruction):
            # don't attempt to compare against unrelated types
            return NotImplemented
        return self.location == other.location and self.a == other.a and self.b == other.b

    def coordinates(self, mem:Memory, instructions:Instructions) -> Coordinates:
        if not self.a in mem:
            if not self.a in instructions:
                raise Exception(f"Undefined instruction {self.a} for {self.location}")
            mem[self.a] = instructions[self.a].coordinates(mem, instructions)
        if not self.b in mem:
            if not self.b in instructions:
                raise Exception(f"Undefined instruction {self.b} for {self.location}")
            mem[self.b] = instructions[self.b].coordinates(mem, instructions)
        a = mem[self.a]
        b = mem[self.b]
        return (b[0] + 2*(a[0]-b[0]), b[1] + 2*(a[1]- a[1]))


InstructionTypes = (AbsoluteInstruction, RelativeInstruction, BetweenInstruction)

def parse(s:str) -> Instruction:
    for type in InstructionTypes:
        if type.matches(s):
            return type.parse(s)

def parse_all(s:str) -> Instructions:
    lines = s.split("\n")
    instructions = Instructions()
    for line in lines:
        i = parse(line)
        i.add_to_instructions(instructions)
    return instructions

if __name__ == '__main__':
    with open('input7.txt', 'r') as input_file:
        input = input_file.read()

    instructions = parse_all(input)
    mem = Memory()
    shovel = instructions["SHOVEL"].coordinates(mem, instructions)
    print(f"{shovel[0]},{shovel[1]}")

    # todo: we need to also used inverse instructions:
    # if Q is -62,-62 from H
    # then H is 62, 62 from Q
    # but instructions are not uniquely defined:
    #   KC is between PHHH and H
    #   KC is -113,-45 from NCPG
    x = instructions["X"].coordinates(mem, instructions)
    print(f"{x[0]},{x[1]}")
