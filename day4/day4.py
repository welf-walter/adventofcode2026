BarcodePattern = str # containing "roygbv?"
Barcode = str # containing "roygbv"
Instruction = str # containing "roygbv"

def generate_barcode(instruction:Instruction, length:int) -> Barcode:
    il = len(instruction)
    barcode = Barcode()
    for i in range(length):
        barcode = barcode + instruction[i%il]
    return barcode


#def instruction_prints_barcodepattern(instruction:Instruction, bp:BarcodePattern):
#    l = len(barcode)
#    genera
#    wh
