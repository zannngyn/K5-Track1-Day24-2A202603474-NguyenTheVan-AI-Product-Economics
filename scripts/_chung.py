"""Hàm dùng chung cho script Lab 24: đọc file Excel CS9 (.xlsx) bằng thư viện chuẩn.

Script KHÔNG tính lại công thức. Nó đọc giá trị mà Excel, Google Sheets hay LibreOffice
đã tính sẵn và lưu trong file. Vì vậy phải mở file bằng một trong các phần mềm đó và lưu lại
sau lần sửa cuối.
"""
import os
import re
import sys
import unicodedata
import zipfile
from pathlib import Path
from xml.etree import ElementTree as ET

GOC = Path(__file__).resolve().parent.parent
NGAY = GOC / "ngay-24"
FILE_EXCEL = NGAY / "CS9_Workshop.xlsx"
PY = "py" if os.name == "nt" else "python3"

_M = "{http://schemas.openxmlformats.org/spreadsheetml/2006/main}"
_R = "{http://schemas.openxmlformats.org/officeDocument/2006/relationships}id"

# Tên sheet chuẩn. Đổi tên nhẹ vẫn tìm được: bỏ dấu, "7 Quyết định", "1. Chi phí mỗi việc".
SHEET = {
    "0": "0_Đầu vào",
    "A": "A_Tài chính căn bản",
    "1": "1_Chi phí mỗi việc",
    "2": "2_Định giá",
    "3": "3_Giả định",
    "4": "4_Chỉ số mỗi khách",
    "5": "5_Dòng tiền & hiệu quả",
    "6": "6_Hiệu quả nội bộ",
    "7": "7_Quyết định",
}

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")


def nfc(s):
    return unicodedata.normalize("NFC", s or "")


def khong_dau(s):
    """Chữ thường, bỏ dấu tiếng Việt, gộp khoảng trắng: dùng để so khớp lỏng."""
    s = nfc(s).replace("đ", "d").replace("Đ", "D")
    s = "".join(c for c in unicodedata.normalize("NFD", s) if unicodedata.category(c) != "Mn")
    return re.sub(r"\s+", " ", s.lower()).strip()


class LoiFile(Exception):
    """File không đọc được như một file CS9 .xlsx."""


class Bang:
    """Một sheet: tra ô theo địa chỉ, ví dụ b["B24"]."""

    def __init__(self, ten, o):
        self.ten = ten
        self._o = o  # ref -> (công thức hoặc None, giá trị đã tính hoặc None)

    def gia_tri(self, ref):
        return self._o.get(ref, (None, None))[1]

    def cong_thuc(self, ref):
        return self._o.get(ref, (None, None))[0]

    def __getitem__(self, ref):
        return self.gia_tri(ref)

    def so(self, ref):
        """Giá trị dạng số, hoặc None nếu ô trống hay là chữ."""
        v = self.gia_tri(ref)
        if isinstance(v, (int, float)) and not isinstance(v, bool):
            return float(v)
        return None

    def chu(self, ref):
        """Giá trị dạng chữ đã strip ('' nếu trống)."""
        v = self.gia_tri(ref)
        if v is None:
            return ""
        if isinstance(v, float) and v.is_integer():
            v = int(v)
        return nfc(str(v)).strip()

    def cac_o_cong_thuc(self):
        return [(r, f, v) for r, (f, v) in self._o.items() if f is not None]


class SoLam:
    """Toàn bộ file CS9 đã mở."""

    def __init__(self, duong_dan=FILE_EXCEL):
        self.duong_dan = Path(duong_dan)
        if not self.duong_dan.exists():
            raise LoiFile(f"Không thấy {self._ten()}.")
        try:
            z = zipfile.ZipFile(self.duong_dan)
        except zipfile.BadZipFile:
            raise LoiFile(f"{self._ten()} không phải file .xlsx (có thể là .numbers, .xls, "
                          "hoặc file Google Sheets chưa tải về). Xuất lại dạng Microsoft Excel (.xlsx).")
        with z:
            ten = set(z.namelist())
            if "xl/workbook.xml" not in ten:
                raise LoiFile(f"{self._ten()} không có cấu trúc .xlsx chuẩn.")
            chuoi = self._chuoi_chung(z, ten)
            wb = ET.fromstring(z.read("xl/workbook.xml"))
            rels = ET.fromstring(z.read("xl/_rels/workbook.xml.rels"))
            dich = {r.get("Id"): r.get("Target") for r in rels}
            self.sheets = {}
            ds_sheet = wb.find(f"{_M}sheets")
            if ds_sheet is None:
                raise LoiFile(f"{self._ten()} lưu dạng Strict Open XML hoặc dạng lạ. Mở file rồi Save As "
                              "'Excel Workbook (.xlsx)' thường, không chọn Strict.")
            for s in ds_sheet:
                dich_den = dich.get(s.get(_R), "")
                dich_den = dich_den.lstrip("/")
                if not dich_den.startswith("xl/"):
                    dich_den = "xl/" + dich_den
                if dich_den in ten:
                    self.sheets[nfc(s.get("name"))] = (z, dich_den)
            self._bang = {}
            for ma, ten_sheet in SHEET.items():
                that = self._tim_sheet(ma, ten_sheet)
                if that:
                    self._bang[ma] = Bang(that, self._doc_sheet(z, self.sheets[that][1], chuoi))

    def _ten(self):
        try:
            return str(self.duong_dan.relative_to(GOC))
        except ValueError:
            return str(self.duong_dan)

    @staticmethod
    def _chuoi_chung(z, ten):
        if "xl/sharedStrings.xml" not in ten:
            return []
        goc = ET.fromstring(z.read("xl/sharedStrings.xml"))
        return ["".join(t.text or "" for t in si.iter(f"{_M}t")) for si in goc.findall(f"{_M}si")]

    def _tim_sheet(self, ma, ten_sheet):
        if ten_sheet in self.sheets:
            return ten_sheet
        muc = khong_dau(ten_sheet)
        for t in self.sheets:
            if khong_dau(t) == muc:
                return t
        # Chấp nhận tên bắt đầu bằng mã sheet rồi "_", ".", "-" hoặc khoảng trắng, ví dụ "1. Chi phi"
        phan_sau = muc.split("_", 1)[1][:4]
        for t in self.sheets:
            m = re.match(r"\s*([0-9a])\s*[_.\-\s]\s*(.*)", khong_dau(t))
            if m and m.group(1) == ma.lower() and m.group(2)[:4] == phan_sau:
                return t
        return None

    @staticmethod
    def _doc_sheet(z, duong, chuoi):
        o = {}
        goc = ET.fromstring(z.read(duong))
        for c in goc.iter(f"{_M}c"):
            ref = c.get("r")
            f = c.find(f"{_M}f")
            v = c.find(f"{_M}v")
            t = c.get("t")
            gia = None
            if t == "inlineStr":
                is_ = c.find(f"{_M}is")
                gia = "".join(x.text or "" for x in is_.iter(f"{_M}t")) if is_ is not None else None
            elif v is not None and v.text is not None:
                if t == "s":
                    gia = chuoi[int(v.text)]
                elif t in ("str", "e"):
                    gia = v.text
                elif t == "b":
                    gia = v.text == "1"
                else:
                    try:
                        gia = float(v.text)
                    except ValueError:
                        gia = v.text
            # Công thức dùng chung chỉ có <f si=".."/> rỗng: vẫn là ô công thức.
            cong_thuc = (f.text or "=") if f is not None else None
            o[ref] = (cong_thuc, gia)
        return o

    def thieu_sheet(self):
        return [SHEET[m] for m in SHEET if m not in self._bang and m != "6"]

    def __getitem__(self, ma):
        return self._bang.get(ma)

    def cong_thuc_chua_tinh(self):
        """Số ô công thức không có giá trị đã tính (file chưa được mở và lưu bằng phần mềm bảng tính)."""
        dem = tong = 0
        for b in self._bang.values():
            for _r, _f, v in b.cac_o_cong_thuc():
                tong += 1
                if v is None:
                    dem += 1
        return dem, tong


def mo_excel(duong_dan=FILE_EXCEL):
    """Mở file; lỗi thì in lời nhắc và thoát."""
    try:
        return SoLam(duong_dan)
    except LoiFile as e:
        print(f"  ✗ {e}")
        sys.exit(1)


def dinh_dang(x, kieu="so"):
    """In số kiểu Việt Nam: 1.234.567 · 12,3% · 10,9 lần."""
    if x is None:
        return "—"
    if isinstance(x, str):
        return x
    if kieu == "%":
        s = f"{x * 100:,.1f}%"
    elif kieu == "x":
        s = f"{x:,.1f}"
    elif kieu == "trieu":
        s = f"{x / 1e6:,.1f} triệu"
    else:
        s = f"{x:,.0f}"
    return s.replace(",", "\x00").replace(".", ",").replace("\x00", ".")


def doc_md(duong_dan):
    p = Path(duong_dan)
    du_lieu = p.read_bytes()
    try:
        if du_lieu[:2] in (b"\xff\xfe", b"\xfe\xff"):
            text = du_lieu.decode("utf-16")
        else:
            text = du_lieu.decode("utf-8-sig")
    except UnicodeDecodeError:
        print(f"  ✗ {p.name} không lưu dạng UTF-8. Mở file, Save As với Encoding UTF-8 rồi chạy lại.")
        sys.exit(1)
    return nfc(text)


def bo_comment(text):
    return re.sub(r"<!--.*?-->", "", text or "", flags=re.S).strip()


def so_chu(text):
    return len(re.findall(r"\w+", text or ""))
