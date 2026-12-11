# Báo cáo cá nhân · Day 25

**Phùng Danh Khoa · 202603206 · P5 · NhomABCDE · K5-L2**
**Bản nháp có hỗ trợ AI theo xác nhận Coach cho phép**

## 1. Phần việc

P5 phụ trách task CVAT `lo6`, nhắc giờ, đổi vòng T4, soát tên tệp và checkpoint, làm slide và tổng hợp báo cáo nhóm. Nhật ký P3 ghi bốn lượt mở của P5 ở vòng 2 và 3. Việc tạo task, điều phối giờ, hỗ trợ phiếu lỗi và chấm QC `lo6` đang chờ xác nhận. [Phân công](../../TEAM.md) · [Nhật ký P3](https://github.com/NEITP/K5-L2-Day25-NhomABCDE-Batch-Audit-Student/blob/1332298/ket-qua/audit_log.csv)

## 2. Phiếu cá nhân

| Phần | Nhận định có căn cứ | Dấu hiệu | Cần xác nhận |
| --- | --- | --- | --- |
| T1 · Mốc đối chiếu | Nhóm tiết kiệm 54% công trong phép đo ≤ 50 m | `s01f05` tốn 4,6 công sửa thay cho 10 công vẽ mới | Ghi chú T1 riêng của P5 |
| Vòng 1 · lo6 | Chẩn đoán nhóm ghi L-Z | 91/128 Car mắc E2 trước sửa, trung vị đáy cao hơn ground proxy 0,518 m | Cờ script và ghi chú ban đầu của P5 |
| Vòng 2 · lo5 | Hai box P5 mở đều ghi OK | `s01f40:p5` Car có đáy −1,72 m so với ground proxy −1,81 m. `s01f18:p13` Cyclist có kích thước 1,90 × 0,69 × 1,76 m | Quyết định cá nhân trước và sau khi mở |
| Vòng 3 · lo4 | Hai box đối chứng được P5 xác minh sau scale 1,17 giữ đáy | `s05f09:p5` có 1.160 → 2.403 điểm trong box. `s03f52:p15` có 361 → 966 điểm | QC T6 và phán quyết sau phản biện |
| Cảnh báo nghi nhầm | Trường hợp để đối chiếu khi có báo cáo script | P1 ghi `lo5/s01f40:p29` đứng trên vỉa hè, cao hơn ground proxy 0,44 m | Cờ thực tế và nhận định của P5 |
| Box định giữ rồi sửa | Chờ ghi chú P5 | Chờ mã frame/box và lý do đổi | Ý kiến P5 |

**Quyết định đã đổi sau khi mở box:** Chờ P5 xác nhận để đưa vào slide 4.
**Điều đổi hoặc còn phân vân sau T7:** Chờ đáp án Coach và ghi chú của P5.
**Kết quả QC lo6:** Chờ bảng QC của P4.

## 3. Exit ticket

1. Lỗi cả lô là một sai lệch cùng kiểu lặp lại theo lớp hoặc trên toàn lô. Lỗi một box chỉ có bằng chứng tại box đó. Ví dụ `L-Z` ở `lo6`. Trong 128 Car, 91 box mắc E2 trước sửa và trung vị đáy cao hơn ground proxy 0,518 m. Hai số này cho phép kiểm lại phạm vi và mức lệch.
2. Giữ phép sửa khi chỉ số lỗi giảm và box kiểm tra độc lập vẫn khớp hình học. Ở `lo4`, sau khi nhân kích thước với 1,17 và giữ đáy, E3 giảm từ 48/135 xuống 1/135. Mở hai Car khác mẫu dùng để chọn phép sửa, `s05f09:p5` và `s03f52:p15`, rồi kiểm tra đáy và biên box với cụm điểm. Số điểm trong box lần lượt tăng từ 1.160 lên 2.403 và từ 361 lên 966. Hoàn tác nếu box sau sửa mất khớp hoặc xuất hiện lỗi mới có tính hệ thống.
3. Chọn **Hold**, xem cả 7 box và bù mẫu từ lô khác để đủ 60 nếu có thể. Ghi lý do thiếu mẫu tại `qc_shortfall` trong `ket-qua/diagnosis.json`, kèm nguyên nhân gốc phù hợp theo quy định, và phản ánh Hold trong `ket-qua/decision.md`. Giữ Hold đến lúc nộp. [Hướng dẫn T6](../../ngay-25/lab-25.md)

Số liệu đối chiếu từ [T1](https://github.com/NEITP/K5-L2-Day25-NhomABCDE-Batch-Audit-Student/blob/0c26b6e/ket-qua/prelabel_report.md), [chẩn đoán P1](https://github.com/NEITP/K5-L2-Day25-NhomABCDE-Batch-Audit-Student/blob/0c26b6e/ket-qua/diagnosis.json) và [nhật ký sửa](https://github.com/NEITP/K5-L2-Day25-NhomABCDE-Batch-Audit-Student/blob/1332298/ket-qua/fix_log.csv).
