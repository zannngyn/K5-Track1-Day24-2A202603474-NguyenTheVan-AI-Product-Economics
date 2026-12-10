# Lab Ngày 24 · Kinh tế sản phẩm AI

240 phút trên lớp · Bàn luận theo nhóm, mỗi người tự làm file Excel trên repo riêng · Nhóm trình bày 3 slide cuối buổi · Mỗi người nộp link repo của mình trên LMS

Không cần API key, không cần biết code. Được dùng AI để phản biện bài của bạn, miễn là khai trong AI log và bạn tự quyết sửa hay giữ. Không dán dữ liệu khách hàng thật hay thông tin mật vào công cụ AI công cộng.

## Đề bài

> "Sản phẩm AI này có lãi không? Bán giá bao nhiêu? Có đáng bỏ tiền làm không?" Trả lời bằng con số, trong 3 phút.

Tài liệu CS9 (slide, hướng dẫn, file Excel) soạn cho lịch Khóa 4. Chỗ tài liệu ghi "Ngày 6", "Ngày 13", "Ngày 14", "Ngày 22", "Ngày 23" là số buổi của K4, không phải lịch K5. Nhận ra bài theo **tên**, không theo số buổi:

| Tài liệu ghi | Là bài gì | Bạn chưa có |
|---|---|---|
| Ngày 6 | Mô hình hiệu quả đầu tư 3–6–12 tháng, tài liệu yêu cầu sản phẩm | Dùng cột "Nếu CHƯA CÓ" ở sheet `0_Đầu vào` |
| Ngày 13 | Bảng giám sát agent: token, chi phí theo ngày | như trên |
| Ngày 14 | Báo cáo đánh giá chất lượng | như trên |
| Ngày 22 | Bài định giá: phiếu bài tập, bài về nhà một trang, ma trận cách tính tiền | như trên |
| Ngày 23 | Bảng theo dõi chỉ số và luật xử lý NẾU – TRONG – THÌ – KHÔNG THÌ | như trên |

Đã làm một bài cùng tên ở buổi K5 nào đó thì đánh `Có`. Không chắc thì hỏi TA; mỗi trang đều có lối làm khi chưa có.

| Phần | Sheet | Bạn làm ra |
|---|---|---|
| NV0 · Gom đầu vào | `0_Đầu vào` | 6 đầu vào có hay chưa, dùng ở đâu |
| Phần A · Ba báo cáo | `A_Tài chính căn bản` | Kết quả kinh doanh, cân đối kế toán, lưu chuyển tiền tệ 3 tháng của công ty Trợ Lý Xanh; trả lời 3 câu |
| NV1 · Chi phí mỗi việc | `1_Chi phí mỗi việc` | Chi phí phục vụ 1 việc, phần chìm, giá sàn |
| NV2 · Định giá | `2_Định giá` | Gói giá, hai nhóm khách, ba phép thử giá |
| NV3 · Ba kịch bản | `3_Giả định` (nhập), `4_Chỉ số mỗi khách` và `5_Dòng tiền & hiệu quả` (đọc) | LTV, CAC, hoàn vốn, NPV, tháng hết tiền, biến nguy hiểm nhất, mức cảnh báo tự tính |
| NV4 · Quyết định | `7_Quyết định` (dự án nội bộ: thêm `6_Hiệu quả nội bộ`) | Làm / Thử nghiệm nhỏ / Dừng; 5 câu, khoảng 200 chữ |
| NV5 · Trình bày | [`ngay-24/slide-trinh-bay.md`](../ngay-24/slide-trinh-bay.md) | 3 slide: kết luận → bằng chứng → rủi ro |

Sheet `0_Hướng dẫn` là luật chơi, `8_Thang điểm` là thang điểm gốc, `9_Số tham khảo` là giá token và tỷ giá để đối chiếu. Ba sheet này chỉ đọc.

> **File Excel là bản K5, dựng lại từ file CS9 của khóa 4.** Đã sửa lời dặn ở `0_Hướng dẫn` (A2, A3, A10), `0_Đầu vào` (A2, D10) và `7_Quyết định` (A13) cho đúng cách làm của lớp: mỗi người một file, tự viết, giữ tên `CS9_Workshop.xlsx`, nộp link repo trên LMS. Sheet `8_Thang điểm` giữ nguyên bản gốc (viết cho cách chấm theo nhóm): bài này chấm theo [RUBRIC.md](../RUBRIC.md). Chỗ nào file và repo nói khác nhau, **làm theo repo**.

Các phần nối vào nhau:

```
1 việc → Chi phí mỗi việc (NV1) → Giá, hai nhóm khách (NV2) → Doanh thu, giá vốn mỗi khách
                                                                    ↓
          Quyết định + luật xử lý (NV4) ← Độ nhạy, mức cảnh báo ← Ba kịch bản 24 tháng (NV3)
                    ↓
              3 slide (NV5)
```

## Chọn sản phẩm: dự án nhóm hay đề giả định

- **Nhóm đã có dự án chung:** làm trên sản phẩm đó suốt buổi.
- **Nhóm ngồi chung bàn nhưng khác dự án, hoặc chưa có số:** chọn **một** trong [ba đề giả định](02-ba-de-gia-dinh.md) ở Nhiệm vụ 0 và dùng xuyên suốt. Đề cho sẵn số cho sheet 1, 2, 3; Phần A thì mọi người làm giống nhau.
- Không ghép số của đề này vào dự án khác. Ghi lựa chọn ở README mục 1 (dòng **Nguồn số liệu**) và sheet 0, ô E10.

## Nhiệm vụ 0 · Gom đầu vào

5 phút, sheet `0_Đầu vào`.

1. Ở **B5:B10**, chọn `Có` hoặc `Chưa` cho từng đầu vào. Đọc cột C (đã có thì dùng ở đâu) và cột D (chưa có thì làm gì).
2. Ở **E5:E10**, ghi tên file hoặc link bạn **thật sự** dùng. Dòng 10 ghi sản phẩm chung hoặc tên đề đã chọn.
3. Chỉ đánh `Có` khi đầu vào tồn tại và sẽ dùng trong bài. Mỗi đầu vào `Có` được dùng thật cộng 2 điểm thưởng ([RUBRIC](../RUBRIC.md#điểm-thưởng-tối-đa-10)); đánh `Có` mà không dùng thì không được gì.
4. Điền README mục 1.

## Cách dùng file Excel

| Bạn thấy | Làm gì |
|---|---|
| Ô **vàng** | Nhập bài làm. Vài ô có sẵn mặc định (hệ số, lãi suất 15%, kịch bản lạc quan và xấu): chỉ đổi khi có lý do, và ghi lý do |
| Ô **xanh lá nhạt** | Công thức, đã khoá. Chỉ đọc |
| Chữ xám ở cột "Gợi ý" | Cách lấy số và số của **bản mẫu** (trợ lý trả lời tin nhắn cho cửa hàng nhỏ). Không phải số của bạn |
| `Chưa điền` | Còn ô vàng trống ở trang này hoặc trang trước. Đừng đọc kết quả |
| `Xem lại`, `Cần kế hoạch cắt giảm` | Câu hỏi để soát: nhập sai thì sửa; số đúng thì giữ và giải thích ở sheet 7 |
| `Chưa đủ sốc` | Kịch bản xấu chưa đủ xấu (sheet 3) |

**Đơn vị.**
- Sheet A: **triệu đồng**. 150 triệu gõ `150`.
- Sheet 1 trở đi: **đồng**. 150 triệu gõ `150000000`. Không gõ chữ "triệu", không gõ dấu chấm phân cách hàng nghìn.
- Ngoại lệ: bảng độ nhạy ở sheet 5 (dòng 56–68) hiện NPV bằng **triệu đồng**.
- Phần trăm gõ kèm `%`, ví dụ `5%`. Số thập phân theo kiểu số của máy: `0,4` (kiểu Việt) hoặc `0.4` (kiểu Mỹ). Google Sheets không theo máy mà theo **từng file**: Tệp → Cài đặt → Ngôn ngữ (Việt Nam: gõ `0,4`; Hoa Kỳ: gõ `0.4`).
- Ô số nhận đúng thì chữ số **dồn sang phải**; dồn sang trái là ô đang hiểu thành chữ, công thức sẽ bỏ qua. `kiem_nop_bai.py` báo ✗ cho ô số bị hiểu thành chữ.

**Nguồn.** Mỗi số có nguồn hoặc lý do ở cột "Nguồn / lý do" cùng dòng:
- **[TỰ ĐO]** số bạn đo (ví dụ chạy thử 5 câu hỏi, đọc token trên trang quản lý API);
- **[TỰ TÍNH]** số tính từ mô hình này hay bài trước, ghi tên file;
- **[NGÀNH]** chỉ khi có nguồn cụ thể (tên báo cáo, link);
- chưa có bằng chứng: `Giả định: … vì … · sẽ đo bằng …`;
- dùng đề giả định: `Đề bài 2` (thêm lý do nếu bạn đổi số của đề). Không gắn nhãn "tự đo" cho số của đề.

File Excel gọi mỗi sheet là "trang": "trang 5, dòng 72" là sheet `5_Dòng tiền & hiệu quả`, dòng 72.

**Lưu file.** Làm bằng Excel, LibreOffice hoặc Google Sheets, theo [bảng trong SUBMISSION](../SUBMISSION.md). Giữ đúng tên `ngay-24/CS9_Workshop.xlsx`, không đổi tên hay xoá sheet. Script đọc số đã tính lúc lưu: sửa xong thì lưu rồi mới chạy `tom_tat.py`.

**Làm việc trong nhóm.** Mỗi người một file. Khi bàn, người giữ vai **Tính số** đọc to kết quả của mình (`python3 scripts/tom_tat.py`), các bạn so với file của mình. Cùng sản phẩm, cùng đầu vào mà ra số khác nhau thì có người nhập sai đơn vị: tìm ra trước khi đi tiếp.

## Thuật ngữ

| Từ | Nghĩa trong bài này |
|---|---|
| 1 việc (job) | Một đơn vị công việc AI làm trọn cho khách, ví dụ 1 hội thoại, 1 hoá đơn, 1 bài chấm |
| Phần chìm (sheet 1, B25) | (Tổng chi phí mỗi việc − tiền gọi AI) ÷ tiền gọi AI. Ví dụ 300%: các khoản ngoài token gấp 3 lần tiền token |
| Giá sàn mỗi việc | 3 × chi phí mỗi việc. Giá mỗi việc (kể cả phí vượt hạn mức) không nên thấp hơn |
| Biên lợi nhuận gộp | (Doanh thu − chi phí phục vụ) ÷ doanh thu |
| LTV | Lợi nhuận gộp một khách mang lại trong suốt thời gian ở lại (lợi nhuận gộp / tháng × số tháng ở lại) |
| CAC | Chi phí để có một khách: quảng cáo, bán hàng, triển khai |
| Hoàn vốn CAC | Số tháng lợi nhuận gộp của một khách bù đủ CAC |
| NPV | Giá trị hiện tại ròng: cộng dòng tiền 24 tháng sau khi quy về hiện tại bằng lãi suất chiết khấu. Âm nghĩa là không bù được vốn bỏ ra |
| IRR | Lãi suất làm NPV bằng 0. Sheet 5 ghi "Không tính được" khi dòng tiền không đổi dấu |
| Ghi nhận theo kỳ | Doanh thu và chi phí tính vào tháng phát sinh, không phải tháng nhận hay trả tiền |
| Doanh thu chưa thực hiện | Tiền khách trả trước cho những tháng chưa phục vụ: là một khoản nợ trên bảng cân đối, chưa phải doanh thu |
| Lưu chuyển tiền tệ, phương pháp gián tiếp | Bắt đầu từ lợi nhuận, cộng trừ các khoản không phải tiền (khấu hao, phải thu, phải trả, trả trước) để ra tiền thực nhận |
| Hai câu hỏi chọn cách tính tiền (sheet 2, B7) | Kết quả có đo được không? AI có tự làm trọn việc không? Hai câu trả lời gợi ý tính theo kết quả, theo lượt dùng hay theo người dùng |

## Sáu luật của bài

1. **Một việc trước, giá sau.** Mọi phép tính bắt đầu từ "1 việc" của sản phẩm là gì.
2. **Chi phí mỗi việc không chỉ là tiền token.** Người kiểm tra, gọi lại khi lỗi, đánh giá, hạ tầng, lưu nhật ký thường lớn hơn tiền gọi mô hình nhiều lần.
3. **Neo giá vào lương hoặc chi phí thuê ngoài**, không neo vào giá ChatGPT.
4. **LTV tính trên lợi nhuận gộp**, không tính trên doanh thu. Một khách có lãi chưa có nghĩa công ty đủ tiền.
5. **Ba kịch bản, kịch bản xấu là cú sốc thật.** Biến nguy hiểm nhất là biến bạn phải theo dõi đầu tiên.
6. **Quyết định bằng số.** "Dừng" là kết luận hợp lệ nếu bảo vệ được bằng số. Không sửa giả định để ô chuyển sang "Đạt".

## Phản biện bằng AI

Cuối mỗi phần, tài liệu có một câu lệnh mẫu để AI phản biện. Quy tắc chung: dán số **của bạn**, yêu cầu AI chỉ ra chỗ yếu và đặt câu hỏi, **không** đưa đáp án, không bịa số, không đổi quyết định thay bạn. Bạn đối chiếu với số và nguồn, sửa nếu có căn cứ, rồi ghi vào AI log.
