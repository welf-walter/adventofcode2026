import unittest
import opt

class TestState(opt.State):
    def __init__(self, value):
        self.value = value

    def __str__(self):
        return str(f"[{ self.value }]")

def double(before:TestState, context:None) -> TestState:
        return TestState(before.value * 2)

def decrement(before:TestState, context:None) -> TestState:
        return TestState(before.value - 1)

def double_with_cost(before:TestState, context:None) -> tuple[TestState,int]:
    return (TestState(before.value * 2), 10)

def increment_with_cost(before:TestState, context:None) -> tuple[TestState,int]:
    return (TestState(before.value + 1), 1)

class TestOpt(unittest.TestCase):
    def test_shortest_path(self):

        # 1 -> 3
        # 1 *2 -> 2 *2 -> 4 -1 -> 3
        self.assertEqual(opt.shortest_path(TestState(1), [double, decrement], lambda s:s.value == 3, None), 3)

        # 5 -> 12
        # 5 -1 -> 4 -1 -> 3 *2 -> 6 *2 -> 12
        self.assertEqual(opt.shortest_path(TestState(5), [double, decrement], lambda s:s.value == 12, None), 4)

    def test_cheapest_path(self):
        # 5 -> 6 -> 7 -> 8 -> 9 -> 10
        self.assertEqual(opt.cheapest_path(TestState(5), [double_with_cost, increment_with_cost], lambda s:s.value == 10, None), 5)
        # 50 -> 100
        self.assertEqual(opt.cheapest_path(TestState(50), [double_with_cost, increment_with_cost], lambda s:s.value == 100, None), 10)
        # 50 -> 100 -> 101
        self.assertEqual(opt.cheapest_path(TestState(50), [double_with_cost, increment_with_cost], lambda s:s.value == 101, None), 11)

if __name__ == '__main__':
    unittest.main()
