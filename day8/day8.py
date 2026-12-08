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
    return password + (password[step-1:step+step-1][::-1])

def find_password(seed:Seed, pw_start:int, pw_len:int):
    s = seed
    for step in range(1,99):
        if len(s) >= pw_start + pw_len:
            return s[pw_start-1:pw_start+pw_len-1]
        s = extend(s, step)
    raise NotImplemented

if __name__ == '__main__':
    with open('input8.txt', 'r') as input_file:
        input = input_file.read()

    (seed, pwstart, pwlen) = parse(input)
    pw = find_password(seed, pwstart, pwlen)
    print(pw)
