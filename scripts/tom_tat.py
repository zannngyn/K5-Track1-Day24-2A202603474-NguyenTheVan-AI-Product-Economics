"""In các con số chính trong file Excel CS9 của bạn, để viết ghi chú quyết định và 3 slide.

Cách chạy:  python3 scripts/tom_tat.py            (Windows: py scripts/tom_tat.py)
            python3 scripts/tom_tat.py duong/dan/file.xlsx

Script chỉ đọc, không sửa file. Số in ra là số Excel đã tính lúc bạn lưu file lần cuối:
sửa ô nào thì mở lại bằng Excel / Google Sheets / LibreOffice và lưu, rồi chạy lại.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _chung import FILE_EXCEL, PY, dinh_dang as d, mo_excel  # noqa: E402


def ngan(s):
    """Rút gọn các nhãn dài của file để vừa cột."""
    s = str(s)
    for dai, ngan_ in (("Không hết tiền trong 24 tháng", "Không hết tiền"),
                       ("Chưa hoàn vốn trong 24 tháng", "Chưa hoàn vốn"),
                       ("Không tính được", "Không tính được")):
        if s.startswith(dai[:12]):
            return ngan_
    return s[:18]


def dong(nhan, *gia, rong=44):
    print(f"  {nhan:<{rong}} " + "  ".join(f"{ngan(g):>18}" for g in gia))


def main():
    duong = Path(sys.argv[1]) if len(sys.argv) > 1 else FILE_EXCEL
    f = mo_excel(duong)
    chua, tong = f.cong_thuc_chua_tinh()
    if tong and chua > tong * 0.5:
        print(f"  ! {chua}/{tong} ô công thức chưa có giá trị tính sẵn. Mở file bằng Excel, Google Sheets "
              "hoặc LibreOffice, lưu lại (Google Sheets: Tải xuống → .xlsx) rồi chạy lại.\n")

    s1, s2, s3, s4, s5, s7 = f["1"], f["2"], f["3"], f["4"], f["5"], f["7"]
    if not all([s1, s2, s3, s4, s5, s7]):
        print("  ✗ Thiếu sheet: " + ", ".join(f.thieu_sheet()) + ". Dùng đúng file CS9_Workshop.xlsx của repo.")
        sys.exit(1)

    print(f"Tóm tắt số · {duong.name}\n")
    print("NHIỆM VỤ 1 · Chi phí mỗi việc (sheet 1)")
    print(f"  Một việc: {s1.chu('B5') or '(chưa điền B5)'}")
    dong("Gọi AI / việc (B21)", d(s1["B21"]) + " đ")
    dong("Người kiểm tra / việc (B22)", d(s1["B22"]) + " đ")
    dong("Hạ tầng + đánh giá + khác / việc (B23)", d(s1["B23"]) + " đ")
    dong("TỔNG chi phí mỗi việc (B24)", d(s1["B24"]) + " đ")
    dong("Phần chìm so với tiền gọi AI (B25)", d(s1["B25"], "%"))
    dong("Giá sàn mỗi việc = 3 × chi phí (B26)", d(s1["B26"]) + " đ")
    dong("Giá bình quân tối thiểu cho biên 60% (B27)", d(s1["B27"]) + " đ")

    print("\nNHIỆM VỤ 2 · Định giá (sheet 2)")
    dong("", "Doanh thu/khách", "Chi phí AI/khách", "Biên gộp")
    for r, ten in (("15", "Khách thường"), ("16", "Khách dùng nhiều"), ("17", "Bình quân")):
        dong(ten, d(s2["D" + r]), d(s2["E" + r]), d(s2["F" + r], "%"))
    dong("Tổng tỷ trọng (B18)", s2.chu("B18"))
    print(f"  Giá vượt hạn mức so với giá sàn (B19): {s2.chu('B19')}")
    dong("Doanh thu từ khách dùng nhiều (B21)", d(s2["B21"], "%"))
    dong("", "So với lương", "Tiền AI/doanh thu")
    for r, ten in (("29", "Khách thường"), ("30", "Khách dùng nhiều, kết hợp"), ("31", "Dùng nhiều, nếu không giới hạn")):
        dong(ten, d(s2["C" + r], "%") if s2.so("C" + r) is not None else "—",
             d(s2["E" + r], "%") if s2.so("E" + r) is not None else "—")
    dong("Biên gộp sau chia đối tác (B32)", (d(s2["B32"], "%") if s2.so("B32") is not None else "—")
         + (f" · {s2.chu('C32')}" if s2.chu("C32") else ""))

    print("\nNHIỆM VỤ 3 · Chỉ số mỗi khách (sheet 4)")
    dong("", "Lạc quan", "Cơ sở", "Xấu")
    dong("Doanh thu bình quân / khách / tháng", *(d(s4[c + "5"]) for c in "BCD"))
    dong("Lợi nhuận gộp / khách / tháng", *(d(s4[c + "6"]) for c in "BCD"))
    dong("Biên lợi nhuận gộp", *(d(s4[c + "7"], "%") for c in "BCD"))
    dong("Số tháng khách ở lại", *(d(s4[c + "8"], "x") for c in "BCD"))
    dong("LTV (trên lợi nhuận gộp)", *(d(s4[c + "9"]) for c in "BCD"))
    dong("CAC", *(d(s4[c + "10"]) for c in "BCD"))
    dong("LTV ÷ CAC", *(d(s4[c + "11"], "x") for c in "BCD"))
    dong("Hoàn vốn CAC (tháng)", *(d(s4[c + "12"], "x") for c in "BCD"))
    dong("Đánh giá", *(s4.chu(c + "13")[:16] for c in "BCD"))

    print("\nNHIỆM VỤ 3 · Dòng tiền 24 tháng (sheet 5)")
    dong("", "Lạc quan", "Cơ sở", "Xấu")
    dong("NPV 24 tháng (dòng 44)", *(d(s5[c + "44"], "trieu") for c in "BCD"))
    dong("IRR quy năm (dòng 45)", *((d(s5[c + "45"], "%") if s5.so(c + "45") is not None else s5.chu(c + "45")[:16])
                                    for c in "BCD"))
    dong("Tiền mặt thấp nhất (dòng 46)", *(d(s5[c + "46"], "trieu") for c in "BCD"))
    dong("Tháng hết tiền (dòng 47)", *(s5.chu(c + "47")[:16] for c in "BCD"))
    dong("Hoàn vốn dự án (dòng 48)", *(s5.chu(c + "48")[:16] for c in "BCD"))
    dong("Khách đang dùng tháng 24 (dòng 49)", *(d(s5[c + "49"]) for c in "BCD"))

    print(f"\n  Bảng độ nhạy, mức làm xấu {d(s5['B54'], '%')} (dòng 57–64, NPV triệu đồng)")
    dong("", "NPV", "Chênh với cơ sở", "Tháng hết tiền")
    for r in range(57, 65):
        r = str(r)
        dong(s5.chu("A" + r)[:44], d(s5["D" + r], "x"), d(s5["E" + r], "x") if s5.so("E" + r) is not None else "—",
             s5.chu("F" + r)[:16])
    print(f"  BIẾN NGUY HIỂM NHẤT (B66): {s5.chu('B66')}")
    dong("Khách dùng nhiều bỏ đi (dòng 68)", d(s5["D68"], "x"), d(s5["E68"], "x") if s5.so("E68") is not None else "—",
         s5.chu("F68")[:16])

    print("\n  Mức cảnh báo tự tính (dòng 72–77, kịch bản cơ sở)")
    dong("", "Hiện tại", "Mức hoà vốn", "Còn cách")
    kieu = {"72": ("so", "%"), "73": ("%", "%"), "74": ("so", "%"), "75": ("x", "%"), "76": ("so", "%"), "77": ("%", "%")}
    for r, (k, kd) in kieu.items():
        c = s5["C" + r]
        dong(s5.chu("A" + r)[:44], d(s5["B" + r], k), d(c, k) if s5.so("C" + r) is not None else "—",
             d(s5["D" + r], kd) if s5.so("D" + r) is not None else "—")

    print("\nNHIỆM VỤ 4 · Tự kiểm tra (sheet 7, dòng 5–12)")
    kieu7 = {5: "%", 6: "%", 7: "x", 8: "x", 9: "", 10: "so", 11: "trieu", 12: ""}
    for r, k in kieu7.items():
        b = s7[f"B{r}"]
        gia = b if isinstance(b, str) or not k else d(b, k)
        print(f"  {s7.chu(f'A{r}')[:52]:<52} {str(gia)[:24]:>24}  → {s7.chu(f'C{r}')}")

    print(f"\nKiểm hình thức trước khi nộp: {PY} scripts/kiem_nop_bai.py")


if __name__ == "__main__":
    main()
