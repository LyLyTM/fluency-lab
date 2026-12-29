# fluency-lab

Kiểm chứng số học chính xác (Fraction) các con số trong abstract về
**tăng tốc policy học bắt chước bằng MPC + continual learning**
(arXiv:2612.44065, Yoshiki Kanai và cộng sự, nộp 28/12/2026). Chỉ đọc
abstract chính thức; repo này **không** tái lập robot/MPC/policy gốc.
Mọi mô hình đồ chơi đều ghi rõ là đồ chơi.

## Bối cảnh từ abstract

- Tốc độ policy học bắt chước bị giới hạn bởi tốc độ demo và chu kỳ
  suy luận. Nén quỹ đạo tham chiếu theo thời gian thì robot nhanh hơn
  demo, nhưng chu kỳ suy luận không rút ngắn được nên hiệu chỉnh bằng
  ảnh không theo kịp, tỉ lệ thành công tụt.
- Phương pháp: vòng lặp thực thi nhanh bằng MPC (model predictive
  control) trong giới hạn phần cứng + continual learning trên dữ liệu
  thành công, policy tự nhanh dần mà không cần demo thêm, không cần
  chu kỳ suy luận ngắn hơn.
- Mô phỏng nâng vật hai tay ở **2,5x** tốc độ demo: thành công tăng
  **55,7% → 91,3%**.
- Gấp quần áo thật hai tuần tại Expo 2025 Osaka, Kansai (**4.530
  lượt**) ở **2x** tốc độ demo: trung bình **90,0%** toàn kỳ. Đổi
  layout tại venue làm tụt tạm thời xuống **83,0%**, continual learning
  trên dữ liệu vận hành thành công kéo lên **95,8%**, nén thời gian
  lại cho phép **4x** tốc độ demo.

Abstract không nêu: số lượt/seed/phương sai của mô phỏng 55,7→91,3%,
số lượt và khoảng thời gian của từng pha 83,0%/95,8%, tỉ lệ thành
công và số lượt ở 4x, thời gian một lượt/giờ chạy mỗi ngày, tỉ lệ
thành công ở tốc độ demo 1x làm mốc, hay mức can thiệp/reset của người
trong 4.530 lượt.

## Phát hiện

- **Mô phỏng cắt 4/5 thất bại:** 55,7→91,3% là +35,6 điểm, thất bại
  44,3→8,7% bị cắt **356/443 ≈ 80,36%**, odds ratio ≈ **8,35x**. Nhưng
  mẫu số không nêu: hai phần trăm một chữ số thập phân này cùng mẫu số
  nhỏ nhất là 115 lượt (64/115 và 105/115) — ở quy mô đó khoảng tin
  cậy còn rộng vài điểm, nên "91,3%" chưa phải con số chính xác tới
  0,1 điểm theo nghĩa thống kê.
- **90,0% của 4.530 là số nguyên sạch:** đúng **4.077 thành công /
  453 thất bại** nếu trung bình tính trên lượt. Wilson 95% đồ chơi
  (giả định lượt độc lập) là **[89,09%; 90,84%]** — nhưng lượt trong
  hai tuần không độc lập (policy học liên tục, layout đổi giữa chừng)
  nên khoảng thật rộng hơn; trung bình toàn kỳ trộn nhiều phiên bản
  policy khác nhau.
- **Trung bình 90,0% nằm trên trung điểm hai pha:** trung điểm của
  83,0 và 95,8 là 89,4%. Đồ chơi trộn hai pha: để ra 90,0%, pha tụt
  83,0% chiếm **29/64 ≈ 45,31%** số lượt. Tức hoặc pha tụt kéo dài
  gần nửa kỳ theo số lượt, hoặc còn pha khác (trước đổi layout) cao
  hơn 90,0% bù vào — abstract không tách pha nên không phân biệt được
  "hồi phục nhanh" với "tụt lâu nhưng pha đầu tốt".
- **Hồi phục cắt 3/4 thất bại:** 83,0→95,8% cắt **64/85 ≈ 75,29%**
  thất bại, odds ratio ≈ **4,67x**. Mẫu số chung nhỏ nhất của hai số
  này là 165 lượt (137/165, 158/165).
- **Học chỉ trên thành công là chọn mẫu có chủ đích:** lúc tụt, 17,0%
  lượt thất bại bị loại khỏi dữ liệu huấn luyện; lúc hồi chỉ còn
  4,2% bị loại. Cách này tránh học hành vi hỏng, nhưng cũng không bao
  giờ thấy trạng thái dẫn tới thất bại — hồi phục 83,0→95,8% cho thấy
  nó đủ trong ca đổi layout này, abstract không cho biết ca nào nó
  không đủ.
- **4x là con số tốc độ không kèm chất lượng:** abstract nói nén lại
  "cho phép 4x" nhưng không nêu % thành công hay số lượt ở 4x, trong
  khi mọi mức tốc độ khác đều kèm %. Đồ chơi năng suất (bỏ qua reset/
  can thiệp): 2x ở 90,0% cho 1,8 việc tốt/đơn vị thời gian demo; 4x
  chỉ cần thành công trên **45%** là thắng năng suất đó, và nếu giữ
  95,8% thì đạt 3,832 — nhưng đó là giả định, không phải số đo.
- **Đồ chơi hiệu chỉnh:** chu kỳ suy luận cố định, nén chuyển động
  2,5x/2x/4x thì số lần hiệu chỉnh bằng ảnh trên một chuyển động còn
  lần lượt 40%/50%/25% so tốc độ demo — đúng chỗ MPC phải lấp, và
  càng nén càng ít cơ hội sửa sai bằng ảnh.
- **Nhịp vận hành hàm ý:** 4.530 lượt/14 ngày ≈ **323,6 lượt/ngày**.
  Đồ chơi theo giờ chạy: 8h/ngày ⇒ ~89,0 giây/lượt, 12h/ngày ⇒
  ~133,5 giây/lượt (gồm cả reset/can thiệp nếu có). Abstract không
  nêu giờ chạy nên không suy ra được thời gian gấp một chiếc áo.

## Chạy

```bash
python3 -m unittest discover -s tests -v
python3 benchmarks/run_benchmarks.py
```

Thư viện chuẩn thuần (Fraction, math), không phụ thuộc ngoài.

## English summary

Exact-arithmetic (Fraction) audit of the abstract numbers in
arXiv:2612.44065 (MPC-accelerated execution + continual learning for
imitation learning). Simulation 55.7%→91.3% at 2.5x cuts 356/443
(~80.4%) of failures (odds ratio ~8.35x), but the shared-denominator
minimum is only 115 trials. Expo garment folding: 90.0% of 4,530 is
exactly 4,077 successes; a two-phase toy mix of the 83.0% dip and
95.8% recovery implies the dip phase is 29/64 (~45.3%) of trials.
The final 4x speed comes with no success rate in the abstract; a toy
throughput model breaks even at 45% success. Abstract only; no
reproduction of the original robot experiments.
