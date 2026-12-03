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
    if y2 - y1 != x2 - x1:
        raise Exception(f"It is no square from ({x1},{y1}) to ({x2},{y2})")
    print("("+str(x1)+","+str(y1)+") in forest: "+str((x1,y1) in forest))
    print("("+str(x2)+","+str(y1)+") in forest: "+str((x2,y1) in forest))
    print("("+str(x1)+","+str(y2)+") in forest: "+str((x1,y2) in forest))
    print("("+str(x2)+","+str(y2)+") in forest: "+str((x2,y2) in forest))
    return \
        (x1,y1) in forest and \
        (x2,y1) in forest and \
        (x1,y2) in forest and \
        (x2,y2) in forest

def count_squares(forest: Forest) -> int:
    print(forest)
    num_of_squares = 0
    for tree1 in forest:
        (x1,y1) = tree1
        for tree2 in forest:
            (x2,y2) = tree2
            if x1 >= x2 or y1 >= y2:
                # only consider if tree2 is lower right of tree1
                continue
            if y2 - y1 != x2 - x1:
                # only consider squares
                continue
            if has_forest_square(forest, tree1, tree2) == True:
                num_of_squares += 1
                print(tree1, tree2)
    return num_of_squares
