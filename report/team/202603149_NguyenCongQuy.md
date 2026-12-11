# Báo cáo cá nhân · Day 25

- **MSSV:** 202603149
- **Họ và tên:** Nguyễn Công Quý
- **Mã vai:** P4
- **Nhóm / Lớp:** NhomABCDE · K5-L2
- **Nhánh phụ trách:** `feat/p4-quy-qc-decision`
- **Task CVAT trên máy:** `lo5`

## 1. Phần việc được phân công

- [ ] T0: Tạo task CVAT `D25-NhomABCDE-lo5` trên máy phụ trách.
- [ ] T4: Vòng 1 đọc báo cáo `lo5` → Vòng 2 mở box & sửa `lo4` → Vòng 3 xác minh `lo3`.
- [ ] T6: Rút mẫu QC trên máy chung với seed `NhomABCDE` (`python scripts/qc_sample.py draw data --group NhomABCDE --fixed ket-qua --out ket-qua/qc.csv`).
- [ ] T6: Điều phối 5 máy chấm đủ ≥ 60 box (≥ 8 box/lô, không sửa `lot_sha256`), tổng hợp bằng `scripts/qc_sample.py summary`.
- [ ] T6: Hoàn thiện `ket-qua/decision.md` (giữ nguyên chuỗi `random.seed("NhomABCDE")`) và đối chiếu `root_cause`/quyết định với P1 trong `diagnosis.json`.
- [ ] T7–T8: Đồng bộ `main` sau `lock-d25` rồi hoàn thiện báo cáo cá nhân & 3 câu Exit Ticket.

## 2. Phiếu cá nhân (điền trước T7, tự đối chiếu sau T7)

| Phần | Kết luận của tôi | Dấu hiệu tôi nhìn thấy | Cần xem thêm gì, làm gì tiếp |
| --- | --- | --- | --- |
| T1 · Frame đo mốc đối chiếu | | | |
| Lô của tôi ở vòng 1 (`lo5`) | | | |
| Lô của tôi ở vòng 2 (`lo4`) | | | |
| Lô của tôi ở vòng 3 (`lo3`) | | | |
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
