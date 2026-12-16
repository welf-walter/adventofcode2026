import unittest
import day12
from day12 import Room, parse

example = """Room "T":

92tt9
2929t
TTt2T
ttt29
99t9t

##.##
##..#
..#..
#...#
##.##


Room "t":

t9tt9
9t2tt
t9t9t
tt22t
9tt29

##.##
##..#
..#..
#..##
##.##


Room "9":

92229
ttt9t
t2ttt
t9t29
9tt9t

##.##
###.#
..#..
#.###
##.##


Room "2":

92299
222t2
222t2
9t222
29229

##.##
#..##
..#..
##..#
##.##"""

class TestRoom(unittest.TestCase):

    def test_parse(self):
        rooms = parse(example)
        self.assertEqual(len(rooms), 4)
        self.assertEqual(list(rooms), list("Tt92"))
        self.assertEqual(rooms["2"].recursive[1], list("222t2"))
        self.assertEqual(rooms["2"].mundane[1], [False, True, True, False, False]) # "#..##"
        self.assertEqual(rooms["T"].rec_at((4,1)), "t")

    def test_mundane(self):
        rooms = parse(example)
        self.assertTrue(isinstance(rooms["T"].mundane, list))
        self.assertEqual(day12.calculate_paths_from_to((0,2),(4,2),rooms["T"].mundane),6)
        self.assertEqual(day12.calculate_paths_from_to((0,2),(2,0),rooms["T"].mundane),8)

        paths_T = day12.calculate_paths_cost_through_mundane(rooms["T"].mundane)
        self.assertEqual(paths_T, {
            "tl": 8, "tr": 4, "tb": 6,
            "lt": 8, "lr": 6, "lb": 4,
            "rt": 4, "rl": 6, "rb": 4,
            "bt": 6, "bl": 4, "br": 4})

        paths_t = day12.calculate_paths_cost_through_mundane(rooms["t"].mundane)
        self.assertEqual(paths_t, {"tr": 4, "lb": 4, "rt": 4, "bl": 4})

        paths_9 = day12.calculate_paths_cost_through_mundane(rooms["9"].mundane)
        self.assertEqual(paths_9, {})

        paths_2 = day12.calculate_paths_cost_through_mundane(rooms["2"].mundane)
        self.assertEqual(paths_2, {"tl":4, "lt":4, "rb": 4, "br": 4})

    def test_move(self):
        self.assertEqual(day12.path_to_delta("lr"),(2,0))
        self.assertEqual(day12.path_to_delta("tr"),(1,1))
        self.assertEqual(day12.path_to_delta("bl"),(-1,-1))

        rooms = parse(example)
        for room in rooms:
            rooms[room].calc_mundane_costs()
        context = day12.Context("T", rooms)
        self.assertEqual(day12.move_recursive("tr", (5,0), context),((6,1),4))
        self.assertEqual(day12.move_recursive("tb", (5,0), context),None)



    def test_recursive(self):
        rooms = parse(example)
        for room in rooms:
            rooms[room].calc_mundane_costs()
        c = day12.calculate_paths_cost_recursive("T", rooms)
        self.assertEqual(c, 40)



if __name__ == '__main__':
    unittest.main()
