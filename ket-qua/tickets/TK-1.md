# TK-1 · Cyclist ở lo3 bị xoay ngược hướng 180 độ hàng loạt (L-YAW)

- **Mã:** TK-1
- **Batch:** lo3
- **Mức:** nang (nặng)
- **Trạng thái:** mở (Coach ghi: tiếp nhận / cần thêm bằng chứng / từ chối)
- **Kiểu:** L-YAW
- **Hiện tượng:** Lớp `Cyclist` (`n = 38`) ở `lo3` bị xoay ngược hướng `~180°` so với dòng phương tiện cùng làn: `7/17` (`41,2%`) cặp `Cyclist` có `Car` lân cận `≤ 8 m` bị lệch `yaw > 135°` (so với `0/3 = 0%` ở `lo2` và `3/23 = 13,0%` ở `lo5`), trong khi mọi chỉ số `L-Z`, `L-SIZE`, `L-XY` đều bình thường.
- **Bằng chứng:** `ket-qua/diagnosis.json` (`lo3`), `ket-qua/audit_log.csv` dòng 10–14 (`P3` mở ở Vòng 2 và `P4` xác minh ở Vòng 3); quan sát trên ảnh camera và BEV tại các frame `s03f14` và `s03f45` cho thấy trục đầu box `Cyclist` quay ngược hoàn toàn `~175–177°` so với hướng di chuyển thực tế của người đi xe đạp/xe máy và xe ô tô chạy cùng chiều kế bên.
- **Ví dụ:** `s03f14:p25` (`Cyclist`, `r = 26,6 m`, lệch `177,3°` so với `Car p4`, `75` điểm LiDAR), `s03f14:p17` (`Cyclist`, `r = 27,1 m`, lệch `177,1°` so với `Car p4`, `51` điểm), `s03f45:p3` (`Cyclist`, `r = 22,7 m`, `pp_score = 0,2733`, lệch `175,7°` so với `Car p39`, `74` điểm).
- **Tác động:** Ảnh hưởng toàn bộ `38` box `Cyclist` (`20,8%` tổng số `183` box của `lo3`); nếu `Release` bản gốc sẽ đảo ngược hoàn toàn vector vận tốc/hướng đi của nhóm phương tiện 2 bánh, làm sai nghiêm trọng các bài toán tracking và dự đoán quỹ đạo.
- **Đề nghị:** Đội model kiểm tra lại quy ước góc `yaw` và đầu phân loại hướng (`direction classifier` / `dir_loss`) của PointPillars riêng cho lớp `Cyclist`, đồng thời rà phép biến đổi góc khi xuất pre-label hoặc augment đối xứng.
- **Đã làm:** Nhóm đã xoay toàn bộ `38` box `Cyclist` bằng `fix_lot.py --class Cyclist --dyaw 3.1416` tạo `lo3_fixed.json` (`ket-qua/fix_log.csv` dòng 3): tỉ lệ ngược hướng `≤ 8 m` giảm từ `7/17 (41,2%)` xuống `3/17 (17,6%)`, hai box `s03f45:p29` (`172,0° → 8,0°`) và `s01f33:p6` (`165,0° → 15,0°`) đã xác minh `OK` ở Vòng 3, không còn lỗi cả lô.
