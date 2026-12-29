"""Kiểm chứng số học chính xác (Fraction) các con số trong abstract
arXiv:2612.44065 — Progressive Motion Fluency in Imitation Learning
through MPC-Accelerated Execution and Continual Learning
(Kanai và cộng sự, nộp 28/12/2026).

Chỉ đọc abstract chính thức. Repo này KHÔNG tái lập robot/MPC/policy gốc;
mọi mô hình đồ chơi đều ghi rõ là đồ chơi.
"""
from fractions import Fraction
import math

# --- Số liệu trích nguyên văn từ abstract ---
SIM_SPEED = Fraction(5, 2)          # nâng hai tay mô phỏng, 2,5x tốc độ demo
SIM_BEFORE = Fraction(557, 1000)    # 55,7%
SIM_AFTER = Fraction(913, 1000)     # 91,3%
EXPO_TRIALS = 4530                  # lượt gấp quần áo, hai tuần Expo 2025
EXPO_SPEED = Fraction(2)            # 2x tốc độ demo
EXPO_MEAN = Fraction(900, 1000)     # trung bình 90,0% toàn kỳ
LAYOUT_DIP = Fraction(830, 1000)    # đổi layout: tụt 83,0%
LAYOUT_RECOVERED = Fraction(958, 1000)  # continual learning: 95,8%
FINAL_SPEED = Fraction(4)           # nén thời gian lại: 4x (không kèm % thành công)


def failure_cut(before: Fraction, after: Fraction) -> Fraction:
    """Phần thất bại bị cắt khi tỉ lệ thành công đi before -> after."""
    return (after - before) / (1 - before)


def odds(p: Fraction) -> Fraction:
    return p / (1 - p)


def odds_ratio(before: Fraction, after: Fraction) -> Fraction:
    return odds(after) / odds(before)


def wilson(k: int, n: int, z: float = 1.959964):
    """Khoảng Wilson 95% cho tỉ lệ k/n (float, chỉ để tham chiếu)."""
    p = k / n
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return c - h, c + h


def expo_successes() -> Fraction:
    """90,0% của 4.530 lượt: có nguyên hay không."""
    return EXPO_MEAN * EXPO_TRIALS


def low_phase_share(mean=EXPO_MEAN, low=LAYOUT_DIP, high=LAYOUT_RECOVERED):
    """Đồ chơi trộn hai pha: nếu toàn kỳ chỉ gồm pha tụt `low` và pha
    hồi `high`, tỉ lệ lượt ở pha tụt để trung bình bằng `mean`."""
    return (high - mean) / (high - low)


def corrections_per_motion(speed: Fraction) -> Fraction:
    """Đồ chơi: chu kỳ suy luận cố định, chuyển động nén `speed` lần
    thì số lần hiệu chỉnh bằng ảnh trên một chuyển động còn 1/speed."""
    return 1 / speed


def good_per_demo_time(speed: Fraction, success: Fraction) -> Fraction:
    """Đồ chơi năng suất: số việc thành công trên một đơn vị thời gian
    demo, nếu thời gian một lượt tỉ lệ nghịch với tốc độ và bỏ qua
    thời gian reset/can thiệp người."""
    return speed * success


def breakeven_success(speed: Fraction, reference: Fraction) -> Fraction:
    """Tỉ lệ thành công tối thiểu ở `speed` để năng suất đồ chơi
    không thua mức tham chiếu `reference` (việc thành công/đơn vị thời gian)."""
    return reference / speed


def smallest_shared_denominator(pct_a_tenths: int, pct_b_tenths: int,
                                limit: int = 5000):
    """Mẫu số n nhỏ nhất sao cho cả hai phần trăm (đơn vị 0,1%) đều có
    thể là k/n làm tròn một chữ số thập phân. Trả (n, k_a, k_b) hoặc None."""
    for n in range(1, limit + 1):
        ka = [k for k in range(n + 1)
              if round(1000 * k / n) == pct_a_tenths]
        if not ka:
            continue
        kb = [k for k in range(n + 1)
              if round(1000 * k / n) == pct_b_tenths]
        if kb:
            return n, ka[0], kb[0]
    return None


def seconds_per_trial(trials=EXPO_TRIALS, days=14, hours_per_day=8):
    """Đồ chơi nhịp vận hành: giây trên một lượt nếu chạy đều
    `hours_per_day` giờ/ngày trong `days` ngày (abstract không nêu giờ chạy)."""
    return Fraction(days * hours_per_day * 3600, trials)


def excluded_share(success: Fraction) -> Fraction:
    """Continual learning chỉ học trên dữ liệu thành công: phần lượt bị
    loại khỏi dữ liệu huấn luyện bằng tỉ lệ thất bại."""
    return 1 - success
