import unittest

class Counter:
    def parse(self, inputString):
        """Expect a list of numbers. Returns a list of ints."""
        lines = inputString.split()
        #return list(map(lambda x: int(x), lines))
        return list(map(int, lines))
