"""Build the public trainer ZIP with a strict file allowlist."""
import tomllib
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

ROOT = Path(__file__).resolve().parents[1]
VERSION = tomllib.loads((ROOT / "pyproject.toml").read_text(encoding="utf-8"))["project"]["version"]
FILES = ("index.html", "app.mjs", "style.css", "subnetting.mjs")
NOTICE = """CCNA Cisco - offline subnetting trainer

Extract this ZIP. In the extracted directory, start a local server:
  macOS/Linux: python3 -m http.server 8000 --bind 127.0.0.1
  Windows:     py -3 -m http.server 8000 --bind 127.0.0.1

Open http://127.0.0.1:8000/ in your browser.
You do not need an internet connection or an account.
Stop the server with Ctrl+C when finished.
"""


def main():
    dist = ROOT / "dist"
    dist.mkdir(exist_ok=True)
    out = dist / f"ccna_subnetting-{VERSION}.zip"
    files = {name: (ROOT / "subnetting" / name).read_bytes() for name in FILES}
    files["START-HERE.txt"] = NOTICE.encode("utf-8")
    with ZipFile(out, "w", compression=ZIP_DEFLATED) as archive:
        for name, data in files.items():
            entry = ZipInfo(name, date_time=(1980, 1, 1, 0, 0, 0))
            archive.writestr(entry, data, compress_type=ZIP_DEFLATED)
    print(out.name)


if __name__ == "__main__":
    main()
