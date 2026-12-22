import random
from fractions import Fraction
rng = random.Random(20636)
for _ in range(5000):
    W = Fraction(rng.randint(50, 2000), 1); b1 = Fraction(rng.randint(5, 30), 100); b0 = b1 + Fraction(rng.randint(1, 40), 100)
    assert W * b0 - W * b1 == W * (b0 - b1) > 0
    B = Fraction(rng.randint(1000, 20000), 1); p1 = Fraction(rng.randint(10, 60), 1); p0 = p1 + Fraction(rng.randint(10, 200), 1)
    assert B / p1 - B / p0 == (B * (p0 - p1)) / (p0 * p1) > 0
assert Fraction(6000, 50) - Fraction(6000, 150) == 80
print("HLTH-20636 VERIFY_ALL_PASS (5000 trials)")
