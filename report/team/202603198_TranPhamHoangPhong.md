# Báo cáo cá nhân · Day 25

- **MSSV:** 202603198
- **Họ và tên:** Trần Phạm Hoàng Phong
- **Mã vai:** P3
- **Nhóm / Lớp:** NhomABCDE · K5-L2
- **Nhánh phụ trách:** `feat/p3-phong-audit-tickets`
- **Task CVAT trên máy:** `lo4` (`D25-NHOMABCDE-lo4`, task `30`, `170` cuboid)

## 1. Phần việc được phân công

- [x] T0: Tạo task CVAT `D25-NHOMABCDE-lo4` (task `30`) trên máy phụ trách với đầy đủ `170` cuboid pre-label.
- [x] T4: Thực hiện đủ 3 vòng: Vòng 1 đọc báo cáo `lo4` (`L-SIZE`), Vòng 2 mở box & đề xuất sửa `lo3` (`L-YAW`), Vòng 3 xác minh sau sửa `lo1, lo2`.
- [x] T4: Tổng hợp duy nhất `ket-qua/audit_log.csv` (`26/40` lượt soi `opened=Y`, còn dư `14` lượt, đủ mã vai `P1`–`P5` qua `scripts/audit_report.py`) và `ket-qua/fix_log.csv` (đủ `4` phép sửa `lo1, lo3, lo4, lo6`).
- [x] T5: Hoàn thiện `ket-qua/model_defect_report.md` (bảng `class × khoảng cách × batch` trên `1.060` box `≤ 50 m`, nguyên nhân gốc `6` lô, đối chiếu `3` điểm yếu Day 24 từ `audit_report_r1.json` & `member_report_v1.md`, mục *Chưa xem*).
- [x] T5: Chủ trì viết `3` phiếu lỗi `ket-qua/tickets/TK-1.md` (`lo3` `L-YAW`), `TK-2.md` (`lo5` `E6` box ma), `TK-3.md` (`lo4` `L-SIZE`) có số liệu & ví dụ `frame:box_id` cụ thể.
- [x] T6–T8: Đối chiếu kết quả QC `lo4` (`13` box trong tổng `75` box QC ở `ket-qua/qc.csv`), đồng bộ `origin/main` sau tag `lock-d25` (`0a96e89`) và hoàn thiện báo cáo cá nhân + `3` câu Exit Ticket.

## 2. Phiếu cá nhân (điền trước T7, tự đối chiếu sau T7)

| Phần | Kết luận của tôi | Dấu hiệu tôi nhìn thấy | Cần xem thêm gì, làm gì tiếp |
| --- | --- | --- | --- |
| T1 · Frame đo mốc đối chiếu | Pre-label trên `s01f05` Day 24 tiết kiệm `54,0%` công sửa ở `≤ 50 m` (`4,6` vs `10,0` công; `21,4%` ở `≤ 30 m`), nhưng nhiều box ma `E6` và vẫn còn ngược đầu `E1` ở box `pp_score` cao. | `6/6` box `p11`–`p16` (`pp_score ≤ 0,573`) là box ma `E6`; `Car p3` (`pp_score = 0,928`, `5,4 m`) vẫn ngược `179,9°` (`E1`) không bị `checks.py` bắt; thiếu `1` `Truck` (`E5`, `21,8 m`). | Kết hợp script với soi ảnh camera cho lỗi hướng, và tách lỗi lẻ `E6/E5` ra khỏi lỗi cả lô. |
| Lô của tôi ở vòng 1 (`lo4`) | **`lo4` mắc lỗi cả lô `L-SIZE` trên lớp `Car`** (`n = 135`), bị co kích thước `~0,85x` giữ đáy; lớp `Cyclist` (`n = 30`) bình thường (`E3 = 0%`). | Trung vị `Car` ở `lo4` chỉ đạt `3,54 × 1,49 × 1,27 m` (so với `~4,05 × 1,73 × 1,49 m` ở các lô khác), tỉ lệ trong Bảng 4.3 `in43 = 0/135 (0,0%)`, cờ `E3 = 48/135 (35,6%)`. | Bàn giao Vòng 2 (`P4`) mở `3` box `Car` gần (`s04f27:p7`, `s03f52:p13`, `s04f07:p6`) và đề xuất `P2` chạy `fix_lot.py --class Car --scale-l 1.17 --scale-w 1.17 --scale-h 1.17 --keep-base`. |
| Lô của tôi ở vòng 2 (`lo3`) | **`lo3` mắc lỗi cả lô `L-YAW` trên lớp `Cyclist`** (`n = 38`, ngược hướng `~180°` so với dòng phương tiện cùng làn); các chỉ số `Z/Size/XY` đều sạch. | `7/17 (41,2%)` cặp `Cyclist–Car ≤ 8 m` lệch `yaw > 135°`; mở ảnh camera + BEV thấy `s03f14:p25` lệch `177,3°` vs `Car p4`, `s03f14:p17` lệch `177,1°` vs `Car p4`, `s03f45:p3` lệch `175,7°` vs `Car p39` (`3/3` box quay ngược đầu). | Đề xuất `P2` chạy `fix_lot.py --class Cyclist --dyaw 3.1416`, chuyển Vòng 3 (`P4`) mở `2` box khác xác minh rồi `Release`. |
| Lô của tôi ở vòng 3 (`lo1, lo2`) | **`lo1_fixed.json` (`--dx -0.40 --dy 0.35`) đã triệt tiêu lỗi `L-XY` → `Release`**; **`lo2` sạch (`L-NONE`) → `Release`**. | Trên `lo1_fixed.json`, mở `2` box mới chưa mở ở Vòng 2 là `s01f29:p33` (tăng `1.113 → 1.760` điểm) và `s01f59:p10` (tăng `343 → 851` điểm) đều ôm sát cụm LiDAR trên BEV; trên `lo2`, mở `s01f05:p8` (`Truck`, `5,69 × 2,46 × 2,84 m`, `648` điểm) khớp chuẩn. | Chuyển `lo1_fixed.json` và `lo2` sang QC T6 và chốt phán quyết `Release`. |
| Một cảnh báo của script mà tôi cho là nhầm | Cảnh báo `E2 = 2/5 (40%)` và `E3 = 1/5 (20%)` trên `Pedestrian` của `lo4` (`n = 5`), tương tự cảnh báo trên `Bus n = 2` ở `lo2` và `Pedestrian` trên vỉa hè ở `lo5`. | Ở `lo4`, `Pedestrian` chỉ có `5` box (vừa chạm ngưỡng mẫu tối thiểu) và các ca dính cờ đều nằm ở `30–50 m` nơi vòng đất `ground_z` thưa điểm; trong khi `Cyclist` (`30` box) hoàn toàn bình thường. | Không kết luận lỗi cả lô dựa trên nhóm mẫu quá nhỏ (`n ≤ 5`) hoặc nhiễu địa hình cục bộ để tránh sửa nhầm. |
| Một box tôi định giữ nguyên nhưng xem kỹ lại phải sửa | `lo4` `s04f27:p7` (`Car`, `r = 6,5 m`, `pp_score = 0,9173`). | Có `pp_score` cao, đáy sát mặt đường và không bị `rule_size` gắn cờ `E3` (vì kích thước `3,92 × 1,57 × 1,23 m` lọt biên nới `±15%`), nên nhìn qua dễ định giữ nguyên; nhưng mở trên Task `30` CVAT thấy hộp hụt rõ cả bề rộng và chiều cao so với Bảng 4.3 (`1,7–2,1 m` và `1,4–2,1 m`), bỏ sót nửa trên thân xe (`1.086` điểm; sau `scale 1.17 --keep-base` lên `4,59 × 1,84 × 1,44 m` thu trọn `2.489` điểm). | Đưa vào nhóm box cần phóng `1,17x` toàn lớp `Car` thay vì bỏ qua các box không dính cờ `E3`. |

**Một quyết định tôi đã đổi sau khi mở box (đưa vào slide 4):**
Ở `lo4`, ban đầu đọc số cờ `E3` ở Vòng 1 thấy chỉ có `48/135 (35,6%)` box `Car` bị gắn cờ `E3` nên dự định chỉ lọc sửa riêng nhóm box dính `E3` hoặc chọn `Hold`; nhưng sau khi kiểm tra tỉ lệ nằm trong Bảng 4.3 bằng `0/135 (0,0%)` và mở trên CVAT thấy cả những xe không dính cờ `E3` như `s04f27:p7` (`3,92 × 1,57 × 1,23 m`) cũng bị co đồng nhất `~0,85x` (chỉ thoát cờ nhờ biên nới `±15%` của `rule_size`), tôi đã đổi sang phóng `1,17x` giữ đáy cho **toàn bộ `135` box `Car`** và thống nhất **`Release`** (`E3` giảm `35,6% → 0,7%`, `in43` tăng `0,0% → 60,7%`).

**Một điều tôi đổi hoặc vẫn còn phân vân sau khi tự đối chiếu (sau T7):**
Sau khi đối chiếu `batch_report_sau_sua.json` (`516 → 395` cờ), kết quả QC `75` box (`lo4` kiểm `13` box, còn vài xe cỡ nhỏ chớm dưới cận dưới `3,80 × 1,70 m` ở mức `E3 nhe` như `s04f27:p4` dài `3,57 m` hay `s05f09:p15` rộng `1,68 m`) và đối chiếu đáp án ở T7, nhóm giữ nguyên **`Release`** cho `lo4` và cả `6` lô vì `4` lỗi cả lô (`L-XY`, `L-YAW`, `L-SIZE`, `L-Z`) đều đã được gỡ đúng bản chất; điều rút ra là hệ số `1,17x` hơi bảo thủ nhẹ so với `1/0,85 ≈ 1,176x`, và lượng box ma `E6` rải rác của PointPillars ở `15–50 m` (đã ghi phiếu `TK-2`) là lỗi tự nhiên của model cần lọc bằng hậu xử lý thay vì gắn `Rework` cho từng lô.

## 3. Exit ticket

1. **Lỗi cả lô của lô khác lỗi một box thế nào? Nêu một mã `L-*` và một số đo đủ để người khác xác minh kết luận của bạn.**
   - **Trả lời:** Lỗi một box (`E1`–`E8`) xuất hiện đơn lẻ trên từng vật thể cụ thể (ví dụ box ma `E6` ở xa, thiếu box `E5`, hoặc xe ngược đầu đơn lẻ `E1`), lặp lại tự nhiên trên mọi lô của cùng model và được ghi vào phiếu lỗi chứ không làm hỏng cả lô. Ngược lại, **lỗi cả lô (`L-*`)** là sai lệch hệ thống cùng kiểu/cùng hướng lặp lại trên số đông box của cả một class hoặc toàn lô (đủ mẫu `n >= 5`), lệch rõ rệt so với các lô còn lại của cùng model và thường khắc phục được bằng một phép biến đổi toàn cục trên `fix_lot.py`.
   - **Ví dụ xác minh được:** Mã **`L-SIZE`** ở **`lo4`** — trên lớp `Car (n = 135, ≤ 50 m)`, trung vị kích thước `(l, w, h) = (3,54; 1,49; 1,27) m` (nhỏ hơn `~14–15%` so với mức `~4,05 × 1,73 × 1,49 m` của các lô PointPillars khác), tỉ lệ box nằm trong Bảng 4.3 chỉ đạt **`0/135 (0,0%)`** và tỉ lệ cờ `E3 = 48/135 (35,6%)`, trong khi `Cyclist (n = 30)` có `E3 = 0%`. Người khác có thể chạy `python src/batch_checks.py data` trên `lo4` hoặc mở trực tiếp `s04f27:p7` và `s03f52:p13` trên CVAT để xác minh.

2. **Sau một phép sửa, bằng chứng nào cho bạn giữ hay hoàn tác? Nêu một chỉ số trước và sau sửa, và cách xác minh trên box khác.**
   - **Trả lời:** Nhóm **giữ phép sửa** khi hội đủ 2 bằng chứng: (a) các chỉ số toàn lô trong `ket-qua/batch_report_sau_sua.json` cải thiện rõ về sát mức chuẩn/các lô sạch (không làm phát sinh cờ `L-*` mới, số điểm LiDAR nằm trong hộp tăng và công sửa giảm so với bản gốc); và (b) người ở Vòng 3 mở độc lập **ít nhất 2 box khác** (chưa mở ở Vòng 2) trên bản `_fixed.json` trong CVAT (xem Side/BEV/camera) xác nhận hộp ôm sát vật thật, không làm hỏng các box vốn đúng. Nếu chỉ số sau sửa xấu đi hoặc công sửa vượt bản gốc thì **hoàn tác ngay** (gỡ tệp `_fixed.json` khỏi `ket-qua/`).
   - **Chỉ số trước/sau và cách xác minh (`lo4`, `--class Car --scale-l 1.17 --scale-w 1.17 --scale-h 1.17 --keep-base`):** Trước sửa, `Car` có `in43 = 0/135 (0,0%)`, cờ `E3 = 48/135 (35,6%)` và tổng điểm LiDAR toàn lô là `20.981`; sau sửa, `in43` tăng lên **`82/135 (60,7%)`**, cờ `E3` giảm còn **`1/135 (0,7%)`**, tổng điểm LiDAR tăng lên **`43.826` (`+108,9%`)**. Để xác minh độc lập trên box khác ở Vòng 3, kiểm tra `2` box chưa mở ở Vòng 2 là `s05f09:p5` (`1.160 → 2.403` điểm) và `s03f52:p15` (`361 → 966` điểm) trên `lo4_fixed.json` (tương tự như ở Vòng 3 `lo1`, `P3` mở `s01f29:p33` `1.113 → 1.760` điểm và `s01f59:p10` `343 → 851` điểm để xác nhận hộp ôm sát cụm điểm LiDAR).

3. **Nếu lô sau sửa chỉ còn 7 box đủ điều kiện QC, nhóm chọn quyết định gì và ghi ở đâu?**
   - **Trả lời:** Vì lô sau sửa chỉ còn **`7 < 8` box** tối thiểu đủ điều kiện QC (trong bán kính `50 m`), nhóm kiểm hết cả `7` box đó (bù số thiếu từ lô khác để tổng QC toàn nhóm `≥ 60`), bắt buộc chọn quyết định **`Hold`** (và giữ nguyên `Hold` đến mốc `submit-d25`), đồng thời ghi rõ lý do vào trường **`"qc_shortfall"`** (ví dụ `"qc_shortfall": "Còn 7 box trong bán kính 50 m sau sửa"`) cùng trường **`"root_cause"`** hợp lệ (`nhãn`, `model`, `cảm biến`, hoặc `quy trình`) trong mục của lô đó ở **`ket-qua/diagnosis.json`**, và ghi chú lại trong **`ket-qua/decision.md`**.
