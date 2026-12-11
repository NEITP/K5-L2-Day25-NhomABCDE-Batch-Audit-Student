# Báo cáo nhóm · Day 25

**NhomABCDE · K5-L2 · Bản hoàn chỉnh sau đối chiếu T7–T8 (mốc khóa `lock-d25` `0a96e89`)**

## 1. Mốc đo và kết quả sáu lô

Trên frame Day 24 `s01f05`, T1 ghi nhận chi phí sửa pre-label là `4,6` công so với `10,0` công vẽ mới ở phạm vi `≤ 50 m`, tiết kiệm `54,0%`. Ở phạm vi `≤ 30 m`, chi phí là `5,5` so với `7,0` công, tiết kiệm `21,4%` (chênh lệch `3` `Car` ở `31,2–38,8 m`). [Báo cáo T1](../../ket-qua/prelabel_report.md)

| Lô | Chẩn đoán khóa (`diagnosis.json`) | Phép sửa (`fix_log.csv`) | Dấu hiệu trước → sau | Nguyên nhân gốc | Phán quyết khóa | QC thật (`75` box) và phán quyết cuối |
| --- | --- | --- | --- | --- | --- | --- |
| lo1 | `L-XY` · toàn lô | `Δx −0,40 m, Δy +0,35 m` (`220` box) | Điểm trong box `30.406 → 45.734`; E6 `18/219 → 5/220`; lệch tâm Cyclist `0,284 → 0,032 m` | quy trình | Release | `13` box (`2 OK`, `5 E3 nhẹ`, `2 E4 nặng`, `4 E6 nặng`) → **Release** |
| lo2 | `L-NONE` | Giữ nguyên | `Car` `n=61`, đáy `−1,753 m`, `E2=11%`, `E3=2%`; `3` lượt mở `OK`; `Bus n=2` | — | Release | `12` box (`2 OK`, `7 E3 nhẹ`, `3 E6 nặng`) → **Release** |
| lo3 | `L-YAW` · Cyclist | Xoay `+3,1416 rad` (`38` Cyclist) | Cặp `Cyclist–Car ≤ 8 m` ngược hướng `7/17 → 3/17` (`41,2% → 17,6%`); `s03f14:p25` `177,3° → 2,8°` | model | Release | `13` box (`4 OK`, `3 E3 nhẹ`, `3 E4 nặng`, `3 E6 nặng`; `0 E1`) → **Release** |
| lo4 | `L-SIZE` · Car | Nhân ba chiều `1,17`, giữ đáy (`135` Car) | E3 `48/135 (35,6%) → 1/135 (0,7%)`; `in43` `0/135 (0,0%) → 82/135 (60,7%)`; điểm `20.981 → 43.826` | quy trình | Release | `13` box (`8 OK`, `4 E3 nhẹ`, `1 E6 nặng`) → **Release** |
| lo5 | `L-NONE` | Giữ nguyên | `Car` `n=123` (`in43=69,1%`, `E3=0%`); `3` lượt mở `OK` (`s01f40:p29` vỉa hè `+0,44 m`) | — | Release | `10` box (`4 OK`, `2 E3 nhẹ`, `4 E6 nặng`) → **Release** |
| lo6 | `L-Z` · toàn lô | `Δz −0,45 m` (`192` box) | Đáy Car `−1,230 → −1,680 m` (`base−gz +0,518 → +0,068 m`); E2 Car `91/128 → 35/128`; điểm `40.497 → 45.884` | cảm biến | Release | `14` box (`3 OK`, `2 E3 nhẹ`, `1 E4 nặng`, `8 E6 nặng`) → **Release** |

Tỉ lệ `Car` đạt Bảng 4.3 sau sửa ở `lo4` đã được thống nhất theo kết quả đo trực tiếp trên `lo4_fixed.json` (`1,17x` giữ đáy) là **`82/135 (60,7%)`** (thay cho mức `64,4%` ước tính ở bản nháp sớm). Các nguồn dữ liệu đều khớp tại mốc `lock-d25`: [Chẩn đoán](../../ket-qua/diagnosis.json) · [Nhật ký sửa](../../ket-qua/fix_log.csv) · [Quyết định QC](../../ket-qua/decision.md) · [Bảng QC](../../ket-qua/qc.csv).

## 2. Ngân sách và hiệu quả script

| Lô | Vòng 1 · đọc script | Vòng 2 · mở box | Vòng 3 · xác minh | Tổng |
| --- | ---: | ---: | ---: | ---: |
| lo1 | 0 | 3 | 2 | 5 |
| lo2 | 0 | 2 | 1 | 3 |
| lo3 | 0 | 3 | 2 | 5 |
| lo4 | 0 | 3 | 2 | 5 |
| lo5 | 0 | 2 | 1 | 3 |
| lo6 | 0 | 3 | 2 | 5 |
| **Tổng** | **0** | **16** | **10** | **26/40** |

Đếm các dòng `opened=Y` trong [nhật ký mở box](../../ket-qua/audit_log.csv) (còn dư `14` lượt trong ngân sách `40`). Các lượt chấm QC T6 (`90` box đã xem, `75` box đủ bằng chứng) nằm ngoài ngân sách `40` lượt này.

- **Tổng hợp số liệu script P2 (`src/batch_checks.py`, `batch_report.json`, `batch_report_sau_sua.json`, `script_note.md`):**
  - Trên `1.060/1.092` box trong bán kính `≤ 50 m`, tổng số cờ đơn lẻ giảm từ **`516` cờ** (trên `456` box: `400 E2`, `66 E3`, `50 E6`) xuống còn **`395` cờ** sau sửa 4 lô (`lo1`: `110 → 102`, `lo4`: `110 → 60`, `lo6`: `143 → 80`; `lo2=26`, `lo3=53`, `lo5=74`).
  - **Cảnh báo đúng:** Phát hiện chính xác cả 4 lỗi cả lô: `lo1` (`L-XY`: `Cyclist` lệch tâm `0,284 m`), `lo3` (`L-YAW`: `7/17 = 41,2%` cặp `Cyclist–Car ≤ 8 m` lệch `> 135°`), `lo4` (`L-SIZE`: `0/135` `Car` đạt Bảng 4.3, `E3 = 35,56%` so với trung vị `0,71%` các lô khác), `lo6` (`L-Z`: `Car` `+0,518 m`, `Cyclist` `+0,555 m`, `Pedestrian` `+0,873 m` so với `ground_z`).
  - **Cảnh báo nhầm (false positive):** `batch_rule_size` gắn `L-SIZE` ở cả 6/6 lô do ngưỡng `in43 < 75%` quá chặt với `Car` (và `lo2` có `Bus n=2 < 5`); `batch_rule_base` gắn `L-Z` do `REF_BASE` trên `Pedestrian lo3` (`n=7`, lệch `-0,270 m` vs `REF_BASE` nhưng `+0,005 m` vs `ground_z`) và `Pedestrian lo5` (`n=10`, `E2=7/10`, `+0,494 m` vs `ground_z` do đứng vỉa hè), cũng như `Cyclist lo1/lo4`; `batch_rule_xy` gắn `L-XY` ở `lo2` (`Car 0,465 m`) và `lo6` (`Car 0,315 m`) do điểm LiDAR phản xạ một phía xe; `batch_rule_yaw` gắn `L-YAW` ở `lo6` (`10/27 = 37,04% > 35%`) do xe ngược chiều/nhiễu cục bộ.
  - **Bỏ sót (điểm mù):** Script LiDAR không tự xác nhận hướng đầu xe thật (bắt buộc soi camera ở `lo3`), và không bắt được ngược đầu đơn lẻ `E1` ở box `pp_score` cao (`s01f05:p3`), sai lớp `E4`, thiếu box `E5`, hay che khuất `E8`.

## 3. QC, phản biện và bài học

- **Kết quả QC T6 (`ket-qua/qc.csv`, `ket-qua/decision.md`):** Rút mẫu theo `random.seed("NhomABCDE")`, đã xem `90` box trên `6` lô và chấm đủ bằng chứng **`75` box** (`lo1: 13`, `lo2: 12`, `lo3: 13`, `lo4: 13`, `lo5: 10`, `lo6: 14`; `15` box còn lại bị che, thưa điểm hoặc thiếu góc camera), khớp `6/6` mã băm `lot_sha256` tại mốc khóa `lock-d25`. Công cụ QC gợi ý `Rework` cho `lo1` (`4/13 E6`), `lo5` (`4/10 E6`) và `lo6` (`8/14 E6`), nhưng nhóm **giữ `Release` cho cả 6 lô** theo quy tắc `README.md`: bốn lỗi hình học cả lô (`L-XY`, `L-YAW`, `L-SIZE`, `L-Z`) đã được sửa sạch và xác minh độc lập, còn `E6` (box ma trùng cây, cột, tường hoặc đường trống) lặp chung trên nhiều lô của cùng model PointPillars và đã được ghi nhận trong [báo cáo lỗi model](../../ket-qua/model_defect_report.md) và [phiếu TK-2](../../ket-qua/tickets/TK-2.md).
- **Đối chiếu T7 (Điều nhóm bỏ sót và quyết định đổi của 5 thành viên):**
  - *Điều nhóm bỏ sót:* Ở Vòng 1–2 `lo3`, nhóm chọn `s03f45:p3` (`175,72°`) làm bằng chứng `E1`, nhưng khi chấm QC trên camera 01/07, P4 xác nhận đây là box ma `E6` trùng thân cây. Loại `s03f45:p3` ra khỏi mẫu đối chứng, tỉ lệ cặp `Cyclist` ngược hướng ở `lo3` vẫn giảm từ `6/16 (37,5%)` xuống `3/16 (18,75%)`, đủ căn cứ giữ phép xoay `3,1416 rad`. Ngoài ra nhóm nhận diện rõ tỉ lệ `E6` cao ở `lo6` (`8/14`) để chủ động giải trình khi phản biện.
  - *Quyết định đổi của 5 thành viên sau khi mở box:* **P1 (Tiến)** định gắn `Hold`/sửa `dz` cho `Pedestrian lo5` (`E2=70%`) → soi `s01f40:p29` trên vỉa hè, đổi sang `L-NONE` & `Release`; **P2 (Vinh)** định giữ `s04f15:p1` (`lo1`, `894` điểm) → thấy 3 frame lệch cùng hướng (`894 → 2.788` điểm sau dịch), đổi sang sửa toàn `lo1`; **P3 (Phong)** định chỉ sửa `48` `Car` dính `E3` ở `lo4` → mở `s04f27:p7` thoát cờ nhưng co `0,85x`, đổi sang scale `1,17x` toàn bộ `135` `Car` & `Release`; **P4 (Quý)** cân nhắc sửa cục bộ `lo4` và `Hold`/`Rework` vì `E6` (`lo5 4/10`, `lo6 8/14`) → xác minh `s04f27:p7` và `E6` lặp chung toàn model, giữ `Release` cả 6 lô; **P5 (Khoa)** phân vân `lo5` và mức `64,4%` nháp ở `lo4` → mở `lo5 OK` và đo lại `lo4` (`in43=60,7%`, `s05f09:p5` `1.160 → 2.403`), chốt `Release` cả 6 lô.
- **Kết luận T8 (Phản biện):** Giữ nguyên **`Release`** cho cả 6 lô (`lo1`–`lo6`) đúng như `ket-qua/diagnosis.json` đã khóa ở `lock-d25`, không phát sinh `verdict_revised.json`.
- **Bài học cốt lõi:** Car `s01f05:p3` ở T1 có `pp_score = 0,928` nhưng ngược `179,9°`; `lo4/s04f27:p7` (`0,9173`) bị co `~0,85x`; `lo5/s01f18:p9` (`0,9199`) có `0` điểm LiDAR. Điểm tin cậy cao không đảm bảo hình học đúng — luôn đo phân bố theo lớp, mở mẫu đa góc nhìn (camera + BEV/Side) và kiểm lại trên box độc lập sau sửa.
