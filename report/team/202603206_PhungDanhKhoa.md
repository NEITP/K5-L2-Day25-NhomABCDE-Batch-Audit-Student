# Báo cáo cá nhân · Day 25

- **MSSV:** 202603206
- **Họ và tên:** Phùng Danh Khoa
- **Mã vai:** P5
- **Nhóm / Lớp:** NhomABCDE · K5-L2
- **Nhánh phụ trách:** `feat/p5-khoa-slide-report`
- **Task CVAT trên máy:** `lo6` (`D25-NHOMABCDE-lo6`, `192` cuboid `≤ 50 m`)

## 1. Phần việc được phân công

- [x] T0: Tạo task CVAT `lo6` trên máy phụ trách, kiểm tra đủ `192` cuboid pre-label trong bán kính `50 m`.
- [x] T1–T5: Canh giờ theo `timer-lab-25.html`, nhắc các mốc cứng `15:00` và `17:25`, điều phối đổi vòng T4, soát tên tệp và cấu trúc `labkit`, hỗ trợ soạn nội dung phiếu lỗi cho P3.
- [x] T4: Hoàn thành đủ 3 vòng: Vòng 1 đọc báo cáo `lo6` (`L-Z`), Vòng 2 mở `2` box `lo5` (`s01f40:p5`, `s01f18:p13` đều `OK`), Vòng 3 xác minh `2` box `lo4_fixed.json` (`s05f09:p5`, `s03f52:p15` đều `OK`).
- [x] T6: Phối hợp chấm và đối chiếu kết quả QC `lo6` (`14` box trong tổng `75` box của `ket-qua/qc.csv`, khớp `lot_sha256` tại `lock-d25`).
- [x] T7–T8: Đồng bộ `origin/main` sau `lock-d25` (`0a96e89`), chốt `ket-qua/present.pdf` (5 slide, 0 ảnh camera/CVAT/BEV), `report/team/group_report.md` và hoàn thiện báo cáo cá nhân + `3` câu Exit Ticket.

[Phân công](../../TEAM.md) · [Nhật ký P3](../../ket-qua/audit_log.csv) · [Báo cáo nhóm](group_report.md)

## 2. Phiếu cá nhân (điền trước T7, tự đối chiếu sau T7)

| Phần | Kết luận của tôi | Dấu hiệu tôi nhìn thấy | Cần xem thêm gì / Kết quả đối chiếu |
| --- | --- | --- | --- |
| T1 · Frame đo mốc đối chiếu | Pre-label trên `s01f05` tiết kiệm `54,0%` công sửa ở `≤ 50 m` (`4,6` vs `10,0` công; `21,4%` ở `≤ 30 m`), nhưng không tin được `yaw` và box điểm thấp. | `Car p3` (`pp_score = 0,928`, `5,4 m`) vẫn ngược `179,9°` (`E1`); `6/6` box `p11`–`p16` (`pp_score ≤ 0,573`) là box ma `E6`; thiếu `1` `Truck` (`E5`, `21,8 m`). | Luôn tách riêng kiểm tra vị trí với kiểm tra hướng qua camera ở T4. |
| Lô của tôi ở vòng 1 (`lo6`) | `lo6` mắc lỗi cả lô `L-Z` (toàn lô bay cao khoảng `+0,45 m` so với mặt đường). | `91/128 (71,1%)` `Car` và `40/59 (67,8%)` `Cyclist` mắc `E2`; trung vị đáy `Car` là `−1,230 m`, cao hơn `ground_z` `+0,518 m` và cao hơn `REF_BASE` `+0,510 m`. | Bàn giao Vòng 2 (`P1`) mở view Side kiểm tra độ cao và đề xuất `P2` chạy `dz = −0,45 m`. |
| Lô của tôi ở vòng 2 (`lo5`) | Giữ nguyên `lo5` (`L-NONE`), không sửa hàng loạt. | Hai box `P5` mở trên `lo5` đều `OK`: `Car s01f40:p5` (`r = 3,3 m`, `4,29 × 1,74 × 1,46 m`, đáy `−1,72 m` vs `gz −1,81 m`, `1.710` điểm) và `Cyclist s01f18:p13` (`r = 16,8 m`, `1,90 × 0,69 × 1,76 m`, `323` điểm). | Chuyển Vòng 3 (`P1`) mở `Pedestrian s01f40:p29` trên vỉa hè để loại trừ cảnh báo nhầm `L-Z`. |
| Lô của tôi ở vòng 3 (`lo4`) | Xác minh phép sửa `scale 1,17` giữ đáy trên `lo4_fixed.json` đạt chuẩn (`Release`). | Mở `2` box chưa mở ở Vòng 2: `s05f09:p5` (`4,00 × 1,52 × 1,24 → 4,68 × 1,78 × 1,45 m`, `1.160 → 2.403` điểm) và `s03f52:p15` (`3,55 × 1,55 × 1,28 → 4,15 × 1,81 × 1,50 m`, `361 → 966` điểm) đều ôm sát cụm LiDAR. | Cờ `E3` giảm `48/135 → 1/135`, `in43` tăng `0,0% → 60,7%` (`82/135`); QC `lo4` đạt `8/13 OK`. |
| Một cảnh báo của script mà tôi cho là nhầm | Cảnh báo `L-Z` trên `Pedestrian` của `lo5` (`7/10 E2`, `base − gz = +0,494 m`) và `L-YAW` trên `lo6` (`10/27 = 37,0%`). | Ở `lo5`, `median base = −1,333 m` chỉ lệch `REF_BASE +0,127 m`, do người đi bộ trên vỉa hè/bậc cao (`s01f40:p29` `+0,44 m`); ở `lo6`, QC không ghi nhận lỗi `E1` hệ thống. | Không dựa vào một chỉ số `ground_z` cục bộ hay tỉ lệ sát ngưỡng `35%` để sửa cả lô khi thiếu xác nhận camera. |
| Một box tôi định giữ nguyên nhưng xem kỹ lại phải sửa | `lo4 · s03f52:p15` (`Car`, `pp_score = 0,9252`, `r = 9,5 m`). | Có `pp_score` rất cao (`0,9252`) và đáy chạm mặt đường (`361` điểm), nhìn qua dễ giữ nguyên; nhưng kích thước thực tế chỉ `3,55 × 1,55 × 1,28 m` (bị co `~0,85x` theo lỗi cả lô `L-SIZE`). | Sau `scale 1,17` giữ đáy đạt `4,15 × 1,81 × 1,50 m` và `966` điểm (`+167,6%`), khẳng định không bỏ qua box `score > 0,9` mà không kiểm kích thước. |

**Quyết định đã đổi sau khi mở box (đưa vào Slide 4):**
Ban đầu khi xem số liệu `lo5` (`Pedestrian E2 = 70%`) và `lo4` (`E3` chỉ gắn cờ `48/135 = 35,6%`, bản nháp sớm ghi `in43 = 64,4%`), tôi phân vân giữ `Hold` cho `lo5` hoặc chỉ sửa nhóm dính cờ ở `lo4`. Sau khi trực tiếp mở `lo5` (`s01f40:p5`, `s01f18:p13` đều `OK`) và kiểm tra `lo4_fixed.json` (`s05f09:p5` `1.160 → 2.403`, `s03f52:p15` `361 → 966` điểm; đối chiếu lại `in43 = 82/135 = 60,7%`), tôi đổi sang thống nhất giữ nguyên `lo5` (`L-NONE`) và chốt **`Release`** cho cả 6 lô.

**Điều đổi hoặc còn phân vân sau T7:**
Sau khi đối chiếu đáp án T7 và `ket-qua/qc.csv` (`75` box), nhóm giữ nguyên **`Release`** cho cả 6 lô (không tạo `verdict_revised.json`). Điều nhóm bỏ sót là ca `lo3/s03f45:p3` từng ghi `E1` ở Vòng 2 thực chất được P4 chấm `E6` (box ma trên thân cây qua Cam01/07); P2 đã loại box này khỏi mẫu đánh giá hướng (còn `6/16 → 3/16`), vẫn giữ phép xoay. Điểm cần tiếp tục theo dõi sau nộp là tỉ lệ box ma `E6` ở `lo6` (`8/14`) và `lo5` (`4/10`), đã được báo cáo trong `TK-2.md` cho đội model.

**Kết quả QC `lo6` (bảng QC của P4):**
Trong `14` box đã chấm của `lo6` (khớp `lot_sha256` `62f7498965b6214b55399720e0c0d9b1596086d74d7d91bcdf0866da86481980` của `lo6_fixed.json`), có **`3` `OK`** (`s01f56:p22`, `s03f57:p12`, `s04f47:p8`), **`2` `E3 nhẹ`** (`s01f43:p18`, `s05f41:p23`), **`1` `E4 nặng`** (`s01f43:p14`) và **`8` `E6 nặng`** (`57,1%`, tập trung ở vùng cây, cột biển và tường xa). Không có lỗi `L-Z` hay `E1` cả lô sau khi hạ `Δz = −0,45 m`, nên `lo6` giữ **`Release`**.

## 3. Exit ticket

1. **Lỗi cả lô của lô khác lỗi một box thế nào? Nêu một mã `L-*` và một số đo đủ để người khác xác minh kết luận của bạn.**
   - **Trả lời:** Lỗi cả lô là một sai lệch hình học cùng kiểu, cùng hướng lặp lại có hệ thống theo lớp hoặc trên toàn lô (`n >= 5`), lệch rõ so với các lô còn lại của cùng model; lỗi một box (`E1`–`E8`) chỉ có bằng chứng tại từng box riêng lẻ. Ví dụ **`L-Z` ở `lo6`**: trong `128` `Car` (`≤ 50 m`), `91` box (`71,1%`) mắc `E2` trước sửa và trung vị đáy đạt `−1,230 m`, cao hơn `ground_z` `+0,518 m` (và cao hơn `REF_BASE` `+0,510 m`). Người khác có thể chạy `python src/batch_checks.py data` trên `lo6` hoặc mở `s01f43:p19` (`+0,56 m`) ở góc Side để xác minh.

2. **Sau một phép sửa, bằng chứng nào cho bạn giữ hay hoàn tác? Nêu một chỉ số trước và sau sửa, và cách xác minh trên box khác.**
   - **Trả lời:** Giữ phép sửa khi chỉ số lỗi toàn lô giảm rõ rệt (không tạo lỗi hệ thống mới, tổng điểm LiDAR trong box tăng) và hai box kiểm tra độc lập ở Vòng 3 (chưa mở ở Vòng 2) khớp hình học trên CVAT. Ở `lo4`, sau khi nhân kích thước `Car` với `1,17` và giữ đáy, cờ `E3` giảm từ **`48/135 (35,6%)` xuống `1/135 (0,7%)`**, `in43` tăng từ **`0/135 (0,0%)` lên `82/135 (60,7%)`**. Mở hai `Car` độc lập là `s05f09:p5` và `s03f52:p15` trên `lo4_fixed.json` kiểm tra đáy và biên hộp với cụm điểm: số điểm trong box tăng lần lượt từ `1.160 → 2.403` và `361 → 966`. Hoàn tác nếu box sau sửa mất khớp hoặc phát sinh lỗi hệ thống mới.

3. **Nếu lô sau sửa chỉ còn 7 box đủ điều kiện QC, nhóm chọn quyết định gì và ghi ở đâu?**
   - **Trả lời:** Chọn **`Hold`**, chấm cả `7` box và bù mẫu từ lô khác để tổng QC đạt `≥ 60` nếu có thể. Ghi lý do thiếu mẫu vào **`"qc_shortfall"`** (ví dụ `"Còn 7 box trong bán kính 50 m sau sửa"`) kèm **`"root_cause"`** hợp lệ (`nhãn`, `model`, `cảm biến`, hoặc `quy trình`) trong **`ket-qua/diagnosis.json`**, đồng thời ghi số liệu và quyết định `Hold` trong **`ket-qua/decision.md`** và giữ `Hold` đến lúc nộp `submit-d25`.

Số liệu đối chiếu từ [T1](../../ket-qua/prelabel_report.md), [chẩn đoán khóa](../../ket-qua/diagnosis.json), [nhật ký sửa](../../ket-qua/fix_log.csv) và [bảng QC](../../ket-qua/qc.csv).
