import re

Display = int

class Button:
    def action(display:Display) -> Display:
        raise Exception("not implemented")

class DigitButton(Button):
    regex = re.compile('\\[(\d)\\]')
    def __init__(self, s:str):
        m = DigitButton.regex.match(s)
        self.digit = int(m.group(1))

    def push(self, display:Display) -> Display:
        return self.digit

class MulButton(Button):
    regex = re.compile('\\[\\*(\d)\\]')
    def __init__(self, s:str):
        m = MulButton.regex.match(s)
        self.digit = int(m.group(1))

class DivButton(Button):
    regex = re.compile('\\[/(\d)\\]')
    def __init__(self, s:str):
        m = DivButton.regex.match(s)
        self.digit = int(m.group(1))

class ReplButton(Button):
    regex = re.compile('\\[(\d)->(\d)]')
    def __init__(self, s:str):
        m = ReplButton.regex.match(s)
        self.old = int(m.group(1))
        self.new = int(m.group(2))

class OctButton(Button):
    regex = re.compile('\\[oct]')
    def __init__(self, s:str):
        pass

class BkspButton(Button):
    regex = re.compile('\\[bksp]')
    def __init__(self, s:str):
        pass

buttonTypes = [DigitButton, MulButton, DivButton, ReplButton, OctButton, BkspButton]

def parse_button(s: str) -> Button:
    for type in buttonTypes:
        if type.regex.match(s):
            return type(s)
    raise Exception(f"Cannot parse button {s}.")

def push_button(display: Display, button:Button) -> Display:
    return button.action(display)
