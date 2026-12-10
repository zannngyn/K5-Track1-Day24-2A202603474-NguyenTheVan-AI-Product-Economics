# Nhiệm vụ 5 · Ba slide, trình bày và nộp bài

3:00–4:00 trên lớp · hoàn thiện và nộp sau buổi, trước hạn LMS

## Chuẩn bị 3 slide (3:00–3:12)

Lãnh đạo nghe kết luận trước. Câu đầu chưa có quyết định và con số thì phần còn lại thường không được nghe kỹ.

| Slide | Nội dung bắt buộc | Mở ở đâu khi bị hỏi |
|---|---|---|
| **1 · Kết luận** | Làm / Thử nghiệm nhỏ / Dừng + giá bán + 1 lý do. Nói ngay câu đầu | Sheet 2; sheet 7, câu 1–2 |
| **2 · Bằng chứng** | Chi phí mỗi việc, biên lợi nhuận gộp, LTV ÷ CAC, hoàn vốn CAC, kết quả kịch bản xấu | Sheet 1, B24; sheet 4; sheet 5, dòng 44–48 |
| **3 · Rủi ro** | Biến nguy hiểm nhất, điều kiện dừng (luật xử lý) | Sheet 5, B66 và dòng 72–77; sheet 7, câu 3–5 |

- Câu mở đầu chưa tốt: "Hôm nay nhóm em xin trình bày về…". Câu mở đầu tốt: "Nhóm em đề xuất thử nghiệm 3 tháng, giá 499 nghìn, vì…" (số của bản mẫu; thay bằng số của bạn).
- Mọi số lấy từ file Excel, giữ đúng đơn vị và tên kịch bản. Không thêm giả định mới để bài nói hấp dẫn hơn.
- Tập nói với đồng hồ: **không quá 3 phút**.

**Mỗi người tự viết 3 slide** vào [`ngay-24/slide-trinh-bay.md`](../ngay-24/slide-trinh-bay.md). Nhóm có thể chiếu chung một bộ slide (Google Slides, Canva, PDF), nhưng người trình bày được **bốc thăm**, nên ai cũng phải nói được kết luận. Có link bộ slide chung thì dán vào cuối file.

**Phản biện bằng AI (trước khi trình bày):**

```text
Chữ trên ba slide của tôi: [dán].
Kiểm tra câu đầu đã có quyết định, giá và lý do chưa.
Đặt 2 câu hỏi khó cần trả lời bằng số; đừng thêm số hoặc bằng chứng mới.
```

## Trình bày và phản biện (3:12–3:55)

- Thứ tự nhóm 1 → nhóm cuối. Mỗi lượt **3 phút trình bày + 2 phút phản biện**. Nhóm kế tiếp phản biện bằng **2 câu hỏi có con số**; nhóm 1 phản biện nhóm cuối.
- Giữa buổi nghỉ vận động 3 phút. Các nhóm nộp phiếu chấm theo hướng dẫn của giảng viên.
- Trả lời thẳng, mở đúng ô trong file. Chưa có bằng chứng thì nói rõ cần đo gì. Không sửa số giữa lượt để né câu hỏi.
- Câu hỏi gợi ý: doanh thu bình quân giảm 20% thì NPV thế nào? Churn có bằng chứng gì? Khách dùng nhiều bỏ đi thì còn hoàn vốn không?

Thang chấm trình bày: [RUBRIC](../RUBRIC.md#trình-bày-trên-lớp-40-điểm-buổi).

## Kết buổi (3:55–4:00)

Ghi một giả định của bạn cần đo trước khi đầu tư tiếp, ai theo dõi biến nguy hiểm nhất, và điều kiện nào làm bạn đổi quyết định. Có thể thêm vào câu 3 hoặc 5 của sheet 7.

## AI log

Ghi vào [`ngay-24/AI_SUPPORT_LOG.md`](../ngay-24/AI_SUPPORT_LOG.md) mỗi lần dùng AI: việc gì, AI làm gì, bạn làm gì, bạn đã kiểm lại và sửa thế nào. Ví dụ một dòng:

| Việc | AI làm gì? | Bạn làm gì? | Đã kiểm lại và sửa thế nào? |
|---|---|---|---|
| Phản biện NV1 | Chỉ ra 3 khoản có thể bị quên | Chọn 1 khoản (lưu nhật ký), tự ước lượng | Hỏi nhóm kỹ thuật chi phí lưu trữ; thêm 30 đồng/việc ở D18, ghi "Giả định" |

Không dùng AI thì thay bảng bằng dòng `Không dùng AI trong bài này.` Thiếu AI log thì không được điểm thưởng.

## Nộp bài (sau buổi, trước hạn LMS)

1. Hoàn thiện phần còn dở trong file Excel, `slide-trinh-bay.md`, AI log.
2. **Mở file Excel, lưu, đóng.** Rồi chạy:

```bash
python3 scripts/tom_tat.py
python3 scripts/kiem_nop_bai.py
```

   Windows: `$env:PYTHONUTF8 = "1"` rồi `py scripts/tom_tat.py` và `py scripts/kiem_nop_bai.py`.
3. Sửa hết dòng `✗`. Đọc từng dòng `!` và tự quyết sửa hay giữ.
4. Commit, push, mở repo bằng cửa sổ ẩn danh, rồi dán link repo vào LMS. Chi tiết: [SUBMISSION](../SUBMISSION.md).
