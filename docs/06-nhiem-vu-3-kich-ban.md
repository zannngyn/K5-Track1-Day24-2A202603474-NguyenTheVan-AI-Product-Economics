# Nhiệm vụ 3 · Chỉ số mỗi khách, dòng tiền và ba kịch bản

1:45–2:17 (nghe 6 phút, làm 26 phút) · Nhập ở `3_Giả định`; đọc `4_Chỉ số mỗi khách` và `5_Dòng tiền & hiệu quả`

Một khách có lãi chưa có nghĩa công ty đủ tiền trả lương đội và chi phí xây dựng. Điền đủ cột **Cơ sở** trước, rồi mới đọc kết quả.

## Sheet 3 · Giả định

| Kịch bản | Dùng để |
|---|---|
| Lạc quan (cột B) | Trình bày với nhà đầu tư; cần điều kiện thuận lợi giải thích được |
| **Cơ sở (cột C)** | Lập kế hoạch |
| Xấu (cột D) | Kiểm tra sống sót |

1. Điền **C7:C13** và nguồn **F7:F13**. Dùng đề giả định thì chép bảng "Sheet 3" của đề.
2. Soát **dòng 5–6** (hệ số doanh thu, hệ số chi phí AI; `1` là giữ nguyên, `0,8` là còn 80%, không gõ `80`) và **dòng 14** (lãi suất chiết khấu 15%). Giữ mặc định nếu không có lý do.
3. Cột B và D đã có công thức mặc định theo cơ sở (ví dụ churn xấu = 1,6 × cơ sở). Đổi được, nhưng ghi lý do ở cột F.

| Dòng | Giả định | Lưu ý |
|---|---|---|
| 7 | Khách mới **tháng 1** | Số khách ký được trong tháng đầu bán, không phải tổng khách tháng 24 |
| 8 | Tăng trưởng **khách mới** / tháng | Tính kép: 5%/tháng là tháng 24 gấp khoảng 3 lần. Trên 10% cần căn cứ mạnh |
| 9 | Tỷ lệ rời bỏ / tháng (churn) | Phải có số đo, nguồn hoặc lý do |
| 10 | Chi phí có một khách (CAC) | Tiền quảng cáo và bán hàng 1 tháng ÷ số khách mới tháng đó |
| 11 | Chi phí cố định / tháng | Lương đội, văn phòng, hạ tầng trả cố định |
| 12 | Chi phí xây dựng ban đầu (tháng 0) | Gồm cả chi phí thử sai trước khi ra mắt |
| 13 | Tiền mặt hoặc ngân sách đã duyệt | Trước khi chi xây dựng. Để trống thì tháng hết tiền vô nghĩa |

**Kịch bản xấu phải là cú sốc thật:** churn và CAC ít nhất **1,5 lần** cơ sở. Kiểm ở **B21, B22**.

## Sheet 4 · Có lãi trên từng khách không?

Chỉ đọc, dòng 5–13, ba cột kịch bản.

| Dòng | Chỉ số | Mốc tham khảo |
|---|---|---|
| 6–7 | Lợi nhuận gộp và biên gộp mỗi khách (đã trừ phần chia đối tác) | Biên ≥ 60% |
| 8 | Số tháng khách ở lại ≈ 1 ÷ churn | |
| 9 | **LTV = lợi nhuận gộp / tháng × số tháng ở lại.** Tính trên lợi nhuận gộp, không phải doanh thu | |
| 11 | LTV ÷ CAC | > 3 |
| 12 | Hoàn vốn CAC = CAC ÷ lợi nhuận gộp / tháng | < 12 tháng |

## Sheet 5 · Công ty có đủ tiền không?

Chỉ đọc, trừ ô vàng **B54** (mức làm xấu).

1. **Dòng 44–50**, ba kịch bản: NPV 24 tháng, IRR, tiền mặt thấp nhất, **tháng hết tiền**, tháng hoàn vốn dự án.
   - **NPV** (giá trị hiện tại ròng): quy dòng tiền tương lai về hiện tại rồi trừ đầu tư ban đầu. Dương theo giả định hiện có là một căn cứ, không thay bằng chứng về khách.
   - **Hoàn vốn dự án** (sheet 5) khác **hoàn vốn CAC** (sheet 4).
   - Kịch bản xấu hết tiền trước tháng 12: ghi lại, NV4 phải có kế hoạch cắt giảm cụ thể.
2. **Bảng độ nhạy, dòng 53–68.** Giữ B54 = 20% để bắt đầu. Mỗi dòng 58–64 làm xấu **một** biến, giữ các biến khác; so cột D–E (NPV, **triệu đồng**) với dòng cơ sở 57.
   - **B66** là biến làm NPV giảm nhiều nhất: **biến nguy hiểm nhất**. Hỏi vì sao biến đó dễ thay đổi trong dự án của bạn, và đo nó hằng tuần bằng cách nào.
   - **Dòng 68:** nếu khách dùng nhiều bỏ đi, thay bằng khách thường thì sao?
3. **Mức cảnh báo tự tính, dòng 72–77, cột C:** mức của từng biến làm NPV 24 tháng bằng 0 khi các biến khác giữ nguyên. Đây là ngưỡng **của chính mô hình bạn**, sẽ dùng ở NV4.

| Dòng | Mức | Cách dùng |
|---|---|---|
| 72 | Doanh thu bình quân / khách tối thiểu | Dưới mức này là "nguy" |
| 73 | Biên gộp tối thiểu | Dưới mức này là "nguy" (mốc 60% là chung; đây là số của bạn) |
| 74 | CAC tối đa | Trên mức này là "nguy" |
| 75 | Khách mới tháng đầu tối thiểu | Ra số lẻ thì làm tròn lên |
| 76 | Chi phí cố định tối đa / tháng | Trần chi cho đội và văn phòng |
| 77 | Tỷ lệ chia đối tác tối đa | Trần khi đàm phán |

NPV cơ sở đang âm thì các mức này là **mục tiêu phải đạt để hoà vốn**, chưa phải vùng an toàn. Mức âm, vượt 100% hoặc vô nghĩa thì hỏi giảng viên, đừng chép máy móc.

Chạy `python3 scripts/tom_tat.py` (Windows: `py scripts/tom_tat.py`) để in gọn các số trên sau khi lưu file.

**Xong khi:** đủ C7:C13 và nguồn; B21, B22 Đạt; bạn nêu được LTV ÷ CAC, tháng hết tiền ở kịch bản xấu và biến nguy hiểm nhất.

**Bị kẹt.** Sheet 4–5 ra số lạ: soát sheet 1–3 đã đủ chưa. Hết tiền ngay tháng 1: soát C13. Mô hình quá đẹp: soát tăng trưởng kép và đơn vị tiền. NPV âm thì giữ số đúng để ra quyết định; đừng tăng giá hay giảm churn vô căn cứ.

**Phản biện bằng AI (cuối NV3):**

```text
Bạn đóng vai nhà đầu tư phản biện. Giả định dòng 5–14 sheet 3 kèm nguồn: [dán].
Kết quả sheet 4 dòng 5–13 và sheet 5 dòng 44–48: [dán].
Chỉ ra 3 giả định cần bằng chứng nhất; mỗi giả định đặt một câu hỏi.
Không sửa số thay tôi, không coi LTV/CAC tốt là đủ để kết luận Làm.
```

**Nghỉ 2:17–2:32.** Lưu file, commit.
