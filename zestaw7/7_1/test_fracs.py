import unittest
from fracs import Frac

class TestFrac(unittest.TestCase):

    # Konstruktor
    def test_constructor(self):
        self.assertEqual(Frac().x, 0)
        self.assertEqual(Frac().y, 1)

        self.assertEqual(Frac(3, 4).x, 3)
        self.assertEqual(Frac(3, 4).y, 4)

        self.assertEqual(Frac(0.5), Frac(1, 2))

    def test_constructor_errors(self):
        with self.assertRaises(ValueError):
            Frac(1, 0)

        with self.assertRaises(ValueError):
            Frac(1.5, 2)

        with self.assertRaises(ValueError):
            Frac(1, 2.5)

    # Skracanie ułamków
    def test_minimize_fraction(self):
        self.assertEqual(Frac(4, 8), Frac(1, 2))
        self.assertEqual(Frac(-4, 8), Frac(-1, 2))
        self.assertEqual(Frac(4, -8), Frac(-1, 2))
        self.assertEqual(Frac(-4, -8), Frac(1, 2))

    # Wyświetlanie
    def test_str(self):
        self.assertEqual(str(Frac(1, 2)), "1 / 2")
        self.assertEqual(str(Frac(5, 1)), "5")
        self.assertEqual(str(Frac(-3, 4)), "-3 / 4")

    def test_repr(self):
        self.assertEqual(repr(Frac(1, 2)), "Frac(1, 2)")

    # Dodawanie
    def test_add(self):
        self.assertEqual(Frac(1, 2) + Frac(1, 3), Frac(5, 6))
        self.assertEqual(Frac(1, 2) + 2, Frac(5, 2))
        self.assertEqual(Frac(1, 2) + 0.5, Frac(1))

    def test_radd(self):
        self.assertEqual(2 + Frac(1, 2), Frac(5, 2))
        self.assertEqual(0.5 + Frac(1, 2), Frac(1))

    # Odejmowanie
    def test_sub(self):
        self.assertEqual(Frac(1, 2) - Frac(1, 3), Frac(1, 6))
        self.assertEqual(Frac(1, 2) - 2, Frac(-3, 2))
        self.assertEqual(Frac(1, 2) - 0.25, Frac(1, 4))

    def test_rsub(self):
        self.assertEqual(2 - Frac(1, 2), Frac(3, 2))
        self.assertEqual(0.5 - Frac(1, 2), Frac(0))

    # Mnożenie
    def test_mul(self):
        self.assertEqual(Frac(1, 2) * Frac(2, 3), Frac(1, 3))
        self.assertEqual(Frac(1, 2) * 2, Frac(1))
        self.assertEqual(Frac(1, 2) * 0.5, Frac(1, 4))

    def test_rmul(self):
        self.assertEqual(2 * Frac(1, 2), Frac(1))
        self.assertEqual(0.5 * Frac(1, 2), Frac(1, 4))

    # Dzielenie
    def test_truediv(self):
        self.assertEqual(Frac(1, 2) / Frac(2, 3), Frac(3, 4))
        self.assertEqual(Frac(1, 2) / 2, Frac(1, 4))
        self.assertEqual(Frac(1, 2) / 0.5, Frac(1))

    def test_rtruediv(self):
        self.assertEqual(2 / Frac(1, 2), Frac(4))
        self.assertEqual(0.5 / Frac(1, 2), Frac(1))

    def test_division_by_zero(self):
        with self.assertRaises(ZeroDivisionError):
            Frac(1, 2) / 0

        with self.assertRaises(ZeroDivisionError):
            2 / Frac(0)

    # Porównania
    def test_eq(self):
        self.assertEqual(Frac(1, 2), Frac(2, 4))
        self.assertEqual(Frac(1, 2), 0.5)

    def test_ne(self):
        self.assertNotEqual(Frac(1, 2), Frac(2, 3))

    def test_lt(self):
        self.assertTrue(Frac(1, 2) < Frac(2, 3))

    def test_le(self):
        self.assertTrue(Frac(1, 2) <= Frac(2, 4))
        self.assertTrue(Frac(1, 2) <= Frac(2, 3))

    def test_gt(self):
        self.assertTrue(Frac(2, 3) > Frac(1, 2))

    def test_ge(self):
        self.assertTrue(Frac(2, 4) >= Frac(1, 2))
        self.assertTrue(Frac(2, 3) >= Frac(1, 2))

    # Operatory jednoargumentowe
    def test_unary_operators(self):
        a = Frac(2, 3)

        self.assertEqual(+a, Frac(2, 3))
        self.assertEqual(-a, Frac(-2, 3))
        self.assertEqual(~a, Frac(3, 2))

    def test_invert_zero(self):
        with self.assertRaises(ZeroDivisionError):
            ~Frac(0)

    # Konwersja na float
    def test_float(self):
        self.assertEqual(float(Frac(1, 2)), 0.5)
        self.assertAlmostEqual(float(Frac(1, 3)), 1 / 3)

    # Hashowanie
    def test_hash(self):
        self.assertEqual(hash(Frac(1, 2)), hash(Frac(2, 4)))
        self.assertEqual(hash(Frac(2)), hash(2))

        self.assertEqual(len({Frac(1, 2), Frac(2, 4)}), 1)


if __name__ == "__main__":
    unittest.main()
