# Báo cáo lỗi model · Nhóm NhomABCDE

## 1. Tóm tắt

Trong 6 lô pre-label PointPillars (`1.092` box gốc, `1.060` box trong bán kính `≤ 50 m`), nhóm phát hiện **4 lô mắc lỗi cả lô** gồm `lo1` (`L-XY` toàn lô dịch mặt bằng `(+0,40; -0,35) m`), `lo3` (`L-YAW` lớp `Cyclist` ngược `180°`), `lo4` (`L-SIZE` lớp `Car` bị co `~0,85x` giữ đáy) và `lo6` (`L-Z` toàn lô bay cao `+0,45 m`), cùng **2 lô sạch** (`lo2`, `lo5`: `L-NONE`). Nhóm đã sử dụng `26/40` lượt soi (`audit_log.csv`), chạy 4 phép biến đổi toàn cục bằng `fix_lot.py` (`fix_log.csv`) và xác minh độc lập ở Vòng 3 với mức cải thiện rõ rệt (tổng điểm LiDAR trong box tăng ở `lo1`, `lo4`, `lo6`; tỉ lệ `Cyclist` ngược chiều `≤ 8 m` ở `lo3` giảm từ `41,2%` xuống `17,6%`), nên cả 6 lô đều đạt **`Release`**. Ngoài 4 lỗi cả lô trên, model PointPillars vẫn tồn tại các lỗi lẻ mang tính hệ thống của model như **box ma `E6`** (`< 5` điểm LiDAR, tập trung ở `15–50 m` khi `pp_score < 0,40`), sai số độ cao đáy `E2` ở nền dốc/vỉa hè và bỏ sót/ngược đầu đơn lẻ.

## 2. Lỗi theo class × khoảng cách × batch

*(Đo trên tập hợp lệ trong bán kính `≤ 50 m`, tổng `1.060` box; mỗi ô ghi `tổng_box (cờ E2 / E3 / E6)` trên pre-label gốc.)*

| Batch | Class | < 15 m | 15–30 m | 30–50 m | Nguồn số |
|---|---|---:|---:|---:|---|
| lo1 | Car (`n=141`) | `29 (E2=9, E3=0, E6=2)` | `55 (E2=18, E3=1, E6=6)` | `57 (E2=23, E3=0, E6=4)` | `src/batch_checks.py` (`rule_base/size/points` trên `data/lo1/prelabel.json`); `audit_log.csv`; `diagnosis.json` |
| lo1 | Cyclist (`n=69`) | `9 (E2=7, E3=0, E6=0)` | `35 (E2=21, E3=0, E6=2)` | `25 (E2=7, E3=0, E6=2)` | `src/batch_checks.py` (`data/lo1/prelabel.json`); `audit_log.csv` |
| lo1 | Pedestrian (`n=9`) | `1 (E2=0, E3=0, E6=0)` | `3 (E2=2, E3=1, E6=1)` | `5 (E2=3, E3=0, E6=1)` | `src/batch_checks.py` (`data/lo1/prelabel.json`) |
| lo2 | Car (`n=61`) | `17 (E2=1, E3=0, E6=0)` | `17 (E2=3, E3=0, E6=0)` | `27 (E2=3, E3=1, E6=0)` | `src/batch_checks.py` (`data/lo2/prelabel.json`); `audit_log.csv`; `diagnosis.json` |
| lo2 | Cyclist (`n=30`) | `3 (E2=0, E3=0, E6=0)` | `16 (E2=4, E3=4, E6=0)` | `11 (E2=1, E3=4, E6=0)` | `src/batch_checks.py` (`data/lo2/prelabel.json`); `audit_log.csv` |
| lo2 | Pedestrian (`n=13`) | `3 (E2=1, E3=0, E6=0)` | `5 (E2=0, E3=0, E6=0)` | `5 (E2=1, E3=0, E6=1)` | `src/batch_checks.py` (`data/lo2/prelabel.json`) |
| lo2 | Truck (`n=8`) | `3 (E2=0, E3=0, E6=0)` | `3 (E2=1, E3=0, E6=0)` | `2 (E2=0, E3=0, E6=0)` | `src/batch_checks.py` (`data/lo2/prelabel.json`); `audit_log.csv` |
| lo2 | Bus (`n=2`) | `0` | `0` | `2 (E2=0, E3=1, E6=0)` | `src/batch_checks.py` (`data/lo2/prelabel.json`); `diagnosis.json` |
| lo3 | Car (`n=138`) | `31 (E2=3, E3=1, E6=0)` | `43 (E2=5, E3=0, E6=2)` | `64 (E2=22, E3=0, E6=2)` | `src/batch_checks.py` (`data/lo3/prelabel.json`) |
| lo3 | Cyclist (`n=38`) | `9 (E2=4, E3=0, E6=0)` | `15 (E2=5, E3=0, E6=0)` | `14 (E2=6, E3=0, E6=0)` | `src/batch_checks.py` + `L-YAW`: `7/17 (41,2%)` ngược `Car <= 8 m`; `audit_log.csv` |
| lo3 | Pedestrian (`n=7`) | `0` | `3 (E2=1, E3=0, E6=0)` | `4 (E2=1, E3=1, E6=0)` | `src/batch_checks.py` (`data/lo3/prelabel.json`) |
| lo4 | Car (`n=135`) | `28 (E2=10, E3=15, E6=0)` | `51 (E2=14, E3=18, E6=4)` | `56 (E2=12, E3=15, E6=5)` | `src/batch_checks.py` (`E3=48/135 = 35,6%`, `in43=0/135`); `audit_log.csv`; `fix_log.csv` |
| lo4 | Cyclist (`n=30`) | `4 (E2=3, E3=0, E6=0)` | `16 (E2=10, E3=0, E6=0)` | `10 (E2=1, E3=0, E6=0)` | `src/batch_checks.py` (`data/lo4/prelabel.json`) |
| lo4 | Pedestrian (`n=5`) | `0` | `2 (E2=0, E3=0, E6=0)` | `3 (E2=2, E3=1, E6=0)` | `src/batch_checks.py` (`data/lo4/prelabel.json`) |
| lo5 | Car (`n=123`) | `29 (E2=8, E3=0, E6=0)` | `36 (E2=13, E3=0, E6=8)` | `58 (E2=15, E3=0, E6=2)` | `src/batch_checks.py` (`data/lo5/prelabel.json`); `audit_log.csv`; `TK-2` |
| lo5 | Cyclist (`n=49`) | `4 (E2=3, E3=0, E6=0)` | `24 (E2=9, E3=0, E6=0)` | `21 (E2=6, E3=0, E6=0)` | `src/batch_checks.py` (`data/lo5/prelabel.json`); `audit_log.csv` |
| lo5 | Pedestrian (`n=10`) | `2 (E2=2, E3=1, E6=0)` | `6 (E2=3, E3=1, E6=0)` | `2 (E2=2, E3=1, E6=0)` | `src/batch_checks.py` (`data/lo5/prelabel.json`); `audit_log.csv` |
| lo6 | Car (`n=128`) | `32 (E2=29, E3=0, E6=1)` | `51 (E2=32, E3=0, E6=3)` | `45 (E2=30, E3=0, E6=4)` | `src/batch_checks.py` (`E2=91/128 = 71,1%`); `audit_log.csv`; `fix_log.csv` |
| lo6 | Cyclist (`n=59`) | `9 (E2=9, E3=0, E6=0)` | `31 (E2=25, E3=0, E6=0)` | `19 (E2=6, E3=0, E6=0)` | `src/batch_checks.py` (`E2=40/59 = 67,8%`); `audit_log.csv` |
| lo6 | Pedestrian (`n=5`) | `0` | `3 (E2=2, E3=0, E6=0)` | `2 (E2=2, E3=0, E6=0)` | `src/batch_checks.py` (`E2=4/5 = 80,0%`) |

**Xu hướng theo khoảng cách:** Ở cự ly gần `< 15 m`, gần như không phát sinh box ma `E6` trên các lô không bị dịch vị trí (`0` ca ở `lo2`, `lo3`, `lo4`, `lo5`), trong khi khoảng `15–50 m` tập trung đa số cờ `E6` (`lo5` có `10/10` ca `E6` ở `15–50 m`; `lo3` có `4/4` ca `E6` ở `15–50 m`) và tỉ lệ `E2` cũng tăng ở rìa `30–50 m` do vòng đất `ground_z` thưa điểm hơn. Ngược lại, các lỗi cả lô (`lo1` `L-XY`, `lo4` `L-SIZE`, `lo6` `L-Z`) xuất hiện đồng đều ở cả 3 dải khoảng cách.

## 3. Nguyên nhân gốc

| Batch | Nguyên nhân (nhãn / model / cảm biến / quy trình) | Bằng chứng |
|---|---|---|
| lo1 | `quy trình` | Toàn lô (cả `Car`, `Cyclist`, `Pedestrian`) bị dịch ngang đồng nhất `(+0,40; -0,35) m` do sai lệch bước biến đổi/xuất tọa độ pre-label: `Cyclist` có `median(dx, dy) = (+0,174; -0,225) m` (so với `~0` ở `lo3–lo6`); khi dịch ngược `(-0,40; +0,35) m`, tổng điểm LiDAR trong box tăng `30.406 -> 45.734` (`+50,4%`) và `E6` giảm `18 -> 5` (`s04f15:p1` tăng `894 -> 2.788` điểm). |
| lo2 | `model` | Không có lỗi cả lô (`L-NONE`): `Car (n=61)` đạt `lwh = 4,39 × 1,83 × 1,56 m`, `base = -1,753 m` (lệch `REF_BASE` `-0,013 m`), `E2 = 11%`, `E3 = 2%`, `E6 = 0%`; chỉ còn vài lỗi lẻ tự nhiên của model (`1` `E6` Pedestrian ở `30–50 m`). |
| lo3 | `model` | Chỉ riêng lớp `Cyclist (n=38)` bị xoay ngược `180°` trong khi `Car` đi cùng làn hoàn toàn đúng chiều và `Z/Size/XY` đều sạch: `7/17 (41,2%)` `Cyclist` có `Car <= 8 m` lệch `> 135°` (vd `s03f14:p25` lệch `177,3°`, `s03f45:p3` lệch `175,7°`), xuất phát từ nhánh dự đoán hướng `yaw` của model với lớp `Cyclist`. |
| lo4 | `quy trình` | Chỉ riêng lớp `Car (n=135)` bị nhân hệ số co `~0,85x` giữ đáy (`median lwh = 3,54 × 1,49 × 1,27 m`, `0/135` trong Bảng 4.3, `E3 = 48/135 = 35,6%`), còn `Cyclist (n=30)` hoàn toàn bình thường (`0` cờ `E3`) → lỗi ở khâu hậu xử lý/cấu hình kích thước theo class; sau `scale 1.17 --keep-base`, `E3` giảm `35,6% -> 0,7%` và tổng điểm LiDAR tăng `20.981 -> 43.826` (`+108,9%`). |
| lo5 | `model` | Không có lỗi cả lô (`L-NONE`): `Car` (`in43 = 69%`, `E3 = 0%`) và `Cyclist` (`in43 = 94%`, ngược hướng `<= 8 m` chỉ `3/23 = 13,0%`) đều đạt chuẩn; các sai sót còn lại là nhiễu tự nhiên của model (`10/123` `Car` bị `E6` ở `15–50 m`, `Pedestrian` trên vỉa hè lệch `ground_z`). |
| lo6 | `cảm biến` | Cả 3 lớp đều bị nâng cao độ đồng loạt `~+0,45 m` so với mặt đường (`Car` `base = -1,230 m`, `base - ground_z = +0,518 m`, `E2 = 91/128 = 71,1%`; `Cyclist` `E2 = 40/59 = 67,8%`; `Pedestrian` `E2 = 4/5 = 80,0%`), đặc trưng cho sai lệch hiệu chuẩn chiều cao trục `z` của LiDAR; sau `dz = -0,45 m`, `Car E2` giảm `71,1% -> 27,3%` và `pts_tot` tăng `40.497 -> 45.884`. |

## 4. So với Day 24

Đối chiếu dữ liệu kiểm định Day 24 (`audit_report_r1.json` và `member_report_v1.md`) với kết quả đo 6 lô hôm nay cho thấy 3 điểm khác biệt và tương đồng rõ rệt:

1. **Lỗi độ cao đáy (`E2`) và box ma (`E6`) tái diễn nhưng khác bản chất ở quy mô:** Ở Vòng 1 Day 24, nhóm mắc nhiều nhất hai lỗi `E2` (`15` ca: `L2` `10` ca, `L3` `3` ca, `L1` `2` ca) và `E6` (`11` ca: `L4` `7` ca, `L2` `3` ca, `L3` `1` ca; bước kiểm K1 còn bỏ lọt `9` ca `E6`) trước khi siết cổng QC `checks.py` kéo về `0/91` ở Vòng 2 (`L3+L4`). Ở Day 25, `E6` của model PointPillars lặp lại đúng thói quen tạo box rỗng `< 5` điểm ở `15–50 m` (`lo5` `10` ca, `lo3` `4` ca, T1 `s01f05` `7` ca với `6/6` box `pp_score <= 0,573`), còn `E2` ở `lo6` không còn là sai sót rải rác của người gán mà là dịch trục `z` cả lô (`71,1%` `Car` dính `E2`).
2. **Lỗi kích thước (`E3`) từ lỗi kéo tay thành lỗi co giãn cả class:** Tại Day 24, nhóm có `8` ca `E3` ở Vòng 1 (tập trung ở `L4`: `6/81` = `0,741` lỗi/10 hộp) và giảm xuống `1/42` (`0,238` lỗi/10 hộp, ca sát biên `#4853` cao `2,14 m`) ở Vòng 2 sau khi chỉnh từng box. Ở Day 25 (`lo4`), lỗi `E3` (`48/135 = 35,6%`, `0/135` nằm trong Bảng 4.3) đồng nhất trên mọi `Car` nên chỉ cần một phép biến đổi tập trung (`--scale-* 1.17 --keep-base`) là hạ ngay `E3` về `1/135 (0,7%)` thay vì sửa thủ công từng hộp.
3. **Điểm mù cố hữu của script LiDAR với lỗi cần ảnh camera (`E1`, `E5`, `E8`):** Ở Vòng 2 Day 24, `5/5 (100%)` lỗi lọt qua `checks.py` đều là lỗi script LiDAR không thấy trực tiếp (`3/5 = 60%` là `E8` occluded cần ảnh camera, `2/5` là `E3/E7` sát ngưỡng). Điểm yếu này lặp lại nguyên vẹn ở Day 25: ở T1 `s01f05`, `checks.py` bỏ sót `Car p3` ngược đầu `179,9°` (`E1`, dù `pp_score = 0,928`) và thiếu `1` `Truck` (`E5`, `21,8 m`); còn ở `lo3`, ba quy tắc `rule_base/rule_size/rule_points` đều không phát hiện được `L-YAW` trên `Cyclist` nếu không có quy tắc `ctx.neighbors` kết hợp soi ảnh camera xác nhận.

## 5. Chưa xem

- **Các box ngoài bán kính `50 m`:** `1` box ở `lo1` (`220 → 219`) và `31` box ở `lo2` (`145 → 114`) bị loại khỏi thống kê và đánh giá theo phạm vi `MAX_RANGE = 50,0 m` của bài lab.
- **Các nhóm lớp mẫu quá nhỏ (`n < 5`):** Lớp `Bus` ở `lo2` (`n = 2` trong `50 m`) không đủ mẫu để kết luận lỗi cả lô (`L-SIZE`), còn `Pedestrian` ở `lo4` (`n = 5`) và `lo6` (`n = 5`) chỉ vừa chạm ngưỡng tối thiểu nên mới kiểm tra xu hướng cùng lớp `Car`/`Cyclist` chứ chưa kết luận riêng.
- **Độ phủ bỏ sót vật thật (`E5`) và thuộc tính che khuất (`E8`) trên toàn bộ `36` frame:** Với ngân sách `40` lượt soi của nhóm (đã dùng `26/40` lượt ở T4 để xác minh lỗi cả lô trước/sau sửa), nhóm chưa mở toàn bộ `36` frame để thống kê đầy đủ tỉ lệ model bỏ sót vật thể (`E5`) hay gán sai mức che khuất (`E8`).
