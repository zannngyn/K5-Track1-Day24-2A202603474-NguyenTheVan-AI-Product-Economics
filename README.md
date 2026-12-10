<p align="center">
  <img alt="Python" src="https://img.shields.io/badge/python-3.9%2B-2e548a?style=flat-square">
  <img alt="Buổi" src="https://img.shields.io/badge/th%E1%BB%B1c%20h%C3%A0nh-240%20ph%C3%BAt-1a3355?style=flat-square">
  <img alt="Hình thức" src="https://img.shields.io/badge/b%C3%A0n%20nh%C3%B3m%20%C2%B7%20n%E1%BB%99p%20c%C3%A1%20nh%C3%A2n-kh%C3%B4ng%20c%E1%BA%A7n%20API%20key-2f8f5b?style=flat-square">
  <img alt="Track" src="https://img.shields.io/badge/AI20K-Track%201%20%C2%B7%20Day%2024-667085?style=flat-square">
</p>

<h3 align="center">Lab ngày 24 · Kinh tế sản phẩm AI<br><em>Sản phẩm AI này có lãi không? Bán giá bao nhiêu? Có đáng bỏ tiền làm không? Trả lời bằng con số, trong 3 phút.</em></h3>

---

> **Mọi con số phải có nguồn hoặc lý do.** Số đo được thì ghi chỗ đo; số ước lượng thì ghi "Giả định: … vì … · sẽ đo bằng …". Số bịa không nguồn, chỉ một kịch bản, nhầm doanh thu với lợi nhuận là ba lỗi bị trừ điểm. Repo là Public: không đưa dữ liệu khách hàng thật hay thông tin cá nhân của người khác.

Bài làm chính là **một file Excel**: [`ngay-24/CS9_Workshop.xlsx`](ngay-24/CS9_Workshop.xlsx). Bạn lập **ba báo cáo tài chính** cho một công ty AI nhỏ, rồi với sản phẩm AI của nhóm (hoặc một trong [ba đề giả định](docs/02-ba-de-gia-dinh.md)) bạn tính **chi phí để AI làm xong một việc**, thử **giá bán** với khách thường và khách dùng nhiều, dựng **ba kịch bản** dòng tiền 24 tháng, tìm **biến nguy hiểm nhất**, và chốt **Làm / Thử nghiệm nhỏ / Dừng** kèm luật xử lý. Cuối buổi, nhóm trình bày **3 slide trong 3 phút**.

**Hình thức: bàn luận theo nhóm, mỗi người tự làm và nộp bài riêng.**
- **Nhóm:** chọn chung một sản phẩm (hoặc một đề), cùng bàn từng nhiệm vụ, so số trên máy từng người, phản biện bài của nhau, và cùng trình bày 3 slide trên lớp.
- **Cá nhân:** mỗi người có **repo riêng**, tự điền file Excel của mình, tự viết nguồn, lý do, câu trả lời Phần A, 5 câu quyết định và 3 slide bằng lời của mình, rồi tự nộp link trên LMS. Không có repo riêng thì không có điểm phần sản phẩm.
- TA chấm từng người, ở commit cuối trước hạn LMS.

**Dành cho ai:** không cần API key hay biết code. Cần Excel, Google Sheets hoặc LibreOffice để làm file. Python 3.9+ (không cài thêm thư viện) chỉ dùng để **in tóm tắt số** và **tự kiểm trước khi nộp**. [Xem các chặng và điểm tự kiểm](CHECKPOINTS.md).

**Sau buổi học bạn làm được:**
- đọc ba báo cáo tài chính và giải thích vì sao có lãi mà vẫn hết tiền;
- tính đủ chi phí phục vụ một việc của sản phẩm AI, không chỉ tiền token;
- thử giá bằng ba phép thử: neo theo lương người được thay, tiền AI của khách dùng nhiều, biên sau khi chia cho đối tác;
- tính LTV, CAC, thời gian hoàn vốn, NPV cho ba kịch bản và đọc bảng độ nhạy;
- chốt quyết định bằng số, viết luật xử lý NẾU – TRONG – THÌ – KHÔNG THÌ, trình bày kết luận trước.

## Trước buổi học

1. Tạo repo của bạn theo [hướng dẫn nộp bài](SUBMISSION.md), clone về máy rồi chạy:

```bash
python3 check_setup.py
```

Khi thấy `Sẵn sàng`, máy đã đọc được file Excel và chạy được script.

Trên Windows, chạy trong PowerShell và bật UTF-8 để script in được tiếng Việt; nếu máy dùng lệnh `python`, thay `py` bằng `python`.

```powershell
$env:PYTHONUTF8 = "1"
py check_setup.py
```

Không cài Git hay Python? Bạn vẫn làm được bài chỉ bằng trình duyệt: xem [lối chỉ dùng trình duyệt](SUBMISSION.md#lối-chỉ-dùng-trình-duyệt-không-cài-gì). Khi đó bạn tự soát các ô "Đạt / Xem lại" trong file và 8 câu cuối [RUBRIC](RUBRIC.md#tự-soi-trước-khi-nộp).

2. Đọc [đề bài, cách dùng file và quy ước số](docs/01-overview.md). Dành 15–20 phút đọc phần **Lý thuyết kinh tế học AI** trong bộ slide CS9: **slide 62–74** (phần "Tự đọc"), trên lớp không giảng lại. Bộ slide (PDF) lấy ở chỗ lớp phát tài liệu Ngày 24 trên LMS; chưa thấy thì hỏi TA trước buổi.
3. Nhóm chốt dùng **sản phẩm của nhóm** hay **một trong [ba đề giả định](docs/02-ba-de-gia-dinh.md)**. Mở sẵn những gì đã có: mô hình hiệu quả đầu tư và tài liệu yêu cầu sản phẩm, bảng giám sát token, báo cáo đánh giá, bài định giá, bảng theo dõi chỉ số. Chưa có cũng được: file có lối "chưa có thì làm mới" ở từng trang.

## Lịch buổi học (240 phút)

```mermaid
flowchart LR
    N0["0:00 NV0<br/>đầu vào"] --> A["0:10 Phần A<br/>ba báo cáo"]
    A --> N1["1:07 NV1<br/>chi phí mỗi việc"]
    N1 --> N2["1:25 NV2<br/>định giá"]
    N2 --> N3["1:45 NV3<br/>3 kịch bản, độ nhạy"]
    N3 --> N4["2:32 NV4<br/>quyết định, commit"]
    N4 --> N5["3:00 NV5<br/>3 slide, trình bày"]
```

| Giờ | Phần | Bạn làm ra |
|---|---|---|
| 0:00–0:10 | Mở đầu · [Nhiệm vụ 0 · Gom đầu vào](docs/01-overview.md#nhiệm-vụ-0--gom-đầu-vào) | README mục 1; sheet `0_Đầu vào` |
| 0:10–0:52 | [Phần A · Ba báo cáo tài chính](docs/03-phan-a-tai-chinh.md) (giảng ngắn xen kẽ, chữa bài 3 phút cuối) | Sheet `A_Tài chính căn bản` |
| 0:52–1:07 | Nghỉ | Lưu file, commit |
| 1:07–1:25 | [Nhiệm vụ 1 · Chi phí mỗi việc](docs/04-nhiem-vu-1-chi-phi.md) | Sheet `1_Chi phí mỗi việc` |
| 1:25–1:45 | [Nhiệm vụ 2 · Định giá](docs/05-nhiem-vu-2-dinh-gia.md) | Sheet `2_Định giá` |
| 1:45–2:17 | [Nhiệm vụ 3 · Ba kịch bản và độ nhạy](docs/06-nhiem-vu-3-kich-ban.md) | Sheet `3_Giả định`; đọc sheet 4, 5 |
| 2:17–2:32 | Nghỉ | Lưu file, commit |
| 2:32–3:00 | [Nhiệm vụ 4 · Quyết định và luật xử lý](docs/07-nhiem-vu-4-quyet-dinh.md) | Sheet `7_Quyết định` (dự án nội bộ: thêm sheet 6); **commit bản Excel** |
| 3:00–3:12 | [Nhiệm vụ 5 · Chuẩn bị 3 slide](docs/08-nhiem-vu-5-trinh-bay-va-nop.md) | [`ngay-24/slide-trinh-bay.md`](ngay-24/slide-trinh-bay.md) |
| 3:12–3:55 | Các nhóm trình bày (3 phút) và nhóm kế tiếp phản biện (2 phút) | |
| 3:55–4:00 | Kết buổi | Một giả định cần đo tiếp |
| Sau buổi, trước hạn LMS | Hoàn thiện, AI log, tự kiểm, nộp | [`AI_SUPPORT_LOG.md`](ngay-24/AI_SUPPORT_LOG.md); link repo trên LMS |

Giờ tính từ lúc bắt đầu buổi; theo tài liệu CS9 là 09:00–13:00. Giảng viên có thể xê dịch từng mốc.

## Vai trò khi bàn trong nhóm

Đổi vai sau mỗi nhiệm vụ. Vai chỉ dùng lúc bàn; ai cũng tự điền file của mình.

| Vai | Làm gì |
|---|---|
| Điều phối | Giữ giờ, dẫn bàn từng nhiệm vụ, nhắc mọi người lưu file và commit |
| Tính số | So kết quả trên máy từng người (`tom_tat.py`); chỗ lệch là chỗ cần bàn |
| Phản biện | Hỏi AI hoặc tự hỏi: số nào chưa có nguồn, giả định nào quá đẹp; nhóm tự quyết sửa hay giữ |
| Ghi chép | Tóm ý nhóm đã thống nhất và chỗ còn khác nhau, để mỗi người tự viết lý do |

## Thứ tự cần giữ

1. **Một việc trước, giá sau.** Chưa nói được "1 việc" của sản phẩm là gì thì chưa tính chi phí, chưa định giá.
2. **Chỉ gõ vào ô vàng.** Ô xanh là công thức, đã khoá. Thấy "Chưa điền" thì đi tìm ô vàng còn trống, đừng đọc kết quả.
3. **Giá trị và nguồn điền cùng lúc.** Mỗi ô vàng có số thì ô "Nguồn / lý do" cùng dòng không được trống.
4. **Đủ ba kịch bản.** Kịch bản xấu phải là cú sốc thật: tỷ lệ rời bỏ và chi phí có khách ít nhất 1,5 lần cơ sở.
5. **Không sửa giả định cho ô báo "Đạt".** "Xem lại" là câu hỏi để soát: nhập sai thì sửa, số đúng thì giữ và giải thích ở sheet 7.
6. **Lưu file bằng phần mềm bảng tính rồi mới chạy script.** Script đọc số Excel đã tính lúc lưu, nó không tự tính lại.

## Cấu trúc repo

| Thư mục, file | Dùng để |
|---|---|
| [`README.md`](README.md) | **Mục 1** của bài nộp: thông tin người nộp và mục lục |
| [`ngay-24/`](ngay-24/) | Bài làm: file Excel, 3 slide, AI log |
| [`docs/`](docs/) | Hướng dẫn từng phần, ba đề giả định |
| [`scripts/`](scripts/) | `tom_tat.py` in các số chính trong file Excel; `kiem_nop_bai.py` tự kiểm trước khi nộp |
| [RUBRIC.md](RUBRIC.md) · [SUBMISSION.md](SUBMISSION.md) · [CHECKPOINTS.md](CHECKPOINTS.md) | Thang điểm · cách nộp · điểm tự kiểm từng chặng |

## 1. Thông tin người nộp

- Họ và tên: Nguyễn Thế Văn
- Mã học viên: 2A202603474
- Lớp: Track 1
- Sản phẩm AI: ShopViết — trợ lý AI viết mô tả sản phẩm theo giọng văn gian hàng và soạn câu trả lời đánh giá cho người bán nhỏ trên sàn TMĐT; "1 việc" là 1 mô tả sản phẩm hoặc 1 câu trả lời đánh giá của khách mua.
- Nguồn số liệu: Đề bài 3 · ShopViết

| Phần | Ở đâu |
|---|---|
| NV0, Phần A, NV1–4 | [`ngay-24/CS9_Workshop.xlsx`](ngay-24/CS9_Workshop.xlsx): sheet `0_Đầu vào` đến `7_Quyết định` |
| NV5 · 3 slide | [`ngay-24/slide-trinh-bay.md`](ngay-24/slide-trinh-bay.md) |
| AI log | [`ngay-24/AI_SUPPORT_LOG.md`](ngay-24/AI_SUPPORT_LOG.md) |
