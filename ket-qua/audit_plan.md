# Kế hoạch kiểm định · Nhóm NhomABCDE

*(Lớp K5-L2 · Lập ở T2 dựa trên thống kê `python check_setup.py --data data --counts`, chưa mở bất kỳ box nào trong 6 lô.)*

## 0. Tóm tắt dữ liệu đầu vào (`--counts`)

| Batch | Số frame | Car | Cyclist | Pedestrian | Truck | Bus | Tổng box | Ghi chú phân bố |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| lo1 | 6 | 142 | 69 | 9 | 0 | 0 | 220 | Đông Car & Cyclist nhất |
| lo2 | 6 | 82 | 34 | 14 | 11 | 4 | 145 | Lô duy nhất có Truck (11) và Bus (4 < 5, tránh báo nhầm mẫu nhỏ) |
| lo3 | 6 | 138 | 38 | 7 | 0 | 0 | 183 | Car cao, Pedestrian thấp (7) |
| lo4 | 6 | 135 | 30 | 5 | 0 | 0 | 170 | Pedestrian sát ngưỡng (5) |
| lo5 | 6 | 123 | 49 | 10 | 0 | 0 | 182 | Cyclist cao (49) |
| lo6 | 6 | 128 | 59 | 5 | 0 | 0 | 192 | Cyclist cao thứ hai (59), Pedestrian sát ngưỡng (5) |
| **Tổng** | **36** | **748** | **279** | **50** | **11** | **4** | **1092** | |

## 1. Giả thuyết (≥ 3, mỗi giả thuyết có cách bác bỏ)

- **H1 (Lỗi độ cao cả lô · `L-Z`):** Ít nhất một lô trong `lo1`–`lo6` có lớp `Car` (82–142 box/lô) hoặc toàn lô bị dịch trục `z` hàng loạt so với mặt đường. **Bác bỏ nếu** trên cả 6 lô (với mọi class có `n >= 5` box trong bán kính 50 m), `|median(base) - REF_BASE| <= 0,20 m` đồng thời `|median(base - ground_z)| <= 0,20 m`, và tỉ lệ cờ `E2` không vượt `25%` ở bất kỳ lô nào.
- **H2 (Lỗi kích thước cả lô · `L-SIZE`):** Ít nhất một lô bị co giãn kích thước hàng loạt (`length`, `width`, hoặc `height`) trên một class đủ mẫu (`Car`, `Cyclist`, `Truck` ở `lo2`, hoặc `Pedestrian`). **Bác bỏ nếu** trên cả 6 lô (với mọi class có `n >= 5`, loại trừ `Bus` ở `lo2` vì chỉ có `n = 4`), tỉ lệ box nằm trong Bảng 4.3 đều `>= 80%`, và trung vị `(l, w, h)` của từng class không lệch quá `12%` so với trung vị 5 lô còn lại (hoặc chuẩn `Car 4,42 × 1,80 × 1,55 m`).
- **H3 (Lỗi lệch vị trí mặt bằng · `L-XY`):** Ít nhất một lô bị dịch đồng loạt theo `(dx, dy)` khiến tâm box lệch khỏi cụm điểm LiDAR bên trong. **Bác bỏ nếu** trên cả 6 lô (xét các box có `>= 10` điểm LiDAR bên trong), độ lớn vector dịch trung vị `hypot(median_dx, median_dy) <= 0,25 m` trên mọi class có `n >= 5`.
- **H4 (Lỗi ngược hướng cả lô · `L-YAW`):** Ít nhất một lô có lớp `Cyclist` (đặc biệt các lô đông Cyclist như `lo1` 69, `lo6` 59, `lo5` 49) bị xoay ngược `yaw` hàng loạt (~180°). **Bác bỏ nếu** trên cả 6 lô, tỉ lệ `Cyclist` lệch `yaw > 135°` so với `Car` gần nhất trong bán kính `8 m` đều `< 35%`, hoặc khi mở kiểm tra tối thiểu 2–3 box kèm ảnh camera cho thấy hướng đầu vật khớp hướng box (`< 2/3` box bị ngược hướng).

## 2. Thống kê sẽ tính (script `src/batch_checks.py`)

| Chỉ số | Theo class | So với | Ngưỡng cảnh báo |
| --- | --- | --- | --- |
| Trung vị đáy box (`z - h/2`) | Car, Truck, Cyclist, Pedestrian (`n >= 5`; riêng Bus ở `lo2` chỉ có `n = 4` nên chỉ ghi chú, không tự động gắn cờ cả lô) | `REF_BASE` trong README (`Car -1,74`, `Truck -1,65`, `Bus -1,73`, `Cyclist -1,56`, `Pedestrian -1,46`) | `|median_base - REF_BASE| > 0,20 m` (cờ `L-Z`) |
| Trung vị độ cao đáy so với mặt đất (`base - ctx.ground_z`) | Từng class (`n >= 5` có `ground_z`) | Mặt đất quanh box (`0 m`) và các lô còn lại | `|median(base - ground_z)| > 0,20 m` (cờ `L-Z`) |
| Trung vị `l, w, h` và tỉ lệ nằm trong Bảng 4.3 | Từng class (`n >= 5`) | Khoảng Bảng 4.3 (`SIZES`), Car điển hình `4,42 × 1,80 × 1,55 m`, và trung vị 5 lô còn lại | Tỉ lệ trong Bảng 4.3 `< 75%` hoặc trung vị 1 cạnh lệch `> 12%` so với các lô khác (cờ `L-SIZE`) |
| Độ lệch có hướng tâm box vs tâm điểm LiDAR (`ctx.points_in`) | Từng class (`n >= 5`, mỗi box `>= 10` điểm) | `0 m` và trung vị 5 lô còn lại | `hypot(median_dx, median_dy) > 0,25 m` (cờ `L-XY`) |
| Tỉ lệ `Cyclist` ngược hướng `> 135°` so với `Car` gần nhất trong `8 m` (`ctx.neighbors`) | `Cyclist` (`n_pairs >= 5`) | Hướng `Car` cùng làn gần nhất và các lô còn lại | Tỉ lệ `> 35%` (dấu hiệu `L-YAW`, bắt buộc soi camera ≥ 2 box để xác nhận) |
| Tỉ lệ box dính cờ theo từng mã `E2`, `E3`, `E6` | Từng class (`n >= 5`) | Trung vị tỉ lệ cờ của 5 lô còn lại | Tỉ lệ `E2` hoặc `E3` `> 30%` và cao hơn các lô còn lại `>= 20 điểm %` |

## 3. Ngân sách 40 lần mở box

| Batch | T1 đã mở | Vòng 2 | Vòng 3 | Dự phòng | Tổng |
| --- | ---: | ---: | ---: | ---: | ---: |
| lo1 | 0 | 3 | 2 | 2 | 7 |
| lo2 | 0 | 3 | 2 | 2 | 7 |
| lo3 | 0 | 3 | 2 | 1 | 6 |
| lo4 | 0 | 3 | 2 | 1 | 6 |
| lo5 | 0 | 3 | 2 | 2 | 7 |
| lo6 | 0 | 3 | 2 | 2 | 7 |
| **Cộng** | **0** | **18** | **12** | **10** | **40** |

*(Phân bổ 2 lượt dự phòng cho `lo1` đông box nhất (220), `lo2` đa dạng 5 class nhất (có Truck/Bus), `lo5` và `lo6` đông Cyclist (49 & 59) để đủ ngân sách xác nhận camera nếu có cờ `L-YAW`.)*

**Cách rút box:**
- **Lô có cờ từ script (`flag=true`):** Ở Vòng 2 chọn tối đa **3 box** bị cảnh báo nặng nhất trên class nghi vấn (ưu tiên box ở cự ly `< 30 m`, có nhiều điểm LiDAR và nhìn rõ trên camera, trải đều ít nhất 2 frame khác nhau).
- **Lô không có cờ từ script (`flag=false`):** Vẫn mở ngẫu nhiên **2–3 box** (rút có seed `NhomABCDE`, ưu tiên 1 `Car` + 1 `Cyclist`/`Pedestrian` hoặc `Truck` ở `lo2`, cự ly `< 30 m`) để tránh bỏ sót lỗi mà script mù (`L-YAW` trên `Car`, `E4`, `E5`).
- **Xác minh sau sửa (Vòng 3):** Với mỗi lô đã chạy `fix_lot.py`, người vòng 3 mở **ít nhất 2 box khác** (chưa mở ở Vòng 2) trên bản `_fixed.json` để xác nhận phép sửa cải thiện thực sự và không làm hỏng box đúng.
- **10 lượt dự phòng:** Chỉ dùng khi có cảnh báo mơ hồ, cần soi camera xác nhận `L-YAW`, hoặc tái kiểm sau khi điều chỉnh tham số sửa; P3 kiểm soát tổng `opened=Y` không vượt 40 bằng `scripts/audit_report.py`.

## 4. Khi nào dừng, khi nào kết luận

- **Script cảnh báo một batch:** Mở tối đa **3 box** ở Vòng 2, bắt buộc kiểm tra đồng thời góc nhìn bên (side view cho `L-Z`/`L-SIZE`), góc nhìn trên (BEV cho `L-XY`) và **ảnh camera** (bắt buộc cho `L-YAW`, `E4`, `E6`) trước khi chạy `fix_lot.py`. Nếu cả `3/3` (hoặc `2/2` khi độ lệch rõ cùng hướng/dấu) khớp lỗi cả lô → dừng mở ở Vòng 2 và chuyển sang sửa cả lô.
- **Coi batch không có lỗi hàng loạt khi:** Script không cảnh báo trên class nào có `n >= 5` (không dựa vào nhóm quá nhỏ như `Bus n=4` ở `lo2`), các chỉ số nằm sát trung vị các lô còn lại, **và** mở ngẫu nhiên **2–3 box** ở Vòng 2 không thấy cùng một lỗi hệ thống lặp lại (`0` lỗi hệ thống; lỗi lẻ như `E5`/`E6` ghi vào phiếu lỗi, không kết luận hỏng cả lô).
- **Kết luận là lỗi hàng loạt (`L-*`) khi:** Thỏa đồng thời 3 điều kiện:
  1. Script chỉ ra độ lệch đồng nhất trên một class đủ mẫu (`n >= 5`) và lệch rõ hơn hẳn các lô còn lại của cùng model;
  2. Soi thực tế trên CVAT xác nhận **≥ 2/3 box** cùng lệch một kiểu lỗi phù hợp số đo của script;
  3. Độ lệch không lặp giống hệt nhau trên cả 6 lô (nếu cả 6 lô đều lệch y nhau → lỗi của model, ghi vào `model_defect_report.md` và phiếu lỗi, không tính lỗi riêng của lô).
- **Dừng sửa / hoàn tác:** Sau khi sửa, nếu `batch_report_sau_sua.json` xấu đi hoặc Vòng 3 soi `>= 2` box thấy lệch nặng hơn → hoàn tác ngay (xóa bản thử khỏi `ket-qua/`), giữ bản tốt hơn và cân nhắc `Hold`/`Rework`.

## 5. Thay đổi sau khóa (ghi giờ và lý do)

- *(Chưa có thay đổi sau mốc 15:00.)*
