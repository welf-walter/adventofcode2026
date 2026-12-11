import re

regex = re.compile('\\[(\d)\\]')


class Condition:
    IS_GREATER = ">"
    IS_LOWER = "<"

    def __init__(self, operator, comparand:int):
        assert(operator in (Condition.IS_GREATER, Condition.IS_LOWER))
        self.operator = operator
        assert(isinstance(comparand,int))
        self.comparand = comparand

    def __eq__(self, other):
        return self.operator == other.operator and self.comparand == other.comparand

    def eval(self, acc:int) -> bool:
        match self.operator:
            case Condition.IS_GREATER:
                return acc > self.comparand
            case Condition.IS_LOWER:
                return acc < self.comparand

class Instruction:
    def __init__(self, subacc:bool, to_add:int, condition:Condition):
        self.subacc = subacc
        self.to_add = to_add
        self.condition = condition

    def __eq__(self, other):
        return self.subacc == other.subacc and self.to_add == other.to_add and self.condition == other.condition

    regex_add = re.compile('acc = acc \+ (-?\d+)( if acc ([<>]) (-?\d+))?')
    regex_sub = re.compile('acc = (-?\d+) - acc( if acc ([<>]) (-?\d+))?')

    def parse(line:str):
        m = Instruction.regex_add.match(line)
        if not m is None:
             condition = None
             if not m.group(2) is None:
                  condition = Condition(m.group(3), int(m.group(4)))
             return Instruction(False, int(m.group(1)), condition)

        m = Instruction.regex_sub.match(line)
        if not m is None:
             condition = None
             if not m.group(2) is None:
                  condition = Condition(m.group(3), int(m.group(4)))
             return Instruction(True, int(m.group(1)), condition)

        raise Exception(f"Could not parse {line}")

    def execute(self, acc:int) -> int:
        if not self.condition is None:
            if not self.condition.eval(acc):
                return acc
        if self.subacc:
            return self.to_add - acc
        else:
            return acc + self.to_add

    def execute_inverse(self, newacc:int) -> list[int]:
        if self.subacc:
            oldacc = self.to_add - newacc
        else:
            oldacc = newacc - self.to_add
        if self.condition is None:
            return [oldacc]
        possible_start = []
        if self.condition.eval(oldacc):
            possible_start.append(oldacc)
        if not self.condition.eval(newacc):
            possible_start.append(newacc)
        return possible_start

was_there = set()

def run_program_inverse(instructions, endvalue, ip) -> set[int]:

    # avoid duplicate effort
    if (endvalue, ip) in was_there:
        print("x")
        return set()
    was_there.add((endvalue,ip))

    if ip < 0:
        return {endvalue}

    i = instructions[ip]
    starts = i.execute_inverse(endvalue)
    #if ip % 10 == 0:
    #print(f"{ ip }: {starts} -> {endvalue}")
    #print(f"{ '/' * ip / 10 } {starts} -> {endvalue}")
    match len(starts):
        case 0:
            return set()
        case 1:
            return run_program_inverse(instructions, starts[0], ip - 1)
        case 2:
            a = run_program_inverse(instructions, starts[0], ip - 1)
            b = run_program_inverse(instructions, starts[1], ip - 1)
            return a | b
        case x:
            raise Exception(x)


if __name__ == '__main__':
    with open('input11.txt', 'r') as input_file:
        input = input_file.read()

    lines = input.split("\n")
    instructions = list(map(Instruction.parse,lines))

    # part 1
    acc = 2026
    for i in instructions:
        acc = i.execute(acc)
    print(acc)

    # part 2
    locations2026 = run_program_inverse(instructions, 2026, len(instructions)-1)
    print(locations2026)