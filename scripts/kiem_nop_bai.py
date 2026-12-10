"""Tự kiểm HÌNH THỨC bài Lab 24 trước khi nộp.

Cách chạy:  python3 scripts/kiem_nop_bai.py        (Windows: py scripts/kiem_nop_bai.py)
TA kiểm repo của học viên bằng bản script của repo đề:
            python3 scripts/kiem_nop_bai.py duong/dan/repo-hoc-vien

✗ = lỗi phải sửa · ! = dấu hiệu dễ mất điểm, đọc lại rồi tự quyết · ✓ = phần đó đã điền đủ.
✓ không có nghĩa là đúng hay đạt điểm: script không biết số của bạn có thật, có hợp lý không.
Script đọc giá trị Excel đã tính lúc bạn lưu file lần cuối; nó không tự tính lại công thức.
"""
import json
import re
import sys
from pathlib import Path

THU_MUC_SCRIPT = Path(__file__).resolve().parent
sys.path.insert(0, str(THU_MUC_SCRIPT))
import _chung  # noqa: E402
from _chung import PY, bo_comment, dinh_dang, doc_md, khong_dau, mo_excel, nfc, so_chu  # noqa: E402

GOC = _chung.GOC
NGAY = _chung.NGAY
FILE_EXCEL = _chung.FILE_EXCEL

loi, canh_bao = [], []


def X(msg):
    loi.append(msg)
    print(f"  ✗ {msg}")


def W(msg):
    canh_bao.append(msg)
    print(f"  ! {msg}")


def OK(msg):
    print(f"  ✓ {msg}")


# ---------------------------------------------------------------- câu chữ
def cau_dau(text):
    """Câu văn đầu tiên; không cắt sau 'vd.', 'tr.', 'TB.'."""
    text = (text or "").strip()
    return re.split(r"(?<![Vv]d\.)(?<!tr\.)(?<!TB\.)(?<=[.!?])\s+", text, maxsplit=1)[0] if text else ""


def quyet_dinh_trong(text):
    """(Quyết định nhắc tới đầu tiên, vị trí): Làm / Thử nghiệm nhỏ / Dừng, hoặc (None, None).

    So khớp có dấu, vì bỏ dấu thì "dừng" lẫn với "dùng" và "làm" có mặt ở khắp nơi.
    "không làm", "chưa nên làm" … không tính là Làm; nếu chỉ có cụm phủ định đó thì là Dừng.
    """
    t = nfc(text).lower()
    phu_dinh = re.compile(r"(?<!\w)(không|chưa|ko|đừng)\s+(nên\s+)?làm(?!\w)")
    co_phu_dinh = phu_dinh.search(t)
    t = phu_dinh.sub(lambda m: " " * len(m.group(0)), t)
    vi_tri = []
    for ten, mau in (("Thử nghiệm nhỏ", r"thử nghiệm"), ("Dừng", r"(?<!\w)dừng(?!\w)"),
                     ("Làm", r"(?<!\w)làm(?!\w)")):
        m = re.search(mau, t)
        if m:
            vi_tri.append((m.start(), ten))
    if vi_tri:
        vt, ten = min(vi_tri)
        return ten, vt
    if co_phu_dinh:
        return "Dừng", co_phu_dinh.start()
    return None, None


def goi_y_go_dau(text):
    """Nếu học viên gõ không dấu, nhắc gõ có dấu."""
    if re.search(r"\b(thu nghiem|dung|lam)\b", khong_dau(text)):
        return " Có vẻ bạn gõ không dấu: script cần đúng chữ có dấu 'Làm', 'Thử nghiệm nhỏ', 'Dừng'."
    return ""


# ---------------------------------------------------------------- README
def kiem_readme():
    print("README · mục 1")
    text = doc_md(GOC / "README.md")
    muc = text.split("## 1. Thông tin người nộp", 1)
    if len(muc) < 2:
        X("README không còn mục '## 1. Thông tin người nộp'. Lấy lại từ repo lớp.")
        return ""
    nhan = ["Họ và tên", "Mã học viên", "Lớp", "Sản phẩm AI", "Nguồn số liệu"]
    thieu = []
    nguon = ""
    for n in nhan:
        m = re.search(rf"^\s*-\s*{re.escape(n)}\s*:(.*)$", muc[1], flags=re.M)
        gia = bo_comment(m.group(1)) if m else ""
        if not gia:
            thieu.append(n)
        if n in ("Sản phẩm AI", "Nguồn số liệu"):
            nguon += " " + gia
    if thieu:
        X("README mục 1 còn trống: " + ", ".join(thieu))
    else:
        OK("README mục 1 đã điền đủ 5 dòng")
    return nguon


# ---------------------------------------------------------------- Excel
# Ô nhập phải là số. Ô là chữ thường do gõ "3.000" trên máy kiểu Mỹ, hoặc "0,4" trên Google Sheets kiểu Mỹ.
O_SO = {
    "1": [f"B{r}" for r in range(6, 19)],
    "2": ["B9", "B10", "B11", "B12", "B15", "C15", "B16", "C16", "B26", "B27"],
    "3": [f"C{r}" for r in range(7, 14)],
}

# Sheet → phần của RUBRIC, để báo ô công thức bị gõ đè thuộc phần nào.
PHAN = {"0": "thưởng", "A": "1", "1": "2", "2": "3", "4": "4", "5": "5", "6": "6", "7": "6"}


def phan_cua(ma, ref):
    if ma == "3":
        return "5" if int(re.sub(r"\D", "", ref)) >= 20 else "4"
    return PHAN.get(ma, "?")


def la_trong(b, ref):
    return b.chu(ref) == ""


def kiem_trang_thai(b, cac_o, ten, bat_buoc=()):
    """Ô tự kiểm: 'Chưa điền' là lỗi; không bắt đầu bằng 'Đạt' là cảnh báo (ô trong bat_buoc: lỗi)."""
    chua, xem, sai = [], [], []
    for r in cac_o:
        v = b.chu(r)
        if v == "" or v.startswith("Chưa điền"):
            chua.append(r)
        elif not v.startswith("Đạt"):
            (sai if r in bat_buoc else xem).append(f"{r} ({v[:40]})")
    if chua:
        X(f"{ten}: ô tự kiểm còn 'Chưa điền': {', '.join(chua)}")
    if sai:
        X(f"{ten}: ô tự kiểm phải Đạt: {'; '.join(sai)}")
    if xem:
        W(f"{ten}: ô tự kiểm chưa Đạt: {'; '.join(xem)}. Sửa nếu nhập sai; số đúng thì giữ và giải thích.")
    if not (chua or xem or sai):
        OK(f"{ten}: mọi ô tự kiểm báo Đạt")


def kiem_nguon(b, hang, cot_gia, cot_nguon, ten, can_nguon=None):
    """Mỗi dòng phải có giá trị; dòng trong can_nguon (mặc định: mọi dòng) phải có nguồn / lý do."""
    trong, khong_nguon, nguon_yeu = [], [], []
    for r in hang:
        if la_trong(b, f"{cot_gia}{r}"):
            trong.append(f"{cot_gia}{r}")
        if can_nguon is not None and r not in can_nguon:
            continue
        n = b.chu(f"{cot_nguon}{r}")
        if not n:
            khong_nguon.append(f"{cot_nguon}{r}")
        elif so_chu(n) < 3 or khong_dau(n) in {"gia dinh", "uoc luong", "tu do", "tu tinh", "nganh", "de bai"}:
            nguon_yeu.append(f"{cot_nguon}{r}")
    if trong:
        X(f"{ten}: còn ô giá trị trống: {', '.join(trong)}")
    if khong_nguon:
        X(f"{ten}: thiếu nguồn / lý do: {', '.join(khong_nguon)}")
    if nguon_yeu:
        W(f"{ten}: nguồn chỉ có nhãn, chưa có lý do hay chỗ lấy số: {', '.join(nguon_yeu)}. "
          "Ví dụ: 'Giả định: … vì … · sẽ đo bằng …', hoặc 'Đề bài 2, bảng số cho trang 1'.")
    if not (trong or khong_nguon or nguon_yeu):
        OK(f"{ten}: đủ giá trị và nguồn / lý do")


def kiem_go_de(f):
    """So tập ô có công thức với file gốc của repo đề (scripts/o_cong_thuc.json)."""
    p = THU_MUC_SCRIPT / "o_cong_thuc.json"
    if not p.exists():
        return
    goc = json.loads(p.read_text(encoding="utf-8"))
    mat = []
    for ma, cac_o in goc.items():
        b = f[ma]
        if b is None:
            continue
        mat += [(ma, r) for r in cac_o if b.cong_thuc(r) is None]
    if mat:
        theo_phan = {}
        for ma, r in mat:
            theo_phan.setdefault(phan_cua(ma, r), []).append(f"{f[ma].ten}!{r}")
        mo_ta = "; ".join(f"phần {k}: {', '.join(v[:6])}{' …' if len(v) > 6 else ''}"
                          for k, v in sorted(theo_phan.items()))
        X(f"{len(mat)} ô công thức (ô xanh) đã bị gõ đè, mất công thức ({mo_ta}). Lấy lại file gốc "
          "ngay-24/CS9_Workshop.xlsx từ repo lớp, chép lại các ô vàng của bạn sang, lưu và chạy lại.")
    else:
        OK("Không ô công thức nào bị gõ đè")


def kiem_o_so(f):
    chu = []
    for ma, cac_o in O_SO.items():
        b = f[ma]
        for r in cac_o:
            v = b.gia_tri(r)
            if isinstance(v, str) and v.strip():
                chu.append(f"{b.ten}!{r} ('{v.strip()[:15]}')")
    if chu:
        X("Ô số đang là chữ, công thức sẽ bỏ qua: " + "; ".join(chu) + ". Gõ lại số không có dấu chấm "
          "ngăn hàng nghìn (26170, không phải 26.170); số thập phân và % gõ theo kiểu máy (0,4 hoặc 0.4).")
    s1 = f["1"]
    ty_gia = s1.so("B11")
    if ty_gia is not None and not 15000 <= ty_gia <= 40000:
        hien = str(round(ty_gia, 4)).replace(".", ",")
        W(f"NV1: tỷ giá B11 = {hien}, ngoài khoảng 15.000–40.000. Gõ '26.170' trên máy kiểu Mỹ "
          "thành 26,17: gõ lại 26170.")
    for r, ten in (("B7", "token đầu vào"), ("B8", "token đầu ra")):
        x = s1.so(r)
        if x is not None and 0 < x < 10:
            W(f"NV1: {ten} ({r}) chỉ {dinh_dang(x, 'x')}: có thể '2.500' bị đọc thành 2,5. Gõ 2500.")
    for r in ("B9", "B10"):
        x = s1.so(r)
        if x is not None and x > 100:
            W(f"NV1: giá token {r} = {dinh_dang(x)} USD / 1 triệu token, cao bất thường. Kiểm lại đơn vị.")


def kiem_excel(nguon_readme):
    print("\nFile Excel · ngay-24/CS9_Workshop.xlsx")
    if not FILE_EXCEL.exists():
        cac = sorted(p.name for p in NGAY.glob("*.xlsx")) if NGAY.exists() else []
        X("Không thấy ngay-24/CS9_Workshop.xlsx" + (f" (đang có: {', '.join(cac)}). Đổi tên đúng như trên."
                                                     if cac else "."))
        return None
    f = mo_excel(FILE_EXCEL)
    thieu = f.thieu_sheet()
    if thieu:
        X("File thiếu sheet: " + ", ".join(thieu) + ". Dùng đúng file của repo, không xoá hay đổi tên sheet.")
        return None
    chua, tong = f.cong_thuc_chua_tinh()
    if tong and chua > tong * 0.5:
        X(f"{chua}/{tong} ô công thức chưa có giá trị tính sẵn. Mở file bằng Excel, Google Sheets hoặc "
          "LibreOffice, lưu lại dạng .xlsx rồi chạy lại.")
        return None
    s0, sA, s1, s2, s3, s4, s5, s7 = (f[m] for m in "0A123457")

    kiem_go_de(f)
    kiem_o_so(f)

    # NV0
    tt = [s0.chu(f"B{r}") for r in range(5, 11)]
    sai = [f"B{r}" for r, v in zip(range(5, 11), tt) if khong_dau(v) not in {"co", "chua"}]
    if sai:
        X(f"Sheet 0_Đầu vào: {', '.join(sai)} phải là 'Có' hoặc 'Chưa'")
    else:
        co_khong_ghi_chu = [f"E{r}" for r, v in zip(range(5, 11), tt) if khong_dau(v) == "co" and la_trong(s0, f"E{r}")]
        if co_khong_ghi_chu:
            W(f"Sheet 0_Đầu vào: dòng 'Có' chưa ghi tên file hoặc link ở {', '.join(co_khong_ghi_chu)}. "
              "Không có nguồn thì không được điểm thưởng.")
        else:
            OK(f"Sheet 0_Đầu vào: 6 dòng Có/Chưa, {tt.count('Có')} đầu vào có sẵn")
        if khong_dau(tt[5]) == "chua" and not re.search(r"de( bai)? [123]", khong_dau(s0.chu("E10") + " " + nguon_readme)):
            W("Sheet 0_Đầu vào: dòng 10 'Chưa' (không có sản phẩm nhóm) mà chưa ghi đề đã chọn (Đề bài 1, 2 hoặc 3) "
              "ở E10 hoặc README.")
    de = re.search(r"de( bai)? ([123])", khong_dau(s0.chu("E10") + " " + nguon_readme))
    de = de.group(2) if de else None

    # Phần A
    kiem_trang_thai(sA, ["G23", "G25", "G27", "G29", "G31", "G33", "G41", "G46", "G50", "G51", "G52", "G53",
                         "G62", "G64", "G67", "G68", "G70", "G71", "G72"], "Phần A · ba báo cáo")
    g_trong = [f"G{r}" for r in range(7, 18) if la_trong(sA, f"G{r}")]
    if g_trong:
        X(f"Phần A · Bài 1: chưa ghi 'Có/Không · vì sao' ở {', '.join(g_trong)}")
    cau = [f"câu {i} (C{r})" for i, r in ((1, 75), (2, 76), (3, 77)) if so_chu(sA.chu(f"C{r}")) < 5]
    if cau:
        X(f"Phần A: chưa trả lời {', '.join(cau)}")
    else:
        OK("Phần A: đã trả lời câu 1–3")

    # NV1
    kiem_nguon(s1, range(5, 19), "B", "D", "NV1 · sheet 1 dòng 5–18", can_nguon=range(6, 19))
    if s1.chu("D9") and not re.search(r"\d{1,2}/\d{1,2}(/\d{2,4})?|(19|20)\d{2}|thang \d{1,2}|de( bai)? [123]",
                                      khong_dau(s1.chu("D9") + " " + s1.chu("D10"))):
        W("NV1: nguồn giá token (D9) chưa có ngày tra giá. Ghi tên mô hình và ngày, ví dụ '… · tra 04/10/2026'.")
    b24 = s1.so("B24")
    if not b24 or b24 <= 0:
        X("NV1: tổng chi phí mỗi việc (sheet 1, B24) đang bằng 0. Điền B6:B18 rồi mở và lưu lại file.")
    else:
        b25 = s1.so("B25") or 0
        if b25 < 0.3:
            W(f"NV1: phần chìm chỉ {dinh_dang(b25, '%')} tiền gọi AI (dưới 30%). Rà lại khoản bị quên, "
              "hoặc giải thích vì sao đủ ở sheet 7.")

    # NV2
    theo_nguoi_dung = "theo nguoi dung" in khong_dau(s2.chu("B6"))
    bo_b11 = theo_nguoi_dung and not s2.so("B11")
    hang2 = [r for r in range(5, 13) if not (bo_b11 and r == 11)]
    kiem_nguon(s2, hang2, "B", "D", "NV2 · sheet 2 dòng 5–12", can_nguon=[5, 8, 9, 10, 11, 12])
    o_khach = [r for r in ("B15", "C15", "B16", "C16") if la_trong(s2, r)]
    if o_khach:
        X(f"NV2: chưa điền tỷ trọng hoặc số việc của nhóm khách: {', '.join(o_khach)}")
    if la_trong(s2, "I15") or la_trong(s2, "I16"):
        W("NV2: chưa ghi nguồn tỷ trọng và mức dùng của hai nhóm khách (I15, I16)")
    if la_trong(s2, "B26") or la_trong(s2, "D26"):
        X("NV2: chưa điền lương người được thay (B26) hoặc nguồn (D26)")
    if bo_b11:
        OK("NV2: tính tiền theo người dùng, không thu phí vượt: bỏ qua B11 và ô tự kiểm B19")
        kiem_trang_thai(s2, ["B18"], "NV2 · tỷ trọng", bat_buoc=["B18"])
    else:
        kiem_trang_thai(s2, ["B18", "B19"], "NV2 · tỷ trọng và giá sàn", bat_buoc=["B18"])
    if de == "2" and not s2.so("B27"):
        W("NV2: làm Đề bài 2 (bán qua đối tác) mà tỷ lệ chia đối tác B27 vẫn là 0%. Kiểm lại đề.")

    # NV3
    kiem_nguon(s3, range(7, 14), "C", "F", "NV3 · sheet 3 cơ sở dòng 7–13")
    kiem_trang_thai(s3, ["B21", "B22"], "NV3 · kịch bản xấu đủ sốc")
    chua4 = [c + "13" for c in "BCD" if s4.chu(c + "13").startswith("Chưa điền")]
    if chua4:
        X(f"NV3: sheet 4 báo 'Chưa điền trang 2–3' ở {', '.join(chua4)}")
    if s5.chu("B66") == "Chưa đủ số liệu":
        X("NV3: bảng độ nhạy chưa ra biến nguy hiểm nhất (sheet 5, B66)")

    # NV4
    print("\nNV4 · Ghi chú quyết định (sheet 7)")
    cau7 = {1: "A15", 2: "A18", 3: "A21", 4: "A24", 5: "A27"}
    text7 = {i: s7.chu(r) for i, r in cau7.items()}
    trong7 = [f"câu {i} ({cau7[i]})" for i, t in text7.items() if so_chu(t) < 8]
    if trong7:
        X("Chưa viết hoặc quá ngắn: " + ", ".join(trong7))
    tong_chu = sum(so_chu(t) for t in text7.values())
    if not trong7:
        OK(f"Đủ 5 câu, khoảng {tong_chu} chữ")
    if tong_chu and (tong_chu < 120 or tong_chu > 450):
        W(f"5 câu đang khoảng {tong_chu} chữ; đề yêu cầu khoảng 200 chữ, mỗi câu 1–3 câu văn.")
    qd, vt = quyet_dinh_trong(cau_dau(text7[1]))
    if text7[1] and not qd:
        X("Câu 1 chưa mở đầu bằng quyết định: Làm / Thử nghiệm nhỏ / Dừng." + goi_y_go_dau(cau_dau(text7[1])))
    elif text7[1] and vt > 25:
        W(f"Câu 1: quyết định '{qd}' nằm sau phần mở đầu. RUBRIC 6a chấm câu 1 'mở bằng' quyết định.")
    if qd == "Thử nghiệm nhỏ" and not re.search(r"\d", text7[1]):
        W("Câu 1 chọn Thử nghiệm nhỏ nhưng chưa có quy mô và thời hạn bằng số")
    het_tien = s5.so("D47")
    ke_hoach = (r"cat giam|cat bot|cat chi|hoan tuyen|hoan chi|giam chi phi|giam quang cao|giam tuyen|thu hep"
                r"|tam dung|giam dot|giam quy mo")
    if het_tien is not None and het_tien < 12 and not re.search(ke_hoach, khong_dau(" ".join(text7.values()))):
        W(f"Kịch bản xấu hết tiền tháng {het_tien:.0f} (< 12) mà 5 câu chưa nói kế hoạch cắt giảm cụ thể "
          "(cắt giảm gì, hoãn tuyển, thu hẹp …)")
    kiem_cau4(text7[4])
    b66 = s5.chu("B66")
    if b66 and b66 != "Chưa đủ số liệu" and text7[3]:
        loi_bien = re.sub(r"\s+(tang|giam)(\s.*)?$", "", khong_dau(b66)).strip()
        if loi_bien and loi_bien not in khong_dau(text7[3]):
            W(f"Câu 3 chưa nhắc biến nguy hiểm nhất mà file tính ra: '{b66}'. Nếu bạn chọn biến khác, nói vì sao.")
    co_muc = [m for m in (s5.so(f"C{r}") for r in range(72, 78)) if m is not None]
    so_trong_cau5 = so_trong(text7[5])
    khop = sum(1 for m in co_muc if any(gan_bang(m, x) for x in so_trong_cau5))
    if text7[5] and co_muc and khop < min(4, len(co_muc)):
        W(f"Câu 5: mới khớp {khop}/{len(co_muc)} mức cảnh báo ở sheet 5 dòng 72–77 (cột C); RUBRIC 6c cần ≥ 4. "
          "Chép các mức tự tính, làm tròn cũng được.")
    return f


def kiem_cau4(text):
    """Luật xử lý: đủ 4 từ khoá NẾU – TRONG – THÌ – KHÔNG THÌ, đúng thứ tự."""
    if not text:
        return
    t = nfc(text).lower()
    m_khong_thi = re.search(r"không\s+thì", t)
    t_bo = re.sub(r"không\s+thì", lambda m: " " * len(m.group(0)), t)
    m_neu = re.search(r"(?<!\w)nếu(?!\w)", t)
    bat_dau = m_neu.end() if m_neu else 0
    m_trong = re.compile(r"(?<!\w)trong(?!\w)").search(t, bat_dau)
    m_thi = re.compile(r"(?<!\w)thì(?!\w)").search(t_bo, m_trong.end() if m_trong else bat_dau)
    thieu = [k for k, m in (("NẾU", m_neu), ("TRONG", m_trong), ("THÌ", m_thi), ("KHÔNG THÌ", m_khong_thi)) if not m]
    if thieu:
        X(f"Câu 4 (luật xử lý) thiếu phần: {', '.join(thieu)} (cần theo thứ tự NẾU – TRONG – THÌ – KHÔNG THÌ)")
    elif m_khong_thi.start() < m_thi.start():
        W("Câu 4: KHÔNG THÌ đứng trước THÌ. Viết theo thứ tự NẾU – TRONG – THÌ – KHÔNG THÌ.")
    else:
        OK("Câu 4 có đủ 4 từ khoá theo thứ tự (script không chấm nội dung từng phần)")
    if len(re.findall(r"\d", text)) < 2:
        W("Câu 4: luật xử lý chưa có ngưỡng và thời gian bằng số")


# ---------------------------------------------------------------- số trong văn bản
DON_VI = {"tỷ": 1e9, "tỉ": 1e9, "ty": 1e9, "ti": 1e9, "triệu": 1e6, "trieu": 1e6, "tr": 1e6,
          "nghìn": 1e3, "nghin": 1e3, "ngàn": 1e3, "ngan": 1e3, "k": 1e3}


def so_trong(text):
    """Các con số trong văn bản tiếng Việt, đã quy đơn vị (1,27 tỷ → 1,27e9; 73,7% → 0,737)."""
    text = nfc(text or "")
    text = re.sub(r"[−–—](?=\s*\d)", "-", text)                          # dấu trừ Unicode
    text = re.sub(r"\(\s*(\d[\d.,\s]*\s*[^\W\d_]*)\s*\)", r"-\1", text)  # số âm kế toán: (3,19 tỷ)
    while True:                                                           # 1 265 447 717 → 1265447717
        moi = re.sub(r"(?<=\d) (?=\d{3}(?!\d))", "", text)
        if moi == text:
            break
        text = moi
    kq = []
    mau = r"(-?\d[\d.,]*)\s*(%|tỷ|tỉ|ty|ti|triệu|trieu|tr|nghìn|nghin|ngàn|ngan|k|đồng|dong|đ|vnd)?(?![\w])"
    for m in re.finditer(mau, text, flags=re.I):
        so, dv = m.group(1).rstrip(".,"), (m.group(2) or "").lower()
        if re.fullmatch(r"-?\d{1,3}(\.\d{3})+", so):
            so = so.replace(".", "")
        elif re.fullmatch(r"-?\d{1,3}(,\d{3}){2,}(\.\d+)?", so):       # kiểu Mỹ 9,999,999
            so = so.replace(",", "")
        elif "," in so:
            so = so.replace(".", "").replace(",", ".")
        try:
            x = float(so)
        except ValueError:
            continue
        if dv == "%":
            x /= 100
        else:
            x *= DON_VI.get(dv, 1)
        kq.append(x)
    return kq


def gan_bang(goc, x, sai=0.03):
    if goc is None:
        return False
    if abs(goc) < 1e-9:
        return abs(x) < 1e-6
    return abs(x - goc) <= abs(goc) * sai or abs(x - goc) < 0.6 and abs(goc) >= 1


def in_so(x, kieu):
    if isinstance(x, str):
        return x
    if kieu == "%":
        return dinh_dang(x, "%")
    if kieu == "đ":
        return dinh_dang(x) + " đ"
    if kieu == "trieu":
        return dinh_dang(x, "trieu")
    if kieu == "lan":
        return dinh_dang(x, "x") + " lần"
    return dinh_dang(x, "x")


# ---------------------------------------------------------------- slide
def tach_slide(text):
    """{1: nội dung, 2: …, 3: …}; nhận '## Slide N', không thấy thì lấy theo thứ tự các mục '##'."""
    phan = re.split(r"^##\s+", text, flags=re.M)[1:]
    ket = {}
    con_lai = []
    for x in phan:
        tieu_de, _, noi_dung = x.partition("\n")
        m = re.match(r"slide\s*(\d)", khong_dau(tieu_de))
        if m:
            ket[int(m.group(1))] = bo_comment(noi_dung)
        elif "link" not in khong_dau(tieu_de):
            con_lai.append(bo_comment(noi_dung))
    for i in (1, 2, 3):
        if i not in ket and con_lai:
            ket[i] = con_lai.pop(0)
    return ket


def tim_goc(f, ten):
    """(giá trị trong file, kiểu in) cho một dòng của bảng Slide 2, hoặc None nếu nhãn lạ."""
    s1, s4, s5 = f["1"], f["4"], f["5"]
    cot = "D" if "xau" in ten else "C"
    if "chi phi" in ten and "viec" in ten:
        return s1["B24"], "đ"
    if "bien" in ten:
        return s4[cot + "7"], "%"
    if "ltv" in ten and "cac" in ten:
        return s4[cot + "11"], "lan"
    if "ltv" in ten:
        return s4[cot + "9"], "đ"
    if "hoan von" in ten:
        return s4[cot + "12"], "thang"
    if "npv" in ten:
        return s5[cot + "44"], "trieu"
    if "het tien" in ten:
        return s5[("C" if "co so" in ten else "D") + "47"], "thang"
    return None


def kiem_slide(f):
    print("\nNV5 · ngay-24/slide-trinh-bay.md")
    p = NGAY / "slide-trinh-bay.md"
    if not p.exists():
        X("Thiếu ngay-24/slide-trinh-bay.md")
        return
    sl = tach_slide(doc_md(p))
    s1, s2, s3 = sl.get(1, ""), sl.get(2, ""), sl.get(3, "")
    if not sl:
        X("Không thấy tiêu đề '## Slide 1', '## Slide 2', '## Slide 3'. Lấy lại khung từ repo lớp.")
    for ten, nd in (("Slide 1", s1), ("Slide 3", s3)):
        if so_chu(re.sub(r"[-|*:]", " ", nd)) < 8:
            X(f"{ten} còn trống")
    dau = cau_dau(s1)
    qd_slide, _ = quyet_dinh_trong(dau)
    gia = r"\d[\d.,]*\s*(k|đ|đồng|vnd|nghìn|ngàn|triệu|tr|usd|\$)(?!\w)|/\s*(tháng|việc|bài|khách|tài khoản)"
    if s1 and not qd_slide:
        X("Slide 1: câu đầu chưa có quyết định (Làm / Thử nghiệm nhỏ / Dừng)." + goi_y_go_dau(dau))
    elif s1 and not re.search(gia, nfc(dau).lower()):
        W("Slide 1: câu đầu chưa có giá bán kèm đơn vị tiền (ví dụ '499.000 đồng/tháng')")
    elif s1:
        OK(f"Slide 1: câu đầu có quyết định ({qd_slide}) và giá")
    if f is not None and qd_slide:
        qd7, _ = quyet_dinh_trong(cau_dau(f["7"].chu("A15")))
        if qd7 and qd7 != qd_slide:
            X(f"Slide 1 nói '{qd_slide}' nhưng sheet 7 câu 1 nói '{qd7}'")
    # Slide 2: bảng con số, đối chiếu với file
    hang = [h for h in (r.strip() for r in s2.splitlines()) if h.startswith("|") and not set(h) <= set("|-: ")]
    hang = [[o.strip() for o in h.strip("|").split("|")] for h in hang[1:]]
    hang = [h for h in hang if len(h) > 1]
    if not hang:
        X("Slide 2: không thấy bảng con số")
        return
    trong2 = [h[0] for h in hang if not bo_comment(h[1])]
    if trong2:
        X("Slide 2: còn trống giá trị: " + ", ".join(trong2))
        return
    if f is None:
        return
    lech, chua, khop = [], [], 0
    for h in hang:
        g = tim_goc(f, khong_dau(h[0]))
        if g is None:
            chua.append(f"{h[0]} (nhãn khác mẫu)")
            continue
        goc, kieu = g
        so = so_trong(h[1])
        if goc is None or isinstance(goc, str):
            # Ví dụ tháng hết tiền: file ghi "Không hết tiền trong 24 tháng".
            if so and goc:
                lech.append(f"{h[0]} (file: {goc})")
            else:
                khop += 1
            continue
        if not so:
            if "het tien" in khong_dau(h[0]):
                lech.append(f"{h[0]} (file: tháng {in_so(goc, kieu)}, slide không có số)")
            else:
                chua.append(f"{h[0]} (không đọc được số)")
        elif gan_bang(goc, so[0]):
            # Chỉ so số đầu tiên trong ô: "12 tháng (file ghi 1,8)" là lệch.
            khop += 1
        else:
            lech.append(f"{h[0]} (file: {in_so(goc, kieu)})")
    if lech:
        W("Slide 2: số không khớp file Excel: " + "; ".join(lech) + ". Kịch bản cơ sở, trừ dòng ghi 'xấu'.")
    if chua:
        W("Slide 2: chưa đối chiếu được: " + "; ".join(chua))
    if not lech and not chua:
        OK(f"Slide 2: khớp file Excel ở {khop}/{len(hang)} dòng")
    else:
        print(f"    (khớp {khop}/{len(hang)} dòng)")


# ---------------------------------------------------------------- AI log
def kiem_ai_log():
    print("\nAI log · ngay-24/AI_SUPPORT_LOG.md")
    p = NGAY / "AI_SUPPORT_LOG.md"
    if not p.exists():
        X("Thiếu ngay-24/AI_SUPPORT_LOG.md")
        return
    text = bo_comment(doc_md(p))
    if re.search(r"^\s*Không dùng AI trong bài này\.?\s*$", text, flags=re.M):
        OK("Khai không dùng AI")
        return
    hang = [h for h in text.splitlines() if h.strip().startswith("|") and not set(h.strip()) <= set("|-: ")][1:]
    du = [h for h in hang if sum(1 for o in h.strip().strip("|").split("|") if o.strip()) >= 4]
    if not du:
        X("AI log chưa có dòng nào đủ 4 cột, và cũng chưa ghi 'Không dùng AI trong bài này.'")
    else:
        OK(f"AI log có {len(du)} dòng đủ 4 cột")


def main():
    global GOC, NGAY, FILE_EXCEL
    if len(sys.argv) > 1:
        GOC = Path(sys.argv[1]).resolve()
        NGAY = GOC / "ngay-24"
        FILE_EXCEL = NGAY / "CS9_Workshop.xlsx"
        if not (GOC / "README.md").exists():
            print(f"  ✗ {GOC} không phải thư mục repo bài làm (không có README.md).")
            sys.exit(1)
        print(f"Kiểm bài Lab 24 · {GOC.name} · chỉ kiểm hình thức\n")
    else:
        print("Kiểm bài Lab 24 · chỉ kiểm hình thức\n")
    nguon = kiem_readme() or ""
    f = kiem_excel(nguon)
    kiem_slide(f)
    kiem_ai_log()
    print()
    if loi:
        print(f"Chưa sẵn sàng nộp: {len(loi)} lỗi ✗, {len(canh_bao)} cảnh báo !")
        print(f"Sửa xong, lưu lại file Excel, rồi chạy lại: {PY} scripts/kiem_nop_bai.py")
        sys.exit(1)
    print(f"Sẵn sàng nộp ({len(canh_bao)} cảnh báo ! cần đọc lại). Commit, push, rồi nộp link repo trên LMS.")


if __name__ == "__main__":
    main()
