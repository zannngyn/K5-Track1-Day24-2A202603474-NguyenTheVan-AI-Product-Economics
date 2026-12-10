# Nhiệm vụ 1 · Chi phí để AI làm xong một việc

1:07–1:25 (nghe 3 phút, làm 15 phút) · Sheet `1_Chi phí mỗi việc`

Tính **chi phí phục vụ một việc** (giá vốn), chưa bàn giá bán. Tiền gọi mô hình chỉ là một phần: ở bản mẫu, tổng khoảng **413 đồng mỗi việc**, trong đó gọi AI chỉ khoảng **73 đồng**.

## Điền giá trị và nguồn cùng lúc

1. **B5:** viết "1 việc" bằng một câu: AI nhận gì, trả gì cho khách. Giữ đúng đơn vị việc này trong cả file.
2. **B6:B18:** giá trị. Có số đo hay bài định giá trước đó thì chép vào rồi soát. Dùng đề giả định thì chép bảng "Sheet 1" của [đề đã chọn](02-ba-de-gia-dinh.md).
3. **D6:D18:** nguồn / lý do cho **từng dòng**. Cột E có gợi ý cách lấy số.

| Dòng | Nhập | Đơn vị |
|---|---|---|
| 6–8 | Số lần gọi mô hình cho 1 việc; token vào và ra **mỗi lần gọi** | lần; token |
| 9–10 | Giá token vào, ra của **cùng một** mô hình | USD / **1 triệu** token |
| 11–12 | Tỷ giá; tỷ lệ gọi lại khi lỗi | đồng / USD; % |
| 13 | Hạ tầng tăng theo từng việc (máy chủ, cơ sở dữ liệu, gửi tin) | đồng / việc |
| 14–16 | Tỷ lệ việc cần người kiểm tra; số phút mỗi lần; chi phí 1 giờ công | %; phút; đồng / giờ |
| 17–18 | Đánh giá chất lượng, giám sát, gán nhãn lại; chi phí khác (tuân thủ, lưu nhật ký) | đồng / việc |

- Token đầu vào gồm câu lệnh hệ thống, tài liệu tra cứu, lịch sử hội thoại và câu hỏi, không chỉ chữ khách gõ. Chưa đo: chạy thử 5 câu hỏi và xem số token trên trang quản lý API.
- Giá token: ghi **tên mô hình và ngày tra giá** ở D9, đối chiếu sheet `9_Số tham khảo` hoặc trang giá chính thức. Dùng đề thì ghi `Đề bài N`, đừng ghi "đã tra hôm nay".
- Tỷ lệ cần người kiểm tra: lấy từ báo cáo đánh giá chất lượng (tỷ lệ chưa đạt). Chưa có thì giả định 10–20% và ghi lý do.
- Khoản nào bằng 0 thì ghi vì sao bằng 0. Bỏ trống không có nghĩa là miễn phí.

## Không tính trùng

| Khoản | Đặt ở đâu |
|---|---|
| Phục vụ thêm một việc: gọi AI, người kiểm tra, hạ tầng theo lượt, đánh giá | Sheet 1 |
| Lương đội phát triển, văn phòng, hạ tầng trả cố định | Sheet 3, dòng 11 |
| Thử sai trước khi ra mắt: công đội, token chạy thử, dữ liệu, kiểm thử | Sheet 3, dòng 12 |
| Quảng cáo, bán hàng để có khách mới | Sheet 3, dòng 10 (CAC) |

## Đọc kết quả

| Ô | Ý nghĩa |
|---|---|
| B21:B24 | Chi phí gọi AI (đã tính gọi lại), người kiểm tra, các khoản còn lại, **tổng chi phí mỗi việc** |
| B25 | Phần chìm so với tiền gọi AI. Dưới 30%: rà lại khoản bị quên; nếu đã đủ thì giải thích ở sheet 7 |
| B26 | **Giá sàn mỗi việc = 3 × chi phí mỗi việc**. Dùng để so với phí vượt hạn mức ở NV2 |
| B27 | Giá bình quân tối thiểu để biên lợi nhuận gộp đạt 60%. Khác B26: đây là giá bình quân cả tệp khách |

Mốc phần chìm 30% và giá sàn 3 lần là **tham khảo của bài**. Đừng thêm khoản bịa để đạt mốc.

**Xong khi:** "1 việc" rõ; đủ ít nhất 4 nhóm chi phí; dòng nào cũng có nguồn; không lẫn chi phí đội, xây dựng, bán hàng; bạn đọc được B24 và B26.

**Bị kẹt.** Tổng quá thấp: soát giá USD / **triệu** token, tỷ giá, công người kiểm tra. Không cần gọi API thật.

**Phản biện bằng AI (cuối NV1):**

```text
Một việc của sản phẩm là [mô tả]. Chi phí dòng 5–24 sheet 1: [dán].
Chỉ ra tối đa 3 khoản phục vụ có thể bị quên hoặc ước thấp,
kèm cách đo nhanh. Không bịa số và chưa bàn giá bán.
```
