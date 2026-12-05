import re

Display = int

class Button:
    def push(self, display:Display) -> Display:
        raise Exception("not implemented")

    def push_safe(self, display:Display) -> Display:
        new = self.push(display)
        if new <= 9999:
            return new
        return display

class DigitButton(Button):
    regex = re.compile('\\[(\d)\\]')
    def __init__(self, s:str):
        m = DigitButton.regex.match(s)
        self.digit = int(m.group(1))

    def push(self, display:Display) -> Display:
        return int(str(display)+str(self.digit))

class MulButton(Button):
    regex = re.compile('\\[\\*(\d+)\\]')
    def __init__(self, s:str):
        m = MulButton.regex.match(s)
        self.digit = int(m.group(1))

    def push(self, display:Display) -> Display:
        return display * self.digit

class DivButton(Button):
    regex = re.compile('\\[/(\d+)\\]')
    def __init__(self, s:str):
        m = DivButton.regex.match(s)
        self.digit = int(m.group(1))

    def push(self, display:Display) -> Display:
        return display // self.digit

class ReplButton(Button):
    regex = re.compile('\\[(\d)->(\d)]')
    def __init__(self, s:str):
        m = ReplButton.regex.match(s)
        self.old = int(m.group(1))
        self.new = int(m.group(2))

    def push(self, display:Display) -> Display:
        return int(str(display).replace(str(self.old), str(self.new)))

class OctButton(Button):
    regex = re.compile('\\[oct]')
    def __init__(self, s:str):
        pass

    def push(self, display:Display) -> Display:
        return int(oct(display)[2:])


class BkspButton(Button):
    regex = re.compile('\\[bksp]')
    def __init__(self, s:str):
        pass

    def push(self, display:Display) -> Display:
        s = str(display)[:-1]
        if s == "":
            return 0
        return int(s)


buttonTypes = [DigitButton, MulButton, DivButton, ReplButton, OctButton, BkspButton]

def parse_button(s: str) -> Button:
    for type in buttonTypes:
        if type.regex.match(s):
            return type(s)
    raise Exception(f"Cannot parse button {s}.")

def push_button(display: Display, button:Button) -> Display:
    return button.action(display)

def push_any_three_buttons(buttons:list[Button]) -> list[Display]:
    displays = set()
    displays.add(0)
    for b1 in buttons:
        displays.add(b1.push(0))
        for b2 in buttons:
            displays.add(b2.push(b1.push(0)))
            for b3 in buttons:
                displays.add(b3.push(b2.push(b1.push(0))))
    return list(sorted(displays))

def push_any_buttons(buttons:list[Button]) -> list[Display]:
    displays = set()
    todo = list()
    displays.add(0)
    todo.append(0)
    while len(todo) > 0:
        display = todo.pop()
        for b1 in buttons:
            new = b1.push_safe(display)
            if not new in displays:
                displays.add(new)
                todo.append(new)
    return list(sorted(displays))

if __name__ == '__main__':
    with open('input5.txt', 'r') as input_file:
        input = input_file.read()

    buttons = list(map(parse_button, input.split()))
    print(sum(push_any_three_buttons(buttons)))
    print(sum(push_any_buttons(buttons)))
