from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

root = Path(__file__).resolve().parent
ex5 = root / "ex5"
source = ex5 / "starter" / "device-api"

if (root / "AGENTS.md").read_bytes() != (source / "AGENTS.md").read_bytes():
    sys.exit("Hai bản AGENTS.md khác nhau.")

# Dựng hai commit gốc ở thư mục tạm rồi kiểm tra mã nguồn đã nộp.
with tempfile.TemporaryDirectory(prefix="ex5_") as temp:
    repo = Path(temp) / "device-api"
    subprocess.run(["node", ex5 / "starter" / "setup-repo.js",
                    "--target", repo, "--base-only"], check=True)
    shutil.copytree(source, repo, dirs_exist_ok=True,
                    ignore=shutil.ignore_patterns(".git", "node_modules"))
    result = subprocess.run([sys.executable, ex5 / "check.py", "--part", "2", temp])
    sys.exit(result.returncode)
