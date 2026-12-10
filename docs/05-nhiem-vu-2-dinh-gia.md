# Nhiệm vụ 2 · Định giá: khách thường và khách dùng nhiều

1:25–1:45 (nghe 5 phút, làm 15 phút) · Sheet `2_Định giá`

Giữ cách tính tiền đã chọn ở bài định giá trước đó (hoặc của đề giả định), rồi kiểm nó bằng số. Bảng giá luôn có dạng **phí cố định + phí mỗi việc vượt hạn mức**; các cách tính tiền khác quy về dạng đó theo bảng dưới.

## Nhập

1. **B5:B8** (nguồn ở **D5** và **D8**): khách trả từ ngân sách nào (Phần mềm hay Nhân sự), cách tính tiền, lý do chọn, neo giá so với cái gì. Neo vào **lương hoặc chi phí thuê ngoài**, không neo vào giá ChatGPT.
2. **B9:B12** và nguồn **D9:D12**, theo cách tính tiền ở B6:

| Cách tính tiền | B9 · phí cố định | B10 · việc gồm sẵn | B11 · giá mỗi việc vượt |
|---|---|---|---|
| Theo lượt dùng | `0` | `0` | Giá mỗi việc |
| Theo người dùng (tài khoản) | Giá mỗi tài khoản × số tài khoản của 1 khách | Mức dùng hợp lý | Phí vượt (không thu thì để trống, bỏ qua kiểm tra B19) |
| Theo kết quả | `0` | `0` | Giá mỗi kết quả × tỷ lệ việc ra kết quả |
| Kết hợp (bản mẫu: 499.000 · 300 việc · 1.500 đồng) | Phí tháng | Hạn mức | Phí vượt |

   **B12** chỉ để so sánh gói không giới hạn: thường bằng B9; B9 bằng 0 thì nhập mức trọn gói bạn từng cân nhắc.
3. **B15:B16** tỷ trọng **số khách** (hai dòng cộng 100%), **C15:C16** số việc của 1 khách mỗi tháng, **I15:I16** nguồn.
4. **B26** lương 1 tháng của người được thay, **B27** tỷ lệ chia doanh thu cho đối tác (bán trực tiếp: `0%`), nguồn ở D26:D27.

## Ba phép thử giá

**Biên lợi nhuận gộp** = (doanh thu − giá vốn) ÷ doanh thu; giá vốn là toàn bộ chi phí phục vụ ở sheet 1.

| Kiểm | Đọc ở đâu | Câu hỏi |
|---|---|---|
| Tỷ trọng, giá sàn | B18, B19 | Tỷ trọng đủ 100%? Phí vượt hạn mức có thấp hơn giá sàn (sheet 1, B26)? |
| **Phép thử 1** · neo lương | Dòng 29–31, cột C–D | Khách trả bao nhiêu % lương người được thay? Mốc 50–70% |
| **Phép thử 2** · tiền AI ÷ doanh thu | Dòng 29–31, cột E–F | Khách dùng nhiều có đẩy tỷ lệ vượt 0,3 không? (dưới 0,3 ổn; 0,3–0,6 đáng lo) |
| **Phép thử 3** · biên sau chia đối tác | B32, C32 | Trên 50% ổn · 35–50% đáng lo · dưới 35% nguy |

1. So khách dùng nhiều ở **dòng 30** (gói kết hợp) với **dòng 31** (nếu bán gói không giới hạn): gói không giới hạn có lỗ trên khách dùng nhiều không?
2. Đọc **B21:B23:** doanh thu có phụ thuộc vào một nhóm nhỏ dùng nhiều không?
3. Khách dùng nhiều vượt 70% lương **không phải lỗi bắt buộc sửa**. Hỏi: khối lượng đó cần một hay nhiều người làm thủ công? **Không hạ phí vượt xuống dưới giá sàn** chỉ để ô đẹp hơn. Giữ rủi ro lại để viết ở sheet 7.
4. Sau khi xong sheet 5, quay lại so tỷ lệ chia ở B27 với **trần chia đối tác** tự tính (sheet 5, C77).

Các mốc 70%, 0,3, 50% là **phép thử tham khảo**, không chứng minh khách chắc chắn sẽ mua.

**Xong khi:** B18 Đạt; giá và mức dùng có nguồn; bạn nói được kết quả ba phép thử và cảnh báo nào còn giữ lại, vì sao.

**Bị kẹt.** Soát đã nhập đủ số đồng, phần trăm có `%`, số việc đúng cột C.

**Phản biện bằng AI (cuối NV2):**

```text
Bạn đóng vai [khách trả tiền]. Chi phí làm thủ công là [số và nguồn].
Gói đề xuất ở dòng 9–12: [dán]; hai mức dùng: [dán dòng 15–16].
Nêu 2 lý do khách có thể từ chối hoặc mặc cả, nhất là khi dùng nhiều.
Phân biệt suy đoán với điều cần phỏng vấn khách; đừng bịa bằng chứng.
```
