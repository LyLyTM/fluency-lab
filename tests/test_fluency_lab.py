import unittest
from fractions import Fraction

from fluency_lab import (
    SIM_SPEED, SIM_BEFORE, SIM_AFTER, EXPO_TRIALS, EXPO_SPEED, EXPO_MEAN,
    LAYOUT_DIP, LAYOUT_RECOVERED, FINAL_SPEED,
    failure_cut, odds, odds_ratio, wilson, expo_successes,
    low_phase_share, corrections_per_motion, good_per_demo_time,
    breakeven_success, smallest_shared_denominator, seconds_per_trial,
    excluded_share,
)


class TestSim(unittest.TestCase):
    def test_gain_points(self):
        self.assertEqual(SIM_AFTER - SIM_BEFORE, Fraction(356, 1000))

    def test_failure_cut(self):
        # thất bại 44,3% -> 8,7%: cắt 356/443 ~ 80,36%
        self.assertEqual(failure_cut(SIM_BEFORE, SIM_AFTER), Fraction(356, 443))
        self.assertAlmostEqual(float(failure_cut(SIM_BEFORE, SIM_AFTER)),
                               0.8036, places=4)

    def test_odds_ratio(self):
        self.assertEqual(odds_ratio(SIM_BEFORE, SIM_AFTER),
                         Fraction(913, 87) / Fraction(557, 443))
        self.assertAlmostEqual(float(odds_ratio(SIM_BEFORE, SIM_AFTER)),
                               8.3464, places=4)

    def test_smallest_shared_denominator(self):
        # 55,7% và 91,3% cùng mẫu số nhỏ nhất 115 (64/115, 105/115)
        self.assertEqual(smallest_shared_denominator(557, 913), (115, 64, 105))


class TestExpo(unittest.TestCase):
    def test_successes_integer(self):
        # 90,0% x 4.530 = 4.077 đúng nguyên, thất bại 453
        self.assertEqual(expo_successes(), 4077)
        self.assertEqual(EXPO_TRIALS - 4077, 453)

    def test_wilson(self):
        lo, hi = wilson(4077, EXPO_TRIALS)
        self.assertAlmostEqual(lo, 0.8909, places=4)
        self.assertAlmostEqual(hi, 0.9084, places=4)

    def test_trials_per_day(self):
        self.assertEqual(Fraction(EXPO_TRIALS, 14), Fraction(2265, 7))
        self.assertAlmostEqual(EXPO_TRIALS / 14, 323.57, places=2)

    def test_seconds_per_trial_toy(self):
        self.assertAlmostEqual(float(seconds_per_trial(hours_per_day=8)),
                               89.01, places=2)
        self.assertAlmostEqual(float(seconds_per_trial(hours_per_day=12)),
                               133.51, places=2)


class TestLayout(unittest.TestCase):
    def test_recovery_failure_cut(self):
        # 83,0% -> 95,8%: cắt 64/85 ~ 75,29% thất bại
        self.assertEqual(failure_cut(LAYOUT_DIP, LAYOUT_RECOVERED),
                         Fraction(64, 85))

    def test_odds_ratio(self):
        self.assertAlmostEqual(
            float(odds_ratio(LAYOUT_DIP, LAYOUT_RECOVERED)), 4.6718, places=4)

    def test_low_phase_share_toy(self):
        # trộn hai pha 83,0/95,8 ra trung bình 90,0 -> 29/64 lượt ở pha tụt
        self.assertEqual(low_phase_share(), Fraction(29, 64))

    def test_mean_above_midpoint(self):
        mid = (LAYOUT_DIP + LAYOUT_RECOVERED) / 2
        self.assertEqual(mid, Fraction(894, 1000))
        self.assertGreater(EXPO_MEAN, mid)

    def test_smallest_shared_denominator(self):
        self.assertEqual(smallest_shared_denominator(830, 958), (165, 137, 158))


class TestSpeedToy(unittest.TestCase):
    def test_corrections_shrink(self):
        self.assertEqual(corrections_per_motion(SIM_SPEED), Fraction(2, 5))
        self.assertEqual(corrections_per_motion(EXPO_SPEED), Fraction(1, 2))
        self.assertEqual(corrections_per_motion(FINAL_SPEED), Fraction(1, 4))

    def test_good_per_demo_time(self):
        # 2x ở 90,0% -> 1,8 việc tốt/đơn vị thời gian demo (đồ chơi)
        self.assertEqual(good_per_demo_time(EXPO_SPEED, EXPO_MEAN),
                         Fraction(9, 5))
        # 4x nếu giữ 95,8% -> 3,832
        self.assertEqual(good_per_demo_time(FINAL_SPEED, LAYOUT_RECOVERED),
                         Fraction(479, 125))

    def test_breakeven_4x(self):
        # 4x chỉ cần >45% thành công để thắng năng suất đồ chơi của 2x@90%
        ref = good_per_demo_time(EXPO_SPEED, EXPO_MEAN)
        self.assertEqual(breakeven_success(FINAL_SPEED, ref), Fraction(9, 20))

    def test_excluded_share(self):
        # học chỉ trên thành công: loại 17,0% lượt lúc tụt, 4,2% lúc hồi
        self.assertEqual(excluded_share(LAYOUT_DIP), Fraction(17, 100))
        self.assertEqual(excluded_share(LAYOUT_RECOVERED), Fraction(42, 1000))

    def test_odds(self):
        self.assertEqual(odds(EXPO_MEAN), Fraction(9, 1))


if __name__ == "__main__":
    unittest.main()
