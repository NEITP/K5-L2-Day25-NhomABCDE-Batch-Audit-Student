# Hướng dẫn hoàn thành Day 25 · P1 (Đinh Quốc Tiến (Lead))

- **MSSV (theo `TEAM.md`):** `202603028`
- **Mã vai ghi trong mọi nhật ký:** `P1`
- **Nhóm / Lớp:** `NhomABCDE` · `K5-L2`
- **Nhánh Git phụ trách:** `feat/p1-tien-plan-lead`
- **Task CVAT trên máy bạn:** `Máy chung (giữ đủ 6 lô data/lo1..lo6) + task CVAT lo1, lo2`
- **Vòng T4 của bạn:** Vòng 1 (`lo1, lo2`) → Vòng 2 (`lo6`) → Vòng 3 (`lo5`)

---

## Bước 0 · Chuẩn bị môi trường & mở gói 6 lô (`d25-lots.enc`)

### 0.1. Clone repo và chuyển đúng nhánh (làm trước giờ lab)

```powershell
git clone https://github.com/NEITP/K5-L2-Day25-NhomABCDE-Batch-Audit-Student.git
cd K5-L2-Day25-NhomABCDE-Batch-Audit-Student
git checkout feat/p1-tien-plan-lead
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
python check_setup.py --data data --cvat-url http://localhost:8080
```

3. Tạo task CVAT 3D và tự động đẩy pre-label cho đúng lô bạn phụ trách:

```powershell
python scripts/prelabel.py create --group NhomABCDE --lot 1 --lot 2 --host http://localhost:8080 --user <tai-khoan-cvat>
```

*(Nhập mật khẩu CVAT khi script hỏi hoặc đặt biến môi trường `CVAT_PASSWORD`. Nếu bị gián đoạn cứ chạy lại đúng lệnh trên — script tự dùng lại task cùng tên và không ghi đè annotation đã có.)*

---

## Lộ trình thực hiện theo từng chặng (Vai trò P1 · Lead)

### T1 · Đo mốc đối chiếu Day 24 (14:10–14:40) → `ket-qua/prelabel_report.md`
1. Lấy 1 frame Day 24 của nhóm và file CSV Day 24 v1 mà Coach chỉ định, lưu thành `local/day24_v1.csv` (nếu thiếu thì xin Coach 1 frame có sẵn).
2. Ở repo Day 14, chạy PointPillars ra `day25_t1_pp.json`, chép sang repo này thành `local/t1_pp.json`.
3. Tạo task CVAT 3D chỉ có frame đó (tên file PCD dạng `sSSfII.pcd`), rồi chạy:
   ```powershell
   python scripts/prelabel.py push local/t1_pp.json --host http://localhost:8080 --user <tai-khoan> --task <task-id>
   python scripts/prelabel.py to-csv local/t1_pp.json --out local/t1_pre.csv
   ```
4. Mở CVAT xử lý 10 box đầu theo `pp_id` (giữ/sửa/xóa/thêm), lưu job rồi xuất và tính 3 công sửa:
   ```powershell
   python scripts/quality_3d.py fetch-job --host http://localhost:8080 --user <tai-khoan> --job <job-id> --out local/t1_final.csv
   python scripts/prelabel.py cost local/t1_pre.csv local/t1_final.csv --frame <sSSfII>
   python scripts/prelabel.py cost local/t1_pre.csv local/day24_v1.csv --frame <sSSfII>
   python scripts/prelabel.py cost local/t1_final.csv local/day24_v1.csv --frame <sSSfII>
   ```
5. Chạy thêm `checks.py` Day 24 trên `local/t1_pre.csv`, điền đủ số liệu + 3 box tin / 3 box không tin vào `ket-qua/prelabel_report.md`.

### T2 · Kế hoạch kiểm định & Ngân sách 40 lượt soi (14:40–15:00) → **HẠN PUSH 15:00**
1. Chạy thống kê số frame & box theo class trên máy chung (chưa mở box 6 lô):
   ```powershell
   python check_setup.py --data data --counts
   ```
2. Điền đầy đủ `ket-qua/audit_plan.md`:
   - Ít nhất 3 giả thuyết (H1–H3) có ngưỡng số để bác bỏ được.
   - Bảng thống kê script sẽ tính + ngưỡng cảnh báo (thống nhất với P2).
   - Bảng phân bổ tổng **đúng 40 lượt mở** cho 6 lô (Vòng 2 + Vòng 3 + Dự phòng; tính cả lượt mở ở T1 nếu có đụng 6 lô).
   - Quy tắc dừng & kết luận lỗi hàng loạt.
3. Kiểm tra mốc `plan`, merge `feat/p1-tien-plan-lead` vào `main` và **push `main` lên GitHub trước 15:00**:
   ```powershell
   python -m labkit --checkpoint plan
   git add ket-qua/prelabel_report.md ket-qua/audit_plan.md
   git commit -m "Lock Day 25 audit plan"
   git push origin feat/p1-tien-plan-lead
   git checkout main
   git merge --no-edit feat/p1-tien-plan-lead
   git push origin main
   git checkout feat/p1-tien-plan-lead
   ```
   *(Sau 15:00 nếu đổi kế hoạch, giữ nguyên phần gốc và chỉ thêm dòng `thay đổi <hh:mm>: <gì> vì <lý do>` ở mục 5 của `audit_plan.md`.)*

### T4 · Tham gia 3 vòng kiểm định (15:50–16:45)
- **Vòng 1:** Đọc `batch_report.json` cho `lo1, lo2` → ghi nhận giả thuyết cần mở box.
- **Vòng 2:** Sang máy P5 (giữ `lo6`), mở tối đa 3 box nếu nghi lỗi cả lô, báo tham số sửa cho P2 và gửi dòng log `opened=Y` (với `reviewer=P1`) cho P3 ghi vào `audit_log.csv`.
- **Vòng 3:** Sang máy P4 (giữ `lo5`), mở lại ≥ 2 box khác sau khi sửa để xác minh, gửi dòng log cho P3.
- Ghi lại 1 quyết định bạn đã đổi sau khi mở box (đưa vào Slide 4 và Phiếu cá nhân).

### T6 · Chốt `diagnosis.json`, gộp nhánh & khóa tag `lock-d25` (17:10–17:25)
1. Cùng P4 rà soát bảng quyết định 6 lô (`Release` / `Hold` / `Rework`) **sau khi đã sửa**:
   - Lô đã sửa tốt → `Release` (không chọn `Rework` vì bản gốc từng hỏng).
   - Lô sau sửa còn lỗi cả lô rõ rệt so với các lô khác → `Rework`.
   - Bằng chứng mơ hồ hoặc lô có dưới 8 box hợp lệ → `Hold` (thiếu box QC phải thêm `"qc_shortfall": "..."`).
   - Mọi lô `Hold` hoặc `Rework` **bắt buộc điền `root_cause`** (`nhãn`, `model`, `cảm biến`, hoặc `quy trình`) — thiếu/sai bị trừ nửa điểm quyết định lô đó.
   - `final_file` phải là `"lo<n>_fixed.json"` nếu có tệp sửa trong `ket-qua/`, hoặc `""` nếu giữ pre-label gốc.
2. Cập nhật `ket-qua/diagnosis.json`, commit trên `feat/p1-tien-plan-lead`, rồi chuyển sang `main` merge **đủ cả 5 nhánh** (kể cả P5 để các file hướng dẫn nằm sẵn trong `lock-d25`, tránh lỗi `tệp đã khóa bị đổi` ở `submit-d25`):
   ```powershell
   git checkout main
   git fetch origin
   git merge --no-edit origin/feat/p2-vinh-script-fix
   git merge --no-edit origin/feat/p3-phong-audit-tickets
   git merge --no-edit origin/feat/p4-quy-qc-decision
   git merge --no-edit origin/feat/p5-khoa-slide-report
   git merge --no-edit feat/p1-tien-plan-lead
   ```
3. Kiểm tra và khóa mốc **17:25**:
   ```powershell
   git add TEAM.md src ket-qua
   python -m labkit --checkpoint lock
   git commit -m "Lock Day 25 audit"
   git tag lock-d25
   git push --atomic origin HEAD refs/tags/lock-d25
   ```
   *(Nhắc cả 4 bạn chạy `git fetch origin && git merge origin/main` ngay sau khi đẩy `lock-d25`.)*

### T7–T8 · Phản biện & Khóa nộp cuối `submit-d25` (17:25–18:00)
1. Nếu đổi phán quyết lô nào sau phản biện, tạo `ket-qua/verdict_revised.json` theo mẫu `templates/verdict_revised.example.json` (nhớ ghi `root_cause` nếu phán quyết mới là `Hold`/`Rework`, **không sửa `diagnosis.json`**).
2. Hoàn thiện `report/team/202603028_DinhQuocTien.md` (Phiếu cá nhân + 3 câu Exit Ticket).
3. Merge bản cập nhật cuối từ tất cả 5 nhánh (chỉ chứa `present.pdf`, `verdict_revised.json`, `report/team/*.md`) vào `main`, rồi chạy:
   ```powershell
   git add ket-qua report/team
   python -m labkit --checkpoint submit
   git commit -m "Submit Day 25"
   git tag submit-d25
   git push --atomic origin HEAD refs/tags/submit-d25
   ```

---

## Quy tắc Git & Nộp bài an toàn (Bắt buộc đọc kỹ)

1. **Làm việc và push trên nhánh `feat/p1-tien-plan-lead`:**
   ```powershell
   git status
   git add <các-tệp-bạn-phụ-trách>
   git commit -m "feat(p1): <mô tả ngắn gọn việc đã xong>"
   git push origin feat/p1-tien-plan-lead
   ```
2. **Không sửa nhầm tệp của thành viên khác** để tránh merge conflict khi Lead (P1) gộp về `main`.
3. **Sau mốc khóa bài `lock-d25` (17:25) — BẮT BUỘC ĐỒNG BỘ `main` TRƯỚC KHI VIẾT BÁO CÁO CÁ NHÂN:**
   ```powershell
   git fetch origin
   git merge origin/main
   ```
   - Sau `lock-d25`, **chỉ được sửa `report/team/202603028_DinhQuocTien.md`** (và với P5 là `ket-qua/present.pdf`, `report/team/group_report.md`; với P1 là `ket-qua/verdict_revised.json` nếu đổi phán quyết).
   - **Tuyệt đối không sửa lại** `docs/huong-dan/P1_Tien.md`, `TEAM.md`, `src/*`, `ket-qua/diagnosis.json`, `ket-qua/qc.csv`, `ket-qua/lo*_fixed.json`… sau mốc `lock-d25` vì `labkit --checkpoint submit` sẽ chặn nếu có bất kỳ byte nào đổi ở tệp đã khóa.
4. **Hoàn thiện báo cáo cá nhân & 3 câu Exit Ticket** trong `report/team/202603028_DinhQuocTien.md`, push lên `feat/p1-tien-plan-lead` để Lead (P1) merge và gắn tag `submit-d25`.
5. **Tự nộp bài trên LMS:** Mỗi cá nhân tự nộp URL fork public `https://github.com/NEITP/K5-L2-Day25-NhomABCDE-Batch-Audit-Student` lên LMS đúng hạn (mặc định **11:59 GMT+7 ngày hôm sau** nếu học ca chiều).

### Tra cứu nhanh mã lỗi khi soi CVAT
- **Lỗi từng box (`E1`–`E8`):** `E1` ngược hướng (>90°) · `E2` đáy lệch mặt đất >0,3 m · `E3` kích thước lệch >15% / ngoài Bảng 4.3 · `E4` sai class · `E5` thiếu box · `E6` box ma · `E7` tâm lệch >0,3 m · `E8` sai occluded. Mức: `nang` / `chinh` / `nhe`.
- **Lỗi cả lô (`L-*`):** `L-YAW` (ngược hướng) · `L-SIZE` (sai kích thước) · `L-Z` (sai độ cao) · `L-XY` (lệch vị trí mặt bằng) · `L-OTHER` · `L-NONE`.
- **Nguyên nhân gốc (`root_cause`):** chỉ dùng 1 trong 4 từ: `nhãn`, `model`, `cảm biến`, `quy trình`.
