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
    return \
        (x1,y1) in forest and \
        (x2,y1) in forest and \
        (x1,y2) in forest and \
        (x2,y2) in forest

def has_forest_rotated_square(forest: Forest, tree1: Tree, tree2: Tree) -> bool:
    """Is there a square from (x1,y1) to (x2,y2)?"""
    (x1, y1) = tree1
    (x2, y2) = tree2
    dx = x2 - x1
    dy = y2 - y1
    (x,y)= tree1
    if not (x,y) in forest: return False
    (x,y) = (x+dx,y+dy)
    assert (x,y) == tree2
    if not (x,y) in forest: return False
    (x,y) = (x-dy,y+dx)
    if not (x,y) in forest: return False
    (x,y) = (x-dx,y-dy)
    if not (x,y) in forest: return False
    (x,y) = (x+dy,y-dx)
    assert (x,y) == tree1
    return True


def count_squares(forest: Forest) -> int:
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
                #print(tree1, tree2)
    return num_of_squares

def count_rotated_squares(forest: Forest) -> int:
    num_of_squares = 0
    for tree1 in forest:
        (x1,y1) = tree1
        for tree2 in forest:
            (x2,y2) = tree2
            if x1 >= x2 or y1 > y2:
                # only consider if tree2 is lower-or-equal and right of tree1
                continue
            if has_forest_rotated_square(forest, tree1, tree2) == True:
                num_of_squares += 1
                #print(tree1, tree2)
    return num_of_squares

if __name__ == '__main__':
    with open('input3.txt', 'r') as input_file:
        input = input_file.read()

    forest = parse_forest(input)
    print(count_squares(forest))
    print(count_rotated_squares(forest))
