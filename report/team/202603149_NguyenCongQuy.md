# Báo cáo cá nhân · Day 25

- **MSSV:** 202603149
- **Họ và tên:** Nguyễn Công Quý
- **Mã vai:** P4
- **Nhóm / Lớp:** NhomABCDE · K5-L2
- **Nhánh phụ trách:** `feat/p4-quy-qc-decision`
- **Task CVAT trên máy:** `lo5`

## 1. Phần việc được phân công

- [x] T0 · Tạo [task CVAT `D25-NhomABCDE-lo5`](http://localhost:8080/tasks/33) trên máy phụ trách. Đã xác minh 182 cuboid trên 6 frame trong job 32.
- [x] T4: Vòng 1 đọc báo cáo `lo5` → Vòng 2 mở box & sửa `lo4` → Vòng 3 xác minh `lo3`.
- [x] T6 · Rút mẫu theo seed `NhomABCDE`, đối chiếu `pp_id` của 10 box lo5 trên CVAT và rút mẫu bổ sung.
- [x] T6 · Soi 90 box bằng hình chiếu LiDAR và camera hiệu chuẩn, ghi 75 kết quả có đủ bằng chứng vào `ket-qua/qc.csv`. Mỗi lô có ít nhất 10 box đã chấm.
- [x] T6 · Cập nhật `ket-qua/decision.md` và đối chiếu quyết định, nguyên nhân gốc với chẩn đoán P1. Phép sửa bốn lô dùng tham số trong nhật ký P3.
- [x] T7–T8: Đồng bộ `main` sau `lock-d25` (`0a96e89`) rồi hoàn thiện báo cáo cá nhân & 3 câu Exit Ticket.

Đối chiếu T6 trên lo5 có 10 kết quả từ 15 box đã soi. Có 4 E6 nặng, 2 E3 nhẹ và 4 box đạt theo dấu hiệu quan sát được. Ví dụ, `s02f33:p22` có cụm LiDAR dựng đứng ngay thân cây trên cam05/cam09, dù hộp ban đầu mang nhãn Cyclist. Năm box chưa phân loại được ghi chú riêng vì vật bị che hoặc chưa đo được tâm vật thể.

## 2. Phiếu cá nhân

Nhật ký P3 ghi ba lượt P4 mở box ở lo4 và hai lượt P4 xác minh ở lo3. Số liệu dưới đây lấy từ báo cáo T1 và chẩn đoán P1 (`0c26b6e`), cùng nhật ký kiểm định và sửa của P3 (`1332298`).

| Phần | Kết luận của tôi | Dấu hiệu tôi nhìn thấy | Cần xem thêm gì, làm gì tiếp |
| --- | --- | --- | --- |
| T1 · Frame đo mốc đối chiếu | Báo cáo nhóm dùng `s01f05` làm mốc. | Sửa pre-label tốn 4,6 công so với 10,0 công khi vẽ mới trong phạm vi 50 m. | Dùng cùng phạm vi để so sánh công sửa. |
| Lô của tôi ở vòng 1 (`lo5`) | Số liệu nhóm chưa cho thấy lỗi hàng loạt. | Car có 123 box, E3 = 0%, thử dịch XY tăng điểm trong box 1,1%. | Đối chiếu mẫu T6 trước khi chốt. |
| Lô của tôi ở vòng 2 (`lo4`) | Car có lỗi hàng loạt L-SIZE. | Nhật ký P4 ghi ba box E3 nặng, gồm `s04f27:p7` có kích thước 3,92 × 1,57 × 1,23 m và điểm LiDAR nằm ngoài hộp. | Scale Car 1,17, giữ đáy. Nhật ký sửa ghi E3 giảm 48/135 → 1/135. |
| Lô của tôi ở vòng 3 (`lo3`) | Hai box xác minh phù hợp với phép xoay Cyclist 3,1416 rad. | Nhật ký P4 ghi `s03f45:p29` lệch yaw so với Car p39 giảm 172° → 8°, `s01f33:p6` so với Car p31 giảm 165° → 15°. | Đối chiếu mẫu T6 trên JSON đã sửa. |
| Một cảnh báo của script mà tôi cho là nhầm | Cần đối chiếu trực quan trước khi kết luận. | Chẩn đoán P1 ghi độ lệch đáy so với ground_z ở Pedestrian lo5 có thể do vỉa hè hoặc nhiễu ước lượng mặt đất. | Mở `s01f40:p29` để kiểm tra mặt đứng thực tế. |
| Một box tôi định giữ nguyên nhưng xem kỹ lại phải sửa | `lo4` `s04f27:p7` (`Car`, `r = 6,5 m`, `pp_score = 0,9173`). | Điểm tin cậy cao, đáy sát mặt đường và không bị script gắn cờ `E3` (kích thước `3,92 × 1,57 × 1,23 m` lọt biên nới ±15%), nhưng soi kỹ trên CVAT thấy cụm LiDAR vượt ra ngoài phần nóc và hai bên hông hộp (`1.086` điểm). | Đưa vào nhóm sửa toàn lớp `Car` (`scale 1,17` giữ đáy → `4,59 × 1,84 × 1,44 m`, thu `2.489` điểm) thay vì chỉ sửa các box dính cờ `E3`. |

**Thay đổi có căn cứ trong nhật ký (quyết định cá nhân):**
- Ở Vòng 2 `lo4`, ban đầu chỉ có `48/135 (35,6%)` `Car` dính cờ `E3` nên dễ định chỉ sửa cục bộ nhóm dính cờ hoặc đặt `Hold`; sau khi mở 3 box `Car` (`s04f27:p7`, `s03f52:p13`, `s04f07:p6`) và đối chiếu tỉ lệ đạt Bảng 4.3 bằng `0/135 (0,0%)`, tôi chuyển sang đề xuất phóng `1,17x` giữ đáy cho **toàn bộ `135` `Car`** và chốt `Release` (`E3` giảm `48/135 → 1/135`, `in43` tăng `0,0% → 60,7%`; QC `lo4` đạt `8/13` `OK`, `4/13` `E3 nhẹ`, `1/13` `E6`).
- Ở T6 QC, công cụ gợi ý `Rework` vì mật độ `E6` trên `lo5` (`4/10`), `lo1` (`4/13`) và `lo6` (`8/14`), khiến tôi ban đầu cân nhắc `Hold`/`Rework`; sau khi kiểm camera xác nhận `E6` là box ma trên cây/trụ/đường trống lặp chung ở nhiều lô PointPillars (không phải lỗi hình học cả lô mới phát sinh), tôi giữ nguyên **`Release`** cho cả 6 lô theo quy tắc `README.md`.

**Kết quả đối chiếu sau T7–T8:** Sau khi đồng bộ `lock-d25` (`0a96e89`) và đối chiếu với `batch_report_sau_sua.json` (`516 → 395` cờ), `75` dòng `qc.csv` khớp `6/6` `lot_sha256` (`lo1: 13`, `lo2: 12`, `lo3: 13`, `lo4: 13`, `lo5: 10`, `lo6: 14`), cả nhóm thống nhất giữ nguyên **`Release`** cho cả 6 lô (không tạo `verdict_revised.json`). Khi tự đối chiếu T7 ở `lo3`, ca `s03f45:p3` mà Vòng 2 ghi `E1` thực tế được tôi chấm ở `qc.csv` là `E6 nặng` (cụm LiDAR dựng đứng trùng thân cây trên cam01/cam07), giúp P2 loại box này khỏi mẫu đối chứng hướng `Cyclist` (còn `6/16 → 3/16` cặp ngược hướng, vẫn giữ phép xoay `3,1416 rad`). Các ca `E6` rải rác (đặc biệt `8/14` ở `lo6`) đã được giữ nguyên trong `decision.md` và `TK-2.md` để giải trình thẳng thắn khi phản biện.

## 3. Exit ticket

1. **Lỗi cả lô của lô khác lỗi một box thế nào? Nêu một mã `L-*` và một số đo đủ để người khác xác minh kết luận của bạn.**
   - Trả lời: Lỗi cả lô (`L-*`) lặp có hệ thống trên số đông box thuộc một lớp hoặc toàn lô (`n >= 5`), lệch rõ rệt so với các lô còn lại của cùng model và xử lý được bằng phép biến đổi toàn cục; lỗi một box (`E1`–`E8`) chỉ là sai lệch ở từng trường hợp riêng lẻ. Ví dụ **`L-SIZE` ở `lo4`**: trước sửa, trên `135` `Car` (`≤ 50 m`), trung vị kích thước chỉ đạt `3,54 × 1,49 × 1,27 m` (so với `~4,05 × 1,73 × 1,49 m` ở các lô khác), `0/135 (0,0%)` nằm trong Bảng 4.3 và `48/135 (35,6%)` dính cờ `E3` (trong khi `Cyclist n=30` có `E3 = 0%`). Người khác có thể chạy `python src/batch_checks.py data` trên `lo4` hoặc mở `s04f27:p7` trong CVAT để xác minh.

2. **Sau một phép sửa, bằng chứng nào cho bạn giữ hay hoàn tác? Nêu một chỉ số trước và sau sửa, và cách xác minh trên box khác.**
   - Trả lời: Giữ phép sửa khi chỉ số lô cải thiện rõ (không phát sinh lỗi cả lô mới, điểm LiDAR trong box tăng) và các box kiểm lại độc lập ở Vòng 3 khớp vật thể hơn. Với `lo3` (xoay `Cyclist` `+3,1416 rad`), tỷ lệ cặp `Cyclist–Car` trong `8 m` lệch trên `135°` giảm từ **`7/17 (41,2%)` xuống `3/17 (17,6%)`** sau xoay (hoặc `6/16 → 3/16` nếu loại `s03f45:p3` là `E6`). Mở hai `Cyclist` khác mẫu ban đầu trên bản đã sửa (`s03f45:p29` lệch Car `p39` giảm `172,0° → 8,0°`; `s01f33:p6` lệch Car `p31` giảm `165,0° → 15,0°`), đối chiếu hướng với cụm LiDAR, làn đường và xe cùng chiều. Nếu hướng lệch hơn hoặc phép xoay làm hỏng các box vốn đúng thì hoàn tác về bản gốc.

3. **Nếu lô sau sửa chỉ còn 7 box đủ điều kiện QC, nhóm chọn quyết định gì và ghi ở đâu?**
   - Trả lời: Chấm cả `7` box (bù thêm từ lô khác để tổng QC toàn nhóm `≥ 60` nếu có thể), bắt buộc chọn **`Hold`** và giữ `Hold` đến `submit-d25`. Ghi lý do và số mẫu thiếu vào **`"qc_shortfall"`** (ví dụ `"Còn 7 box trong bán kính 50 m sau sửa"`) kèm **`"root_cause"`** hợp lệ (`nhãn`, `model`, `cảm biến` hoặc `quy trình`) trong **`ket-qua/diagnosis.json`** cho lô đó, đồng thời ghi số liệu vào **`ket-qua/decision.md`**.
