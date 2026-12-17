BarcodePattern = str # containing "roygbv?"
Barcode = str # containing "roygbv"
Instruction = str # containing "roygbv"

colors = "roygbv"

def generate_barcode(instruction:Instruction, length:int) -> Barcode:
    il = len(instruction)
    barcode = Barcode()
    for i in range(length):
        barcode = barcode + instruction[i%il]
    return barcode

def barcode_matches(barcode:Barcode, pattern:BarcodePattern):
    assert len(barcode) == len(pattern)
    for i in range(len(barcode)):
        if pattern[i] != '?' and pattern[i] != barcode[i]:
            return False

    return True

def find_minimal_instruction_int(instr:Instruction, pattern:BarcodePattern) -> Instruction:
    """continue to build up instruction until pattern can be generated"""
    # are we already complete?
    if instr != "" and barcode_matches(generate_barcode(instr, len(pattern)), pattern):
        return instr
    # can we add an instruction?
    if len(instr) >= len(pattern):
        return None

    i = len(instr)

    if pattern[i] != "?":
        return find_minimal_instruction_int(instr + pattern[i], pattern)

    possible_instrs = list()
    for i_try in colors:
        instr_new = find_minimal_instruction_int(instr + i_try, pattern)
        if instr_new != None:
            possible_instrs.append(instr_new)

    if len(possible_instrs) > 0:
        sorted_instrs = sorted(possible_instrs, key=len)
        return sorted_instrs[0]
    else:
        return None # did not find any way to generate it

def find_minimal_instruction(pattern:BarcodePattern):
    return find_minimal_instruction_int("", pattern)

def find_matching_instruction(length: int, result: BarcodePattern) -> Barcode:
    """find an instruction list with the given length that can generate the result
       return None if not possible
    """
    barcode = list("?" * length)
    for i in range(len(result)):
        ip = i % length
        if result[i] != "?":
            if barcode[ip] == "?":
                barcode[ip] = result[i]
            else: 
                if barcode[ip] != result[i]:
                    return None

    # convert list to string
    barcode = "".join(barcode)

    # set arbitrary instructions to default ("r")
    barcode.replace("?", "r")
    return barcode


if __name__ == '__main__':
    with open('input4.txt', 'r') as input_file:
        input = input_file.read()

    pattern_list = input.split("\n")
    costs = 0
    for pattern in pattern_list:
        instr = find_minimal_instruction(pattern)
        costs += len(instr)
    print(costs)
