# Nhiệm vụ 4 · Quyết định và luật xử lý

2:32–3:00 (nghe 5 phút, làm 23 phút) · Sheet `7_Quyết định` (dự án nội bộ: thêm `6_Hiệu quả nội bộ`) · **Cuối nhiệm vụ: commit và push bản Excel**

"Dừng" là kết luận hợp lệ nếu bảo vệ được bằng số.

## Dự án nội bộ (sản phẩm phục vụ chính công ty)

Vẫn làm đủ sheet 1–5 (coi các phòng ban là khách), rồi làm thêm sheet 6: điền **B5:D12** và nguồn ở cột F (số người dùng, giờ tiết kiệm, tỷ lệ người dùng thật, giá 1 giờ công, giá trị khác, chi phí xây dựng, đào tạo, vận hành), đọc **dòng 16–22**. Chỉ quy giờ tiết kiệm thành tiền khi giờ đó được dùng vào việc khác hoặc giúp giảm tuyển. Sản phẩm bán ra ngoài và ba đề giả định bỏ qua sheet 6.

## Soát dòng 5–12

Đọc cột C. Nhập sai thì sửa. "Xem lại" hay "Cần kế hoạch cắt giảm" phản ánh đúng mô hình thì **giữ và giải thích** trong 5 câu dưới, không sửa giả định cho ô chuyển "Đạt".

## Năm câu quyết định

Viết vào ô vàng dưới từng câu hỏi: **A15, A18, A21, A24, A27**. Mỗi câu 1–3 câu văn, cả phần khoảng **200 chữ**. **Tự viết bằng lời của bạn**, kể cả khi nhóm đã thống nhất quyết định.

| Câu | Ô | Cần có |
|---|---|---|
| 1 · Quyết định | A15 | Mở bằng **Làm / Thử nghiệm nhỏ / Dừng**, lý do bằng số của cả cơ sở và xấu. Thử nghiệm nhỏ: quy mô, thời hạn, điều kiện mở rộng. Xấu hết tiền trước tháng 12: cắt khoản nào, khi nào |
| 2 · Giá | A18 | Giá bán, cách tính tiền; vì sao khách chấp nhận (dẫn ba phép thử ở NV2) |
| 3 · Biến nguy hiểm nhất | A21 | Biến ở sheet 5, B66, NPV giảm bao nhiêu; theo dõi thế nào, ai theo dõi |
| 4 · Luật xử lý | A24 | NẾU – TRONG – THÌ – KHÔNG THÌ (khuôn dưới) |
| 5 · Mức cảnh báo | A27 | Các mức tự tính (sheet 5, dòng 72–77) đã đưa vào bảng theo dõi chỉ số thế nào. Chưa có bảng: chép các mức, ghi mức nào là "nguy", ai theo dõi |

| Quyết định | Khi nào |
|---|---|
| **Làm** | Cả cơ sở và xấu đều chịu được; đủ tiền và người |
| **Thử nghiệm nhỏ** | Cơ sở tốt, xấu rủi ro; thử để đo giả định trước khi mở rộng |
| **Dừng** | Lỗ trên từng khách hoặc không hoàn vốn; chỉ rõ biến làm quyết định này hợp lý |

Làm đề giả định: lồng câu trả lời cho **3 câu hỏi riêng của đề** vào 5 câu này và vào slide.

## Luật xử lý

```text
NẾU [chỉ số vượt mức nào, bằng số]
TRONG [bao lâu, trên bao nhiêu khách]
THÌ [việc cụ thể, bắt đầu bằng động từ]
KHÔNG THÌ [việc cấm làm, để chặn phản xạ sai]
```

**KHÔNG THÌ là việc cấm làm**, không phải nhánh "ngược lại".

| Viết chưa tốt | Viết tốt (ví dụ của bản mẫu) |
|---|---|
| "Nếu không hiệu quả thì sẽ xem xét lại." Không có thời điểm, không có con số | "NẾU doanh thu bình quân dưới 951 nghìn/cửa hàng, TRONG 2 tháng liên tiếp trên ít nhất 20 cửa hàng, THÌ dừng mở rộng, thiết kế lại gói giá. KHÔNG THÌ không giảm giá gói cơ bản để kéo thêm khách." |

Ngưỡng trong luật nên lấy từ **mức cảnh báo tự tính** của bạn (sheet 5, dòng 72–77), không lấy số của bản mẫu. Không viết "theo dõi thêm" hay "tối ưu chi phí": phải biết lúc nào, ai, làm việc gì.

**Xong khi:** 5 câu khớp số trong file; câu 1 có quyết định; câu 4 đủ bốn phần; câu 5 có các mức tự tính.

**Phản biện bằng AI (trước khi lưu):**

```text
Năm câu quyết định của tôi: [dán]. Số chính ở sheet 7 dòng 5–12: [dán].
Nêu tối đa 3 chỗ quyết định chưa khớp số hoặc luật chưa đủ
NẾU – TRONG – THÌ – KHÔNG THÌ. Đừng đổi quyết định hay bịa nguồn thay tôi.
```

## Lưu và commit (trước mốc 3:00)

Lưu file Excel, đóng file, rồi commit và push. Trên máy:

```bash
git add ngay-24/CS9_Workshop.xlsx
git commit -m "Lab 24: NV0-4"
git push
```

Làm bằng Google Sheets hoặc trên web: tải `.xlsx` về, đổi tên `CS9_Workshop.xlsx`, rồi **Add file → Upload files** vào thư mục `ngay-24/` trên GitHub. Mở repo trên GitHub, thấy commit mới là xong.
