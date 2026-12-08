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

def extended(i):
    match i:
        case 1:return 1

        case 2:return 2+1
        case 3:return 2

        case 4:return 3+2
        case 5:return 3+1
        case 6:return 3

        case 7:return 4+3
        case 8:return 4+2
        case 9:return 4+1
        case 10:return 4
    return NotImplemented


def find_password_index(seed:Seed, index:int):
    i = index
    while i > len(seed):
        i = extended(i-len(seed))
    return i


if __name__ == '__main__':
    with open('input8.txt', 'r') as input_file:
        input = input_file.read()

    (seed, pwstart, pwlen) = parse(input)
    pw = find_password(seed, pwstart, pwlen)
    print(pw)
