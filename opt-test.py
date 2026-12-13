import unittest
import opt

class TestState(opt.State):
    def __init__(self, value):
        self.value = value

    def __str__(self):
        return str(f"[{ self.value }]")

class Double(opt.Action):
    def do(before:TestState) -> TestState:
        return TestState(before.value * 2)

class Decrement(opt.Action):
    def do(before:TestState) -> TestState:
        return TestState(before.value - 1)

class TestOpt(unittest.TestCase):
    def test_shortest_path(self):

        # 1 -> 3
        # 1 *2 -> 2 *2 -> 4 -1 -> 3
        self.assertEqual(opt.shortest_path(TestState(1), [Double, Decrement], lambda s:s.value == 3), 3)

        # 5 -> 12
        # 5 -1 -> 4 -1 -> 3 *2 -> 6 *2 -> 12
        self.assertEqual(opt.shortest_path(TestState(5), [Double, Decrement], lambda s:s.value == 12), 4)

if __name__ == '__main__':
    unittest.main()
