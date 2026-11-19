"""把各專案 docs/screenshots/ 同步到 screenshots/<id>/，並改寫 api/v1/projects.json 的 screenshots。

用法：
  py tools/sync_screenshots.py zing-explore zoo-type      指定專案
  py tools/sync_screenshots.py ani-gamer-history@chore/x   從指定分支（GitHub）讀取
  py tools/sync_screenshots.py --all                       所有通過 audit 的專案

只同步通過 tools/audit.py 的專案。不更新 apiVersion / updatedAt，由同步流程統一處理。
"""
import json
import shutil
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import audit  # noqa: E402

ROOT = audit.ROOT
SITE = "https://zoosewu.github.io/apex-code/"
API = ROOT / "api/v1/projects.json"


def source_for(spec: str):
    pid, _, ref = spec.partition("@")
    src = next((p for p in audit.SOURCES["projects"] if p["id"] == pid), None)
    if not src:
        raise SystemExit(f"tools/sources.json 沒有 {pid}")
    local = (ROOT / src["local"]).resolve() if src["local"] else None
    if not ref and local and local.is_dir():
        return pid, audit.Local(local)
    return pid, audit.Remote(f"zoosewu/{pid}", ref or src["branch"])


def sync(pid: str, src) -> list[dict]:
    files = [f for f in src.list("docs/screenshots") if f != "captions.json"]
    captions = json.loads(src.read("docs/screenshots/captions.json"))
    out_dir = ROOT / "screenshots" / pid
    if out_dir.exists():
        shutil.rmtree(out_dir)
    out_dir.mkdir(parents=True)

    groups: dict[str, dict[str | None, str]] = {}
    for f in files:
        m = audit.SHOT.match(f)
        groups.setdefault(f"{m[1]}-{m[2]}", {})[m[3]] = f

    shots = []
    for key in sorted(groups):
        by_lang = groups[key]
        src_url, size = {}, None
        for lang in ("zh-TW", "en"):
            name = by_lang.get(lang) or by_lang[None]
            data = src.read(f"docs/screenshots/{name}")
            (out_dir / name).write_bytes(data)
            src_url[lang] = f"{SITE}screenshots/{pid}/{name}"
            size = size or audit.image_size(data)
        shots.append({"src": src_url, "caption": captions[key], "width": size[0], "height": size[1]})
    return shots


def main() -> int:
    args = sys.argv[1:]
    if args == ["--all"]:
        args = [p["id"] for p in audit.SOURCES["projects"]]
    data = json.loads(API.read_text(encoding="utf-8"))
    by_id = {p["id"]: p for p in data["projects"]}
    for spec in args:
        pid, src = source_for(spec)
        problems = audit.audit(src)
        if problems:
            print(f"✗ {pid} 未通過 audit，略過：{problems}")
            continue
        if pid not in by_id:
            print(f"✗ {pid} 不在 projects.json，略過")
            continue
        by_id[pid]["screenshots"] = sync(pid, src)
        print(f"✓ {pid}：{len(by_id[pid]['screenshots'])} 張（{src.where}）")
    API.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
