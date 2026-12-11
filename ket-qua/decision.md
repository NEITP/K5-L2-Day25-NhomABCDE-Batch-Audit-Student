# Quyết định cho 6 batch · Nhóm NhomABCDE

Seed QC: `random.seed("NhomABCDE")` · lệnh: `python scripts/qc_sample.py draw data --group NhomABCDE --fixed ket-qua --out ket-qua/qc.csv` · đã rút và đối chiếu 60 box; 42 dòng có kết quả sơ bộ hợp lệ

> Quyết định dưới đây lấy từ bản chẩn đoán P1 (`0c26b6e`). Chờ QC T6 trên tệp cuối của từng lô để xác nhận. Mã lỗi ghi nhận ở T4, số đo lấy từ chẩn đoán P1 và nhật ký sửa P3 (`1332298`).

Mẫu rút trên bốn bản sửa tái tạo từ nhật ký P3 và hai bản giữ nguyên. Phân bổ lo1–lo6 lần lượt là 9, 9, 10, 11, 10, 11 box. Đã đối chiếu ba hình chiếu LiDAR quanh từng box với ảnh camera có hiệu chuẩn. Có 18 box cần xem thêm do bị che, cụm điểm thưa hoặc thiếu góc nhìn. Bốn bản tái tạo cần được xác nhận với P2 trước khi chốt mẫu.

| Batch | Quyết định dự kiến | Lỗi hàng loạt | Số lỗi `chinh` trong mẫu | Số lỗi `nang` | Nguyên nhân gốc | Số liệu |
|---|---|---|---|---:|---|---|
| lo1 | Release | L-XY | 0 (sơ bộ, 6 box) | 2 (sơ bộ) | quy trình | Sau dịch (−0,40; +0,35) m, tổng điểm LiDAR trong box tăng 30.406 → 45.734, E6 giảm 18/219 → 5/219. |
| lo2 | Release | L-NONE | 0 (sơ bộ, 5 box) | 0 (sơ bộ) | — | Car có 61 box, trung vị đáy −1,753 m. Bus chỉ có 2 box trong 50 m. |
| lo3 | Release | L-YAW | 0 (sơ bộ, 8 box) | 3 (sơ bộ) | model | Sau xoay Cyclist 3,1416 rad, cặp Cyclist–Car trong 8 m lệch trên 135° giảm 7/17 → 3/17. |
| lo4 | Release | L-SIZE | 0 (sơ bộ, 9 box) | 0 (sơ bộ) | quy trình | Sau scale Car 1,17 và giữ đáy, E3 giảm 48/135 → 1/135. |
| lo5 | Release | L-NONE | 0 (sơ bộ, 6 box) | 2 (sơ bộ) | — | Car có 123 box, E3 = 0%, mức tăng điểm khi thử dịch XY là 1,1%. |
| lo6 | Release | L-Z | 0 (sơ bộ, 8 box) | 4 (sơ bộ) | cảm biến | Sau hạ 0,45 m, trung vị đáy Car đổi từ −1,230 m → −1,680 m, E2 giảm 91/128 → 35/128. |

Luật đối chiếu theo README. Xét bản cuối sau sửa. Nếu phép sửa làm lô tệ hơn, hoàn tác rồi xét lại. Chọn Hold khi mẫu quá nhỏ hoặc bằng chứng chưa đủ. Nếu cùng độ lệch xuất hiện ở các lô khác của cùng model, ghi vào báo cáo lỗi model và chọn Release. Chọn Rework nếu còn lỗi hàng loạt đặc thù của lô. Các lô còn lại chọn Release và ghi riêng các lỗi từng box. Ghi nguyên nhân gốc cho Hold và Rework.

Cần đối chiếu các cờ L-Z của script starter sau sửa. Trung vị đáy Cyclist ở lo1 và lo4 là −1,183 m và −1,139 m so với mốc −1,56 m. Pedestrian lo3 có trung vị −1,730 m so với mốc −1,46 m, với 7 box. Khi chấm QC, đối chiếu các box với mặt đất và so sánh giữa các lô.

Trong phần đã chấm sơ bộ, lo6 có 3 E6 trên 8 box có kết quả. Ba box còn lại có thể làm thay đổi tỷ lệ, nên cần chấm đủ mẫu và so sánh với lỗi model đã ghi nhận trước khi dùng tỷ lệ này để quyết định.
