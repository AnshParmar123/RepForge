import math
import unittest

from src.personal_trainer.geometry import calculate_angle


class CalculateAngleTests(unittest.TestCase):
    def test_returns_ninety_degrees_for_right_angle(self) -> None:
        angle = calculate_angle([1, 0], [0, 0], [0, 1])
        self.assertTrue(math.isclose(angle, 90.0, rel_tol=0.0, abs_tol=1e-6))

    def test_normalizes_reflex_angle(self) -> None:
        angle = calculate_angle([0, 1], [0, 0], [1, -1])
        self.assertTrue(math.isclose(angle, 135.0, rel_tol=0.0, abs_tol=1e-6))


if __name__ == "__main__":
    unittest.main()
