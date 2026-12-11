# Hướng dẫn hoàn thành Day 25 · P3 (Trần Phạm Hoàng Phong)

- **MSSV (theo `TEAM.md`):** `202603198`
- **Mã vai ghi trong mọi nhật ký:** `P3`
- **Nhóm / Lớp:** `NhomABCDE` · `K5-L2`
- **Nhánh Git phụ trách:** `feat/p3-phong-audit-tickets`
- **Task CVAT trên máy bạn:** `lo4`
- **Vòng T4 của bạn:** Vòng 1 (`lo4`) → Vòng 2 (`lo3`) → Vòng 3 (`lo1, lo2`)

---

## Bước 0 · Chuẩn bị môi trường & mở gói 6 lô (`d25-lots.enc`)

### 0.1. Clone repo và chuyển đúng nhánh (làm trước giờ lab)

```powershell
git clone https://github.com/NEITP/K5-L2-Day25-NhomABCDE-Batch-Audit-Student.git
cd K5-L2-Day25-NhomABCDE-Batch-Audit-Student
git checkout feat/p3-phong-audit-tickets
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
python check_setup.py --data data --lots lo4 --cvat-url http://localhost:8080
```

3. Tạo task CVAT 3D và tự động đẩy pre-label cho đúng lô bạn phụ trách:

```powershell
python scripts/prelabel.py create --group NhomABCDE --lot 4 --host http://localhost:8080 --user <tai-khoan-cvat>
```

*(Nhập mật khẩu CVAT khi script hỏi hoặc đặt biến môi trường `CVAT_PASSWORD`. Nếu bị gián đoạn cứ chạy lại đúng lệnh trên — script tự dùng lại task cùng tên và không ghi đè annotation đã có.)*

---

## Lộ trình thực hiện theo từng chặng (Vai trò P3 · Nhật ký, Ngân sách & Báo cáo lỗi Model)

### T1–T3 (14:10–15:50) · Giữ kỷ luật ngân sách 40 lượt soi
- Nếu trong T1 có ai mở box thuộc 6 lô `lo1`–`lo6`, ghi ngay vào `ket-qua/audit_log.csv` (`opened=Y`, `reviewer=P1..P5`).
- Thống nhất với cả nhóm kênh gom log (ví dụ nhắn nhanh từng dòng cho bạn) để **chỉ một mình bạn sửa `ket-qua/audit_log.csv` và `ket-qua/fix_log.csv`** trên nhánh `feat/p3-phong-audit-tickets` → tránh 100% merge conflict.

### T4 · Quản lý `audit_log.csv` & `fix_log.csv` + Tham gia 3 vòng (15:50–16:45)
- **Vòng 1:** Đọc báo cáo script cho `lo4`.
- **Vòng 2:** Sang máy P2 (giữ `lo3`), mở tối đa 3 box nếu nghi lỗi cả lô, đề xuất phép sửa cho P2.
- **Vòng 3:** Sang máy P1 (giữ `lo1, lo2`), mở ≥ 2 box khác sau khi sửa để xác minh.
- **Quy cách ghi `ket-qua/audit_log.csv`:**
  - Cột bắt buộc: `lot,frame,box_id,class,pass,reviewer,opened,code,level,scope,fixed,note`.
  - `opened` chỉ nhận `Y` hoặc `N`. Mọi dòng `opened=Y` bắt buộc có `reviewer` là mã vai `P1`–`P5` (**không ghi tên thật**).
  - `code` chỉ nhận rỗng, `OK`, hoặc `E1`–`E8`. `level`: `nang`, `chinh`, `nhe`.
  - Theo dõi ngân sách liên tục bằng lệnh (tổng `opened` **bắt buộc ≤ 40**, vượt mỗi 5 lượt bị trừ 1 điểm):
    ```powershell
    python scripts/audit_report.py ket-qua/audit_log.csv
    ```
    > **Không dùng `--json ket-qua/audit_summary.json` rồi commit**, vì `audit_summary.json` không thuộc danh sách tệp cho phép của `labkit`. Nếu cần lưu nháp, xuất ra `local/audit_summary.json`.
- **Quy cách ghi `ket-qua/fix_log.csv`:**
  - Mỗi phép sửa P2 chạy trên `fix_lot.py` (hoặc sửa tay CVAT) phải có 1 dòng đủ các cột: `lot,scope,class,param,value,reason,n_boxes,before,after,rechecked`.
  - Mục `before`/`after` phải có con số cụ thể (ví dụ `median_base -1.32 -> -1.73`), `rechecked` ghi các `frame:box_id` đã mở lại ở Vòng 3 để xác minh.

### T5 · Báo cáo lỗi model & ≥ 3 Phiếu lỗi (16:45–17:10) → `model_defect_report.md`, `tickets/TK-*.md`
1. Hoàn thiện `ket-qua/model_defect_report.md` (13 điểm trong Rubric):
   - **Tóm tắt (3–5 câu):** lô nào hỏng, kiểu `L-*`, mức độ, đã sửa gì.
   - **Bảng `class × khoảng cách (<15 m, 15–30 m, 30–50 m) × lô`:** phải có số liệu cụ thể và ghi rõ nguồn số (`flags.csv`, `audit_log.csv`, `batch_report.json`).
   - **Nguyên nhân gốc từng lô:** chọn đúng 1 trong `nhãn` / `model` / `cảm biến` / `quy trình` kèm bằng chứng số.
   - **So với Day 24:** đối chiếu rõ **ít nhất 2 điểm yếu của nhóm ở Day 24** với lỗi model gặp hôm nay.
   - **Mục Chưa xem:** trung thực ghi những class/khoảng cách/lô chưa kiểm và lý do.
2. Hoàn thiện tối thiểu **3 phiếu lỗi** trong `ket-qua/tickets/TK-1.md`, `TK-2.md`, `TK-3.md` (có thể thêm `TK-4.md` nếu cần; nhờ P5 phụ 1–2 phiếu nếu gấp):
   - Mỗi phiếu 1 vấn đề cụ thể (lỗi hệ thống của model hoặc lỗi lẻ lặp lại như box ma / thiếu box / lệch kích thước ở xa).
   - Đủ mọi trường theo mẫu: `Mã`, `Batch`, `Mức`, `Trạng thái`, `Kiểu`, `Hiện tượng` (có số), `Bằng chứng` (dẫn dòng `audit_log.csv` / `batch_report.json` / mô tả camera bằng chữ — **không đính kèm ảnh**), `Ví dụ` (đúng `frame` + `box_id` để Coach mở lại kiểm tra khớp!), `Tác động`, `Đề nghị`, `Đã làm`.
3. Kiểm tra & push lên nhánh trước 17:15 để P1 kịp merge trước `lock-d25`:
   ```powershell
   python scripts/audit_report.py ket-qua/audit_log.csv
   git add ket-qua/audit_log.csv ket-qua/fix_log.csv ket-qua/model_defect_report.md ket-qua/tickets
   git commit -m "feat(p3): finalize audit/fix logs, model defect report and tickets"
   git push origin feat/p3-phong-audit-tickets
   ```

### T6–T8 (17:10–18:00)
- T6: Chấm các box QC thuộc `lo4` theo danh sách P4 gửi rồi trả kết quả cho P4.
- T7–T8: Sau khi P1 đẩy tag `lock-d25`, kéo `origin/main` về nhánh bạn (`git fetch origin && git merge origin/main`), điền hoàn chỉnh `report/team/202603198_TranPhamHoangPhong.md` và push lên `feat/p3-phong-audit-tickets`.

---

## Quy tắc Git & Nộp bài an toàn (Bắt buộc đọc kỹ)

1. **Làm việc và push trên nhánh `feat/p3-phong-audit-tickets`:**
   ```powershell
   git status
   git add <các-tệp-bạn-phụ-trách>
   git commit -m "feat(p3): <mô tả ngắn gọn việc đã xong>"
   git push origin feat/p3-phong-audit-tickets
   ```
2. **Không sửa nhầm tệp của thành viên khác** để tránh merge conflict khi Lead (P1) gộp về `main`.
3. **Sau mốc khóa bài `lock-d25` (17:25) — BẮT BUỘC ĐỒNG BỘ `main` TRƯỚC KHI VIẾT BÁO CÁO CÁ NHÂN:**
   ```powershell
   git fetch origin
   git merge origin/main
   ```
   - Sau `lock-d25`, **chỉ được sửa `report/team/202603198_TranPhamHoangPhong.md`** (và với P5 là `ket-qua/present.pdf`, `report/team/group_report.md`; với P1 là `ket-qua/verdict_revised.json` nếu đổi phán quyết).
   - **Tuyệt đối không sửa lại** `docs/huong-dan/P3_Phong.md`, `TEAM.md`, `src/*`, `ket-qua/diagnosis.json`, `ket-qua/qc.csv`, `ket-qua/lo*_fixed.json`… sau mốc `lock-d25` vì `labkit --checkpoint submit` sẽ chặn nếu có bất kỳ byte nào đổi ở tệp đã khóa.
4. **Hoàn thiện báo cáo cá nhân & 3 câu Exit Ticket** trong `report/team/202603198_TranPhamHoangPhong.md`, push lên `feat/p3-phong-audit-tickets` để Lead (P1) merge và gắn tag `submit-d25`.
5. **Tự nộp bài trên LMS:** Mỗi cá nhân tự nộp URL fork public `https://github.com/NEITP/K5-L2-Day25-NhomABCDE-Batch-Audit-Student` lên LMS đúng hạn (mặc định **11:59 GMT+7 ngày hôm sau** nếu học ca chiều).

### Tra cứu nhanh mã lỗi khi soi CVAT
- **Lỗi từng box (`E1`–`E8`):** `E1` ngược hướng (>90°) · `E2` đáy lệch mặt đất >0,3 m · `E3` kích thước lệch >15% / ngoài Bảng 4.3 · `E4` sai class · `E5` thiếu box · `E6` box ma · `E7` tâm lệch >0,3 m · `E8` sai occluded. Mức: `nang` / `chinh` / `nhe`.
- **Lỗi cả lô (`L-*`):** `L-YAW` (ngược hướng) · `L-SIZE` (sai kích thước) · `L-Z` (sai độ cao) · `L-XY` (lệch vị trí mặt bằng) · `L-OTHER` · `L-NONE`.
- **Nguyên nhân gốc (`root_cause`):** chỉ dùng 1 trong 4 từ: `nhãn`, `model`, `cảm biến`, `quy trình`.
