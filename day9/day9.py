
traces = list("|-F7LJ")

Mainboard = list[str]

def add_traces(old:Mainboard) -> Mainboard:
    h = len(old)
    w = len(old[0])
    newlines = []
    for y in range(h):
        line = old[y]
        newline = ""
        for x in range(w):
            c = line[x]
            if c == ".":
                # can we connect?
                left = x > 0 and line[x-1] in "-FL"
                right = x < w-1 and line[x+1] in "-7J"
                above = y > 0 and old[y-1][x] in "|F7"
                below = y < h-1 and old[y+1][x] in "|LJ"
                sum = (1 if left else 0) + (1 if right else 0) + (1 if above else 0) + (1 if below else 0)
                if sum > 2:
                    raise Exception(f"Sum is {sum} at {x}:{y}")
                if sum == 2:
                    if left and right:
                        c = "-"
                    elif above and below:
                        c = "|"
                    elif left and above:
                        c = "J"
                    elif right and above:
                        c = "L"
                    elif left and below:
                        c = "7"
                    elif right and below:
                        c = "F"
                    else:
                        raise NotImplemented
            if c == ".":
                # can we be sure we can not connect?
                left = x == 0 or line[x-1] in "#|7J"
                right = x == w-1 or line[x+1] in "#|FL"
                above = y == 0 or old[y-1][x] in "#-LJ"
                below = y == h-1 or old[y+1][x] in "#-F7"
                sum = (1 if left else 0) + (1 if right else 0) + (1 if above else 0) + (1 if below else 0)
                if sum > 2:
                    raise Exception(f"Sum is {sum} at {x}:{y}")
                if sum == 2:
                    if left and right:
                        c = "|"
                    elif above and below:
                        c = "-"
                    elif left and above:
                        c = "F"
                    elif right and above:
                        c = "7"
                    elif left and below:
                        c = "L"
                    elif right and below:
                        c = "J"
                    else:
                        raise NotImplemented
            newline = newline + c
        newlines.append(newline)
    return newlines
