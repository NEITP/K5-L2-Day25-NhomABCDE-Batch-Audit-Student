# Quyết định cho 6 batch · Nhóm NhomABCDE

Seed QC: `random.seed("NhomABCDE")`

Rút 60 box bằng `python scripts/qc_sample.py draw data --group NhomABCDE --fixed ket-qua --out local/qc_mau_goc.csv`. Rút thêm 5 box mỗi lô bằng `random.Random("NhomABCDE")`, lấy mẫu không lặp từ danh sách còn lại theo thứ tự `population()` và duyệt từ lo1 đến lo6. Mọi box đều nằm trong bán kính 50 m và được đối chiếu trên ba hình chiếu LiDAR với ảnh camera có hiệu chuẩn.

Tổng cộng xem 90 box. `qc.csv` ghi 75 dòng đủ bằng chứng. Có 15 box bị che, mẫu điểm thưa hoặc thiếu góc nhìn và được giữ trong bảng đối chiếu đầy đủ với ghi chú. Tỷ lệ lỗi dưới đây tính trên các box đã phân loại, vì vậy có thể chịu ảnh hưởng của các góc khó quan sát.

Bản dùng để rút mẫu gồm dữ liệu gốc của lo2 và lo5, cùng bốn JSON tái tạo đúng tham số trong nhật ký sửa P3 (`1332298`). Bảng ghi lại mã lỗi T4 và phán quyết đối chiếu với `diagnosis.json` của P1 (`0c26b6e`). Khi tích hợp, dùng đúng các phiên bản khớp `lot_sha256` trong `qc.csv`.

| Batch | Quyết định | Lỗi hàng loạt T4 | Box đã chấm | Lỗi `chinh` | Lỗi `nang` | Nguyên nhân gốc | Số liệu |
|---|---|---|---:|---:|---:|---|---|
| lo1 | Release | L-XY | 13 | 0 | 6 | quy trình | Sau dịch (−0,40; +0,35) m, tổng điểm LiDAR trong box tăng 30.406 → 45.734, E6 giảm 18/219 → 5/219. |
| lo2 | Release | L-NONE | 12 | 0 | 3 | — | Car có 61 box, trung vị đáy −1,753 m. Bus chỉ có 2 box trong 50 m. |
| lo3 | Release | L-YAW | 13 | 0 | 6 | model | Sau xoay Cyclist 3,1416 rad, cặp Cyclist–Car trong 8 m lệch trên 135° giảm 7/17 → 3/17. |
| lo4 | Release | L-SIZE | 13 | 0 | 1 | quy trình | Sau scale Car 1,17 và giữ đáy, E3 giảm 48/135 → 1/135. |
| lo5 | Release | L-NONE | 10 | 0 | 4 | — | Car có 123 box, E3 = 0%, mức tăng điểm khi thử dịch XY là 1,1%. |
| lo6 | Release | L-Z | 14 | 0 | 9 | cảm biến | Sau hạ 0,45 m, trung vị đáy Car đổi từ −1,230 m → −1,680 m, E2 giảm 91/128 → 35/128. |

Luật đối chiếu theo README. Xét bản cuối sau sửa. Nếu phép sửa làm lô tệ hơn, hoàn tác rồi xét lại. Chọn Hold khi mẫu quá nhỏ hoặc bằng chứng chưa đủ. Nếu cùng độ lệch xuất hiện ở các lô khác của cùng model, ghi vào báo cáo lỗi model và chọn Release. Chọn Rework nếu còn lỗi hàng loạt đặc thù của lô. Các lô còn lại chọn Release và ghi riêng các lỗi từng box. Ghi nguyên nhân gốc cho Hold và Rework.

Cần đối chiếu các cờ L-Z của script starter sau sửa. Trung vị đáy Cyclist ở lo1 và lo4 là −1,183 m và −1,139 m so với mốc −1,56 m. Pedestrian lo3 có trung vị −1,730 m so với mốc −1,46 m, với 7 box. Khi chấm QC, đối chiếu các box với mặt đất và so sánh giữa các lô.

Script gợi ý Rework cho lo1 (4/13 E6), lo5 (4/10 E6) và lo6 (8/14 E6). Giữ Release theo luật README vì E6 lặp ở nhiều lô PointPillars và đã có trong báo cáo lỗi model của P3. QC thấy các box trùng cây, trụ hoặc vùng đường trống. Tín hiệu này khác các sai lệch hình học đồng loạt L-XY hay L-Z ghi ở T4. Tỷ lệ E6 ở lo6 cao hơn các lô còn lại trong mẫu và cần được nêu khi phản biện.
