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
- [x] T2: Hoàn thiện `ket-qua/audit_plan.md` (tổng 40 lượt soi), merge vào `main` và **push trước 15:00**.
- [ ] T4: Vòng 1 đọc báo cáo `lo1, lo2` → Vòng 2 mở box & sửa `lo6` → Vòng 3 xác minh `lo5`.
- [ ] T6: Chốt `ket-qua/diagnosis.json`, merge 5 nhánh vào `main`, chạy `python -m labkit --checkpoint lock`, đẩy tag `lock-d25` lúc **17:25**.
- [ ] T7–T8: Tạo `ket-qua/verdict_revised.json` nếu đổi phán quyết, merge slide & 5 báo cáo cá nhân, chạy `python -m labkit --checkpoint submit`, đẩy tag `submit-d25`.

## 2. Phiếu cá nhân (điền trước T7, tự đối chiếu sau T7)

| Phần | Kết luận của tôi | Dấu hiệu tôi nhìn thấy | Cần xem thêm gì, làm gì tiếp |
| --- | --- | --- | --- |
| T1 · Frame đo mốc đối chiếu | Pre-label trên `s01f05` tiết kiệm `54,0%` công (`4,6` vs `10,0` ở `≤ 50 m`; `21,4%` so với Day 24 v1 `≤ 30 m`), nhưng phải xóa nhiều box ma (`pp_score < 0,60`) và sửa ngược đầu (`E1`). | `6/6` box `p11`–`p16` (`score <= 0,573`) là box ma `E6`; `p3` (`score = 0,928`, `5,4 m`) vẫn ngược `179,9°`; `checks.py` bắt được `E2` ở `p6, p10` nhưng bỏ sót `E1`, `E6` và `1` `Truck` (`E5`, `21,8 m`). | Sang T3/T4 phải ưu tiên kiểm hướng bằng camera kể cả với box `score` cao, và dùng script tách lỗi cả lô với lỗi lẻ `E6`/`E5`. |
| Lô của tôi ở vòng 1 (`lo1, lo2`) | | | |
| Lô của tôi ở vòng 2 (`lo6`) | | | |
| Lô của tôi ở vòng 3 (`lo5`) | | | |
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
