# Báo cáo cá nhân · Day 25

- **MSSV:** 202603198
- **Họ và tên:** Trần Phạm Hoàng Phong
- **Mã vai:** P3
- **Nhóm / Lớp:** NhomABCDE · K5-L2
- **Nhánh phụ trách:** `feat/p3-phong-audit-tickets`
- **Task CVAT trên máy:** `lo4`

## 1. Phần việc được phân công

- [ ] T0: Tạo task CVAT `D25-NhomABCDE-lo4` trên máy phụ trách.
- [ ] T4: Vòng 1 đọc báo cáo `lo4` → Vòng 2 mở box & sửa `lo3` → Vòng 3 xác minh `lo1, lo2`.
- [ ] T4: Tổng hợp duy nhất `ket-qua/audit_log.csv` (kiểm soát tổng `opened=Y` ≤ 40 bằng `python scripts/audit_report.py ket-qua/audit_log.csv`) và `ket-qua/fix_log.csv`.
- [ ] T5: Hoàn thiện `ket-qua/model_defect_report.md` (bảng class × khoảng cách × lô, so sánh Day 24, nguyên nhân gốc).
- [ ] T5: Chủ trì viết tối thiểu 3 phiếu lỗi `ket-qua/tickets/TK-1.md`, `TK-2.md`, `TK-3.md` có số liệu & ví dụ frame/box.
- [ ] T6–T8: Hỗ trợ chấm QC cho `lo4`, đồng bộ `main` sau `lock-d25` rồi hoàn thiện báo cáo cá nhân & 3 câu Exit Ticket.

## 2. Phiếu cá nhân (điền trước T7, tự đối chiếu sau T7)

| Phần | Kết luận của tôi | Dấu hiệu tôi nhìn thấy | Cần xem thêm gì, làm gì tiếp |
| --- | --- | --- | --- |
| T1 · Frame đo mốc đối chiếu | | | |
| Lô của tôi ở vòng 1 (`lo4`) | | | |
| Lô của tôi ở vòng 2 (`lo3`) | | | |
| Lô của tôi ở vòng 3 (`lo1, lo2`) | | | |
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
