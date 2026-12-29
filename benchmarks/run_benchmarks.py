"""Bảng kiểm chứng số học abstract arXiv:2612.44065 (Fraction chính xác)."""
import os
import sys
from fractions import Fraction

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from fluency_lab import (  # noqa: E402
    SIM_BEFORE, SIM_AFTER, EXPO_TRIALS, EXPO_MEAN, LAYOUT_DIP,
    LAYOUT_RECOVERED, failure_cut, odds_ratio, wilson, expo_successes,
    low_phase_share, corrections_per_motion, good_per_demo_time,
    breakeven_success, seconds_per_trial, excluded_share,
)


def pct(fr):
    return f"{float(fr) * 100:.2f}%"


print("== 1. Mô phỏng nâng hai tay 2,5x: 55,7% -> 91,3% ==")
print(f"tăng {float(SIM_AFTER - SIM_BEFORE) * 100:.1f} điểm; "
      f"cắt thất bại {failure_cut(SIM_BEFORE, SIM_AFTER)} "
      f"= {pct(failure_cut(SIM_BEFORE, SIM_AFTER))}; "
      f"odds ratio {float(odds_ratio(SIM_BEFORE, SIM_AFTER)):.4f}x")

print("\n== 2. Expo 2025 gấp quần áo 2x: 4.530 lượt, trung bình 90,0% ==")
print(f"thành công hàm ý {expo_successes()} lượt (nguyên), "
      f"thất bại {EXPO_TRIALS - int(expo_successes())}")
lo, hi = wilson(4077, EXPO_TRIALS)
print(f"Wilson 95% đồ chơi (lượt độc lập): [{lo * 100:.2f}%; {hi * 100:.2f}%]")
print(f"nhịp: {EXPO_TRIALS / 14:.2f} lượt/ngày trong 14 ngày")
for h in (8, 10, 12, 24):
    print(f"  đồ chơi chạy {h}h/ngày: {float(seconds_per_trial(hours_per_day=h)):.1f} giây/lượt")

print("\n== 3. Đổi layout 83,0% -> continual learning 95,8% ==")
print(f"cắt thất bại {failure_cut(LAYOUT_DIP, LAYOUT_RECOVERED)} "
      f"= {pct(failure_cut(LAYOUT_DIP, LAYOUT_RECOVERED))}; "
      f"odds ratio {float(odds_ratio(LAYOUT_DIP, LAYOUT_RECOVERED)):.4f}x")
print(f"đồ chơi trộn hai pha ra trung bình 90,0%: pha tụt chiếm "
      f"{low_phase_share()} = {pct(low_phase_share())} số lượt")
print(f"dữ liệu học chỉ-gồm-thành-công loại {pct(excluded_share(LAYOUT_DIP))} "
      f"lượt lúc tụt, {pct(excluded_share(LAYOUT_RECOVERED))} lúc hồi")

print("\n== 4. Đồ chơi tốc độ: hiệu chỉnh ảnh và năng suất ==")
for speed, label in ((Fraction(2), "2x Expo"), (Fraction(5, 2), "2,5x mô phỏng"),
                     (Fraction(4), "4x cuối kỳ")):
    print(f"{label}: hiệu chỉnh/chuyển động còn {corrections_per_motion(speed)} "
          f"so tốc độ demo")
ref = good_per_demo_time(Fraction(2), EXPO_MEAN)
print(f"năng suất đồ chơi 2x@90,0% = {ref} việc tốt/đơn vị thời gian demo")
print(f"4x hòa vốn năng suất đó ở thành công {pct(breakeven_success(Fraction(4), ref))}; "
      f"nếu giữ 95,8% thì {float(good_per_demo_time(Fraction(4), LAYOUT_RECOVERED)):.3f}")
print("abstract không nêu % thành công hay số lượt ở 4x")
