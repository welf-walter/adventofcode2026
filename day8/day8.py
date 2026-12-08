import re
Seed = str
Password = str

def parse(input:str) -> tuple[Seed,int,int]:
    regex = re.compile("""Seed: (\w+)
Password start: (\d+)
Password length: (\d+)""")
    m = regex.match(input)
    return m.group(1), int(m.group(2)), int(m.group(3))

def extend(password:Password, step:int) -> Password:
    return password+password[step+step:step:-1]
