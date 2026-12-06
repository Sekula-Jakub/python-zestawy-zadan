from points import Point

class Rectangle:
    def __init__(self, x1, y1, x2, y2):
        if x1 > x2 or y1 > y2:
            raise ValueError("Wymagane: x1 <= x2 oraz y1 <= y2")
        self.pt1 = Point(x1, y1)
        self.pt2 = Point(x2, y2)

    @classmethod
    def from_points(cls, point1, point2):
        pt1 = point1
        pt2 = point2
        return cls(pt1.x, pt1.y, pt2.x, pt2.y)

    def __str__(self):
        return f"[{str(self.pt1)}, {str(self.pt2)}]"

    def __repr__(self):
        return f"Rectangle({self.pt1.x}, {self.pt1.y}, {self.pt2.x}, {self.pt2.y})"

    def __eq__(self, other):
        return (self.pt1 == other.pt1) & (self.pt2 == other.pt2)

    def __ne__(self, other):
        return not (self == other)

    @property
    def left(self):
        return self.pt1.x

    @property
    def right(self):
        return self.pt2.x

    @property
    def bottom(self):
        return self.pt1.y

    @property
    def top(self):
        return self.pt2.y

    @property
    def width(self):
        return self.pt2.x - self.pt1.x

    @property
    def height(self):
        return self.pt2.y - self.pt1.y

    @property
    def bottomleft(self):
        return Point(self.left, self.bottom)

    @property
    def bottomright(self):
        return Point(self.right, self.bottom)

    @property
    def topleft(self):
        return Point(self.left, self.top)

    @property
    def topright(self):
        return Point(self.right, self.top)

    @property
    def center(self):
        return Point((self.left + self.right) / 2, (self.bottom + self.top) / 2)

    def area(self):
        return self.width * self.height

    def move(self, x, y):
        self.pt1.x += x
        self.pt2.x += x
        self.pt1.y += y
        self.pt2.y += y
