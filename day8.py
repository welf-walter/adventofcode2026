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
    #block = int(-1/2 +- (Math.sqrt(1/4-2+2*i)))
    match i:
        # Block 1 starts at 1
        case 1:return 1

        # Block 2 starts at 1 + 1
        case 2:return 2+1
        case 3:return 2

        # Block 3 starts at 1 + 1+2
        case 4:return 3+2
        case 5:return 3+1
        case 6:return 3

        # Block 4 starts at 1 + 1+2+3
        case 7:return 4+3
        case 8:return 4+2
        case 9:return 4+1
        case 10:return 4

        # Block 5 starts at 1 + 1+2+3+4 = 1 + (1+4)*4/2
        case 11:return 5+4
        case 12:return 5+3
        case 13:return 5+2
        case 14:return 5+1
        case 15:return 5

        # Block n starts at 1 + (1+n)*n/2 = 1 + 1/2*n + 1/2*nn
    return NotImplemented

# 1/2*n + 1/2*nn + (1-start) = 0
# nn + n + (2-2*start) = 0
# n = -1/2 +- (sqrt(1/4-2+2*start))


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
