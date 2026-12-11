#!/usr/bin/env python3
"""Check or refresh the vibe reference snapshot from GitHub.

--check compares references/UPSTREAM.md with esp-mosaico-vibe main and
prints status=current or status=behind. It does not write files.
Without --check, partitions.csv, recovery-manifest.json,
raylib-toolchain.json and UPSTREAM.md are replaced. Language-page files
are never changed.
"""

import json
import re
import sys
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REF = ROOT / "references"
VIBE_REPO = "esp-mosaico/esp-mosaico-vibe"
UTILS_REPO = "esp-mosaico/esp-mosaico-utils"
FILES = {
    "partitions.csv": "mosaico-tools/templates/hello_world/partitions.csv",
    "recovery-manifest.json": "firmware/recovery/manifest.json",
    "raylib-toolchain.json": "mosaico-tools/raylib-toolchain.json",
}


def fetch(url):
    request = urllib.request.Request(
        url,
        headers={
            "User-Agent": "idea-merge-review",
            "Accept": "application/vnd.github+json",
        },
    )
    with urllib.request.urlopen(request, timeout=60) as response:
        return response.read()


def remote_pins():
    commit = json.loads(fetch(f"https://api.github.com/repos/{VIBE_REPO}/commits/main"))
    vibe_sha = commit["sha"]
    submodule = json.loads(
        fetch(
            "https://api.github.com/repos/"
            f"{VIBE_REPO}/contents/submodule/esp-mosaico-utils?ref={vibe_sha}"
        )
    )
    return vibe_sha, submodule["sha"]


def local_pins():
    text = (REF / "UPSTREAM.md").read_text(encoding="utf-8")
    vibe = re.search(r"esp-mosaico-vibe main：`([0-9a-f]{40})`", text)
    utils = re.search(r"esp-mosaico-utils：`([0-9a-f]{40})`", text)
    version = re.search(r"recovery manifest version：`([^`]+)`", text)
    if not vibe or not utils:
        raise ValueError("UPSTREAM.md 缺少提交号")
    return vibe.group(1), utils.group(1), version.group(1) if version else ""


def check():
    local_vibe, local_utils, local_version = local_pins()
    remote_vibe, remote_utils = remote_pins()
    manifest = json.loads(
        fetch(
            "https://raw.githubusercontent.com/"
            f"{UTILS_REPO}/{remote_utils}/firmware/recovery/manifest.json"
        )
    )
    remote_version = manifest["version"]
    status = "current" if (local_vibe, local_utils) == (remote_vibe, remote_utils) else "behind"
    print(f"status={status}")
    print(f"local_vibe={local_vibe}")
    print(f"remote_vibe={remote_vibe}")
    print(f"local_utils={local_utils}")
    print(f"remote_utils={remote_utils}")
    print(f"local_version={local_version}")
    print(f"remote_version={remote_version}")
    return 0 if status == "current" else 1


def refresh():
    REF.mkdir(parents=True, exist_ok=True)
    vibe_sha, utils_sha = remote_pins()
    for name, path in FILES.items():
        data = fetch(f"https://raw.githubusercontent.com/{UTILS_REPO}/{utils_sha}/{path}")
        (REF / name).write_bytes(data)
    manifest = json.loads((REF / "recovery-manifest.json").read_text(encoding="utf-8"))
    recovered = manifest["images"]["recovery"]["sha256"]
    stamped = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    (REF / "UPSTREAM.md").write_text(
        "\n".join(
            [
                "# 上游快照",
                "",
                "验收只读本目录里的文件。下面的提交是上次刷新时的上游位置。",
                "",
                f"- 刷新时间：{stamped}",
                f"- esp-mosaico-vibe main：`{vibe_sha}`",
                f"- esp-mosaico-utils：`{utils_sha}`",
                f"- recovery manifest version：`{manifest['version']}`",
                f"- vibe-mode.bin sha256：`{recovered}`",
                "",
                "分区表：`partitions.csv`",
                "固件清单：`recovery-manifest.json`",
                "",
                "这两个文件不含 bin。设备上的 vibe mode 仍用该 utils 提交里的",
                "`firmware/recovery/` 固件包。",
                "",
            ]
        ),
        encoding="utf-8",
    )
    print("status=updated")
    print(f"vibe {vibe_sha}")
    print(f"utils {utils_sha}")
    print(f"version {manifest['version']}")


if __name__ == "__main__":
    if "--check" in sys.argv:
        sys.exit(check())
    refresh()
