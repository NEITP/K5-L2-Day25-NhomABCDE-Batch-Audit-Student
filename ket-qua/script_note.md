# Ghi chú script · Nhóm NhomABCDE

## 1. Quy tắc đo cả lô và ngưỡng cảnh báo

Script xét 1.060/1.092 box trong bán kính 50 m. Mỗi phép đo cần ít nhất 5 mẫu hợp lệ cùng lớp trong lô. Khi so với các lô khác, mỗi lô đủ mẫu đóng góp một giá trị, loại lô đang xét. Ngưỡng gắn cờ lấy theo mục 2 của `audit_plan.md`. Mốc 80% ở H2 dùng để bác bỏ giả thuyết, còn ngưỡng gắn cờ kích thước là 75%.

| Mã | Cách đo và điều kiện gắn cờ |
| --- | --- |
| L-Z | Đáy bằng z − h/2. Trị tuyệt đối của độ lệch trung vị đáy so với REF_BASE hoặc của trung vị (đáy − mặt đường tại từng box) vượt 0,20 m. Bỏ qua phép đo mặt đường khi thiếu điểm. |
| L-SIZE | Dưới 75% box có cả ba cạnh trong Bảng 4.3, hoặc trung vị một cạnh lệch trên 12% so với trung vị các lô khác. Nếu không có lô đối chiếu cho Car, dùng 4,42 × 1,80 × 1,55 m. |
| L-XY | Với ít nhất 10 điểm trong mỗi box, lấy tâm cụm điểm trừ tâm box. Gắn cờ nếu độ dài vector gồm hai trung vị dx, dy vượt 0,25 m. |
| L-YAW | Ghép Cyclist với Car gần nhất trong 8 m cùng frame. Trên 35% cặp có góc nhỏ nhất giữa hai hướng lớn hơn 135°. |

Cờ từng box gồm E2 (đáy lệch mặt đường trên 0,30 m), E3 (cạnh ngoài khoảng đã nới 15%) và E6 (dưới 5 điểm). Tỉ lệ E2 hoặc E3 trên 30% và cao hơn trung vị các lô khác ít nhất 20 điểm phần trăm cũng kích hoạt L-Z hoặc L-SIZE tương ứng. Có 516 cờ trên 456 box riêng biệt, gồm 400 E2, 66 E3 và 50 E6.

## 2. Dấu hiệu cần kiểm tra và nguy cơ báo nhầm

| Lô | Kết quả cần đối chiếu ở T4 |
| --- | --- |
| lo1 | Cyclist lệch tâm 0,284 m. Điểm LiDAR tập trung ở một phía có thể làm lệch tâm đo được. |
| lo2 | Car lệch tâm 0,465 m trên 57 box đủ điểm. Chỉ 2 Bus trong phạm vi đo nên bỏ qua khi kết luận cả lô. |
| lo3 | 7/17 cặp lệch hướng (41,18%). Với 7 Pedestrian, đáy lệch mốc VF −0,270 m nhưng chỉ cách mặt đường +0,005 m. Chưa có cơ sở dịch z cho cả lô. |
| lo4 | Cả 6 lô đều có dưới 75% Car đạt Bảng 4.3. Riêng lo4 có 0/135 Car đạt, 48/135 dính E3 (35,56% so với trung vị 0,71% ở các lô khác). |
| lo5 | 7/10 Pedestrian dính E2, trung vị đáy cao hơn mặt đường 0,494 m. |
| lo6 | Đáy Car, Cyclist và Pedestrian cao hơn mặt đường lần lượt 0,518, 0,555 và 0,873 m. Có 10/27 cặp lệch hướng. |

## 3. Điểm mù và cách kiểm tra trên CVAT

Car gần nhất có thể đi ngược chiều Cyclist. Kiểm tra hướng đầu xe trên camera ở ít nhất hai frame, ưu tiên Cyclist `s03f14/p25` và `s03f45/p3` của lo3. Đối chiếu thêm đám mây điểm để tìm lỗi hướng Car đơn lẻ, sai lớp (E4), thiếu box (E5) hoặc vật bị che khuất. Chỉ kết luận khi đủ tiêu chí ở mục 4 của kế hoạch, gồm ít nhất 2/3 box cùng lỗi. Chưa có xác nhận thủ công trong báo cáo này.

AI hỗ trợ viết quy tắc. Đã kiểm lại bằng dữ liệu thử nâng box 0,60 m rồi hạ về, so số đo độ cao lo3 và lo6 với lần chạy riêng, và đối chiếu số cờ từng mã theo lô và lớp giữa CSV với JSON.
