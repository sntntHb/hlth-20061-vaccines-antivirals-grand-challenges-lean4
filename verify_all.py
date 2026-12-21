import random
from fractions import Fraction
rng = random.Random(20061)
for _ in range(5000):
    m1 = Fraction(rng.randint(1, 49), 100); m2 = Fraction(rng.randint(1, 49), 100)
    assert m1 * m2 < m1 and m1 * m2 < m2
    R0 = Fraction(rng.randint(2, 12), 1); e = Fraction(rng.randint(50, 99), 100)
    c0 = Fraction(rng.randint(10, 60), 100); c1 = c0 + Fraction(rng.randint(1, 39), 100)
    assert R0 * (1 - e * c0) - R0 * (1 - e * c1) == R0 * e * (c1 - c0) > 0
    B = Fraction(rng.randint(1000, 10000), 1); p1 = Fraction(rng.randint(10, 80), 1); p0 = p1 + Fraction(rng.randint(10, 150), 1)
    assert B / p1 - B / p0 == (B * (p0 - p1)) / (p0 * p1) > 0
assert Fraction(1, 100) * Fraction(1, 50) == Fraction(1, 5000) < Fraction(1, 100)
print("HLTH-20061 VERIFY_ALL_PASS (5000 trials)")
