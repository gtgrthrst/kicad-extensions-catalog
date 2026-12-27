#!/usr/bin/env python3
"""Fetch the latest official KiCad PCM v2 repository metadata and extract package icons into icons/."""
import io
import json
import os
import ssl
import urllib.request
import zipfile

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT_DIR = os.path.join(REPO_ROOT, "data", "raw")
ICONS_DIR = os.path.join(REPO_ROOT, "icons")
os.makedirs(OUT_DIR, exist_ok=True)
os.makedirs(ICONS_DIR, exist_ok=True)

CTX = ssl.create_default_context()
HEADERS = {"User-Agent": "KiCad-Extensions-Catalog/2.0"}


def fetch(url: str) -> bytes:
    req = urllib.request.Request(url, headers=HEADERS)
    with urllib.request.urlopen(req, timeout=30, context=CTX) as resp:
        return resp.read()


def main() -> None:
    repo_raw = fetch("https://gitlab.com/kicad/addons/repository/-/raw/main/repository.json")
    with open(os.path.join(OUT_DIR, "repository.json"), "wb") as f:
        f.write(repo_raw)
    repo = json.loads(repo_raw.decode("utf-8"))
    pkg_url = repo["packages"]["url"]
    res_url = repo["resources"]["url"]
    updated = repo["packages"].get("update_time_utc", "unknown")
    print(f"Repository: {repo.get('name')} (schema v{repo.get('schema_version')}) | Updated: {updated}")

    pkg_raw = fetch(pkg_url)
    with open(os.path.join(OUT_DIR, "packages.json"), "wb") as f:
        f.write(pkg_raw)
    pkgs = json.loads(pkg_raw.decode("utf-8"))
    print(f"Downloaded {len(pkgs.get('packages', []))} packages to {OUT_DIR}")

    res_raw = fetch(res_url)
    icon_count = 0
    with zipfile.ZipFile(io.BytesIO(res_raw), "r") as zf:
        for entry in zf.namelist():
            if entry.endswith("/icon.png"):
                pid = entry.split("/")[0]
                with open(os.path.join(ICONS_DIR, f"{pid}.png"), "wb") as out_f:
                    out_f.write(zf.read(entry))
                icon_count += 1
    print(f"Extracted {icon_count} icons into {ICONS_DIR}")


if __name__ == "__main__":
    main()
