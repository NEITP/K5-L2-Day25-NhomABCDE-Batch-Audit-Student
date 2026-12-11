# Báo cáo nhóm · Day 25

**NhomABCDE · K5-L2 · Bản nháp trước khi đối chiếu T7–T8**

## 1. Mốc đo và kết quả sáu lô

Trên frame Day 24 `s01f05`, T1 ghi nhận chi phí sửa pre-label là 4,6 công so với 10 công vẽ mới ở phạm vi ≤ 50 m, tiết kiệm 54%. Ở phạm vi ≤ 30 m, chi phí là 5,5 so với 7 công, tiết kiệm 21,4%. Hai phép so sánh dùng hai phạm vi và bản đối chiếu khác nhau. [Báo cáo T1](https://github.com/NEITP/K5-L2-Day25-NhomABCDE-Batch-Audit-Student/blob/0c26b6e/ket-qua/prelabel_report.md)

| Lô | Chẩn đoán P1 | Phép sửa ghi trong nhật ký | Dấu hiệu trước → sau | Nguyên nhân P1 ghi | Phán quyết P1 | QC và phán quyết cuối |
| --- | --- | --- | --- | --- | --- | --- |
| lo1 | L-XY · toàn lô | Δx −0,40 m, Δy +0,35 m | E6 18/219 → 5/219 | quy trình | Release | Chờ QC và T8 |
| lo2 | L-NONE | Giữ nguyên | 3 lượt mở, cả 3 ghi OK | — | Release | Chờ QC và T8 |
| lo3 | L-YAW · Cyclist | Xoay +3,1416 rad | Cặp Cyclist–Car ≤ 8 m ngược hướng 7/17 → 3/17 | model | Release | Chờ QC và T8 |
| lo4 | L-SIZE · Car | Nhân ba chiều với 1,17, giữ đáy | E3 48/135 → 1/135 | quy trình | Release | Chờ QC và T8 |
| lo5 | L-NONE | Giữ nguyên | 3 lượt mở, cả 3 ghi OK. P1 ghi nhận Pedestrian trên vỉa hè, đáy cao hơn ground proxy 0,44 m | — | Release | Chờ QC và T8 |
| lo6 | L-Z · toàn lô | Δz −0,45 m | Trung vị đáy Car so với ground proxy +0,518 → +0,068 m. E2 91/128 → 35/128 | cảm biến | Release | Chờ QC và T8 |

Số trước và sau trong bảng lấy từ nhật ký sửa. Nguyên nhân và phán quyết lấy từ chẩn đoán P1 trên nhánh riêng, chờ đối chiếu với bản khóa. [Chẩn đoán P1](https://github.com/NEITP/K5-L2-Day25-NhomABCDE-Batch-Audit-Student/blob/0c26b6e/ket-qua/diagnosis.json) · [Nhật ký sửa](https://github.com/NEITP/K5-L2-Day25-NhomABCDE-Batch-Audit-Student/blob/1332298/ket-qua/fix_log.csv)

## 2. Ngân sách và hiệu quả script

| Lô | Vòng 1 · đọc script | Vòng 2 · mở box | Vòng 3 · xác minh | Tổng |
| --- | ---: | ---: | ---: | ---: |
| lo1 | 0 | 3 | 2 | 5 |
| lo2 | 0 | 2 | 1 | 3 |
| lo3 | 0 | 3 | 2 | 5 |
| lo4 | 0 | 3 | 2 | 5 |
| lo5 | 0 | 2 | 1 | 3 |
| lo6 | 0 | 3 | 2 | 5 |
| **Tổng** | **0** | **16** | **10** | **26/40** |

Đếm các dòng `opened=Y` trong bản log của P3. Còn 14 lượt theo nhật ký hiện có. [Nhật ký mở box](https://github.com/NEITP/K5-L2-Day25-NhomABCDE-Batch-Audit-Student/blob/1332298/ket-qua/audit_log.csv)

- **Chờ đối chiếu script.** Cần `batch_report.json`, `batch_report_sau_sua.json` và `script_note.md` đã điền để xác định cảnh báo đúng, cảnh báo nhầm và lỗi bỏ sót.
- **Hai trường hợp cần đối chiếu khi có báo cáo.** `lo4` có E3 giảm từ 48/135 xuống 1/135. Ở `lo5`, P1 ghi nhận chênh cao độ 0,44 m trên một Pedestrian đứng vỉa hè. Đây là dữ liệu đối chiếu khi đọc cờ của script.
- **Chờ đối chiếu số liệu lo4.** Tỷ lệ Car trong Bảng 4.3 sau sửa là 60,7% theo nhật ký sửa và 64,4% theo chẩn đoán P1. Bảng tổng hợp dùng E3, chỉ số khớp giữa hai nguồn.

## 3. QC, phản biện và bài học

- **QC T6 · Chờ** `qc.csv` và `decision.md` hoàn chỉnh để xác nhận cỡ mẫu, lỗi còn lại và phán quyết ở mốc khóa.
- **T7 · Chờ** đáp án Coach, điều nhóm bỏ sót và quyết định từng thành viên đổi sau khi mở box (P1–P5).
- **T8 · Chờ** lý do giữ hoặc đổi phán quyết từng lô. Nếu có thay đổi, đối chiếu với `verdict_revised.json`.
- **Bài học từ T1.** Car `s01f05:p3` có điểm tin cậy 0,928 nhưng lệch hướng 179,9°. Khi có dấu hiệu lỗi hệ thống, dùng số đo theo lớp để chọn mẫu rồi kiểm tra hình học trên các box độc lập.

Coach cho phép dùng AI để soạn nháp từ số liệu và văn bản trong repo. Số lượt mở được đếm lại từ nhật ký, số liệu trước và sau được đối chiếu giữa chẩn đoán và nhật ký sửa.
