from enum import IntEnum

class Color(IntEnum):
    RED = 0
    ORANGE = 1
    YELLOW = 2
    GREEN = 3
    BLUE = 4
    VIOLET = 5
    COUNT = 6  

    def from_char(s:str): # -> Color
        str2color = {
            "r":Color.RED,
            "o":Color.ORANGE,
            "y":Color.YELLOW,
            "g":Color.GREEN,
            "b":Color.BLUE,
            "v":Color.VIOLET
        }
        return str2color[s]

def color_at_position(position:int) -> Color:
    return Color(position % Color.COUNT)

def goto(position:int, color:Color) -> int:
    position += 1
    while color_at_position(position) != color:
        position += 1
    return position

def run_program(program:str) -> int:
    position = 0
    for c in program:
        color = Color.from_char(c)
        position = goto(position, color)
    return position

if __name__ == '__main__':
    with open('input1.txt', 'r') as input_file:
        input = input_file.read()

    position = run_program(input)
    print(position)
