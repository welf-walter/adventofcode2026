import unittest

class Counter:

    def parse(inputString: str) -> list[int]:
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

    def getThreeMostCommonIds(idList: list[int]) -> tuple[int, int, int]:
        countedIds = Counter.countIds(idList)
        sortedIds = sorted(countedIds.items(), key=lambda e: -e[1])
        return (sortedIds[0][0], sortedIds[1][0], sortedIds[2][0])

    def getThreeLeastCommonIds(idList: list[int]) -> tuple[int, int, int]:
        countedIds = Counter.countIds(idList)
        sortedIds = sorted(countedIds.items(), key=lambda e: e[1])
        return (sortedIds[0][0], sortedIds[1][0], sortedIds[2][0])

if __name__ == '__main__':
    with open('input1.txt', 'r') as input_file:
        input = input_file.read()
    (a,b,c) = Counter.getThreeMostCommonIds(Counter.parse(input))
    print(a*b*c)
    (a,b,c) = Counter.getThreeLeastCommonIds(Counter.parse(input))
    print(a*b*c)
