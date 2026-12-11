# Hướng dẫn hoàn thành Day 25 · P4 (Nguyễn Công Quý)

- **MSSV (theo `TEAM.md`):** `202603149`
- **Mã vai ghi trong mọi nhật ký:** `P4`
- **Nhóm / Lớp:** `NhomABCDE` · `K5-L2`
- **Nhánh Git phụ trách:** `feat/p4-quy-qc-decision`
- **Task CVAT trên máy bạn:** `lo5`
- **Vòng T4 của bạn:** Vòng 1 (`lo5`) → Vòng 2 (`lo4`) → Vòng 3 (`lo3`)

---

## Bước 0 · Chuẩn bị môi trường & mở gói 6 lô (`d25-lots.enc`)

### 0.1. Clone repo và chuyển đúng nhánh (làm trước giờ lab)

```powershell
git clone https://github.com/NEITP/K5-L2-Day25-NhomABCDE-Batch-Audit-Student.git
cd K5-L2-Day25-NhomABCDE-Batch-Audit-Student
git checkout feat/p4-quy-qc-decision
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
python check_setup.py --data data --lots lo5 --cvat-url http://localhost:8080
```

3. Tạo task CVAT 3D và tự động đẩy pre-label cho đúng lô bạn phụ trách:

```powershell
python scripts/prelabel.py create --group NhomABCDE --lot 5 --host http://localhost:8080 --user <tai-khoan-cvat>
```

*(Nhập mật khẩu CVAT khi script hỏi hoặc đặt biến môi trường `CVAT_PASSWORD`. Nếu bị gián đoạn cứ chạy lại đúng lệnh trên — script tự dùng lại task cùng tên và không ghi đè annotation đã có.)*

---

## Lộ trình thực hiện theo từng chặng (Vai trò P4 · QC ≥ 60 box & Quyết định 6 lô)

### T1–T3 (14:10–15:50)
- Nắm chắc bảng chọn quyết định (`Release` / `Hold` / `Rework`) và bảng chấm điểm quyết định trong `README.md` và `RUBRIC.md` để chuẩn bị cho T6.
- Nhắc cả nhóm: QC ở T6 là lượt xem riêng **không tính vào ngân sách 40 lượt soi**.

### T4 · Tham gia 3 vòng kiểm định (15:50–16:45)
- **Vòng 1:** Đọc báo cáo script cho `lo5`.
- **Vòng 2:** Sang máy P3 (giữ `lo4`), mở tối đa 3 box nếu nghi lỗi cả lô, báo tham số sửa cho P2 và gửi dòng log `opened=Y` (`reviewer=P4`) cho P3.
- **Vòng 3:** Sang máy P2 (giữ `lo3`), mở lại ≥ 2 box khác sau khi sửa để xác minh, gửi dòng log cho P3.

### T6 · Rút mẫu QC, tổng hợp `qc.csv` & soạn `decision.md` (17:10–17:25)
1. **Chờ P2 chốt xong toàn bộ các tệp `ket-qua/lo<n>_fixed.json`** (nhận đủ tệp sửa trên máy chung giữ `data/lo1`–`lo6`).
2. Rút mẫu QC bằng đúng mã nhóm `NhomABCDE` làm seed (lệnh tự tạo mới `ket-qua/qc.csv`, ≥ 60 box, ≥ 8 box/lô trong bán kính 50 m):
   ```powershell
   python scripts/qc_sample.py draw data --group NhomABCDE --fixed ket-qua --out ket-qua/qc.csv
   ```
   > **Cảnh báo `lot_sha256`:** Tuyệt đối **không sửa cột `lot_sha256`**. Nếu sau khi rút mẫu mà P2 sửa lại bất kỳ file `lo<n>_fixed.json` nào, phải xóa `ket-qua/qc.csv` (hoặc xuất ra tên khác), chạy lại `draw` và chấm lại lô đó!
3. Chia danh sách trong `ket-qua/qc.csv` cho 5 máy theo từng lô (`lo1, lo2` → P1; `lo3` → P2; `lo4` → P3; `lo5` → P4; `lo6` → P5):
   - Cách tìm đúng box trên CVAT: xem cặp `frame` + `box_id` (ví dụ `p7` là box thứ 7 đếm từ 1 của frame đó trong file JSON cuối của lô), tra `pp_id` trong file JSON cuối rồi tìm đúng box cùng `pp_id` trong CVAT (với lô đã sửa, nhớ mở task CVAT đã đẩy bản `_fixed.json`!).
   - Quy cách điền từng dòng `qc.csv`:
     - `reviewer`: mã vai người chấm (`P1`–`P5`, không ghi tên thật).
     - Box đúng: `code=OK`, để **trống** cột `level`.
     - Box sai: `code` là `E1`–`E8`, `level` là `nang`, `chinh` hoặc `nhe`.
4. Gom đủ ≥ 60 dòng hợp lệ vào `ket-qua/qc.csv` và chạy tổng hợp kiểm tra:
   ```powershell
   python scripts/qc_sample.py summary ket-qua/qc.csv --data data --fixed ket-qua
   ```
   *(Phải đảm bảo không có dòng bị bỏ qua do trống/trùng/sai ID và mỗi lô đạt ≥ 8 box. Nếu lô nào thực tế chỉ có dưới 8 box trong bán kính 50 m → xem hết, chọn **Hold**, và báo P1 ghi `"qc_shortfall"` trong `diagnosis.json`.)*
5. Điền hoàn thiện `ket-qua/decision.md`:
   - **Bắt buộc giữ nguyên chuỗi** `random.seed("NhomABCDE")` (bộ kiểm `labkit` quét đúng regex này).
   - Điền đủ 6 dòng `lo1`–`lo6` với quyết định, mã lỗi hàng loạt, số lỗi `chinh`/`nang` từ `qc_sample.py summary`, nguyên nhân gốc (`nhãn`/`model`/`cảm biến`/`quy trình`) và số liệu dẫn chứng.
   - Ghi rõ luật quyết định nhóm áp dụng ở cuối file.
6. Đối chiếu khớp 100% quyết định & `root_cause` với `ket-qua/diagnosis.json` của P1, rồi commit & push trước **17:20**:
   ```powershell
   git add ket-qua/qc.csv ket-qua/decision.md
   git commit -m "feat(p4): complete QC sample (60+ boxes) and decision.md"
   git push origin feat/p4-quy-qc-decision
   ```

### T7–T8 (17:25–18:00)
- Hỗ trợ nhóm trả lời câu hỏi chất vấn bằng số liệu từ `qc.csv` và `decision.md`.
- Sau khi P1 đẩy tag `lock-d25`, kéo `origin/main` về nhánh bạn (`git fetch origin && git merge origin/main`), điền hoàn chỉnh `report/team/202603149_NguyenCongQuy.md` và push lên `feat/p4-quy-qc-decision`.

---

## Quy tắc Git & Nộp bài an toàn (Bắt buộc đọc kỹ)

1. **Làm việc và push trên nhánh `feat/p4-quy-qc-decision`:**
   ```powershell
   git status
   git add <các-tệp-bạn-phụ-trách>
   git commit -m "feat(p4): <mô tả ngắn gọn việc đã xong>"
   git push origin feat/p4-quy-qc-decision
   ```
2. **Không sửa nhầm tệp của thành viên khác** để tránh merge conflict khi Lead (P1) gộp về `main`.
3. **Sau mốc khóa bài `lock-d25` (17:25) — BẮT BUỘC ĐỒNG BỘ `main` TRƯỚC KHI VIẾT BÁO CÁO CÁ NHÂN:**
   ```powershell
   git fetch origin
   git merge origin/main
   ```
   - Sau `lock-d25`, **chỉ được sửa `report/team/202603149_NguyenCongQuy.md`** (và với P5 là `ket-qua/present.pdf`, `report/team/group_report.md`; với P1 là `ket-qua/verdict_revised.json` nếu đổi phán quyết).
   - **Tuyệt đối không sửa lại** `docs/huong-dan/P4_Quy.md`, `TEAM.md`, `src/*`, `ket-qua/diagnosis.json`, `ket-qua/qc.csv`, `ket-qua/lo*_fixed.json`… sau mốc `lock-d25` vì `labkit --checkpoint submit` sẽ chặn nếu có bất kỳ byte nào đổi ở tệp đã khóa.
4. **Hoàn thiện báo cáo cá nhân & 3 câu Exit Ticket** trong `report/team/202603149_NguyenCongQuy.md`, push lên `feat/p4-quy-qc-decision` để Lead (P1) merge và gắn tag `submit-d25`.
5. **Tự nộp bài trên LMS:** Mỗi cá nhân tự nộp URL fork public `https://github.com/NEITP/K5-L2-Day25-NhomABCDE-Batch-Audit-Student` lên LMS đúng hạn (mặc định **11:59 GMT+7 ngày hôm sau** nếu học ca chiều).

### Tra cứu nhanh mã lỗi khi soi CVAT
- **Lỗi từng box (`E1`–`E8`):** `E1` ngược hướng (>90°) · `E2` đáy lệch mặt đất >0,3 m · `E3` kích thước lệch >15% / ngoài Bảng 4.3 · `E4` sai class · `E5` thiếu box · `E6` box ma · `E7` tâm lệch >0,3 m · `E8` sai occluded. Mức: `nang` / `chinh` / `nhe`.
- **Lỗi cả lô (`L-*`):** `L-YAW` (ngược hướng) · `L-SIZE` (sai kích thước) · `L-Z` (sai độ cao) · `L-XY` (lệch vị trí mặt bằng) · `L-OTHER` · `L-NONE`.
- **Nguyên nhân gốc (`root_cause`):** chỉ dùng 1 trong 4 từ: `nhãn`, `model`, `cảm biến`, `quy trình`.
