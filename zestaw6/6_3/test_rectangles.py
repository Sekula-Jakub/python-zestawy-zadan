import unittest
from points import Point
from rectangles import Rectangle

class TestRectangle(unittest.TestCase):
    def setUp(self):
        self.rectangle_list = [
            Rectangle(-1, 1, 3, 3),
            Rectangle(3, 4, 7, 7),
            Rectangle(-2, 3, 10, 7)
        ]

    def test_str_(self):
        a = self.rectangle_list[0]
        b = self.rectangle_list[1]
        self.assertEqual(str(a), "[(-1, 1), (3, 3)]")
        self.assertEqual(str(b), "[(3, 4), (7, 7)]")

    def test_repr_(self):
        a = self.rectangle_list[0]
        b = self.rectangle_list[1]
        self.assertEqual(repr(a), "Rectangle(-1, 1, 3, 3)")
        self.assertEqual(repr(b), "Rectangle(3, 4, 7, 7)")

    def test_eq_(self):
        a = self.rectangle_list[0]
        b = self.rectangle_list[1]
        self.assertTrue(a == a)
        self.assertFalse(a == b)

    def test_ne_(self):
        a = self.rectangle_list[0]
        b = self.rectangle_list[2]
        self.assertTrue(a != b)
        self.assertFalse(a != a)

    def test_center(self):
        a = self.rectangle_list[0]
        b = self.rectangle_list[2]
        self.assertEqual(a.center(), Point(1, 2))
        self.assertEqual(b.center(), Point(4, 5))

    def test_area(self):
        a = self.rectangle_list[0]
        b = self.rectangle_list[2]
        self.assertEqual(a.area(), 8)
        self.assertEqual(b.area(), 48)

    def test_move(self):
        a = self.rectangle_list[0]
        b = self.rectangle_list[2]
        a.move(2, -3)
        self.assertEqual(a, Rectangle(1, -2, 5, 0))
        b.move(-1, 5)
        self.assertEqual(b, Rectangle(-3, 8, 9, 12))
