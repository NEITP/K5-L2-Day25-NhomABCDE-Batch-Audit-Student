# Báo cáo cá nhân · Day 25

- **MSSV:** 202603028
- **Họ và tên:** Đinh Quốc Tiến (Lead)
- **Mã vai:** P1
- **Nhóm / Lớp:** NhomABCDE · K5-L2
- **Nhánh phụ trách:** `feat/p1-tien-plan-lead`
- **Task CVAT trên máy:** `Máy chung (đủ 6 lô) + task lo1, lo2`

## 1. Phần việc được phân công

- [x] T0: Giải nén `d25-lots.enc` vào `data/` trên máy chung, chạy `check_setup.py --data data --counts` (chờ bật CVAT local để tạo task `lo1, lo2`).
- [x] T1: Thực hiện đo mốc đối chiếu Day 24 (frame `s01f05`) và hoàn thiện `ket-qua/prelabel_report.md`.
- [x] T2: Hoàn thiện `ket-qua/audit_plan.md` (tổng 40 lượt soi, có bảng `--counts` 6 lô), đạt `labkit --checkpoint plan`.
- [x] T4: Hoàn thành phân tích Vòng 1 (`lo1, lo2`), Vòng 2 (`lo6`) và Vòng 3 (`lo5`) với số liệu & danh sách box cụ thể để đối chiếu CVAT.
- [x] T6: Hoàn thiện bản `ket-qua/diagnosis.json` đủ 6 lô (`lo1`: `L-XY`, `lo2`: `L-NONE`, `lo3`: `L-YAW`, `lo4`: `L-SIZE`, `lo5`: `L-NONE`, `lo6`: `L-Z`); chờ ghép `lo*_fixed.json`, `audit_log.csv`, `qc.csv` từ P2–P4 để chạy `lock-d25` và `submit-d25`.
- [ ] T7–T8: Đối chiếu đáp án Coach ở T7, cập nhật mục "điều tự đối chiếu sau T7", tạo `ket-qua/verdict_revised.json` nếu đổi phán quyết, merge 5 nhánh và đẩy tag `lock-d25` / `submit-d25`.

## 2. Phiếu cá nhân (điền trước T7, tự đối chiếu sau T7)

| Phần | Kết luận của tôi | Dấu hiệu tôi nhìn thấy | Cần xem thêm gì, làm gì tiếp |
| --- | --- | --- | --- |
| T1 · Frame đo mốc đối chiếu | Pre-label trên `s01f05` tiết kiệm `54,0%` công (`4,6` vs `10,0` ở `≤ 50 m`; `21,4%` so với Day 24 v1 `≤ 30 m`), nhưng nhiều box ma (`pp_score < 0,60`) và vẫn có ngược đầu (`E1`). | `6/6` box `p11`–`p16` (`score <= 0,573`) là box ma `E6`; `p3` (`score = 0,928`, `5,4 m`) vẫn ngược `179,9°`; `checks.py` bắt được `E2` ở `p6, p10` nhưng bỏ sót `E1`, `E6` và `1` `Truck` (`E5`, `21,8 m`). | Sang T3/T4 ưu tiên kiểm hướng bằng camera kể cả với box `score` cao, và dùng script tách lỗi cả lô với lỗi lẻ `E6`/`E5`. |
| Lô của tôi ở vòng 1 (`lo1, lo2`) | **`lo1` bị lỗi cả lô `L-XY` toàn lô** (dịch mặt bằng ~`(+0,40, -0,35) m`); **`lo2` sạch (`L-NONE`)**, không có lỗi cả lô. | Ở `lo1`, tâm box lệch có hệ thống trên cả 3 lớp: `Cyclist (n=64)` có `median(dx,dy) = (+0,212, -0,239) m` (so với `~0` ở `lo3–lo6`); dịch ngược `(-0,40, +0,35)` làm số điểm LiDAR trong box tăng `+45,5%` Car, `+63,3%` Cyclist, `+228,5%` Pedestrian (`s04f15:p1` `894 -> 2.788` điểm). Ở `lo2`, `Car` `lwh=(4,39,1,83,1,56)`, `base=-1,753`, `E2=11%`, `E3=2%`, `E6=0%`; `Bus` chỉ có `n=2` (`<= 50 m`) nên không đủ mẫu. | Bàn giao Vòng 2 (P2) mở tối đa 3 box `lo1` (`s04f15:p1`, `s05f39:p29`, `s03f49:p7`) ở góc BEV rồi chạy `fix_lot.py --dx -0.40 --dy 0.35`; với `lo2` chỉ mở ngẫu nhiên 2–3 box (vd `s01f05:p15`) để xác nhận `L-NONE`. |
| Lô của tôi ở vòng 2 (`lo6`) | **`lo6` bị lỗi cả lô `L-Z` toàn lô** (bay cao khoảng `+0,45 m` so với mặt đường). | Cả 3 lớp đều bay cao đồng loạt: `Car (n=128)` `base = -1,230` (`+0,510 m` so với `REF_BASE`, `base - ground_z = +0,518 m`, `E2 = 71%`), `Cyclist (n=59)` `base - ground_z = +0,555 m` (`E2 = 68%`), `Pedestrian (n=5)` `E2 = 80%`. Các box gần `< 15 m` như `s01f43:p19` (`+0,56 m`), `s01f56:p11` (`+0,48 m`), `s01f43:p23` (`+0,55 m`) đều lơ lửng rõ ở view Side. | Chạy `fix_lot.py data/lo6/prelabel.json --out ket-qua/lo6_fixed.json --dz -0.45` (giảm `Car E2` từ `71%` xuống `27%`, `pts_in` đạt cực đại `45.884`), chuyển Vòng 3 (P2) mở ≥ 2 box khác (`s03f57:p4`, `s04f47:p3`) xác minh rồi `Release`. |
| Lô của tôi ở vòng 3 (`lo5`) | **`lo5` sạch (`L-NONE`)**, giữ nguyên pre-label gốc và chọn **`Release`**. | `Car (n=123)` `lwh=(4,12,1,74,1,50)`, `in43=69%`, `E3=0%`, `base - ground_z = +0,143 m`; `Cyclist (n=49)` `in43=94%`, `base - ground_z = +0,026 m`, ngược hướng `<= 8 m` chỉ `3/23 (13,0%)`; các box gần như `s01f40:p5` (`+0,09 m`), `s01f40:p6` (`+0,01 m`), `s01f18:p13` (`-0,10 m`) đều ôm sát LiDAR và mặt đường. | Kiểm tra nhanh 1–2 box `Pedestrian` (`s01f40:p29`, `7,0 m`, `353` điểm) để loại trừ cảnh báo nhầm `L-Z` do người đứng vỉa hè, sau đó đưa thẳng vào QC T6 và `Release`. |
| Một cảnh báo của script mà tôi cho là nhầm | Cảnh báo `L-Z` / `E3` trên `Bus` ở `lo2` (`n = 2` trong `50 m`) và `Pedestrian` ở `lo5` (`base - ground_z = +0,494 m`, `n = 10`). | Ở `lo2`, chỉ có 2 box `Bus` (`s04f12:p15` đúng chuẩn `12,36 m`, `s05f28:p9` dài `6,35 m`), mẫu quá nhỏ (`n < 5`). Ở `lo5`, `Pedestrian` có `median base = -1,333 m` chỉ lệch `REF_BASE (-1,46 m)` `+0,127 m` — độ lệch so với `ground_z` là do người đi bộ trên vỉa hè/bậc cao chứ không phải lỗi cả lô. | Khóa ngưỡng `n >= 5` cho mọi `batch_rule_*` và luôn đối chiếu đồng thời `base - REF_BASE` lẫn các lô còn lại trước khi kết luận lỗi cả lô. |
| Một box tôi định giữ nguyên nhưng xem kỹ lại phải sửa | Frame T1 `s01f05:p3` (`Car`, `pp_score = 0,928`, `r = 5,4 m`). | Lúc đầu thấy `pp_score = 0,928` rất cao, nằm ngay sát xe ego (`5,4 m`), kích thước `4,57 × 1,76 × 1,41 m` và đáy `-1,71 m` đẹp nên định giữ nguyên, nhưng xem hướng đầu xe thì bị **ngược `179,9°` (`E1`)**. | Luôn đối chiếu ảnh camera cho hướng đầu xe kể cả khi `pp_score > 0,90`; ghi nhận bài học vào Slide 5. |

**Một quyết định tôi đã đổi sau khi mở box (đưa vào slide 4):**
Ban đầu thấy `lo5` có `Pedestrian (n=10)` bị `E2 = 70%` (`base - ground_z = +0,494 m`) và `in43 = 20%` nên dự định gắn cờ `Hold` hoặc sửa `dz` cho `Pedestrian` của `lo5`; nhưng sau khi kiểm tra sâu (`median base = -1,333 m` chỉ lệch `REF_BASE` `+0,127 m`, `s01f40:p29` có `353` điểm trên vỉa hè, trong khi `Car` và `Cyclist` đều sạch) đã đổi sang kết luận `lo5` là **`L-NONE`** và **`Release`** (không sửa để tránh làm hỏng box đúng).

**Một điều tôi đổi hoặc vẫn còn phân vân sau khi tự đối chiếu (sau T7):**
*(Điền ngay trong 1 phút sau khi Coach công bố đáp án thật ở T7: đối chiếu riêng `lo3` `L-YAW` trên `Cyclist` sau khi soi ảnh camera và độ chính xác tham số sửa `lo1`/`lo4`/`lo6`.)*

## 3. Exit ticket

1. **Lỗi cả lô của lô khác lỗi một box thế nào? Nêu một mã `L-*` và một số đo đủ để người khác xác minh kết luận của bạn.**
   - **Trả lời:** Lỗi một box (`E1`–`E8`) xuất hiện lẻ tẻ trên từng vật thể cụ thể (ví dụ 1 box ma `E6` ở xa, 1 vật bị che khuất `E5`, hoặc 1 xe ngược đầu đơn lẻ `E1`) và lặp lại tự nhiên ở mọi lô của cùng model; nó không làm hỏng cả lô mà chỉ ghi vào phiếu lỗi. Ngược lại, **lỗi cả lô (`L-*`)** là sai lệch hệ thống cùng hướng/cùng kiểu lặp lại trên số đông box của cả một class hoặc toàn lô (đủ mẫu `n >= 5`), lệch rõ rệt so với các lô còn lại của cùng model, và thường khắc phục được bằng một phép biến đổi toàn cục (`fix_lot.py`).
   - **Ví dụ xác minh được:** Mã **`L-Z`** ở **`lo6`** — trên `Car (n = 128, <= 50 m)`, trung vị đáy box `median(z - h/2) = -1,230 m` (lệch `REF_BASE = -1,74 m` tới `+0,510 m` và cao hơn trung vị 4 lô PointPillars còn lại `-1,683 m` tới `+0,454 m`), độ lệch mặt đất `median(base - ground_z) = +0,518 m`, tỉ lệ cờ `E2 = 71%` (`91/128` box); `Cyclist (n = 59)` cũng bay cao tương tự (`base - ground_z = +0,555 m`, `E2 = 68%`). Người khác có thể chạy lại `python src/batch_checks.py data` trên `lo6` hoặc mở trực tiếp `s01f43:p19` (`+0,56 m`) và `s01f56:p11` (`+0,48 m`) ở góc Side trong CVAT để xác minh.

2. **Sau một phép sửa, bằng chứng nào cho bạn giữ hay hoàn tác? Nêu một chỉ số trước và sau sửa, và cách xác minh trên box khác.**
   - **Trả lời:** Nhóm **giữ phép sửa** khi hội đủ 2 bằng chứng: (a) các chỉ số toàn lô trong `ket-qua/batch_report_sau_sua.json` cải thiện rõ về sát mức chuẩn/các lô sạch (không làm xuất hiện cờ `L-*` mới, số điểm LiDAR trong box tăng lên và công sửa giảm so với bản gốc); và (b) người ở Vòng 3 mở độc lập **ít nhất 2 box khác** (chưa mở ở Vòng 2) trên bản `_fixed.json` trong CVAT (kiểm tra góc Side/BEV/camera) xác nhận box ôm sát vật thật, không làm hỏng box vốn đúng. Nếu chỉ số sau sửa xấu đi hoặc công sửa vượt bản gốc → **hoàn tác ngay** (gỡ tệp `_fixed.json` khỏi `ket-qua/`).
   - **Ví dụ trước/sau sửa và cách xác minh (`lo6`, `--dz -0.45`):** Trước sửa, `Car` của `lo6` có tỉ lệ cờ `E2 = 71%` (`91/128`), `median(base - ground_z) = +0,518 m`; sau khi áp `--dz -0.45`, `Car E2` giảm mạnh còn **`27%` (`35/128`)**, `median(base - ground_z)` về sát `~+0,07 m` (tương đương các lô sạch `lo2, lo3`), và tổng số điểm LiDAR nằm trong box toàn lô đạt cực đại **`45.884` điểm**. Để xác minh độc lập, người Vòng 3 mở 2 box chưa mở ở Vòng 2 là `s03f57:p4` và `s04f47:p3` trên task CVAT của `lo6_fixed.json`, kiểm tra ở view Side thấy đáy box chạm sát mặt đường và số điểm trong box tăng (`887 -> 966` và `1.071 -> 1.174`).

3. **Nếu lô sau sửa chỉ còn 7 box đủ điều kiện QC, nhóm chọn quyết định gì và ghi ở đâu?**
   - **Trả lời:** Vì lô chỉ còn **7 box < 8 box** tối thiểu trong bán kính `50 m`, nhóm xem hết toàn bộ 7 box đó (bù thêm 1 box từ lô khác để tổng QC đạt 60), bắt buộc chọn quyết định **`Hold`** (và giữ nguyên `Hold` đến lúc nộp `submit-d25`, không đổi trong `verdict_revised.json`), đồng thời ghi rõ lý do vào trường **`"qc_shortfall"`** (ví dụ `"qc_shortfall": "Còn 7 box trong bán kính 50 m sau sửa"`) cùng trường **`"root_cause"`** hợp lệ (`nhãn`, `model`, `cảm biến` hoặc `quy trình`) trong mục lô tương ứng của **`ket-qua/diagnosis.json`**, và ghi chú lại trong **`ket-qua/decision.md`**.
