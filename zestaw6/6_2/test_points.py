import unittest
from points import Point

class TestPoints(unittest.TestCase):

    def setUp(self):
        self.points_list = [
            Point(-1, 2),
            Point(123, -9),
            Point(3, 4),
            Point(7, -2),
            Point(-5, 12)
        ]
    def test_str_(self):
        a = self.points_list[0]
        b = self.points_list[1]
        self.assertEqual(str(a), "(-1, 2)")
        self.assertEqual(str(b), "(123, -9)")

    def test_repr_(self):
        a = self.points_list[0]
        b = self.points_list[1]
        self.assertEqual(repr(a), "Point(-1, 2)")
        self.assertEqual(repr(b), "Point(123, -9)")

    def test_eq_(self):
        a = self.points_list[0]
        b = self.points_list[1]
        c = self.points_list[0]
        self.assertTrue(a == c)
        self.assertFalse(a == b)

    def test_ne_(self):
        a = self.points_list[0]
        b = self.points_list[1]
        c = self.points_list[0]
        self.assertTrue(a != b)
        self.assertFalse(a != c)

    def test_add_(self):
        a = self.points_list[0]
        b = self.points_list[2]
        c = self.points_list[3]
        self.assertEqual((a + b), Point(2, 6))
        self.assertEqual((b + c), Point(10, 2))

    def test_sub_(self):
        a = self.points_list[0]
        b = self.points_list[2]
        c = self.points_list[3]
        self.assertEqual((a - b), Point(-4, -2))
        self.assertEqual((b - c), Point(-4, 6))

    def test_mul_(self):
        a = self.points_list[0]
        b = self.points_list[2]
        c = self.points_list[3]
        self.assertEqual((a * b), 5)
        self.assertEqual((b * c), 13)

    def test_cross(self):
        a = self.points_list[0]
        b = self.points_list[2]
        c = self.points_list[3]
        self.assertEqual(a.cross(b), -10)
        self.assertEqual(b.cross(c), -34)

    def test_length(self):
        a = self.points_list[2]
        b = self.points_list[4]
        self.assertEqual(a.length(), 5)
        self.assertEqual(b.length(), 13)


if __name__ == "__main__":
    unittest.main()



