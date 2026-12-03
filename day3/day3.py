Tree = tuple[int,int]
Forest = set[Tree]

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
    return set(forest)

def has_forest_square(forest: Forest, x1y1: Tree, x2y2: Tree) -> bool:
    """Is there a square from (x1,y1) to (x2,y2)?"""
    (x1, y1) = x1y1
    (x2, y2) = x2y2
    return \
        (x1,y1) in forest and \
        (x2,y1) in forest and \
        (x1,y2) in forest and \
        (x2,y2) in forest
