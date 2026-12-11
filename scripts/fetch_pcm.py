#!/usr/bin/env python3
"""Fetch the latest official KiCad PCM repository metadata into data/raw/."""
import json
import os
import ssl
import urllib.request

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT_DIR = os.path.join(REPO_ROOT, "data", "raw")
os.makedirs(OUT_DIR, exist_ok=True)

CTX = ssl.create_default_context()
HEADERS = {"User-Agent": "KiCad-Extensions-Catalog/1.0"}


def fetch(url: str) -> bytes:
    req = urllib.request.Request(url, headers=HEADERS)
    with urllib.request.urlopen(req, timeout=30, context=CTX) as resp:
        return resp.read()


def main() -> None:
    repo_raw = fetch("https://repository.kicad.org/repository.json")
    with open(os.path.join(OUT_DIR, "repository.json"), "wb") as f:
        f.write(repo_raw)
    repo = json.loads(repo_raw.decode("utf-8"))
    pkg_url = repo["packages"]["url"]
    updated = repo["packages"].get("update_time_utc", "unknown")
    print(f"Repository: {repo.get('name')} | Updated: {updated}")
    pkg_raw = fetch(pkg_url)
    with open(os.path.join(OUT_DIR, "packages.json"), "wb") as f:
        f.write(pkg_raw)
    pkgs = json.loads(pkg_raw.decode("utf-8"))
    print(f"Downloaded {len(pkgs.get('packages', []))} packages to {OUT_DIR}")


if __name__ == "__main__":
    main()
