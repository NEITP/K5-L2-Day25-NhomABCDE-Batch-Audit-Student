# Báo cáo cá nhân · Day 25

**Trần Đình Quang Vinh · 202603041 · P2 · NhomABCDE · K5-L2**
Nhánh `feat/p2-vinh-script-fix` · Task gốc `D25-NHOMABCDE-lo3`

## 1. Phần việc và kết quả

Tôi phụ trách script đo 6 lô, các phép sửa hàng loạt và đo lại kết quả. Task gốc lo3 có 6 frame và 183 box. [Script kiểm định](../../src/batch_checks.py) đo L-Z, L-SIZE, L-XY, L-YAW và đếm cảnh báo E2, E3, E6 theo lớp. [Ghi chú T3](../../ket-qua/script_note.md) nêu ngưỡng, cách kiểm tra và giới hạn của từng phép đo.

Từ thông số trong [nhật ký sửa của P3](https://github.com/NEITP/K5-L2-Day25-NhomABCDE-Batch-Audit-Student/blob/1332298/ket-qua/fix_log.csv) và [chẩn đoán của P1](https://github.com/NEITP/K5-L2-Day25-NhomABCDE-Batch-Audit-Student/blob/0c26b6e/ket-qua/diagnosis.json), tôi dùng `scripts/fix_lot.py` tạo bốn bản sửa. Tổng cộng 585 box thay đổi, không xóa box nào. Lo2 và lo5 dùng bản gốc.

| Lô | Phạm vi và phép sửa | Kết quả đo lại |
| --- | --- | --- |
| [lo1](../../ket-qua/lo1_fixed.json) | 220 box, dịch x −0,40 m và y +0,35 m | Độ lệch tâm Cyclist giảm từ 0,284 xuống 0,032 m. E6 giảm từ 18/219 xuống 5/220. |
| [lo3](../../ket-qua/lo3_fixed.json) | 38 Cyclist, cộng 3,1416 rad vào yaw | Số cặp lệch trên 135° giảm từ 7/17 xuống 3/17. Tại s03f14/p25, góc lệch với Car p4 giảm từ 177,25° xuống 2,75°. |
| [lo4](../../ket-qua/lo4_fixed.json) | 135 Car, nhân cả ba cạnh với 1,17 và giữ đáy | E3 giảm từ 48/135 xuống 1/135. Số Car đạt cả ba khoảng của Bảng 4.3 tăng từ 0 lên 82/135 (60,7%). |
| [lo6](../../ket-qua/lo6_fixed.json) | 192 box, hạ z 0,45 m | Trung vị đáy Car so với mặt đường giảm từ +0,518 xuống +0,068 m. E2 của Car giảm từ 91/128 xuống 35/128. |

**Cách kiểm tra lại.** Chạy `python src/batch_checks.py data --fixed ket-qua --out local/kiem_lai.json` rồi so với [báo cáo sau sửa](../../ket-qua/batch_report_sau_sua.json) và [báo cáo gốc](../../ket-qua/batch_report.json). Toàn bộ 6 lô có 516 cờ trước sửa và 395 cờ sau sửa. Một box có thể mang nhiều cờ.

**Vì sao mẫu lo1 tăng một box?** Car s03f21/p16 từ 50,067 m vào 49,565 m, thêm 33 điểm LiDAR. Trên cùng 219 box ban đầu, tổng điểm trong box tăng từ 30.406 lên 45.734. Tính lại phạm vi 50 m sau dịch cho 45.767 điểm trên 220 box. Với lo4, số đo 60,7% lấy trực tiếp từ JSON sau sửa, khác mức 64,4% trong bản chẩn đoán của P1.

## 2. Phiếu cá nhân

[Nhật ký mở box của P3](https://github.com/NEITP/K5-L2-Day25-NhomABCDE-Batch-Audit-Student/blob/1332298/ket-qua/audit_log.csv) ghi 26/40 lượt của nhóm, trong đó 7 lượt mang mã P2. Bảng dưới đối chiếu nhật ký với số đo từ các tệp nhãn. Các lần chạy script không phát sinh lượt mở.

| Phần | Kết luận | Bằng chứng | Bước kiểm tra |
| --- | --- | --- | --- |
| T1 · s01f05 | Pre-label giảm công sửa trong phạm vi 50 m. | [Mốc T1 của nhóm](https://github.com/NEITP/K5-L2-Day25-NhomABCDE-Batch-Audit-Student/blob/0c26b6e/ket-qua/prelabel_report.md) ghi 6 giữ, 3 sửa, 7 xóa, 1 thêm. Chi phí 4,6 so với 10 công vẽ mới, tiết kiệm 54%. | So trên cùng bán kính vì bản Day 24 chỉ xét 30 m. |
| Vòng 1 · lo3 | Ưu tiên kiểm tra hướng của Cyclist. | 7/17 cặp lệch trên 135%, vượt ngưỡng 35%. P3 ghi E1 ở s03f14/p25, s03f14/p17 và s03f45/p3. | So hướng đầu xe trên camera. Car gần nhất có thể đi ngược chiều. |
| Vòng 2 · lo1 và lo2 | Dịch lo1, giữ lo2. | Lo1 có 3 E7 cùng hướng ở hai Car và một Cyclist. Lo2 có Car s01f05/p15 và Cyclist s01f44/p19 được ghi OK. P3 kiểm tra thêm Truck s01f05/p8 và ghi OK. | Khi tâm cụm điểm lệch, kiểm tra mặt xe hướng về LiDAR trước khi dịch. |
| Vòng 3 · lo6 | Giữ phép hạ 0,45 m theo kết quả trên hai Car khác vòng 2. | s03f57/p4 tăng từ 887 lên 966 điểm, đáy sau sửa cách mặt đường khoảng 0,05 m. s04f47/p3 tăng từ 1.071 lên 1.174 điểm, cách khoảng 0,14 m. | Xem riêng Pedestrian vì 4/5 vẫn có E2. |
| Cảnh báo có thể nhầm | Chưa đủ căn cứ hạ Pedestrian ở lo3. | Với 7 box, đáy lệch mốc VF −0,270 m nhưng trung vị chênh với mặt đường chỉ +0,005 m. | Ưu tiên mặt đường tại chỗ khi ước lượng đáng tin cậy. |
| Box dễ bị giữ nhầm | Car s04f15/p1 của lo1 có 894 điểm bên trong nên dễ bỏ qua lỗi tâm. | Nhật ký ghi E7. Sau dịch có 2.788 điểm trong box, cùng xu hướng với s05f39/p29 và s03f49/p7. | Kiểm tra độ phủ ở cả hai phía của box. |

**Quyết định thay đổi khi đối chiếu bằng chứng.** Nếu chỉ nhìn số điểm của s04f15/p1, tôi có thể giữ nguyên box. Ba trường hợp lệch cùng hướng ở ba frame và mức tăng điểm sau dịch là căn cứ để chọn sửa toàn lo1.

## 3. Exit ticket

### 1. Lỗi cả lô khác lỗi một box thế nào?

Một E2 chỉ cho biết đáy của một box lệch mặt đường quá 0,30 m. L-Z cần bằng chứng cho thấy nhiều box lệch có hệ thống. Ở lo6, trung vị chênh đáy so với mặt đường là +0,518 m trên 117 Car và +0,555 m trên 56 Cyclist đo được mặt đường. Cả hai lớp đều vượt ngưỡng +0,20 m và cùng lệch lên trên. Có thể kiểm lại các trường `delta_ground_car` và `delta_ground_cyclist` trong báo cáo gốc.

### 2. Bằng chứng nào để giữ hoặc hoàn tác phép sửa?

Với lo3, sau khi xoay Cyclist, tỉ lệ cặp lệch trên 135° giảm từ 41,2% xuống 17,6%. Hai box vòng 3 khác mẫu ban đầu, s03f45/p29 và s01f33/p6, giảm góc lệch lần lượt từ 171,97° xuống 8,03° và từ 165,02° xuống 14,98°. Nhật ký P4 ghi cả hai OK. Tôi giữ phép xoay với bằng chứng này. Nếu camera cho thấy các box vốn đúng bị đảo đầu, hoặc phép đo xấu đi trên mẫu độc lập, tôi sẽ quay về bản gốc và kiểm tra lại phạm vi sửa.

### 3. Nếu chỉ còn 7 box đủ điều kiện QC thì làm gì?

Chọn **Hold** đến khi nộp, chấm cả 7 box và ghi kết quả vào `ket-qua/qc.csv`. Ghi `verdict` là `Hold`, điền `root_cause` theo bằng chứng và `qc_shortfall` là “Còn 7 box trong bán kính 50 m sau sửa” cho lô đó trong `ket-qua/diagnosis.json`. Ghi lý do và số thực tế vào `ket-qua/decision.md`. Bù mẫu từ các lô khác để đủ 60 nếu có thể.

## 4. Phần chờ xác nhận

- **T6.** Rút thử mẫu bằng seed `NhomABCDE` trên các tệp cuối cho 10 box lo3 trong 60 box của nhóm. Chờ đối chiếu danh sách và kết quả chấm với P4. Chưa tính các cờ tự động là lỗi QC.
- **T7–T8.** Chờ đáp án của Coach và phản biện để ghi điều bỏ sót hoặc quyết định cần đổi. Điểm cần xem lại là lo6 còn 10/27 cặp lệch hướng và 4/5 Pedestrian có E2. Chưa có đủ căn cứ để áp thêm phép sửa.
