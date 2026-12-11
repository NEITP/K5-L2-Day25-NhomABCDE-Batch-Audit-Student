# Pre-label có tiết kiệm công không · Nhóm NhomABCDE

Frame Day 24 đã đo: `s01f05` · bản CSV sau khi sửa: `local/t1_final.csv` (từ `r1_L1_T.csv`), bản Day 24 v1: `local/day24_v1.csv` (từ `r2_L1_K2.csv`) · lệnh:
- `python scripts/prelabel.py cost local/t1_pre.csv local/t1_final.csv --frame s01f05`
- `python scripts/prelabel.py cost local/t1_pre.csv local/day24_v1.csv --frame s01f05`
- `python scripts/prelabel.py cost local/t1_final.csv local/day24_v1.csv --frame s01f05`

| So sánh | Giữ nguyên | Sửa | Xóa | Thêm | Công sửa (0,3·xóa + 1·thêm + 0,5·sửa) |
| --- | ---: | ---: | ---: | ---: | ---: |
| pre-label → bản bạn sửa (`r1_L1_T`, ≤ 50 m) | 6 | 3 | 7 | 1 | 4,6 |
| pre-label → Day 24 v1 (`r2_L1_K2`, ≤ 30 m) | 3 | 3 | 10 | 1 | 5,5 |
| bản bạn sửa → Day 24 v1 | 7 | 0 | 3 | 0 | 0,9 |

Vẽ mới toàn bộ tốn 1 × số box (`10,0` công cho 10 box ở bản sửa `≤ 50 m`; `7,0` công cho 7 box ở bản Day 24 v1 `≤ 30 m`). Sửa pre-label tiết kiệm được: **`5,4` công (`54,0%`)** so với vẽ mới trên bản sửa `≤ 50 m`, và **`1,5` công (`21,4%`)** so với bản Day 24 v1 `≤ 30 m` (chênh lệch `3` box giữa bản bạn sửa và Day 24 v1 là 3 xe `Car` ở `31,2–38,8 m` — `p1`, `p5`, `p9` — bị loại ở Vòng 2 Day 24 do vượt bán kính `30 m` của Đơn A; trong phạm vi `≤ 30 m`, bản sửa khớp hoàn toàn `7/7` box với Day 24 v1).

Một lỗi `checks.py` bắt được: **`E2` (`R_DAY`, đáy lệch mặt đất > 0,3 m)** ở `p6` (`z_base = -1,93 m`) và `p10` (`z_base = -1,30 m`) trên `s01f05` (tổng `16` cờ trên `85` hộp L1). · Một lỗi nó bỏ sót: **ngược đầu `179,9°` (`E1`)** ở `p3` (`Car`, `pp_score = 0,928`, `5,4 m`), loạt **box ma `E6`** (`p7`, `p11`–`p16`) và **thiếu hẳn 1 xe tải `Truck` (`E5`)** ở `21,8 m` (`6,01 × 2,29 × 2,96 m`) phải vẽ thêm mới.

## 3 box tôi tin

| Frame | box_id | Class | pp_score | Vì sao tin |
| --- | --- | --- | ---: | --- |
| s01f05 | p2 | Car | 0,958 | Cự ly gần (`14,7 m`), kích thước chuẩn (`4,44 × 1,81 × 1,42 m`), đáy `-1,66 m` sát mặt đường, giữ nguyên ở cả bản sửa và Day 24 v1 (`IoU = 1,00`). |
| s01f05 | p4 | Car | 0,868 | Cự ly gần (`14,3 m`), kích thước hợp lý (`4,07 × 1,66 × 1,39 m`), đáy `-1,60 m`, giữ nguyên hoàn toàn (`IoU = 1,00`). |
| s01f05 | p8 | Car | 0,779 | Cự ly trung bình gần (`17,0 m`), kích thước `4,09 × 1,82 × 1,47 m`, đáy `-1,59 m`, không có cờ `checks.py`, giữ nguyên hoàn toàn (`IoU = 1,00`). |

## 3 box tôi không tin

| Frame | box_id | Class | pp_score | Vì sao không tin |
| --- | --- | --- | ---: | --- |
| s01f05 | p3 | Car | 0,928 | Dù `pp_score` rất cao (`0,928`) và rất gần (`5,4 m`), box bị **ngược đầu `179,9°` (`E1`)** và không bị `checks.py` cảnh báo — bắt buộc kiểm hướng bằng ảnh camera. |
| s01f05 | p10 | Car | 0,626 | Cự ly `26,2 m`, `pp_score` trung bình thấp, đáy lơ lửng `z_base = -1,30 m` (bị `checks.py` bắt `E2/R_DAY`), đồng thời ngược đầu `164,4°` (`E1`) và sai kích thước `0,42 m` (`E3`). |
| s01f05 | p11 | Cyclist | 0,573 | `pp_score` thấp (`0,573`), đáy bay cao `z_base = -1,01 m`, là **box ma (`E6`)** bị xóa (toàn bộ `6/6` box `p11`–`p16` có `pp_score <= 0,573` đều là box ma phải xóa). |

Tôi tin model ở **lớp `Car` cự ly `< 20 m` có `pp_score >= 0,75`** về vị trí tâm và kích thước (giữ nguyên `3/4` xe gần với `IoU = 1,00`), nhưng **không tin vào `yaw` ngay cả khi `pp_score > 0,9`** (`p3` ngược `179,9°`), **không tin các box `pp_score < 0,60`** (`6/6` box `p11`–`p16` là box ma `E6`), và **không tin độ phủ với xe tải lớn `Truck`** (bỏ sót `1` xe tải `21,8 m` lỗi `E5`).
