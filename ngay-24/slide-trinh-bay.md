# Ba slide trình bày · Nhiệm vụ 5

Tự viết bằng lời của bạn, kể cả khi nhóm chiếu chung một bộ slide: trên lớp ai cũng có thể bị bốc thăm trình bày. Mọi số lấy từ file Excel của bạn; chạy `python3 scripts/tom_tat.py` (Windows: `py scripts/tom_tat.py`) để xem số. Cách viết: [docs/08](../docs/08-nhiem-vu-5-trinh-bay-va-nop.md).

## Slide 1 · Kết luận

Đề xuất **Dừng** triển khai ShopViết theo mô hình bán trực tiếp gói 99.000 đồng/tháng (gồm 300 việc, vượt hạn mức 300 đồng/việc), vì LTV ÷ CAC cơ sở chỉ đạt 1,19 lần và NPV 24 tháng âm 5.591,2 triệu đồng.

- **Giá bán & chi phí:** Chi phí phục vụ chỉ **52,1 đồng/việc** (biên gộp **89,5%**), gói 99.000 đồng chỉ bằng **3,3%** (khách thường) đến **12,3%** (khách dùng nhiều) lương cộng tác viên 3 triệu/tháng nên giá rất dễ chấp nhận, nhưng doanh thu bình quân **139.500 đồng/tháng** không đủ bù chi phí có khách **700.000 đồng**.
- **Không phải sản phẩm tốt để đầu tư lúc này:** Cả kịch bản cơ sở và xấu đều âm nặng (**-5.591,2 triệu** và **-6.128,2 triệu**) và **hết tiền ngay tháng 5**; cần dừng chi quảng cáo và không giải ngân 400 triệu xây dựng trước khi tìm được kênh bán có CAC dưới **360.582 đồng**.

## Slide 2 · Bằng chứng

Số của kịch bản cơ sở, trừ dòng ghi "xấu". Giữ nguyên chữ ở cột "Con số" để script đối chiếu được.

| Con số | Giá trị | Ở đâu trong file |
|---|---|---|
| Chi phí mỗi việc | 52,1 đồng | Sheet 1, B24 |
| Biên lợi nhuận gộp | 89,5% | Sheet 4, C7 |
| LTV ÷ CAC | 1,19 lần | Sheet 4, C11 |
| LTV ÷ CAC, kịch bản xấu | 0,37 lần | Sheet 4, D11 |
| Hoàn vốn CAC (tháng) | 5,6 tháng | Sheet 4, C12 |
| Hoàn vốn CAC (tháng), kịch bản xấu | 11,2 tháng | Sheet 4, D12 |
| NPV 24 tháng | -5.591,2 triệu đồng | Sheet 5, C44 |
| NPV 24 tháng, kịch bản xấu | -6.128,2 triệu đồng | Sheet 5, D44 |
| Tháng hết tiền, kịch bản xấu | Tháng 5 | Sheet 5, D47 |

- Khách ở lại trung bình: **6,7 tháng** (cơ sở, rời bỏ 15%/tháng; LTV = 832.002 đồng) và **4,2 tháng** (xấu, rời bỏ 24%/tháng; LTV = 391.502 đồng — ngắn hơn cả thời gian hoàn vốn 11,2 tháng).

## Slide 3 · Rủi ro

- **Biến nguy hiểm nhất (sheet 5, B66):** **Chi phí có một khách tăng** — tăng 20% làm NPV giảm thêm **2.306,2 triệu đồng** (từ -5.591,2 triệu xuống -7.897,4 triệu), dễ xảy ra do giá quảng cáo mạng xã hội tăng theo mùa.
- **Vì sao bán thêm khách không cứu được dự án:** Giảm khách mới tháng đầu hoặc giảm tăng trưởng lại làm NPV bớt âm thêm **543,3 triệu** và **754,7 triệu**, vì mỗi khách mới tiêu ngay **700.000 đồng CAC** trong khi biên đóng góp theo vòng đời quá mỏng, càng mở rộng càng đốt tiền mặt.
- **Luật xử lý:** NẾU chi phí có một khách (CAC) vượt **360.582 đồng** hoặc doanh thu bình quân dưới **218.661 đồng/khách/tháng** TRONG **4 tuần liên tiếp** trên tối thiểu **100 người bán thử nghiệm**, THÌ dừng toàn bộ chiến dịch quảng cáo trả phí và chuyển sang thử kênh bán kèm qua sàn hoặc gói năm. KHÔNG THÌ không tăng ngân sách quảng cáo hay hạ giá gói 99.000 đồng để kéo thêm khách.
- **Mức cảnh báo theo dõi hằng tuần:** Trưởng nhóm sản phẩm và tăng trưởng theo dõi **CAC tối đa 360.582 đồng** và **doanh thu bình quân tối thiểu 218.661 đồng/khách/tháng** (các mức biên gộp 146,2%, khách mới -318, chi phí cố định -151,1 triệu và chia đối tác -56,8% là vô nghĩa do giá gói hiện tại chưa đủ bù vốn).

## Link slide của nhóm (nếu có)

