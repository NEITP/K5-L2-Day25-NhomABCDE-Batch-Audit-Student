# Hướng dẫn hoàn thành Day 25 · P2 (Trần Đình Quang Vinh)

- **MSSV (theo `TEAM.md`):** `202603041`
- **Mã vai ghi trong mọi nhật ký:** `P2`
- **Nhóm / Lớp:** `NhomABCDE` · `K5-L2`
- **Nhánh Git phụ trách:** `feat/p2-vinh-script-fix`
- **Task CVAT trên máy bạn:** `lo3`
- **Vòng T4 của bạn:** Vòng 1 (`lo3`) → Vòng 2 (`lo1, lo2`) → Vòng 3 (`lo6`)

---

## Bước 0 · Chuẩn bị môi trường & mở gói 6 lô (`d25-lots.enc`)

### 0.1. Clone repo và chuyển đúng nhánh (làm trước giờ lab)

```powershell
git clone https://github.com/NEITP/K5-L2-Day25-NhomABCDE-Batch-Audit-Student.git
cd K5-L2-Day25-NhomABCDE-Batch-Audit-Student
git checkout feat/p2-vinh-script-fix
```

> Nếu máy Windows báo lỗi SSL `SEC_E_UNTRUSTED_ROOT`, chạy thêm `-c http.sslBackend=openssl` hoặc cấu hình một lần:
> `git config --global http.sslBackend openssl`

Tạo môi trường ảo Python và kiểm tra starter:

```powershell
# Windows PowerShell
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python check_setup.py
```

*(macOS / Linux / Git Bash thay bước kích hoạt bằng `source .venv/bin/activate`.)*

### 0.2. Tải gói 6 lô đã khoá `d25-lots.enc` (tải trước giờ lab được)

Tải `d25-lots.enc` (~156 MB / `163 952 712` byte) từ Release `d25-lots-v1` về thư mục gốc của repo:

```powershell
curl.exe -fL -o d25-lots.enc https://github.com/VinUni-AI20k/K5-L23-Day25-Batch-Audit-Student/releases/download/d25-lots-v1/d25-lots.enc
```

> **Tuyệt đối không commit** `d25-lots.enc`, thư mục `data/`, thư mục `local/`, ảnh camera, ảnh BEV hay mật khẩu CVAT.

### 0.3. Khi Coach công bố mật khẩu trên lớp (14:00–14:10)

1. Bật Docker / CVAT local tại `http://localhost:8080`.
2. Giải nén gói lô vào `data/` (nhập đúng mật khẩu Coach đọc, phân biệt hoa thường):

```powershell
python -c "from pathlib import Path; Path('ket-qua/tickets').mkdir(parents=True, exist_ok=True); Path('local').mkdir(exist_ok=True)"
python -m labkit.vault unlock d25-lots.enc --out data
python check_setup.py --data data --lots lo3 --cvat-url http://localhost:8080
```

3. Tạo task CVAT 3D và tự động đẩy pre-label cho đúng lô bạn phụ trách:

```powershell
python scripts/prelabel.py create --group NhomABCDE --lot 3 --host http://localhost:8080 --user <tai-khoan-cvat>
```

*(Nhập mật khẩu CVAT khi script hỏi hoặc đặt biến môi trường `CVAT_PASSWORD`. Nếu bị gián đoạn cứ chạy lại đúng lệnh trên — script tự dùng lại task cùng tên và không ghi đè annotation đã có.)*

---

## Lộ trình thực hiện theo từng chặng (Vai trò P2 · Script & Sửa hàng loạt)

> **Lưu ý dữ liệu:** Để chạy `batch_checks.py` và `fix_lot.py` trên đủ 6 lô, bạn cần thư mục `data/` đã giải nén đủ `lo1`–`lo6` (giải nén từ `d25-lots.enc` trên máy bạn hoặc chạy trên máy chung P1). Trên CVAT local của máy bạn chỉ cần tạo task `lo3`.

### T1–T2 (14:10–15:00) · Phối hợp với P1
- Hỗ trợ P1 chốt mục 2 của `audit_plan.md` (danh sách chỉ số và ngưỡng cảnh báo cho các `batch_rule_*`).
- Đọc kỹ khung code sẵn có ở `src/batch_checks.py` (`LotContext.points_in`, `ctx.ground_z`, `ctx.neighbors`, `SIZES`, `REF_BASE`).

### T3 · Viết script đo cả lô (15:00–15:50) → `src/batch_checks.py`, `batch_report.json`, `flags.csv`, `script_note.md`
1. Mở `src/batch_checks.py` và viết thêm các hàm `batch_rule_*(lot, ctx)` (mỗi hàm trả `{"flag": bool, "type": "L-...", "evidence": {...}}`, với `type` thuộc `L-YAW`, `L-SIZE`, `L-Z`, `L-XY`, `L-OTHER`, `L-NONE`). Cần đo đủ theo từng class (nên yêu cầu `n >= 5` box để tránh cảnh báo nhầm mẫu quá nhỏ):
   - **`L-Z` (`batch_rule_base` cải tiến):** Trung vị đáy box (`z - h/2`) so với `REF_BASE` **và** độ lệch trung vị giữa đáy box với mặt đất quanh box (`ctx.ground_z(b)`).
   - **`L-SIZE` (`batch_rule_size`):** Trung vị `l, w, h` từng class, tỉ lệ box nằm trong Bảng 4.3 (`SIZES`), và độ lệch so với trung vị các lô còn lại (hoặc kích thước Car điển hình `4.42 × 1.80 × 1.55 m`).
   - **`L-XY` (`batch_rule_xy`):** Độ lệch `(dx, dy)` có hướng giữa tâm box `(box["x"], box["y"])` và tâm cụm điểm LiDAR bên trong box (`ctx.points_in(box)` với các box có đủ điểm, ví dụ `>= 10` điểm).
   - **`L-YAW` (`batch_rule_yaw`):** Tỉ lệ `Cyclist` quay ngược (lệch yaw > 135°, tính góc vòng tròn trên `2π`) so với `Car` gần nhất trong bán kính `8 m` (`ctx.neighbors(box, 8.0)`). *Lưu ý: đây là dấu hiệu để Vòng 2 mở camera xác nhận.*
   - **Tỉ lệ cảnh báo theo mã `E`:** Thống kê tỉ lệ box dính `E2`, `E3`, `E6` theo từng class/lô để hỗ trợ đọc báo cáo.
2. Chạy script và kiểm tra mốc `script`:
   ```powershell
   python src/batch_checks.py data --out ket-qua/batch_report.json --flags ket-qua/flags.csv
   ```
3. Điền đầy đủ `ket-qua/script_note.md`:
   - Quy tắc đo cả lô nào bắt được gì, ngưỡng bao nhiêu.
   - Cảnh báo nhầm đã phát hiện (lô nào, vì sao).
   - Điểm mù script không bắt được (ví dụ E1 trên Car đơn lẻ, E4 sai class, E5 thiếu box) và cách nhóm bù bằng mở box.
4. Tự soát & push lên nhánh (để cả nhóm dùng kết quả bước vào T4 lúc 15:50):
   ```powershell
   python -m labkit --checkpoint script
   git add src/batch_checks.py ket-qua/batch_report.json ket-qua/flags.csv ket-qua/script_note.md
   git commit -m "feat(p2): implement batch_rule_* and generate initial batch_report"
   git push origin feat/p2-vinh-script-fix
   ```

### T4 · Mở box, sửa hàng loạt & xác minh sau sửa (15:50–16:45)
- **Vòng 1:** Đọc báo cáo `batch_report.json` cho `lo3`.
- **Vòng 2:** Sang máy P1 (giữ `lo1, lo2`), mở tối đa 3 box nếu nghi lỗi cả lô, gửi log `opened=Y` (`reviewer=P2`) cho P3.
- **Vòng 3:** Sang máy P5 (giữ `lo6`), mở lại ≥ 2 box khác sau khi sửa để xác minh, gửi log cho P3.
- **Thực hiện sửa cả lô cho cả nhóm** bằng `scripts/fix_lot.py` (chỉ tạo `ket-qua/lo<n>_fixed.json` cho những lô thật sự sửa; lô giữ nguyên **không** tạo `_fixed.json`):
  ```powershell
  # Xem đầy đủ tham số dịch, xoay, co giãn, giữ đáy, lọc class, xóa box:
  python scripts/fix_lot.py -h

  # Ví dụ sửa độ cao Car của lo3 (thử ra local/ trước, tốt hơn mới ghi vào ket-qua/):
  python scripts/fix_lot.py data/lo3/prelabel.json --out local/lo3_try.json --class Car --dz -0.4
  # Khi đã xác nhận tốt hơn:
  python scripts/fix_lot.py data/lo3/prelabel.json --out ket-qua/lo3_fixed.json --class Car --dz -0.4
  ```
  > *Gợi ý dung sai để đạt điểm tối đa (`RUBRIC.md`):* yaw ±10°, hệ số scale ±0,05, độ cao ±0,1 m, dịch ngang ≤ 0,15 m. Nếu sửa kích thước chiều cao (`--scale-h`) nhớ kiểm tra xem có cần cờ `--keep-base` hay không!
  > Nếu phải chỉnh sửa mã nguồn `scripts/fix_lot.py`, chép bản đã chỉnh sang `src/fix_lot.py` để nộp.
- Để xem bản đã sửa trên CVAT trước khi chốt, tạo 1 task trống cùng `cvat.zip` rồi đẩy bản sửa:
  ```powershell
  python scripts/prelabel.py push ket-qua/lo3_fixed.json --host http://localhost:8080 --user <tai-khoan> --task <task-id-moi>
  ```
- Sau mỗi lần sửa, gửi ngay thông số (`lot, scope, class, param, value, reason, n_boxes, before, after, rechecked`) cho P3 ghi vào `ket-qua/fix_log.csv`.
- **Cuối T4 (trước 16:45):** Chạy lại script trên bản đã sửa để tạo `ket-qua/batch_report_sau_sua.json`, commit và push lên nhánh `feat/p2-vinh-script-fix` (và gửi các file `lo<n>_fixed.json` sang máy chung P1 để P4 rút mẫu QC):
  ```powershell
  python src/batch_checks.py data --fixed ket-qua --out ket-qua/batch_report_sau_sua.json
  git add src ket-qua/batch_report.json ket-qua/batch_report_sau_sua.json ket-qua/flags.csv ket-qua/script_note.md ket-qua/lo*_fixed.json
  git commit -m "feat(p2): add fixed lot files and post-fix batch report"
  git push origin feat/p2-vinh-script-fix
  ```

### T6–T8 (17:10–18:00)
- T6: Chấm các box QC thuộc `lo3` theo danh sách P4 gửi (mở `lo3_fixed.json` hoặc `data/lo3/prelabel.json` lấy `pp_id` tương ứng `frame` + `box_id`, tìm trong CVAT và gửi kết quả cho P4).
- T7–T8: Sau khi P1 đẩy tag `lock-d25`, kéo `origin/main` về nhánh bạn (`git fetch origin && git merge origin/main`), điền hoàn chỉnh `report/team/202603041_TranDinhQuangVinh.md` và push lên `feat/p2-vinh-script-fix`.

---

## Quy tắc Git & Nộp bài an toàn (Bắt buộc đọc kỹ)

1. **Làm việc và push trên nhánh `feat/p2-vinh-script-fix`:**
   ```powershell
   git status
   git add <các-tệp-bạn-phụ-trách>
   git commit -m "feat(p2): <mô tả ngắn gọn việc đã xong>"
   git push origin feat/p2-vinh-script-fix
   ```
2. **Không sửa nhầm tệp của thành viên khác** để tránh merge conflict khi Lead (P1) gộp về `main`.
3. **Sau mốc khóa bài `lock-d25` (17:25) — BẮT BUỘC ĐỒNG BỘ `main` TRƯỚC KHI VIẾT BÁO CÁO CÁ NHÂN:**
   ```powershell
   git fetch origin
   git merge origin/main
   ```
   - Sau `lock-d25`, **chỉ được sửa `report/team/202603041_TranDinhQuangVinh.md`** (và với P5 là `ket-qua/present.pdf`, `report/team/group_report.md`; với P1 là `ket-qua/verdict_revised.json` nếu đổi phán quyết).
   - **Tuyệt đối không sửa lại** `docs/huong-dan/P2_Vinh.md`, `TEAM.md`, `src/*`, `ket-qua/diagnosis.json`, `ket-qua/qc.csv`, `ket-qua/lo*_fixed.json`… sau mốc `lock-d25` vì `labkit --checkpoint submit` sẽ chặn nếu có bất kỳ byte nào đổi ở tệp đã khóa.
4. **Hoàn thiện báo cáo cá nhân & 3 câu Exit Ticket** trong `report/team/202603041_TranDinhQuangVinh.md`, push lên `feat/p2-vinh-script-fix` để Lead (P1) merge và gắn tag `submit-d25`.
5. **Tự nộp bài trên LMS:** Mỗi cá nhân tự nộp URL fork public `https://github.com/NEITP/K5-L2-Day25-NhomABCDE-Batch-Audit-Student` lên LMS đúng hạn (mặc định **11:59 GMT+7 ngày hôm sau** nếu học ca chiều).

### Tra cứu nhanh mã lỗi khi soi CVAT
- **Lỗi từng box (`E1`–`E8`):** `E1` ngược hướng (>90°) · `E2` đáy lệch mặt đất >0,3 m · `E3` kích thước lệch >15% / ngoài Bảng 4.3 · `E4` sai class · `E5` thiếu box · `E6` box ma · `E7` tâm lệch >0,3 m · `E8` sai occluded. Mức: `nang` / `chinh` / `nhe`.
- **Lỗi cả lô (`L-*`):** `L-YAW` (ngược hướng) · `L-SIZE` (sai kích thước) · `L-Z` (sai độ cao) · `L-XY` (lệch vị trí mặt bằng) · `L-OTHER` · `L-NONE`.
- **Nguyên nhân gốc (`root_cause`):** chỉ dùng 1 trong 4 từ: `nhãn`, `model`, `cảm biến`, `quy trình`.
