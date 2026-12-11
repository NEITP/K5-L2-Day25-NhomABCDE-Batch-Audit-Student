# Quyết định cho 6 batch · Nhóm NhomABCDE

Seed QC: `random.seed("NhomABCDE")` · lệnh: `python scripts/qc_sample.py draw data --group NhomABCDE --fixed ket-qua --out ket-qua/qc.csv` · số box đã chấm QC: chưa có số liệu

> Quyết định dưới đây lấy từ bản chẩn đoán P1 (`0c26b6e`). Chờ QC T6 trên tệp cuối của từng lô để xác nhận. Mã lỗi ghi nhận ở T4, số đo lấy từ chẩn đoán P1 và nhật ký sửa P3 (`1332298`).

| Batch | Quyết định dự kiến | Lỗi hàng loạt | Số lỗi `chinh` trong mẫu | Số lỗi `nang` | Nguyên nhân gốc | Số liệu |
|---|---|---|---|---:|---|---|
| lo1 | Release | L-XY | Chờ QC | Chờ QC | quy trình | Sau dịch (−0,40; +0,35) m, tổng điểm LiDAR trong box tăng 30.406 → 45.734, E6 giảm 18/219 → 5/219. |
| lo2 | Release | L-NONE | Chờ QC | Chờ QC | — | Car có 61 box, trung vị đáy −1,753 m. Bus chỉ có 2 box trong 50 m. |
| lo3 | Release | L-YAW | Chờ QC | Chờ QC | model | Sau xoay Cyclist 3,1416 rad, cặp Cyclist–Car trong 8 m lệch trên 135° giảm 7/17 → 3/17. |
| lo4 | Release | L-SIZE | Chờ QC | Chờ QC | quy trình | Sau scale Car 1,17 và giữ đáy, E3 giảm 48/135 → 1/135. |
| lo5 | Release | L-NONE | Chờ QC | Chờ QC | — | Car có 123 box, E3 = 0%, mức tăng điểm khi thử dịch XY là 1,1%. |
| lo6 | Release | L-Z | Chờ QC | Chờ QC | cảm biến | Sau hạ 0,45 m, trung vị đáy Car đổi từ −1,230 m → −1,680 m, E2 giảm 91/128 → 35/128. |

Luật đối chiếu theo README. Xét bản cuối sau sửa. Nếu phép sửa làm lô tệ hơn, hoàn tác rồi xét lại. Chọn Hold khi mẫu quá nhỏ hoặc bằng chứng chưa đủ. Nếu cùng độ lệch xuất hiện ở các lô khác của cùng model, ghi vào báo cáo lỗi model và chọn Release. Chọn Rework nếu còn lỗi hàng loạt đặc thù của lô. Các lô còn lại chọn Release và ghi riêng các lỗi từng box. Ghi nguyên nhân gốc cho Hold và Rework.
