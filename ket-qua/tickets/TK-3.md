# TK-3 · Toàn bộ Car ở lo4 bị co kích thước ~0,85x giữ đáy (L-SIZE)

- **Mã:** TK-3
- **Batch:** lo4
- **Mức:** nang (nặng)
- **Trạng thái:** mở (Coach ghi: tiếp nhận / cần thêm bằng chứng / từ chối)
- **Kiểu:** L-SIZE
- **Hiện tượng:** Toàn bộ `135` box `Car` ở `lo4` bị co nhỏ đồng loạt `~0,85–0,86x` theo cả 3 chiều `(l, w, h)` trong khi giữ nguyên cao độ đáy: trung vị `3,54 × 1,49 × 1,27 m` (so với `~4,05 × 1,73 × 1,49 m` ở các lô còn lại), khiến `0/135` (`0,0%`) nằm trong Bảng 4.3 và `48/135` (`35,6%`) dính cờ `E3`, trong khi `Cyclist` (`n = 30`) hoàn toàn bình thường (`0` cờ `E3`).
- **Bằng chứng:** `ket-qua/diagnosis.json` (`lo4`), `ket-qua/audit_log.csv` dòng 15–19 (`P4` mở ở Vòng 2 và `P5` xác minh ở Vòng 3), `ket-qua/fix_log.csv` dòng 4; trên cụm điểm LiDAR của `data/lo4/prelabel.json`, các box `Car` gần đều bị lọt phần nóc và hai bên hông xe ra ngoài hộp, khi phóng `1,17x` giữ đáy tổng điểm LiDAR nằm trong box toàn lô tăng hơn gấp đôi (`20.981 → 43.826`, `+108,9%`).
- **Ví dụ:** `s04f27:p7` (`Car`, `r = 6,5 m`, `pp_score = 0,9173`, kích thước `3,92 × 1,57 × 1,23 m → 4,59 × 1,84 × 1,44 m`, điểm trong box `1.086 → 2.489`), `s03f52:p13` (`Car`, `r = 8,3 m`, cờ `E3`, `3,84 × 1,52 × 1,16 m → 4,50 × 1,78 × 1,36 m`, `251 → 1.314` điểm), `s04f07:p6` (`Car`, `r = 5,0 m`, `4,06 × 1,58 × 1,29 m → 4,75 × 1,85 × 1,51 m`, `2.424 → 4.414` điểm).
- **Tác động:** Ảnh hưởng toàn bộ `135` box `Car` (`79,4%` tổng số `170` box của `lo4`); nếu `Release` nguyên bản, toàn bộ box `Car` đều lệch cạnh `> 0,2 m` (tính là phải sửa toàn lô, làm tăng vọt công sửa và sai lệch ước lượng kích thước phương tiện).
- **Đề nghị:** Kiểm tra cấu hình kích thước anchor hoặc hệ số hậu xử lý riêng theo class `Car` trong pipeline xuất pre-label, đồng thời bổ sung cổng kiểm tự động tỉ lệ `in_table_4_3` (cảnh báo ngay khi `Car` có `in43 < 75%`).
- **Đã làm:** Đã áp dụng `fix_lot.py --class Car --scale-l 1.17 --scale-w 1.17 --scale-h 1.17 --keep-base` tạo `lo4_fixed.json` (`ket-qua/fix_log.csv` dòng 4): cờ `E3` trên `Car` giảm từ `48/135 (35,6%)` xuống `1/135 (0,7%)`, tỉ lệ nằm trong Bảng 4.3 tăng từ `0/135 (0,0%)` lên `82/135 (60,7%)`, hai box `s05f09:p5` (`1.160 → 2.403` điểm) và `s03f52:p15` (`361 → 966` điểm) đã xác minh `OK` ở Vòng 3.
