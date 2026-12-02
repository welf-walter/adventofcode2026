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

    def to_char(s) -> str:
        str2color = {
            Color.RED:"r",
            Color.ORANGE:"o",
            Color.YELLOW:"y",
            Color.GREEN:"g",
            Color.BLUE:"b",
            Color.VIOLET:"v"
        }
        return str2color[s]

    def color_preferences(current):
        """ list of colors: most far away first """
        match current:
            case Color.RED: return [Color.RED, Color.VIOLET, Color.BLUE, Color.GREEN, Color.YELLOW, Color.ORANGE]
            case Color.VIOLET: return [Color.VIOLET, Color.BLUE, Color.GREEN, Color.YELLOW, Color.ORANGE, Color.RED]
            case Color.BLUE: return [Color.BLUE, Color.GREEN, Color.YELLOW, Color.ORANGE, Color.RED, Color.VIOLET]
            case Color.GREEN: return [Color.GREEN, Color.YELLOW, Color.ORANGE, Color.RED, Color.VIOLET, Color.BLUE]
            case Color.YELLOW: return [Color.YELLOW, Color.ORANGE, Color.RED, Color.VIOLET, Color.BLUE, Color.GREEN]
            case Color.ORANGE: return [Color.ORANGE, Color.RED, Color.VIOLET, Color.BLUE, Color.GREEN, Color.YELLOW]
        raise current + " is a strange color"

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

def reorder_program(program:str) -> int:
    position = 0
    while program != "":
        current = color_at_position(position)
        pref = current.color_preferences()
        for nextcolor in pref:
            c = nextcolor.to_char()
            if c in program:
                #print(c)
                program = program.replace(c, "", 1)
                position = goto(position, nextcolor)
                break
    return position

if __name__ == '__main__':
    with open('input1.txt', 'r') as input_file:
        input = input_file.read()

    position = run_program(input)
    print(position)
    position = reorder_program(input)
    print(position)
