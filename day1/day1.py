import unittest

class Counter:

    def parse(self, inputString: str) -> list[int]:
        """Expect a list of numbers. Returns a list of ints."""
        lines = inputString.split()
        #return list(map(lambda x: int(x), lines))
        return list(map(int, lines))

    def countIds(idList: list[int]) -> dict[int,int]:
        """Count how often each id occurs"""
        d = dict()
        for id in idList:
            if id in d:
                d[id] += 1
            else:
                d[id] = 1
        return d
