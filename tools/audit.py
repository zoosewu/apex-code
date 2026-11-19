"""檢查各專案是否依最新接入指引完成：指引版本標記、截圖、captions.json。

用法：
  py tools/audit.py            有本機路徑讀本機，沒有讀 GitHub（main/master 分支）
  py tools/audit.py --remote   全部讀 GitHub（確認已 push）
"""
import json
import re
import struct
import sys
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SOURCES = json.loads((ROOT / "tools/sources.json").read_text(encoding="utf-8"))
LATEST = SOURCES["integrationVersion"]
MARKER = re.compile(r"apex-code-integration:\s*v(\d+)")
# 加入版本標記前的段落標題，視為 v1（相容，不要求專案補標記）
LEGACY_V1 = "## 作品集（apex-code）"
SHOT = re.compile(r"^(\d{2})-([a-z0-9-]+?)(?:\.(zh-TW|en))?\.(png|webp|jpe?g)$")
AGENT_FILES = ["CLAUDE.md", "AGENTS.md"]


def fetch(url: str) -> bytes | None:
    req = urllib.request.Request(url, headers={"User-Agent": "apex-code-audit"})
    try:
        with urllib.request.urlopen(req, timeout=20) as r:
            return r.read()
    except urllib.error.HTTPError as e:
        if e.code == 404:
            return None
        raise


class Local:
    def __init__(self, path: Path):
        self.path = path
        self.where = str(path)

    def read(self, rel: str) -> bytes | None:
        f = self.path / rel
        return f.read_bytes() if f.is_file() else None

    def list(self, rel: str) -> list[str] | None:
        d = self.path / rel
        return sorted(p.name for p in d.iterdir() if p.is_file()) if d.is_dir() else None


class Remote:
    def __init__(self, repo: str, branch: str):
        self.repo, self.branch = repo, branch
        self.where = f"github:{repo}@{branch}"

    def read(self, rel: str) -> bytes | None:
        return fetch(f"https://raw.githubusercontent.com/{self.repo}/{self.branch}/{rel}")

    def list(self, rel: str) -> list[str] | None:
        data = fetch(f"https://api.github.com/repos/{self.repo}/contents/{rel}?ref={self.branch}")
        return None if data is None else sorted(i["name"] for i in json.loads(data) if i["type"] == "file")


def image_size(data: bytes) -> tuple[int, int] | None:
    if data[:8] == b"\x89PNG\r\n\x1a\n":
        return struct.unpack(">II", data[16:24])
    if data[:4] == b"RIFF" and data[8:12] == b"WEBP":
        chunk = data[12:16]
        if chunk == b"VP8X":
            return int.from_bytes(data[24:27], "little") + 1, int.from_bytes(data[27:30], "little") + 1
        if chunk == b"VP8 ":
            w, h = struct.unpack("<HH", data[26:30])
            return w & 0x3FFF, h & 0x3FFF
        if chunk == b"VP8L":
            b = int.from_bytes(data[21:25], "little")
            return (b & 0x3FFF) + 1, ((b >> 14) & 0x3FFF) + 1
    if data[:2] == b"\xff\xd8":
        i = 2
        while i + 9 < len(data):
            if data[i] != 0xFF:
                i += 1
                continue
            marker, length = data[i + 1], int.from_bytes(data[i + 2:i + 4], "big")
            if 0xC0 <= marker <= 0xCF and marker not in (0xC4, 0xC8, 0xCC):
                h, w = struct.unpack(">HH", data[i + 5:i + 9])
                return w, h
            i += 2 + length
    return None


def audit(src) -> list[str]:
    problems = []

    # 1. 指引版本標記
    versions = []
    for name in AGENT_FILES:
        text = src.read(name)
        if text:
            text = text.decode("utf-8", "replace")
            versions += [int(v) for v in MARKER.findall(text)]
            if LEGACY_V1 in text:
                versions.append(1)
    if not versions:
        problems.append("CLAUDE.md / AGENTS.md 沒有 apex-code-integration 標記")
    elif max(versions) < LATEST:
        problems.append(f"指引版本 v{max(versions)}，最新為 v{LATEST}")

    # 2. 截圖
    files = src.list("docs/screenshots")
    if files is None:
        problems.append("沒有 docs/screenshots/")
        return problems
    shots = [f for f in files if f != "captions.json"]
    keys: dict[str, set[str | None]] = {}
    for f in shots:
        m = SHOT.match(f)
        if not m:
            problems.append(f"檔名不符規格：{f}")
            continue
        keys.setdefault(f"{m[1]}-{m[2]}", set()).add(m[3])
        size = image_size(src.read(f"docs/screenshots/{f}") or b"")
        if not size:
            problems.append(f"讀不出尺寸：{f}")
        elif size[0] < 1280 or not 1.5 <= size[0] / size[1] <= 1.7:
            problems.append(f"尺寸 {size[0]}×{size[1]} 不符（寬 ≥ 1280、比例 1.5–1.7）：{f}")
    if not 1 <= len(keys) <= 5:
        problems.append(f"截圖 {len(keys)} 組，應為 1–5 組")
    numbers = sorted(k[:2] for k in keys)
    if numbers != [f"{i:02d}" for i in range(1, len(numbers) + 1)]:
        problems.append(f"編號不連續：{numbers}")
    for k, langs in keys.items():
        if langs not in ({None}, {"zh-TW", "en"}):
            problems.append(f"{k}：語言版本應為「無語言」或「zh-TW + en」，實際 {sorted(map(str, langs))}")

    # 3. captions.json
    raw = src.read("docs/screenshots/captions.json")
    if raw is None:
        problems.append("沒有 captions.json")
    else:
        try:
            captions = json.loads(raw)
        except json.JSONDecodeError as e:
            problems.append(f"captions.json 格式錯誤：{e}")
        else:
            for k in keys.keys() - captions.keys():
                problems.append(f"captions.json 缺少 {k}")
            for k in captions.keys() - keys.keys():
                problems.append(f"captions.json 多出 {k}（沒有對應截圖）")
            for k, v in captions.items():
                if not (isinstance(v, dict) and v.get("zh-TW") and v.get("en")):
                    problems.append(f"captions.json 的 {k} 缺少 zh-TW 或 en")
    return problems


def main() -> int:
    remote_only = "--remote" in sys.argv
    failed = 0
    print(f"最新指引版本：v{LATEST}\n")
    for p in SOURCES["projects"]:
        local = (ROOT / p["local"]).resolve() if p["local"] else None
        if local and local.is_dir() and not remote_only:
            src = Local(local)
        else:
            src = Remote(f"zoosewu/{p['id']}", p["branch"])
        try:
            problems = audit(src)
        except Exception as e:  # 網路或權限問題不中斷其他專案
            problems = [f"無法檢查：{e}"]
        failed += bool(problems)
        print(f"{'✓' if not problems else '✗'} {p['id']}  ({src.where})")
        for msg in problems:
            print(f"    - {msg}")
    print(f"\n{len(SOURCES['projects']) - failed}/{len(SOURCES['projects'])} 個專案完成")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
