# TK-2 · Box ma (E6, < 5 điểm LiDAR) lặp lại trên Car ở cự ly trung–xa

- **Mã:** TK-2
- **Batch:** lo5 (lặp lại tương tự trên `lo3`, `lo6` và frame đối chiếu T1 `s01f05`)
- **Mức:** chinh (đáng kể)
- **Trạng thái:** mở (Coach ghi: tiếp nhận / cần thêm bằng chứng / từ chối)
- **Kiểu:** E6
- **Hiện tượng:** Model PointPillars liên tục sinh box ma `Car` chứa `< 5` điểm LiDAR (nhiều box chỉ có `0–1` điểm) ở cự ly `15–50 m`: trên `lo5` (`L-NONE`) có `10/123` (`8,1%`) `Car` dính `E6` (`8` ca ở `15–30 m`, `2` ca ở `30–50 m`, `0` ca ở `< 15 m`); tương tự ở `lo3` (`4` ca `Car`) và `lo6` sau sửa vẫn còn `7` ca `E6`.
- **Bằng chứng:** Đầu ra `rule_points` (`pts_in < 5`) của `src/batch_checks.py` trên `data/lo5/prelabel.json`, `data/lo3/prelabel.json` và `data/lo6` sau sửa (`ket-qua/model_defect_report.md` mục 2); đối chiếu với kết quả T1 trên `s01f05` (`6/6` box `p11`–`p16` có `pp_score ≤ 0,573` đều là box ma `E6` không có vật thật trên ảnh camera).
- **Ví dụ:** Ở `lo5`: `s01f18:p9` (`Car`, `r = 28,0 m`, `pp_score = 0,9199`, `0` điểm LiDAR), `s02f33:p9` (`Car`, `r = 27,1 m`, `pp_score = 0,2918`, `0` điểm), `s02f33:p2` (`Car`, `r = 18,0 m`, `pp_score = 0,2179`, `1` điểm), `s01f18:p10` (`Car`, `r = 34,4 m`, `pp_score = 0,3112`, `1` điểm).
- **Tác động:** Khoảng `4–10` box `Car` mỗi lô (`~3–8%` tổng số `Car`), làm tăng chi phí xóa thủ công ở khâu hậu kiểm (`0,3` công/box) và gây cảnh báo vật cản giả nếu đẩy thẳng xuống tầng lập kế hoạch.
- **Đề nghị:** Đội model bổ sung bộ lọc hậu xử lý loại bỏ hoặc hạ độ ưu tiên các box có `points_in < 5` trong bán kính `≤ 35 m`, đồng thời hiệu chỉnh lại độ tin cậy (`score calibration`) cho lớp `Car` ở vùng `15–50 m` để tránh trường hợp box `0` điểm vẫn đạt `pp_score = 0,9199` (`s01f18:p9`).
- **Đã làm:** Nhóm giữ nguyên pre-label gốc ở `lo5` (`L-NONE`, không sửa hàng loạt để tránh xóa nhầm xe bị che khuất ở xa), đã tổng hợp số liệu vào `ket-qua/model_defect_report.md` để đội model xử lý ở vòng huấn luyện kế tiếp.
