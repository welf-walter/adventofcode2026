
traces = list("|-F7LJ")

Mainboard = list[str]

def add_traces(old:Mainboard) -> tuple[Mainboard,int]:
    h = len(old)
    w = len(old[0])
    changes = 0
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
                    changes += 1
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
                    changes += 1
            newline = newline + c
        newlines.append(newline)
    return (newlines, changes)

def add_all_traces(old:Mainboard) -> Mainboard:
    while True:
        (new_mb, changes) = add_traces(old)
        #print("\n".join(new_mb))
        #print(f"{changes}")
        if changes == 0:
            return new_mb
        old = new_mb

def trace_cost(trace) -> int:
    match trace:
        case "|": return 2
        case "-": return 3
        case "F": return 5
        case "7": return 7
        case "L": return 11
        case "J": return 13
    return 0

def calculate_costs(mainboard:Mainboard) -> int:
    costs = 0
    h = len(mainboard)
    w = len(mainboard[0])
    for y in range(h):
        line = mainboard[y]
        for x in range(w):
            posfactor = 1 + y + x * 1000
            #print(f"{trace_cost(line[x])}*{posfactor}")
            costs += trace_cost(line[x]) * posfactor
    return costs

if __name__ == '__main__':
    with open('input9.txt', 'r') as input_file:
        input = input_file.read()

    mainboard = add_all_traces(input.split("\n"))
    costs = calculate_costs(mainboard)
    print(costs)
