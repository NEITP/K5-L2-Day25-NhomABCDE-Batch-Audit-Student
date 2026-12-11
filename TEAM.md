# TEAM · Day 25

- Mã nhóm: NhomABCDE
- Lớp: K5-L2

Mỗi người có một mã vai `P1` … `P5`; dùng đúng mã này trong mọi nhật ký. T4 có 3 vòng, sau mỗi vòng lô chuyển sang người kế tiếp, nên mỗi lô qua 3 người. `lo1` … `lo6` trong bảng là 6 lô; số lô trong ô là lô bạn phụ trách ở vòng đó.

## Thành viên

Mỗi người một dòng. Giữ nguyên cột MSSV vì `labkit` đối chiếu cột này với tên tệp báo cáo cá nhân.

| MSSV | Họ và tên | Mã vai | Phần việc |
| --- | --- | --- | --- |
| 202603028 | Đinh Quốc Tiến (Lead) | P1 | Hướng dẫn, kế hoạch T1–T2, chẩn đoán & nguyên nhân gốc, máy chung, tích hợp `main` và tag `lock-d25`/`submit-d25` |
| 202603041 | Trần Đình Quang Vinh | P2 | Script `src/batch_checks.py`, `script_note.md`, sửa cả lô `fix_lot.py`, tạo `lo<n>_fixed.json` và `batch_report_sau_sua.json` |
| 202603198 | Trần Phạm Hoàng Phong | P3 | Nhật ký `audit_log.csv`, `fix_log.csv`, kiểm soát ngân sách 40 lượt soi, `model_defect_report.md` và phiếu lỗi `TK-*` |
| 202603149 | Nguyễn Công Quý | P4 | Rút mẫu và tổng hợp QC ≥ 60 box (`qc.csv`), soạn `decision.md`, đối chiếu quyết định 6 lô |
| 202603206 | Phùng Danh Khoa | P5 | Nhắc giờ, đổi vòng T4, soát tên tệp & `labkit`, thiết kế 5 slide `present.pdf` và tổng hợp `group_report.md` |

## Chia vòng

**Nhóm 3 người**

| Vòng | P1 | P2 | P3 |
| --- | --- | --- | --- |
| 1 · Đọc báo cáo script | lo1, lo2 | lo3, lo4 | lo5, lo6 |
| 2 · Mở box và sửa | lo5, lo6 | lo1, lo2 | lo3, lo4 |
| 3 · Xác minh sau sửa | lo3, lo4 | lo5, lo6 | lo1, lo2 |

**Nhóm 4 người**

| Vòng | P1 | P2 | P3 | P4 |
| --- | --- | --- | --- | --- |
| 1 · Đọc báo cáo script | lo1, lo2 | lo3, lo4 | lo5 | lo6 |
| 2 · Mở box và sửa | lo6 | lo1, lo2 | lo3, lo4 | lo5 |
| 3 · Xác minh sau sửa | lo5 | lo6 | lo1, lo2 | lo3, lo4 |

**Nhóm 5 người**

| Vòng | P1 | P2 | P3 | P4 | P5 |
| --- | --- | --- | --- | --- | --- |
| 1 · Đọc báo cáo script | lo1, lo2 | lo3 | lo4 | lo5 | lo6 |
| 2 · Mở box và sửa | lo6 | lo1, lo2 | lo3 | lo4 | lo5 |
| 3 · Xác minh sau sửa | lo5 | lo6 | lo1, lo2 | lo3 | lo4 |

| Vai trò | Thành viên |
| --- | --- |
| Phụ trách hướng dẫn: kế hoạch, mã lỗi, luật quyết định, nguyên nhân gốc | P1 · Đinh Quốc Tiến (nhánh `feat/p1-tien-plan-lead`, máy chung + task `lo1, lo2`) |
| Phụ trách script: `batch_checks.py`, `fix_lot.py` | P2 · Trần Đình Quang Vinh (nhánh `feat/p2-vinh-script-fix`, task `lo3`) |
| Phụ trách nhật ký: nhật ký mở box và sửa, ngân sách, báo cáo lỗi model, phiếu lỗi | P3 · Trần Phạm Hoàng Phong (nhánh `feat/p3-phong-audit-tickets`, task `lo4`) |
| Phụ trách QC: QC ≥ 60 box, `qc.csv`, `decision.md` | P4 · Nguyễn Công Quý (nhánh `feat/p4-quy-qc-decision`, task `lo5`) |
| Thành viên thứ 5: nhắc giờ, đổi vòng, tên tệp, slide | P5 · Phùng Danh Khoa (nhánh `feat/p5-khoa-slide-report`, task `lo6`) |

Làm lô nào thì ngồi máy giữ task của lô đó; máy chung giữ đủ 6 lô (xem [RULES](RULES.md)). Mỗi người ghi một quyết định mình đã đổi sau khi mở box, đưa vào slide 4.
