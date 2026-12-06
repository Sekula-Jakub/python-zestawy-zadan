import math

class Frac:

    @staticmethod
    def minimize_fraction(frac):
        if frac.y < 0:
            frac.x *= -1
            frac.y *= -1

        gcd = math.gcd(frac.x, frac.y)
        frac.x //= gcd
        frac.y //= gcd

    @staticmethod
    def lcm(a, b):
        if a == 0 or b == 0:
            return 0
        return abs(a * b) // math.gcd(a, b)

    @staticmethod
    def common_denominator(frac1, frac2):
        Frac.minimize_fraction(frac1)
        Frac.minimize_fraction(frac2)

        least_common_multiple = Frac.lcm(frac1.y, frac2.y)

        frac1.x *= least_common_multiple // frac1.y
        frac2.x *= least_common_multiple // frac2.y

        frac1.y = least_common_multiple
        frac2.y = least_common_multiple

    def __init__(self, x = 0, y = 1):
        if isinstance(x, float) and y == 1:
            x, y = x.as_integer_ratio()

        if not isinstance(x, int) or not isinstance(y, int):
            raise ValueError("Licznik i mianownik musza byc liczbami calkowitymi")

        if y == 0:
            raise ValueError("Mianownik nie moze byc zerem")

        self.x = x
        self.y = y

        Frac.minimize_fraction(self)

    def __str__(self):
        if self.y == 1:
            return f"{self.x}"
        return f"{self.x} / {self.y}"

    def __repr__(self):
        return f"Frac({self.x}, {self.y})"

    def __eq__(self, other):
        if isinstance(other, (int, float)):
            other = Frac(other)

        if not isinstance(other, Frac):
            return NotImplemented

        return self.x == other.x and self.y == other.y

    def __ne__(self, other):
        if not isinstance(other, Frac) and not isinstance(other, (int, float)):
            return NotImplemented

        return not self == other

    def __lt__(self, other):
        if isinstance(other, (int, float)):
            other = Frac(other)

        if not isinstance(other, Frac):
            return NotImplemented

        return self.x * other.y < other.x * self.y

    def __le__(self, other):
        if not isinstance(other, Frac) and not isinstance(other, (int, float)):
            return NotImplemented

        return self < other or self == other

    def __gt__(self, other):
        if not isinstance(other, Frac) and not isinstance(other, (int, float)):
            return NotImplemented

        return other < self

    def __ge__(self, other):
        if not isinstance(other, Frac) and not isinstance(other, (int, float)):
            return NotImplemented

        return other <= self

    def __add__(self, other):
        if isinstance(other, (int, float)):
            other = Frac(other)

        if not isinstance(other, Frac):
            return NotImplemented

        frac1 = Frac(self.x, self.y)
        frac2 = Frac(other.x, other.y)

        Frac.common_denominator(frac1, frac2)

        return Frac(frac1.x + frac2.x, frac1.y)

    __radd__ = __add__

    def __sub__(self, other):
        if isinstance(other, (int, float)):
            other = Frac(other)

        if not isinstance(other, Frac):
            return NotImplemented

        frac1 = Frac(self.x, self.y)
        frac2 = Frac(other.x, other.y)

        Frac.common_denominator(frac1, frac2)

        return Frac(frac1.x - frac2.x, frac1.y)

    def __rsub__(self, other):
        if isinstance(other, (int, float)):
            other = Frac(other)
            return other - self

        return NotImplemented

    def __mul__(self, other):
        if isinstance(other, (int, float)):
            other = Frac(other)

        if not isinstance(other, Frac):
            return NotImplemented

        return Frac(self.x * other.x, self.y * other.y)

    __rmul__ = __mul__

    def __truediv__(self, other):
        if isinstance(other, (int, float)):
            other = Frac(other)

        if not isinstance(other, Frac):
            return NotImplemented

        if other.x == 0:
            raise ZeroDivisionError("Nie mozna dzielic przez zero")

        return Frac(self.x * other.y, self.y * other.x)

    def __rtruediv__(self, other):
        if isinstance(other, (int, float)):
            other = Frac(other)
            return other / self

        return NotImplemented

    def __pos__(self):
        return self

    def __neg__(self):
        return Frac(-self.x, self.y)

    def __invert__(self):
        if self.x == 0:
            raise ZeroDivisionError("Nie mozna odwrocic ulamka zerowego")

        return Frac(self.y, self.x)

    def __float__(self):
        return self.x / self.y

    def __hash__(self):
        return hash(float(self))