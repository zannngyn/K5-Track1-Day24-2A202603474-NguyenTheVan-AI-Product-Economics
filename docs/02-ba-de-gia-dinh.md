# Ba đề bài giả định

Dùng khi nhóm chưa có dự án chung, hoặc ngồi chung bàn nhưng khác dự án: **chọn 1 trong 3 đề** ở Nhiệm vụ 0 và dùng xuyên suốt buổi. Nguồn: tài liệu CS9, "Ba đề bài giả định".

- Mỗi đề cho sẵn số cho sheet 1, 2, 3 của file Excel. Phần A (bài tập tài chính) giống nhau cho mọi người.
- Mọi con số trong đề là **giả định của đề bài**, trừ giá token và tỷ giá lấy từ sheet `9_Số tham khảo`. Ở cột "Nguồn / lý do" ghi `Đề bài 1`, `Đề bài 2` hoặc `Đề bài 3`. Đổi số được chấp nhận nếu ghi lý do ở cột đó.
- **Cột "Ô · gõ vào"** cho biết ô cần điền và cách gõ. Cột "Giá trị" viết kiểu sách (`26.170`); gõ vào Excel thì theo cột "Ô · gõ vào": số nguyên gõ liền, **không có dấu chấm** (`26170`). Gõ `26.170` trên máy hoặc Google Sheets đặt kiểu Mỹ sẽ thành 26,17 mà không báo lỗi. Số thập phân viết kiểu Việt (`1,5`); máy kiểu Mỹ thì gõ `1.5`. Phần trăm gõ cả dấu `%`.
- Sheet 3: chỉ điền cột **Cơ sở**. Cột Lạc quan và Xấu giữ mặc định của file, hoặc tự đặt nếu có lý do. Hệ số doanh thu, hệ số chi phí AI và lãi suất chiết khấu giữ mặc định (1; 1; 15%).
- Câu hỏi riêng của đề: trả lời trong 5 câu quyết định (sheet 7) và trong 3 slide.

| Đề | Sản phẩm | 1 việc là gì | Khách trả tiền | Điểm cần chú ý |
|---|---|---|---|---|
| 1 | SổSạch: trợ lý đọc hoá đơn đầu vào cho văn phòng kế toán dịch vụ | 1 hoá đơn đầu vào được đọc, đối chiếu mã số thuế và nhập vào phần mềm kế toán | Văn phòng kế toán dịch vụ | Chi phí người kiểm tra lớn; văn phòng lớn thấy đắt |
| 2 | ChấmNhanh: trợ lý chấm bài viết tiếng Anh cho trung tâm ngoại ngữ | 1 bài viết tiếng Anh (250–300 từ) được chấm theo 4 tiêu chí và nhận xét | Trung tâm ngoại ngữ, bán qua đối tác phân phối | Mô hình đắt; chia doanh thu cho đối tác |
| 3 | ShopViết: trợ lý viết mô tả sản phẩm và trả lời đánh giá cho người bán trên sàn | 1 mô tả sản phẩm hoặc 1 câu trả lời đánh giá của khách mua | Người bán nhỏ trên sàn thương mại điện tử | Khách rời bỏ nhanh, chi phí có khách cao |

---

## Đề 1 · SổSạch

**Bối cảnh.** Văn phòng kế toán dịch vụ nhận ảnh và file hoá đơn đầu vào của khách (hộ kinh doanh, doanh nghiệp nhỏ), rồi cho nhân viên gõ lại vào phần mềm kế toán. SổSạch dùng AI đọc hoá đơn, đối chiếu mã số thuế và nhập vào phần mềm. Hoá đơn mờ, viết tay hoặc trên 20 triệu được chuyển cho kế toán viên kiểm tra. Ở bài định giá trước đó, nhóm đã chọn tính tiền theo lượt dùng, đóng thành gói tháng.

**Sheet 1 · Chi phí mỗi việc**

| Hạng mục | Giá trị | Ô · gõ vào | Ghi chú |
|---|---|---|---|
| Số lần gọi mô hình / việc | 2 | B6: `2` | Đọc và trích xuất; tự kiểm tra chéo |
| Token đầu vào / lần gọi | 2.500 | B7: `2500` | Ảnh hoá đơn và hướng dẫn |
| Token đầu ra / lần gọi | 400 | B8: `400` |  |
| Mô hình | Claude Haiku 4.5: 1 USD vào, 5 USD ra mỗi triệu token | B9: `1` · B10: `5` | Sheet 9 |
| Tỷ giá | 26.170 đồng/USD | B11: `26170` | Sheet 9 |
| Gọi lại khi lỗi | 8% | B12: `8%` |  |
| Hạ tầng / việc | 120 đồng | B13: `120` | Lưu ảnh, kết nối phần mềm kế toán |
| Tỷ lệ cần người kiểm tra | 20% | B14: `20%` | Hoá đơn mờ, viết tay, trên 20 triệu |
| Phút kiểm tra / việc | 1,5 phút | B15: `1,5` |  |
| Chi phí kế toán viên kiểm tra | 50.000 đồng/giờ | B16: `50000` |  |
| Đánh giá chất lượng / việc | 50 đồng | B17: `50` |  |
| Chi phí khác / việc | 30 đồng | B18: `30` | Lưu chứng từ |

**Sheet 2 · Định giá**

| Mục | Giá trị | Ô · gõ vào |
|---|---|---|
| Khách trả từ ngân sách | Nhân sự: thay một phần nhân viên nhập liệu | B5: viết chữ |
| Cách tính tiền | Kết hợp: phí cố định + phí vượt hạn mức | B6: chọn trong danh sách |
| Phí cố định | 1.990.000 đồng/tháng, gồm 1.000 hoá đơn | B9: `1990000` · B10: `1000` |
| Phí vượt hạn mức | 2.200 đồng/hoá đơn | B11: `2200` |
| Gói không giới hạn (để so sánh) | 1.990.000 đồng/tháng | B12: `1990000` |
| Khách thường | 70% số khách, mỗi khách 800 hoá đơn/tháng (văn phòng nhỏ) | B15: `70%` · C15: `800` |
| Khách dùng nhiều | 30% số khách, mỗi khách 4.000 hoá đơn/tháng (văn phòng lớn) | B16: `30%` · C16: `4000` |
| Lương người được thay (dòng 26) | 8.000.000 đồng/tháng: nhân viên nhập liệu | B26: `8000000` |
| Tỷ lệ chia cho đối tác (dòng 27) | 0%: bán trực tiếp | B27: `0%` |

**Sheet 3 · Giả định, cột Cơ sở**

| Giả định | Cơ sở | Ô · gõ vào | Ghi chú |
|---|---|---|---|
| Khách mới tháng 1 | 12 văn phòng | C7: `12` |  |
| Tăng trưởng khách mới | 5%/tháng | C8: `5%` |  |
| Tỷ lệ rời bỏ | 3%/tháng | C9: `3%` | Dữ liệu đã nối vào phần mềm kế toán, khó bỏ |
| Chi phí có một khách | 9.000.000 đồng | C10: `9000000` | Bán trực tiếp: demo, tích hợp |
| Chi phí cố định | 200.000.000 đồng/tháng | C11: `200000000` | Đội 6 người và văn phòng |
| Chi phí xây dựng ban đầu | 900.000.000 đồng | C12: `900000000` | Gồm chi phí thử sai: 4 tháng đội và văn phòng (800 triệu); token chạy thử, kiểm thử trên 2.000 hoá đơn mẫu, rà soát pháp lý (100 triệu) |
| Tiền mặt sẵn có | 2.500.000.000 đồng | C13: `2500000000` |  |

**Câu hỏi riêng của đề**
1. Trong chi phí mỗi việc, phần nào lớn hơn: tiền gọi AI hay người kiểm tra?
2. Văn phòng lớn trả bằng bao nhiêu phần trăm lương một nhân viên nhập liệu? Họ có lý do để bỏ đi không?
3. Kịch bản xấu có hết tiền không, tháng nào? Bạn quyết định Làm, Thử nghiệm nhỏ hay Dừng?

**Nâng cao (tuỳ chọn, ở nhà).** Hoá đơn không cần đọc ngay. Nếu gửi theo lô với giá giảm 50% (bảng giá Anthropic), chi phí mỗi việc và NPV đổi thế nào? Văn phòng lớn có xuống dưới 70% lương được không?

---

## Đề 2 · ChấmNhanh

**Bối cảnh.** Trung tâm ngoại ngữ giao bài viết hằng tuần, nhưng giáo viên mất khoảng 10 phút chấm và nhận xét một bài. ChấmNhanh dùng AI chấm theo 4 tiêu chí và viết nhận xét; bài sát ngưỡng điểm hoặc bị học viên khiếu nại được giáo viên chấm lại. ChấmNhanh không tự bán mà đi qua một công ty phân phối giải pháp giáo dục, chia cho đối tác 20% doanh thu. Trung tâm chấp nhận nhận kết quả trong 24 giờ.

**Sheet 1 · Chi phí mỗi việc**

| Hạng mục | Giá trị | Ô · gõ vào | Ghi chú |
|---|---|---|---|
| Số lần gọi mô hình / việc | 2 | B6: `2` | Chấm điểm; viết nhận xét |
| Token đầu vào / lần gọi | 3.000 | B7: `3000` | Đề, bài viết, thang điểm, bài mẫu |
| Token đầu ra / lần gọi | 800 | B8: `800` |  |
| Mô hình | Claude Sonnet 5.5: 2 USD vào, 10 USD ra mỗi triệu token | B9: `2` · B10: `10` | Sheet 9 |
| Tỷ giá | 26.170 đồng/USD | B11: `26170` | Sheet 9 |
| Gọi lại khi lỗi | 5% | B12: `5%` |  |
| Hạ tầng / việc | 80 đồng | B13: `80` |  |
| Tỷ lệ cần người kiểm tra | 10% | B14: `10%` | Bài sát ngưỡng điểm, bị khiếu nại |
| Phút kiểm tra / việc | 3 phút | B15: `3` |  |
| Chi phí giáo viên kiểm tra | 120.000 đồng/giờ | B16: `120000` |  |
| Đánh giá chất lượng / việc | 150 đồng | B17: `150` | Giáo viên chấm lại mẫu hằng tháng để hiệu chỉnh |
| Chi phí khác / việc | 20 đồng | B18: `20` |  |

**Sheet 2 · Định giá**

| Mục | Giá trị | Ô · gõ vào |
|---|---|---|
| Khách trả từ ngân sách | Nhân sự: giờ chấm bài của giáo viên | B5: viết chữ |
| Cách tính tiền | Kết hợp: phí cố định + phí vượt hạn mức | B6: chọn trong danh sách |
| Phí cố định | 3.900.000 đồng/tháng cho mỗi trung tâm, gồm 600 bài | B9: `3900000` · B10: `600` |
| Phí vượt hạn mức | 5.500 đồng/bài | B11: `5500` |
| Gói không giới hạn (để so sánh) | 3.900.000 đồng/tháng | B12: `3900000` |
| Khách thường | 75% số khách, mỗi trung tâm 500 bài/tháng (trung tâm nhỏ) | B15: `75%` · C15: `500` |
| Khách dùng nhiều | 25% số khách, mỗi trung tâm 2.500 bài/tháng (trung tâm lớn) | B16: `25%` · C16: `2500` |
| Lương người được thay (dòng 26) | 25.000.000 đồng/tháng: chi phí giáo viên chấm bài của một trung tâm | B26: `25000000` |
| Tỷ lệ chia cho đối tác (dòng 27) | 20% | B27: `20%` |

**Sheet 3 · Giả định, cột Cơ sở**

| Giả định | Cơ sở | Ô · gõ vào | Ghi chú |
|---|---|---|---|
| Khách mới tháng 1 | 10 trung tâm | C7: `10` |  |
| Tăng trưởng khách mới | 5%/tháng | C8: `5%` |  |
| Tỷ lệ rời bỏ | 4,5%/tháng | C9: `4,5%` | Trung tâm nhỏ đóng cửa, nghỉ hè |
| Chi phí có một khách | 7.000.000 đồng | C10: `7000000` | Đào tạo giáo viên, triển khai, tiếp thị chung với đối tác |
| Chi phí cố định | 160.000.000 đồng/tháng | C11: `160000000` | Đội 5 người và văn phòng |
| Chi phí xây dựng ban đầu | 600.000.000 đồng | C12: `600000000` | Gồm chi phí thử sai: 3 tháng đội và văn phòng (480 triệu); giáo viên chấm mẫu 1.000 bài để đối chiếu, token chạy thử, kiểm thử (120 triệu) |
| Tiền mặt sẵn có | 3.000.000.000 đồng | C13: `3000000000` |  |

**Câu hỏi riêng của đề**
1. Dùng mô hình đắt mà biên lợi nhuận gộp vẫn trên 70%: vì sao?
2. Sau khi chia 20% cho đối tác, biên còn bao nhiêu? Theo mốc biên sau chia (trên 50% ổn, 35–50% đáng lo) là ổn hay đáng lo? Đối tác đòi tối đa bao nhiêu thì vẫn đáng làm?
3. Nếu các trung tâm lớn bỏ đi thì dự án ra sao?

**Nâng cao (tuỳ chọn, ở nhà).** Trung tâm nhận kết quả trong 24 giờ. Thử: (a) gửi theo lô với cùng mô hình, giá giảm 50%; (b) đối tác đòi tăng tỷ lệ chia lên 30%. Mỗi trường hợp, NPV và biên sau chia đổi thế nào?

---

## Đề 3 · ShopViết

**Bối cảnh.** Người bán nhỏ trên sàn thương mại điện tử phải viết mô tả cho hàng trăm sản phẩm và trả lời đánh giá của khách mua mỗi ngày. ShopViết dùng AI viết mô tả theo giọng văn của gian hàng và soạn câu trả lời đánh giá; người bán chỉ bấm duyệt. Khách tìm đến qua quảng cáo mạng xã hội, trả theo tháng và dễ bỏ khi hết mùa bán hàng.

**Sheet 1 · Chi phí mỗi việc**

| Hạng mục | Giá trị | Ô · gõ vào | Ghi chú |
|---|---|---|---|
| Số lần gọi mô hình / việc | 1 | B6: `1` |  |
| Token đầu vào / lần gọi | 1.200 | B7: `1200` | Thông tin sản phẩm và giọng văn của gian hàng |
| Token đầu ra / lần gọi | 400 | B8: `400` |  |
| Mô hình | OpenAI GPT-6 Luna: 0,1 USD vào, 0,5 USD ra mỗi triệu token | B9: `0,1` · B10: `0,5` | Sheet 9 |
| Tỷ giá | 26.170 đồng/USD | B11: `26170` | Sheet 9 |
| Gọi lại khi lỗi | 5% | B12: `5%` |  |
| Hạ tầng / việc | 20 đồng | B13: `20` |  |
| Tỷ lệ cần người kiểm tra | 2% | B14: `2%` | Chỉ khi người bán báo lỗi |
| Phút kiểm tra / việc | 1 phút | B15: `1` |  |
| Chi phí nhân viên kiểm tra | 40.000 đồng/giờ | B16: `40000` |  |
| Đánh giá chất lượng / việc | 5 đồng | B17: `5` |  |
| Chi phí khác / việc | 5 đồng | B18: `5` |  |

**Sheet 2 · Định giá**

| Mục | Giá trị | Ô · gõ vào |
|---|---|---|
| Khách trả từ ngân sách | Phần mềm: người bán tự trả, ngân sách nhỏ | B5: viết chữ |
| Cách tính tiền | Kết hợp: phí cố định + phí vượt hạn mức | B6: chọn trong danh sách |
| Phí cố định | 99.000 đồng/tháng, gồm 300 việc | B9: `99000` · B10: `300` |
| Phí vượt hạn mức | 300 đồng/việc | B11: `300` |
| Gói không giới hạn (để so sánh) | 99.000 đồng/tháng | B12: `99000` |
| Khách thường | 85% số khách, mỗi khách 120 việc/tháng | B15: `85%` · C15: `120` |
| Khách dùng nhiều | 15% số khách, mỗi khách 1.200 việc/tháng | B16: `15%` · C16: `1200` |
| Lương người được thay (dòng 26) | 3.000.000 đồng/tháng: cộng tác viên viết nội dung bán thời gian | B26: `3000000` |
| Tỷ lệ chia cho đối tác (dòng 27) | 0%: bán trực tiếp | B27: `0%` |

**Sheet 3 · Giả định, cột Cơ sở**

| Giả định | Cơ sở | Ô · gõ vào | Ghi chú |
|---|---|---|---|
| Khách mới tháng 1 | 300 người bán | C7: `300` |  |
| Tăng trưởng khách mới | 8%/tháng | C8: `8%` |  |
| Tỷ lệ rời bỏ | 15%/tháng | C9: `15%` | Người bán nhỏ, trả theo tháng, bỏ khi hết mùa |
| Chi phí có một khách | 700.000 đồng | C10: `700000` | Quảng cáo mạng xã hội |
| Chi phí cố định | 120.000.000 đồng/tháng | C11: `120000000` | Đội 4 người và văn phòng |
| Chi phí xây dựng ban đầu | 400.000.000 đồng | C12: `400000000` | Gồm chi phí thử sai: 3 tháng đội và văn phòng (360 triệu); token chạy thử, kiểm thử, dữ liệu mẫu (40 triệu) |
| Tiền mặt sẵn có | 1.500.000.000 đồng | C13: `1500000000` |  |

**Câu hỏi riêng của đề**
1. Chi phí AI mỗi việc chỉ vài chục đồng. Vậy đây có phải sản phẩm tốt không?
2. LTV ÷ CAC là bao nhiêu? Khách ở lại trung bình bao lâu?
3. Biến nào nguy hiểm nhất? Vì sao bán thêm khách lại không cứu được dự án?

**Nâng cao (tuỳ chọn, ở nhà).** Thử hai hướng: (a) bán kèm qua sàn, chi phí có một khách còn 350 nghìn; (b) bán gói năm, tỷ lệ rời bỏ còn 8%/tháng. Hướng nào cứu được dự án?

---

**Đáp số không có trong repo.** Giảng viên và TA chữa bài trên lớp. So số với bạn cùng nhóm bằng `python3 scripts/tom_tat.py`: cùng đề mà khác số thì có người nhập sai đơn vị.
