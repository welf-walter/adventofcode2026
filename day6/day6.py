Light = int

Connections = list[tuple[int]]
Neighbours = list[Light]

def parse_manual(s:str) -> tuple[set[Light],Connections]:
    lines = s.split("\n")
    lights = set()
    c = Connections()
    for line in lines:
        (astr,bliststr) = line.split("-")
        a = int(astr)
        blist = bliststr.split(",")
        for bstr in blist:
            b = int(bstr)
            lights.add(a)
            lights.add(b)
            c.append((a,b))
    return (list(sorted(lights)), c)
