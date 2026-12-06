def iterator_a():
    i = 0
    while True:
        yield i
        i = 1 - i

import random

def iterator_b():
    directions = ("N", "E", "S", "W")

    while True:
        yield random.choice(directions)

def iterator_c():
    i = 0

    while True:
        yield i
        i = (i + 1) % 7

a = iterator_a()
b = iterator_b()
c = iterator_c()

print([next(a) for _ in range(10)])
print([next(b) for _ in range(10)])
print([next(c) for _ in range(15)])