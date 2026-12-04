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

def barcode_matches(barcode:Barcode, pattern:BarcodePattern) -> tuple[bool,int]:
    assert len(barcode) == len(pattern)
    for i in range(len(barcode)):
        if pattern[i] != '?' and pattern[i] != barcode[i]:
            return (False, i)

    return (True, len(pattern))

def find_minimal_instruction(pattern:BarcodePattern) -> Instruction:
    """continue to build up instruction until pattern can be generated"""

    possible_instrs = [("",0)] # (instr, matchlen)
    while True:
        #sorted_instrs = sorted(possible_instrs, key=lambda s,i: len(s))
        # is already sorted :)
        (shortest_instr, matchlen) = possible_instrs[0]
        del possible_instrs[0]
        #print(f"{ shortest_instr } for { pattern }")
        print(f"{ shortest_instr } matches { matchlen }")
        for i_try in colors:
            instr_new = shortest_instr + i_try
            (matches, matchlen_new) = barcode_matches(generate_barcode(instr_new, len(pattern)), pattern)
            #print(f"{ instr_new }: { matchlen_new} vs { matchlen }")
            if matches:
                return instr_new
            #if matchlen_new > matchlen:
            if matchlen_new >= len(instr_new):
                # not yet finished, but I could match more
                possible_instrs.append((instr_new, matchlen_new))

if __name__ == '__main__':
    with open('input4.txt', 'r') as input_file:
        input = input_file.read()

    # part 1
    #pattern_list = input.split("\n")
    #costs = 0
    #for pattern in pattern_list:
    #    instr = find_minimal_instruction(pattern)
    #    costs += len(instr)
    #print(costs)

    # part 2
    pattern = input.replace("\n","")
    # does not work, takes too long...
    costs2 = len(find_minimal_instruction(pattern))
    print(costs2)