BarcodePattern = str # containing "roygbv?"
Instruction = str # containing "roygbv"

#colors = "roygbv"
DEFAULT_COLOR = "r"

def find_matching_instruction(length: int, result: BarcodePattern) -> Instruction:
    """find an instruction list with the given length that can generate the result
       return None if not possible
    """
    # print(f"  find instructions for {result} with length {length}")
    instructions = list("?" * length)
    for i in range(len(result)):
        ip = i % length
        if result[i] != "?":
            if instructions[ip] == "?":
                instructions[ip] = result[i]
            else: 
                if instructions[ip] != result[i]:
                    return None
        bcstr = "".join(instructions)
        # print(f"  {i}: current instructions = {bcstr}")

    # convert list to string
    instructions = "".join(instructions)

    # set arbitrary instructions to default color
    instructions = instructions.replace("?", DEFAULT_COLOR)
    return instructions

def find_minimal_instruction(pattern:BarcodePattern) -> Instruction:
    # print(f"Find instructions for {pattern}")
    for l in range(1, len(pattern)+1):
        instructions = find_matching_instruction(l, pattern)
        #print(f"Found with length {l}: {instructions}")
        if instructions:
            return instructions
    raise Exception(f"Could not find instruction for {pattern}!?!")

if __name__ == '__main__':
    with open('input4.txt', 'r') as input_file:
        input = input_file.read()

    # Part 1
    pattern_list = input.split("\n")
    costs = 0
    for pattern in pattern_list:
        instr = find_minimal_instruction(pattern)
        costs += len(instr)
    print(costs)

    # Part 2
    long_pattern = "".join(pattern_list)
    instr = find_minimal_instruction(long_pattern)
    print(len(instr))
