# Hướng dẫn hoàn thành Day 25 · P5 (Phùng Danh Khoa)

- **MSSV (theo `TEAM.md`):** `202603206`
- **Mã vai ghi trong mọi nhật ký:** `P5`
- **Nhóm / Lớp:** `NhomABCDE` · `K5-L2`
- **Nhánh Git phụ trách:** `feat/p5-khoa-slide-report`
- **Task CVAT trên máy bạn:** `lo6`
- **Vòng T4 của bạn:** Vòng 1 (`lo6`) → Vòng 2 (`lo5`) → Vòng 3 (`lo4`)

---

## Bước 0 · Chuẩn bị môi trường & mở gói 6 lô (`d25-lots.enc`)

### 0.1. Clone repo và chuyển đúng nhánh (làm trước giờ lab)

```powershell
git clone https://github.com/NEITP/K5-L2-Day25-NhomABCDE-Batch-Audit-Student.git
cd K5-L2-Day25-NhomABCDE-Batch-Audit-Student
git checkout feat/p5-khoa-slide-report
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
python check_setup.py --data data --lots lo6 --cvat-url http://localhost:8080
```

3. Tạo task CVAT 3D và tự động đẩy pre-label cho đúng lô bạn phụ trách:

```powershell
python scripts/prelabel.py create --group NhomABCDE --lot 6 --host http://localhost:8080 --user <tai-khoan-cvat>
```

*(Nhập mật khẩu CVAT khi script hỏi hoặc đặt biến môi trường `CVAT_PASSWORD`. Nếu bị gián đoạn cứ chạy lại đúng lệnh trên — script tự dùng lại task cùng tên và không ghi đè annotation đã có.)*

---

## Lộ trình thực hiện theo từng chặng (Vai trò P5 · Điều phối giờ, Soát hồ sơ & Slide)

### T0–T6 (14:00–17:25) · Canh giờ, đổi vòng & soát checkpoint
1. Mở đồng hồ buổi lab tại `docs/lab/timer-lab-25.html` trên trình duyệt và nhắc nhóm trước mỗi mốc 5 phút:
   - **14:40** xong T1 (`prelabel_report.md`)
   - **15:00** **HẠN CỨNG** push `ket-qua/audit_plan.md` lên `main`
   - **15:50** xong T3 (`batch_checks.py`, `batch_report.json`, `script_note.md`)
   - **16:45** xong T4 (3 vòng đổi máy: ~15–18 phút/vòng; hoàn tất `audit_log.csv`, `fix_log.csv`, `lo*_fixed.json`, `batch_report_sau_sua.json`)
   - **17:10** xong T5 (`model_defect_report.md` + ≥ 3 phiếu `TK-*.md`)
   - **17:25** **HẠN CỨNG** tag `lock-d25` trên `main`
2. **Tham gia 3 vòng T4:**
   - **Vòng 1:** Đọc báo cáo script cho `lo6`.
   - **Vòng 2:** Sang máy P4 (giữ `lo5`), mở tối đa 3 box nếu nghi lỗi cả lô, báo tham số sửa cho P2 và gửi dòng log `opened=Y` (`reviewer=P5`) cho P3.
   - **Vòng 3:** Sang máy P3 (giữ `lo4`), mở lại ≥ 2 box khác sau khi sửa để xác minh, gửi dòng log cho P3.
3. **Hỗ trợ T5 & T6:**
   - Phụ P3 soạn nội dung 1–2 phiếu lỗi `TK-*.md` (gửi text cho P3 commit để tránh conflict).
   - Chấm các box QC thuộc `lo6` theo danh sách P4 gửi rồi trả kết quả cho P4.
   - Nhắc mọi người soát tệp trước khi merge (không có file rác/ảnh/data trong `git status`).
4. **Chuẩn bị sẵn dàn ý 5 slide** từ 16:45 để kịp chốt ngay sau T7.

### T7–T8 · Hoàn thiện Slide `present.pdf` & Báo cáo nhóm `group_report.md` (17:25–18:00)
1. **Ngay sau khi P1 đẩy tag `lock-d25`**, đồng bộ `main` vào nhánh bạn trước khi sửa:
   ```powershell
   git fetch origin
   git merge origin/main
   ```
2. **T7 (17:25–17:40):** Khi Coach công bố đáp án thật của 6 lô, nhóm có **1 phút** tổng hợp **"điều tôi bỏ sót"** và 1 quyết định mỗi thành viên đã đổi sau khi mở box → đưa ngay vào **Slide 4**.
3. Xuất `ket-qua/present.pdf` đúng **5 slide** theo khuôn `ngay-25/lab-25.md`:
   - **Slide 1:** Lô hỏng và số liệu (mã `L-*`, thông số đo trước/sau sửa).
   - **Slide 2:** Ngân sách đã dùng (số `opened=Y` / 40 theo lô và theo vòng, trích từ `audit_report.py`).
   - **Slide 3:** Script `batch_checks.py` cảnh báo đúng và nhầm/bỏ sót chỗ nào.
   - **Slide 4:** Quyết định 6 lô, nguyên nhân gốc, **"điều tôi bỏ sót"**, quyết định đã đổi của từng thành viên, số liệu giải thích vì sao giữ hoặc đổi sau phản biện.
   - **Slide 5:** Một bài học cốt lõi về việc tin kết quả của model pre-label.
   > **QUY ĐỊNH BẮT BUỘC:** `present.pdf` **chỉ dùng bảng, biểu đồ, sơ đồ**. **Tuyệt đối không chèn** ảnh camera VF, ảnh chụp màn hình CVAT hay ảnh BEV (muốn minh họa khi thuyết trình thì mở trực tiếp CVAT trên máy).
4. Hoàn thiện `report/team/group_report.md` (bảng tổng hợp 6 batch, ngân sách, hiệu quả script, kết luận sau phản biện và điều nhóm bỏ sót).
5. Hoàn thiện báo cáo cá nhân `report/team/202603206_PhungDanhKhoa.md` (Phiếu cá nhân + 3 câu Exit Ticket).
6. Commit và push lên `feat/p5-khoa-slide-report` để P1 merge và gắn tag `submit-d25`:
   ```powershell
   git add ket-qua/present.pdf report/team/group_report.md report/team/202603206_PhungDanhKhoa.md
   git commit -m "feat(p5): add 5-slide presentation, group report and personal report"
   git push origin feat/p5-khoa-slide-report
   ```

---

## Quy tắc Git & Nộp bài an toàn (Bắt buộc đọc kỹ)

1. **Làm việc và push trên nhánh `feat/p5-khoa-slide-report`:**
   ```powershell
   git status
   git add <các-tệp-bạn-phụ-trách>
   git commit -m "feat(p5): <mô tả ngắn gọn việc đã xong>"
   git push origin feat/p5-khoa-slide-report
   ```
2. **Không sửa nhầm tệp của thành viên khác** để tránh merge conflict khi Lead (P1) gộp về `main`.
3. **Sau mốc khóa bài `lock-d25` (17:25) — BẮT BUỘC ĐỒNG BỘ `main` TRƯỚC KHI VIẾT BÁO CÁO CÁ NHÂN:**
   ```powershell
   git fetch origin
   git merge origin/main
   ```
   - Sau `lock-d25`, **chỉ được sửa `report/team/202603206_PhungDanhKhoa.md`** (và với P5 là `ket-qua/present.pdf`, `report/team/group_report.md`; với P1 là `ket-qua/verdict_revised.json` nếu đổi phán quyết).
   - **Tuyệt đối không sửa lại** `docs/huong-dan/P5_Khoa.md`, `TEAM.md`, `src/*`, `ket-qua/diagnosis.json`, `ket-qua/qc.csv`, `ket-qua/lo*_fixed.json`… sau mốc `lock-d25` vì `labkit --checkpoint submit` sẽ chặn nếu có bất kỳ byte nào đổi ở tệp đã khóa.
4. **Hoàn thiện báo cáo cá nhân & 3 câu Exit Ticket** trong `report/team/202603206_PhungDanhKhoa.md`, push lên `feat/p5-khoa-slide-report` để Lead (P1) merge và gắn tag `submit-d25`.
5. **Tự nộp bài trên LMS:** Mỗi cá nhân tự nộp URL fork public `https://github.com/NEITP/K5-L2-Day25-NhomABCDE-Batch-Audit-Student` lên LMS đúng hạn (mặc định **11:59 GMT+7 ngày hôm sau** nếu học ca chiều).

### Tra cứu nhanh mã lỗi khi soi CVAT
- **Lỗi từng box (`E1`–`E8`):** `E1` ngược hướng (>90°) · `E2` đáy lệch mặt đất >0,3 m · `E3` kích thước lệch >15% / ngoài Bảng 4.3 · `E4` sai class · `E5` thiếu box · `E6` box ma · `E7` tâm lệch >0,3 m · `E8` sai occluded. Mức: `nang` / `chinh` / `nhe`.
- **Lỗi cả lô (`L-*`):** `L-YAW` (ngược hướng) · `L-SIZE` (sai kích thước) · `L-Z` (sai độ cao) · `L-XY` (lệch vị trí mặt bằng) · `L-OTHER` · `L-NONE`.
- **Nguyên nhân gốc (`root_cause`):** chỉ dùng 1 trong 4 từ: `nhãn`, `model`, `cảm biến`, `quy trình`.
