# Nộp bài · Ngày 24

**Bàn luận theo nhóm, mỗi người nộp bài riêng.** Mỗi người một repo, tự điền file Excel và các file `.md`, tự nộp link trên LMS. TA chấm từng người.

1. Từ repo lớp [VinUni-AI20k/K5-Track1-Day24-AI-Product-Economics](https://github.com/VinUni-AI20k/K5-Track1-Day24-AI-Product-Economics), chọn **Use this template → Create a new repository**. Tạo repo **Public** tên `K5-Track1-Day24-MaHocVien-HoVaTen-AI-Product-Economics` (thêm tên lab vào cuối), viết không dấu, không cách; ví dụ `K5-Track1-Day24-2501234-NguyenVanAn-AI-Product-Economics`. Không có nút template thì tạo repo riêng rồi sao chép nội dung repo lớp. Clone về máy và chạy `python3 check_setup.py` (Windows: `py check_setup.py`).
2. Làm trên nhánh `main` của repo bạn. Không mở pull request vào repo đề bài.
3. **Làm file Excel** bằng một trong ba cách. Cách nào cũng phải giữ **đúng tên và chỗ** `ngay-24/CS9_Workshop.xlsx`.

| Cách | Mở | Lưu lại vào repo |
|---|---|---|
| Excel (Windows, Mac) | Mở thẳng file trong thư mục repo | **Ctrl/Cmd + S**, giữ dạng `.xlsx` |
| LibreOffice | Mở thẳng file | Lưu, chọn **Keep current format** (giữ `.xlsx`) |
| Google Sheets | Tải file lên Drive, mở bằng Google Sheets. Trước khi gõ: **Tệp → Cài đặt → Ngôn ngữ** = Việt Nam (gõ `0,4`) hoặc Hoa Kỳ (gõ `0.4`) | **Tệp → Tải xuống → Microsoft Excel (.xlsx)**, đổi tên thành `CS9_Workshop.xlsx`, chép đè vào `ngay-24/` (hoặc **Add file → Upload files** trên GitHub) |
| Mac không có Excel | Dùng Google Sheets hoặc LibreOffice. **Đừng mở bằng Numbers** (bấm đúp file `.xlsx` trên Mac thường mở Numbers): chuột phải → **Open With** | như dòng tương ứng |

   Google Sheets và LibreOffice có thể không khoá ô xanh: **đừng gõ vào ô xanh**, kể cả khi phần mềm cho gõ. Không nộp file Numbers, PDF, ảnh chụp hay link Google Sheets thay cho file `.xlsx`. Đóng Excel trước khi commit để không đẩy nhầm file khoá `~$CS9_Workshop.xlsx`.
4. **Trên lớp:** nhóm ngồi cùng nhau bàn từng nhiệm vụ, nhưng mỗi người điền file của mình. Được dùng chung sản phẩm, đề giả định và số liệu đầu vào có nguồn; nguồn / lý do, câu trả lời Phần A, 5 câu quyết định và 3 slide thì tự viết ([chi tiết](RUBRIC.md#bàn-nhóm-nộp-cá-nhân)). Trước giờ trình bày (mốc 3:00), mỗi người **commit và push bản Excel** đang có.
5. **Sau buổi, trước hạn nộp:** hoàn thiện phần còn dở, `slide-trinh-bay.md` và `AI_SUPPORT_LOG.md`. Không chép file của bạn khác.
6. Trước khi đẩy lần cuối: **mở file Excel, lưu lại, đóng**, rồi chạy:

```bash
python3 scripts/tom_tat.py
python3 scripts/kiem_nop_bai.py
```

Windows (PowerShell):

```powershell
$env:PYTHONUTF8 = "1"
py scripts/tom_tat.py
py scripts/kiem_nop_bai.py
```

7. Dán link repo vào bài **Lab Submission** của ngày 24 trên LMS, trước hạn hiển thị trên LMS. TA chấm commit cuối cùng trước hạn đó. Link có dạng `https://github.com/ten-github-cua-ban/K5-Track1-Day24-2501234-NguyenVanAn-AI-Product-Economics`.

| Mốc | Phải có | Chấm |
|---|---|---|
| Mốc 3:00, trước giờ trình bày | Repo của bạn đã có bản Excel làm đến Nhiệm vụ 4 | Giảng viên xem tiến độ, không chấm điểm |
| Trình bày trên lớp | Nhóm trình bày 3 slide, 3 phút; nhóm kế tiếp phản biện 2 phút | [Phần trình bày](RUBRIC.md#trình-bày-trên-lớp-40-điểm-buổi), chấm theo nhóm |
| Hạn nộp trên LMS, repo của bạn | README mục 1; file Excel đủ sheet 0, A, 1–5, 7 (dự án nội bộ: thêm sheet 6); `slide-trinh-bay.md`; `AI_SUPPORT_LOG.md` | [Sản phẩm, 100 điểm](RUBRIC.md#sản-phẩm-cá-nhân-100-điểm-cộng-tối-đa-10-điểm-thưởng), chấm từng người |

## Lối chỉ dùng trình duyệt (không cài gì)

Dùng khi máy không có Git hay Python. Lối này không chạy được script: tự soát các ô "Đạt / Xem lại" trong file và 8 câu cuối [RUBRIC](RUBRIC.md#tự-soi-trước-khi-nộp).

1. Ở repo lớp, bấm **Use this template → Create a new repository**, đặt tên như bước 1, chọn **Public**.
2. Trong repo của bạn, mở thư mục `ngay-24/`, bấm `CS9_Workshop.xlsx`, rồi bấm nút **Download raw file** (mũi tên tải xuống, góc phải).
3. Làm file bằng Excel hoặc Google Sheets như bảng trên. Lưu dạng `.xlsx`, tên đúng `CS9_Workshop.xlsx`.
4. Quay lại repo, **vào thư mục `ngay-24/` trước**, rồi bấm **Add file → Upload files**, kéo file vào, bấm **Commit changes**. Nếu tải lên ở thư mục gốc, repo sẽ có hai file CS9 và TA chấm file trong `ngay-24/`.
5. Sửa `README.md`, `ngay-24/slide-trinh-bay.md`, `ngay-24/AI_SUPPORT_LOG.md` ngay trên web: mở file, bấm biểu tượng **bút chì (Edit)**, sửa, rồi **Commit changes**.
6. Nộp link repo trên LMS như bước 7.

Cấu trúc sau khi làm xong:

```
K5-Track1-Day24-2501234-NguyenVanAn-AI-Product-Economics/
├── README.md                  ← mục 1: họ tên, mã HV, lớp, sản phẩm, nguồn số liệu
└── ngay-24/
    ├── CS9_Workshop.xlsx      ← NV0, Phần A, NV1–4 (sheet 0 đến 7)
    ├── slide-trinh-bay.md     ← NV5: 3 slide của bạn
    └── AI_SUPPORT_LOG.md
```

Mở link repo (và link slide, nếu có) bằng cửa sổ ẩn danh trước khi nộp để chắc chắn giảng viên đọc được. Repo Public: không đưa dữ liệu khách hàng thật, số điện thoại hay thông tin cá nhân của người khác. Mã học viên chỉ ghi của bạn.
