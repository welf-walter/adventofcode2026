BarcodePattern = str # containing "roygbv?"
Barcode = str # containing "roygbv"
Instruction = str # containing "roygbv"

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


#def instruction_prints_barcodepattern(instruction:Instruction, bp:BarcodePattern):
#    l = len(barcode)
#    genera
#    wh
