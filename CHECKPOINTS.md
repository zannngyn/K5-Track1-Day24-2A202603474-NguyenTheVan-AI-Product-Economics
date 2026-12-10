# Các chặng và điểm tự kiểm · Ngày 24

Mỗi chặng có một điểm kiểm tra, phần lớn nằm ngay trong file Excel (ô "Đạt / Xem lại / Chưa điền"). Chưa qua thì ghi lại chỗ vướng và làm tiếp. Script chỉ dùng thư viện chuẩn Python 3.9+; trên Windows dùng `py` thay `python3` và chạy `$env:PYTHONUTF8 = "1"` trước. **Script đọc số lúc bạn lưu file lần cuối:** sửa xong thì lưu rồi mới chạy.

| Giờ | Chặng | Ra được | Điểm kiểm tra |
|---|---|---|---|
| Trước buổi | Chuẩn bị | Repo đã tạo và clone; nhóm chốt sản phẩm hoặc đề; đọc slide 62–74 (phần "Tự đọc") | `python3 check_setup.py` in `Sẵn sàng` |
| 0:00–0:10 | [NV0 · Đầu vào](docs/01-overview.md#nhiệm-vụ-0--gom-đầu-vào) | README mục 1; sheet `0_Đầu vào` | B5:B10 đều là `Có` hoặc `Chưa`; dòng `Có` có tên file hoặc link ở cột E |
| 0:10–0:52 | [Phần A · Ba báo cáo](docs/03-phan-a-tai-chinh.md) | Sheet `A_Tài chính căn bản` | Cột G dòng 23–72 báo `Đạt`; câu 1–3 có câu trả lời |
| 1:07–1:25 | [NV1 · Chi phí mỗi việc](docs/04-nhiem-vu-1-chi-phi.md) | Sheet 1 đủ dòng 5–18, nguồn dòng 6–18 | B24 > 0; đọc được B24, B25, B26; B25 ≥ 30% hoặc đã biết vì sao |
| 1:25–1:45 | [NV2 · Định giá](docs/05-nhiem-vu-2-dinh-gia.md) | Sheet 2 đủ dòng 5–16, 26–27 | B18 `Đạt`; B19 `Đạt` hoặc ghi lý do (tính theo người dùng, không thu phí vượt: bỏ qua B19); đọc được dòng 29–32 |
| 1:45–2:17 | [NV3 · Ba kịch bản](docs/06-nhiem-vu-3-kich-ban.md) | Sheet 3 đủ C7:C13 và nguồn F7:F13 | Sheet 3 B21, B22 `Đạt`; sheet 4 dòng 13 hết `Chưa điền`; sheet 5 B66 ra tên biến |
| 2:32–3:00 | [NV4 · Quyết định](docs/07-nhiem-vu-4-quyet-dinh.md) | Sheet 7 đủ 5 câu (A15, A18, A21, A24, A27) | Câu 1 mở bằng Làm / Thử nghiệm nhỏ / Dừng; câu 4 đủ NẾU – TRONG – THÌ – KHÔNG THÌ; **commit và push bản Excel** |
| 3:00–3:12 | [NV5 · 3 slide](docs/08-nhiem-vu-5-trinh-bay-va-nop.md) | `slide-trinh-bay.md` | Câu đầu Slide 1 có quyết định, giá, lý do; tập nói dưới 3 phút |
| 3:12–3:55 | Trình bày | Nhóm trình bày, nhóm kế tiếp phản biện | Trả lời câu hỏi bằng con số trong file |
| Sau buổi | Hoàn thiện, nộp | Phần còn dở; `AI_SUPPORT_LOG.md` | `python3 scripts/kiem_nop_bai.py` in `Sẵn sàng nộp` (không dùng Python: tự soát 8 câu cuối [RUBRIC](RUBRIC.md#tự-soi-trước-khi-nộp)) |

`tom_tat.py` in ra các con số chính của file: chi phí mỗi việc, biên lợi nhuận, LTV ÷ CAC, NPV ba kịch bản, tháng hết tiền, bảng độ nhạy, mức cảnh báo dòng 72–77. Dùng nó khi viết sheet 7 và slide, và để so số với bạn cùng nhóm. Script chỉ đọc, không sửa file.

`kiem_nop_bai.py` chỉ kiểm **hình thức**: đủ ô, đủ nguồn, ô số không bị hiểu thành chữ, ô công thức không bị gõ đè, ô tự kiểm của file, câu 1 mở bằng quyết định, câu 4 có đủ 4 từ khoá theo thứ tự (không chấm nội dung từng phần), số trên Slide 2 khớp file. Dòng `✗` là lỗi phải sửa; dòng `!` là dấu hiệu dễ mất điểm, đọc lại rồi tự quyết; dòng `✓` chỉ nói phần đó đã điền đủ, không nói đã đạt. Script không biết số có thật hay giả định có hợp lý. Phần đó bạn tự kiểm, bàn với nhóm, và TA chấm.
