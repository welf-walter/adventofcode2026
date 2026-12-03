Tree = tuple[int,int]
Forest = list[Tree]

def parse_forest(input:str) -> Forest:
    forest = list()
    lines = input.split("\n")
    for y in range(len(lines)):
        line = lines[y]
        for x in range(len(line)):
            match line[x]:
                case '#': forest.append((x,y))
                case '.': pass
                case _: raise "Unexpected character "+line[x]
    return forest


