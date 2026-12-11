# Báo cáo cá nhân · Day 25

- **MSSV:** 202603149
- **Họ và tên:** Nguyễn Công Quý
- **Mã vai:** P4
- **Nhóm / Lớp:** NhomABCDE · K5-L2
- **Nhánh phụ trách:** `feat/p4-quy-qc-decision`
- **Task CVAT trên máy:** `lo5`

## 1. Phần việc được phân công

- [x] T0 · Tạo [task CVAT `D25-NhomABCDE-lo5`](http://localhost:8080/tasks/33) trên máy phụ trách. Đã xác minh 182 cuboid trên 6 frame trong job 32.
- [ ] T4: Vòng 1 đọc báo cáo `lo5` → Vòng 2 mở box & sửa `lo4` → Vòng 3 xác minh `lo3`.
- [x] T6 · Rút mẫu theo seed `NhomABCDE`, đối chiếu `pp_id` của 10 box lo5 trên CVAT và rút mẫu bổ sung.
- [x] T6 · Soi 90 box bằng hình chiếu LiDAR và camera hiệu chuẩn, ghi 75 kết quả có đủ bằng chứng vào `ket-qua/qc.csv`. Mỗi lô có ít nhất 10 box đã chấm.
- [x] T6 · Cập nhật `ket-qua/decision.md` và đối chiếu quyết định, nguyên nhân gốc với chẩn đoán P1. Phép sửa bốn lô dùng tham số trong nhật ký P3.
- [ ] T7–T8: Đồng bộ `main` sau `lock-d25` rồi hoàn thiện báo cáo cá nhân & 3 câu Exit Ticket.

Đối chiếu T6 trên lo5 có 10 kết quả từ 15 box đã soi. Có 4 E6 nặng, 2 E3 nhẹ và 4 box đạt theo dấu hiệu quan sát được. Ví dụ, `s02f33:p22` có cụm LiDAR dựng đứng ngay thân cây trên cam05/cam09, dù hộp ban đầu mang nhãn Cyclist. Năm box chưa phân loại được ghi chú riêng vì vật bị che hoặc chưa đo được tâm vật thể.

## 2. Phiếu cá nhân

Nhật ký P3 ghi ba lượt P4 mở box ở lo4 và hai lượt P4 xác minh ở lo3. Số liệu dưới đây lấy từ báo cáo T1 và chẩn đoán P1 (`0c26b6e`), cùng nhật ký kiểm định và sửa của P3 (`1332298`).

| Phần | Kết luận của tôi | Dấu hiệu tôi nhìn thấy | Cần xem thêm gì, làm gì tiếp |
| --- | --- | --- | --- |
| T1 · Frame đo mốc đối chiếu | Báo cáo nhóm dùng `s01f05` làm mốc. | Sửa pre-label tốn 4,6 công so với 10,0 công khi vẽ mới trong phạm vi 50 m. | Dùng cùng phạm vi để so sánh công sửa. |
| Lô của tôi ở vòng 1 (`lo5`) | Số liệu nhóm chưa cho thấy lỗi hàng loạt. | Car có 123 box, E3 = 0%, thử dịch XY tăng điểm trong box 1,1%. | Đối chiếu mẫu T6 trước khi chốt. |
| Lô của tôi ở vòng 2 (`lo4`) | Car có lỗi hàng loạt L-SIZE. | Nhật ký P4 ghi ba box E3 nặng, gồm `s04f27:p7` có kích thước 3,92 × 1,57 × 1,23 m và điểm LiDAR nằm ngoài hộp. | Scale Car 1,17, giữ đáy. Nhật ký sửa ghi E3 giảm 48/135 → 1/135. |
| Lô của tôi ở vòng 3 (`lo3`) | Hai box xác minh phù hợp với phép xoay Cyclist 3,1416 rad. | Nhật ký P4 ghi `s03f45:p29` lệch yaw so với Car p39 giảm 172° → 8°, `s01f33:p6` so với Car p31 giảm 165° → 15°. | Đối chiếu mẫu T6 trên JSON đã sửa. |
| Một cảnh báo của script mà tôi cho là nhầm | Cần đối chiếu trực quan trước khi kết luận. | Chẩn đoán P1 ghi độ lệch đáy so với ground_z ở Pedestrian lo5 có thể do vỉa hè hoặc nhiễu ước lượng mặt đất. | Mở `s01f40:p29` để kiểm tra mặt đứng thực tế. |
| Một box tôi định giữ nguyên nhưng xem kỹ lại phải sửa | Chờ xác nhận cá nhân. | | |

**Thay đổi có căn cứ trong nhật ký:** Ba box Car do P4 mở ở lo4 củng cố đề xuất scale theo lớp và giữ đáy. Phần thay đổi quyết định cá nhân chờ xác nhận.

**Điểm cần đối chiếu khi phản biện:** Ban đầu tôi chú ý lỗi cả lô. QC cho thấy lo5 vẫn có 4/10 box ma trong các box đã chấm, dù không có dấu hiệu lệch hình học đồng loạt. Tôi giữ Release theo quy tắc lỗi model lặp ở nhiều lô và ghi tỷ lệ theo mẫu đã chấm. Kết quả phản biện T7 chưa được ghi nhận.

## 3. Exit ticket

1. **Lỗi cả lô của lô khác lỗi một box thế nào? Nêu một mã `L-*` và một số đo đủ để người khác xác minh kết luận của bạn.**
   - Trả lời: Lỗi cả lô lặp có hệ thống trên nhiều box thuộc lô hoặc một lớp. Lỗi một box là sai lệch ở một trường hợp riêng. Ví dụ L-SIZE ở lo4, 0/135 Car có kích thước trong Bảng 4.3 trước sửa.

2. **Sau một phép sửa, bằng chứng nào cho bạn giữ hay hoàn tác? Nêu một chỉ số trước và sau sửa, và cách xác minh trên box khác.**
   - Trả lời: Giữ phép sửa khi chỉ số giảm và các box kiểm lại khớp vật thể hơn. Với lo3, tỷ lệ cặp Cyclist–Car trong 8 m lệch trên 135° giảm từ 7/17 xuống 3/17 sau xoay. Mở hai Cyclist khác trong CVAT, đối chiếu hướng với cụm LiDAR, làn đường và Car cùng chiều. Nếu hướng lệch hơn hoặc phép xoay làm hỏng các box vốn đúng, kiểm lại phạm vi áp dụng trước khi giữ.

3. **Nếu lô sau sửa chỉ còn 7 box đủ điều kiện QC, nhóm chọn quyết định gì và ghi ở đâu?**
   - Trả lời: Chấm cả 7 box, chọn Hold và ghi số mẫu thiếu trong `ket-qua/decision.md`. P1 ghi `qc_shortfall` trong `ket-qua/diagnosis.json` cho lô đó.
