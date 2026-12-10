"""Kiểm môi trường cho Lab 24: Python 3.9+, đủ file khung, đọc được file Excel."""
import subprocess
import sys
from pathlib import Path

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

goc = Path(__file__).resolve().parent
ok = True
if sys.version_info < (3, 9):
    print(f"✗ Cần Python 3.9+, đang dùng {sys.version.split()[0]}"); ok = False
for p in ["README.md", "ngay-24/CS9_Workshop.xlsx", "ngay-24/slide-trinh-bay.md", "ngay-24/AI_SUPPORT_LOG.md",
          "scripts/_chung.py", "scripts/tom_tat.py", "scripts/kiem_nop_bai.py"]:
    if not (goc / p).exists():
        print(f"✗ Thiếu {p}"); ok = False
if ok:
    chay = subprocess.run([sys.executable, str(goc / "scripts" / "tom_tat.py")], cwd=goc, capture_output=True,
                          text=True, encoding="utf-8", errors="replace", timeout=30)
    if chay.returncode != 0 or "Traceback" in chay.stderr:
        dong = (chay.stdout + chay.stderr).strip().splitlines()
        print("✗ Không đọc được ngay-24/CS9_Workshop.xlsx:\n  " + (dong[-1] if dong else "lỗi không rõ")); ok = False
try:
    origin = subprocess.run(["git", "remote", "get-url", "origin"], cwd=goc, capture_output=True,
                            text=True, timeout=10).stdout
except (OSError, subprocess.SubprocessError):
    origin = ""
if "VinUni-AI20k/K5-Track1-Day24-AI-Product-Economics" in origin:
    print("! Đây là repo đề của lớp, bạn sẽ không push được. Tạo repo của bạn bằng "
          "Use this template theo SUBMISSION.md rồi clone repo đó.")
print("Sẵn sàng" if ok else "Chưa sẵn sàng: kiểm lại repo đã tạo từ template chưa")
sys.exit(0 if ok else 1)
