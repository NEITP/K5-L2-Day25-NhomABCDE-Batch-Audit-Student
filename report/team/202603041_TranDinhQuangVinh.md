# Báo cáo cá nhân · Day 25

- **MSSV:** 202603041
- **Họ và tên:** Trần Đình Quang Vinh
- **Mã vai:** P2
- **Nhóm / Lớp:** NhomABCDE · K5-L2
- **Nhánh phụ trách:** `feat/p2-vinh-script-fix`
- **Task CVAT trên máy:** `lo3`

## 1. Phần việc được phân công

- [ ] T0: Tạo task CVAT `D25-NhomABCDE-lo3` trên máy phụ trách.
- [ ] T3: Hoàn thiện các hàm `batch_rule_*` trong `src/batch_checks.py` (`L-Z`, `L-SIZE`, `L-XY`, `L-YAW`, tỉ lệ E1–E8).
- [ ] T3: Chạy `python src/batch_checks.py data --out ket-qua/batch_report.json --flags ket-qua/flags.csv` và điền `ket-qua/script_note.md`.
- [ ] T4: Vòng 1 đọc báo cáo `lo3` → Vòng 2 mở box & sửa `lo1, lo2` → Vòng 3 xác minh `lo6`.
- [ ] T4: Chạy `scripts/fix_lot.py` xuất `ket-qua/lo<n>_fixed.json` (chép vào `src/fix_lot.py` nếu chỉnh tool) và chạy lại `ket-qua/batch_report_sau_sua.json`.
- [ ] T6–T8: Hỗ trợ chấm QC cho `lo3`, đồng bộ `main` sau `lock-d25` rồi hoàn thiện báo cáo cá nhân & 3 câu Exit Ticket.

## 2. Phiếu cá nhân (điền trước T7, tự đối chiếu sau T7)

| Phần | Kết luận của tôi | Dấu hiệu tôi nhìn thấy | Cần xem thêm gì, làm gì tiếp |
| --- | --- | --- | --- |
| T1 · Frame đo mốc đối chiếu | | | |
| Lô của tôi ở vòng 1 (`lo3`) | | | |
| Lô của tôi ở vòng 2 (`lo1, lo2`) | | | |
| Lô của tôi ở vòng 3 (`lo6`) | | | |
| Một cảnh báo của script mà tôi cho là nhầm | | | |
| Một box tôi định giữ nguyên nhưng xem kỹ lại phải sửa | | | |

**Một quyết định tôi đã đổi sau khi mở box (đưa vào slide 4):**

**Một điều tôi đổi hoặc vẫn còn phân vân sau khi tự đối chiếu (sau T7):**

## 3. Exit ticket

1. **Lỗi cả lô của lô khác lỗi một box thế nào? Nêu một mã `L-*` và một số đo đủ để người khác xác minh kết luận của bạn.**
   - Trả lời:

2. **Sau một phép sửa, bằng chứng nào cho bạn giữ hay hoàn tác? Nêu một chỉ số trước và sau sửa, và cách xác minh trên box khác.**
   - Trả lời:

3. **Nếu lô sau sửa chỉ còn 7 box đủ điều kiện QC, nhóm chọn quyết định gì và ghi ở đâu?**
   - Trả lời:
