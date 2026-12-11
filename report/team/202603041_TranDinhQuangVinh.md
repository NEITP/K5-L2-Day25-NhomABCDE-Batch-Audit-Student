# Báo cáo cá nhân · Day 25

**Trần Đình Quang Vinh · 202603041 · P2 · NhomABCDE · K5-L2**

Nhánh `feat/p2-vinh-script-fix` · Task gốc `D25-NHOMABCDE-lo3`

## 1. Phần việc và kết quả

Tôi phụ trách script đo 6 lô, các phép sửa hàng loạt và đo lại kết quả. Task gốc lo3 có 6 frame và 183 box. [Script kiểm định](../../src/batch_checks.py) đo L-Z, L-SIZE, L-XY, L-YAW và đếm cảnh báo E2, E3, E6 theo lớp. [Ghi chú T3](../../ket-qua/script_note.md) nêu ngưỡng, cách kiểm tra và giới hạn của từng phép đo.

Từ thông số trong [nhật ký sửa của P3](../../ket-qua/fix_log.csv) và [chẩn đoán của P1](../../ket-qua/diagnosis.json), tôi dùng `scripts/fix_lot.py` tạo bốn bản sửa. Tổng cộng 585 box thay đổi, không xóa box nào. Lo2 và lo5 dùng bản gốc.

| Lô | Phạm vi và phép sửa | Kết quả đo lại |
| --- | --- | --- |
| [lo1](../../ket-qua/lo1_fixed.json) | 220 box, dịch x −0,40 m và y +0,35 m | Độ lệch tâm Cyclist giảm từ 0,284 xuống 0,032 m. E6 giảm từ 18/219 xuống 5/220. |
| [lo3](../../ket-qua/lo3_fixed.json) | 38 Cyclist, cộng 3,1416 rad vào yaw | Số cặp lệch trên 135° giảm từ 7/17 xuống 3/17. Tại s03f14/p25, góc lệch với Car p4 giảm từ 177,25° xuống 2,75°. |
| [lo4](../../ket-qua/lo4_fixed.json) | 135 Car, nhân cả ba cạnh với 1,17 và giữ đáy | E3 giảm từ 48/135 xuống 1/135. Số Car đạt cả ba khoảng của Bảng 4.3 tăng từ 0 lên 82/135 (60,7%). |
| [lo6](../../ket-qua/lo6_fixed.json) | 192 box, hạ z 0,45 m | Trung vị đáy Car so với mặt đường giảm từ +0,518 xuống +0,068 m. E2 của Car giảm từ 91/128 xuống 35/128. |

**Cách kiểm tra lại.** Chạy `python src/batch_checks.py data --fixed ket-qua --out local/kiem_lai.json` rồi so với [báo cáo sau sửa](../../ket-qua/batch_report_sau_sua.json) và [báo cáo gốc](../../ket-qua/batch_report.json). Toàn bộ 6 lô có 516 cờ trước sửa và 395 cờ sau sửa. Một box có thể mang nhiều cờ.

**Vì sao mẫu lo1 tăng một box?** Car s03f21/p16 từ 50,067 m vào 49,565 m, thêm 33 điểm LiDAR. Trên cùng 219 box ban đầu, tổng điểm trong box tăng từ 30.406 lên 45.734. Tính lại phạm vi 50 m sau dịch cho 45.767 điểm trên 220 box.

**Đối chiếu lo4.** Với hệ số 1,17 và giữ đáy, tôi đếm lại được 82/135 Car đạt Bảng 4.3 (60,7%). Con số này khớp với [chẩn đoán đã khóa](../../ket-qua/diagnosis.json) và thay cho mức 64,4% trong bản nháp.

## 2. Phiếu cá nhân

[Nhật ký mở box của P3](../../ket-qua/audit_log.csv) ghi 26/40 lượt của nhóm, trong đó 7 lượt mang mã P2. Bảng dưới đối chiếu nhật ký với số đo từ các tệp nhãn. Các lần chạy script không phát sinh lượt mở.

| Phần | Kết luận | Bằng chứng | Bước kiểm tra |
| --- | --- | --- | --- |
| T1 · s01f05 | Pre-label giảm công sửa trong phạm vi 50 m. | [Mốc T1 của nhóm](../../ket-qua/prelabel_report.md) ghi 6 giữ, 3 sửa, 7 xóa, 1 thêm. Chi phí 4,6 so với 10 công vẽ mới, tiết kiệm 54%. | So trên cùng bán kính vì bản Day 24 chỉ xét 30 m. |
| Vòng 1 · lo3 | Ưu tiên kiểm tra hướng của Cyclist. | 7/17 cặp (41,2%) lệch hướng trên 135°, vượt ngưỡng cảnh báo 35%. P3 ghi E1 ở s03f14/p25, s03f14/p17 và s03f45/p3. P4 sau đó phân loại s03f45/p3 là E6 (mục 4). | So hướng đầu xe trên camera. Car gần nhất có thể đi ngược chiều. |
| Vòng 2 · lo1 và lo2 | Dịch lo1, giữ lo2. | Lo1 có 3 E7 cùng hướng ở hai Car và một Cyclist. Lo2 có Car s01f05/p15 và Cyclist s01f44/p19 được ghi OK. P3 kiểm tra thêm Truck s01f05/p8 và ghi OK. | Khi tâm cụm điểm lệch, kiểm tra mặt xe hướng về LiDAR trước khi dịch. |
| Vòng 3 · lo6 | Giữ phép hạ 0,45 m theo kết quả trên hai Car khác vòng 2. | s03f57/p4 tăng từ 887 lên 966 điểm, đáy sau sửa cách mặt đường khoảng 0,05 m. s04f47/p3 tăng từ 1.071 lên 1.174 điểm, cách khoảng 0,14 m. | Xem riêng Pedestrian vì 4/5 vẫn có E2. |
| Cảnh báo có thể nhầm | Chưa đủ căn cứ hạ Pedestrian ở lo3. | Với 7 box, đáy lệch mốc VF −0,270 m nhưng trung vị chênh với mặt đường chỉ +0,005 m. | Ưu tiên mặt đường tại chỗ khi ước lượng đáng tin cậy. |
| Box dễ bị giữ nhầm | Car s04f15/p1 của lo1 có 894 điểm bên trong nên dễ bỏ qua lỗi tâm. | Nhật ký ghi E7. Sau dịch có 2.788 điểm trong box, cùng xu hướng với s05f39/p29 và s03f49/p7. | Kiểm tra độ phủ ở cả hai phía của box. |

**Quyết định thay đổi khi đối chiếu bằng chứng.** Nếu chỉ nhìn số điểm của s04f15/p1, tôi có thể giữ nguyên box. Ba trường hợp lệch cùng hướng ở ba frame và mức tăng điểm sau dịch là căn cứ để chọn sửa toàn lo1.

## 3. Exit ticket

### 1. Lỗi cả lô khác lỗi một box thế nào?

Một E2 chỉ cho biết đáy của một box lệch mặt đường quá 0,30 m. L-Z cần bằng chứng cho thấy nhiều box lệch có hệ thống. Ở lo6, trung vị chênh đáy so với mặt đường là +0,518 m trên 117 Car và +0,555 m trên 56 Cyclist đo được mặt đường. Cả hai lớp đều vượt ngưỡng +0,20 m và cùng lệch lên trên. Có thể kiểm lại các trường `delta_ground_car` và `delta_ground_cyclist` trong báo cáo gốc.

### 2. Bằng chứng nào để giữ hoặc hoàn tác phép sửa?

Với lo3, sau khi xoay Cyclist, tỉ lệ cặp lệch trên 135° giảm từ 41,2% xuống 17,6% trên đủ 17 cặp. Khi loại trường hợp E6 ở mục 4, mức giảm vẫn còn 18,75 điểm phần trăm. Hai box vòng 3 khác mẫu ban đầu, s03f45/p29 và s01f33/p6, giảm góc lệch lần lượt từ 171,97° xuống 8,03° và từ 165,02° xuống 14,98°. Nhật ký P4 ghi cả hai OK. Tôi giữ phép xoay với bằng chứng này. Nếu camera cho thấy các box vốn đúng bị đảo đầu, hoặc phép đo xấu đi trên mẫu độc lập, tôi sẽ quay về bản gốc và kiểm tra lại phạm vi sửa.

### 3. Nếu chỉ còn 7 box đủ điều kiện QC thì làm gì?

Chọn **Hold** đến khi nộp, chấm cả 7 box và ghi kết quả vào `ket-qua/qc.csv`. Ghi `verdict` là `Hold`, điền `root_cause` theo bằng chứng và `qc_shortfall` là “Còn 7 box trong bán kính 50 m sau sửa” cho lô đó trong `ket-qua/diagnosis.json`. Ghi lý do và số thực tế vào `ket-qua/decision.md`. Bù mẫu từ các lô khác để đủ 60 nếu có thể.
## 4. Đối chiếu sau khóa và nhận xét T7–T8

### T6 · Đối chiếu kết quả QC của P4

Tôi đối chiếu [phiếu QC của P4](../../ket-qua/qc.csv) với các tệp nhãn cuối tại [mốc khóa `0a96e89`](https://github.com/NEITP/K5-L2-Day25-NhomABCDE-Batch-Audit-Student/tree/lock-d25). Theo [bảng quyết định](../../ket-qua/decision.md), nhóm đã xem 90 box trên 6 lô. Trong đó 75 box đủ bằng chứng để chấm, 15 box còn lại bị che, thưa điểm hoặc thiếu góc nhìn. Tôi đã kiểm tra mã SHA-256 của cả 6 lô, gồm 4 bản sửa và 2 bản gốc. Cả 75 dòng đều khớp mã box, lớp và mã băm của lô tương ứng. Lo3 có **13 box đã chấm**, gồm 9 box trùng mẫu rút thử của tôi và 4 box bổ sung.

| Kết quả của P4 | Số box | Ví dụ và bằng chứng |
| --- | ---: | --- |
| OK | 4 | `s05f12/p4` có người đi xe hai bánh, đáy lệch mặt đường 0,04 m. |
| E3 nhẹ · kích thước | 3 | Car `s03f14/p16` dài 3,73 m, thấp hơn cận dưới 3,80 m. |
| E4 nặng · sai lớp | 3 | `s01f33/p17` được gán Cyclist nhưng P4 thấy thân ô tô bạc trên hai góc camera. |
| E6 nặng · box ma | 3 | Car `s03f45/p6` chỉ chứa 2 điểm. P4 ghi nhận hàng cây ở vị trí này. |

**Tôi giữ đề xuất Release cho lo3.** Có 6/13 box lỗi nặng (46,2%). Hai mã E4 và E6 mỗi mã chiếm 3/13 (23,1%), dưới ngưỡng gợi ý Rework khi cùng một mã lỗi nặng hoặc chính lặp trên 30% mẫu. P4 không ghi nhận E1 trong 13 box này. Trong 4 box mang nhãn Cyclist, P4 ghi 2 OK, 1 E4 và 1 E6. Hai trường hợp OK chưa đủ để xác nhận hướng của cả 38 box mang nhãn này.

### T7 · Điều tôi đã bỏ sót ở vòng 1

Tôi đã dùng `s03f45/p3` để đánh giá hướng vì box này lệch Car gần nhất 175,72°. [Nhật ký vòng 2](../../ket-qua/audit_log.csv) ghi E1. Khi đối chiếu lại, P4 ghi E6 vì camera 01 và 07 cho thấy vị trí box trùng thân cây. Xoay box làm góc lệch giảm xuống 4,28° nhưng vẫn để nguyên một box ma. Tôi rút trường hợp này khỏi các ví dụ xác nhận sửa đúng hướng.

Tôi tính lại trên cùng hai bộ nhãn, tạm bỏ riêng `s03f45/p3` trong bộ nhớ. Số cặp lệch trên 135° giảm từ **6/16 (37,5%) xuống 3/16 (18,75%)**. Kết quả vẫn đi từ trên xuống dưới ngưỡng cảnh báo 35%. Hai box vòng 3 ở mục 3 cũng ủng hộ việc giữ phép xoay. Lần sau, tôi sẽ xác nhận vật thể có thật và đúng lớp trước khi dùng hướng của nó làm bằng chứng.

### T8 · Quyết định và điểm tôi còn phân vân

Ở lo6, hạ đáy giúp giảm E2 trên Car, nhưng P4 vẫn ghi 8/14 box ma (57,1%). Công cụ QC gợi ý Rework cho lo6, lo1 (4/13 E6) và lo5 (4/10 E6). [Nhóm giữ Release](../../ket-qua/decision.md) vì E6 xuất hiện ở nhiều lô dùng chung model. Tôi giữ phép hạ 0,45 m và đề nghị kiểm tra thêm các vùng có cây, trụ và khoảng đường trống ở lo6 trước khi quy toàn bộ E6 cho model. Dịch z thêm có thể làm lệch những Car đã sát mặt đường mà vẫn giữ lại các box ma.

Theo [báo cáo sau T7 của P3](https://github.com/NEITP/K5-L2-Day25-NhomABCDE-Batch-Audit-Student/blob/ed59309/report/team/202603198_TranPhamHoangPhong.md), nhóm giữ Release cho cả 6 lô sau khi đối chiếu đáp án. Tôi đồng ý giữ quyết định này. Điều tôi thay đổi là cách chọn bằng chứng cho lo3. Một box sai lớp hoặc không có vật thật phải được loại khỏi mẫu đánh giá hướng, dù góc sau xoay khớp với xe bên cạnh.
