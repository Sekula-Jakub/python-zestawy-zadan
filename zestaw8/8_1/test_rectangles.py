import pytest
from points import Point
from rectangles import Rectangle


def test_init():
    r = Rectangle(1, 2, 5, 8)
    assert r.pt1 == Point(1, 2)
    assert r.pt2 == Point(5, 8)


def test_from_points():
    p1 = Point(0, 0)
    p2 = Point(4, 6)

    r = Rectangle.from_points(p1, p2)

    assert r == Rectangle(0, 0, 4, 6)


def test_str_and_repr():
    r = Rectangle(1, 2, 3, 4)
    assert str(r) == "[(1, 2), (3, 4)]"
    assert repr(r) == "Rectangle(1, 2, 3, 4)"


def test_eq_and_ne():
    r1 = Rectangle(1, 2, 5, 6)
    r2 = Rectangle(1, 2, 5, 6)
    r3 = Rectangle(0, 0, 2, 2)

    assert r1 == r2
    assert r1 != r3


def test_coordinate_properties():
    r = Rectangle(1, 2, 7, 10)
    assert r.left == 1
    assert r.right == 7
    assert r.bottom == 2
    assert r.top == 10
    assert r.width == 6
    assert r.height == 8


def test_point_properties():
    r = Rectangle(1, 2, 7, 10)
    assert r.bottomleft == Point(1, 2)
    assert r.bottomright == Point(7, 2)
    assert r.topleft == Point(1, 10)
    assert r.topright == Point(7, 10)
    assert r.center == Point(4.0, 6.0)


def test_read_only_properties():
    r = Rectangle(0, 0, 4, 4)
    with pytest.raises(AttributeError):
        r.left = 1
    with pytest.raises(AttributeError):
        r.width = 5
    with pytest.raises(AttributeError):
        r.topright = Point(2, 2)
    with pytest.raises(AttributeError):
        r.center = Point(1, 1)


def test_area_and_move():
    r = Rectangle(0, 0, 4, 3)
    assert r.area() == 12

    r.move(2, 5)
    assert r == Rectangle(2, 5, 6, 8)