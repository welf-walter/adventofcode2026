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
