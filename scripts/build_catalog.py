#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Weekly catalog updater for KiCad official PCM extensions.
Usage:
  python scripts/build_catalog.py --fetch   # Fetch upstream GitLab repository + metadata + icons, list untranslated IDs
  python scripts/build_catalog.py --build   # Rebuild all Markdown guides, READMEs, CSV, and JSON from data/raw + translations_zh.json
"""
import argparse
import csv
import io
import json
import re
import ssl
import urllib.error
import urllib.request
import zipfile
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
RAW_DIR = REPO_ROOT / "data" / "raw"
ICONS_DIR = REPO_ROOT / "icons"
TRANS_PATH = REPO_ROOT / "data" / "translations_zh.json"

CTX = ssl.create_default_context()
HEADERS = {"User-Agent": "KiCad-Extensions-Catalog/2.0"}


def fetch_bytes(url: str) -> bytes:
    req = urllib.request.Request(url, headers=HEADERS)
    with urllib.request.urlopen(req, timeout=30, context=CTX) as resp:
        return resp.read()


def gfm_slug(heading: str) -> str:
    s = heading.strip().lower()
    s = re.sub(r"[^\w\s-]|_", "", s, flags=re.UNICODE)
    s = re.sub(r"\s+", "-", s)
    return s


def esc(s: str) -> str:
    return (s or "").replace("|", "\\|").replace("\n", " ").strip()


def do_fetch() -> int:
    RAW_DIR.mkdir(parents=True, exist_ok=True)
    ICONS_DIR.mkdir(parents=True, exist_ok=True)

    repo_raw = fetch_bytes("https://gitlab.com/kicad/addons/repository/-/raw/main/repository.json")
    (RAW_DIR / "repository.json").write_bytes(repo_raw)
    repo = json.loads(repo_raw.decode("utf-8"))

    pkg_raw = fetch_bytes(repo["packages"]["url"])
    (RAW_DIR / "packages.json").write_bytes(pkg_raw)
    pkgs_list = json.loads(pkg_raw.decode("utf-8")).get("packages", [])
    pkgs_by_id = {p["identifier"]: p for p in pkgs_list}
    repo_ids = set(pkgs_by_id.keys())

    # Check metadata repository for newly merged packages not yet built into packages.json
    meta_dirs = []
    page = 1
    while True:
        url = f"https://gitlab.com/api/v4/projects/kicad%2Faddons%2Fmetadata/repository/tree?path=packages&per_page=100&page={page}"
        items = json.loads(fetch_bytes(url).decode("utf-8"))
        if not items:
            break
        for it in items:
            if it.get("type") == "tree":
                meta_dirs.append(it["name"])
        page += 1

    extra_ids = sorted(set(meta_dirs) - repo_ids)
    for pid in extra_ids:
        m_url = f"https://gitlab.com/kicad/addons/metadata/-/raw/main/packages/{pid}/metadata.json"
        try:
            extra_pkg = json.loads(fetch_bytes(m_url).decode("utf-8"))
            pkgs_by_id[pid] = extra_pkg
        except Exception as exc:
            print(f"Warning: could not fetch metadata.json for {pid}: {exc}")

    # Extract icons from resources.zip
    res_raw = fetch_bytes(repo["resources"]["url"])
    have_icon = set()
    with zipfile.ZipFile(io.BytesIO(res_raw), "r") as zf:
        for entry in zf.namelist():
            if entry.endswith("/icon.png"):
                pid = entry.split("/")[0]
                (ICONS_DIR / f"{pid}.png").write_bytes(zf.read(entry))
                have_icon.add(pid)

    # Fetch icon.png from metadata for any package not in resources.zip
    for pid in sorted(set(pkgs_by_id.keys()) - have_icon):
        i_url = f"https://gitlab.com/kicad/addons/metadata/-/raw/main/packages/{pid}/icon.png"
        try:
            data = fetch_bytes(i_url)
            if data[:8] == b"\x89PNG\r\n\x1a\n":
                (ICONS_DIR / f"{pid}.png").write_bytes(data)
                have_icon.add(pid)
        except urllib.error.HTTPError:
            pass

    upstream_summary = {
        "updated_utc": repo["packages"].get("update_time_utc", "unknown"),
        "repository_ids": sorted(repo_ids),
        "metadata_only_ids": extra_ids,
        "packages_by_id": pkgs_by_id,
    }
    (RAW_DIR / "all_upstream_packages.json").write_text(
        json.dumps(upstream_summary, indent=2, ensure_ascii=False), encoding="utf-8"
    )

    trans = json.loads(TRANS_PATH.read_text(encoding="utf-8")) if TRANS_PATH.exists() else {"categories": [], "packages": {}}
    known_ids = set(trans.get("packages", {}).keys())
    new_ids = sorted(set(pkgs_by_id.keys()) - known_ids)
    removed_ids = sorted(known_ids - set(pkgs_by_id.keys()))

    print(f"Snapshot UTC: {upstream_summary['updated_utc']}")
    print(f"Total upstream packages: {len(pkgs_by_id)} (repository={len(repo_ids)}, metadata_pending={len(extra_ids)})")
    print(f"Total icons on disk: {len(list(ICONS_DIR.glob('*.png')))}")
    print(f"Removed package IDs: {removed_ids}")
    print(f"New untranslated package IDs ({len(new_ids)}):")
    for pid in new_ids:
        p = pkgs_by_id[pid]
        print(json.dumps({
            "identifier": pid,
            "type": p.get("type"),
            "name": p.get("name"),
            "tags": p.get("tags", []),
            "description": p.get("description", ""),
            "description_full": (p.get("description_full") or "")[:500],
        }, ensure_ascii=False))
    return 0


def do_build() -> int:
    upstream = json.loads((RAW_DIR / "all_upstream_packages.json").read_text(encoding="utf-8"))
    trans = json.loads(TRANS_PATH.read_text(encoding="utf-8"))

    updated_utc = upstream["updated_utc"]
    repo_ids = set(upstream["repository_ids"])
    extra_ids = set(upstream["metadata_only_ids"])
    pkgs_by_id = upstream["packages_by_id"]
    trans_pkgs = trans["packages"]
    categories = trans["categories"]

    # Fallback category by type if any brand-new ID wasn't mapped yet
    default_cat = {"plugin": "ai_toolkits", "library": "lib_general", "colortheme": "theme_dark"}

    cat_buckets = {c["key"]: [] for c in categories}
    # Preserve curated order in translations_zh.json first, then append any additional upstream IDs
    for pid, meta in trans_pkgs.items():
        if pid in pkgs_by_id:
            ck = meta.get("category")
            if ck not in cat_buckets:
                ck = default_cat.get(pkgs_by_id[pid].get("type", "plugin"), "ai_toolkits")
            cat_buckets[ck].append(pid)

    for pid, p in sorted(pkgs_by_id.items()):
        if pid not in trans_pkgs:
            ck = default_cat.get(p.get("type", "plugin"), "ai_toolkits")
            cat_buckets[ck].append(pid)

    def get_zh(pid: str) -> str:
        if pid in trans_pkgs and trans_pkgs[pid].get("description_zh"):
            return trans_pkgs[pid]["description_zh"].strip()
        return (pkgs_by_id[pid].get("description") or "").strip()

    def pkg_info(pid: str):
        p = pkgs_by_id[pid]
        name = p.get("name", pid)
        res = p.get("resources", {})
        url = ""
        if isinstance(res, dict) and res:
            url = res.get("homepage", "") or next(iter(res.values()), "")
        vers = p.get("versions", [])
        if vers:
            v0 = vers[0]
            ver = v0.get("version", "N/A")
            kver = v0.get("kicad_version", "")
            kver_max = v0.get("kicad_version_max", "")
            rts = sorted({(v.get("runtime") or "swig") for v in vers})
            rt_md = " / ".join(f"`{r.upper()}`" if r.lower() == "ipc" else r.upper() for r in rts)
            rt_guide = " / ".join(f"`{r.upper()}`" for r in rts)
            rt_raw = "/".join(rts)
            status = v0.get("status", "stable")
        else:
            ver = "N/A"
            kver = ""
            kver_max = ""
            rt_md = "—"
            rt_guide = "—"
            rt_raw = ""
            status = "delisted"
        icon_rel = f"icons/{pid}.png" if (ICONS_DIR / f"{pid}.png").exists() else ""
        return {
            "identifier": pid,
            "name": name,
            "type": p.get("type", ""),
            "version": ver,
            "kicad_version": kver,
            "kicad_version_max": kver_max,
            "runtime": rt_raw,
            "runtime_md": rt_md,
            "runtime_guide": rt_guide,
            "status": status,
            "license": p.get("license", ""),
            "author": p.get("author", {}).get("name", ""),
            "url": url,
            "icon": icon_rel,
            "description_zh": get_zh(pid),
            "description_en": (p.get("description") or "").replace("\n", " ").strip(),
            "in_official_repository_json": pid in repo_ids,
        }

    total_pkgs = len(pkgs_by_id)
    type_counts = {"plugin": 0, "library": 0, "colortheme": 0}
    repo_type_counts = {"plugin": 0, "library": 0, "colortheme": 0}
    meta_type_counts = {"plugin": 0, "library": 0, "colortheme": 0}
    ipc_count = 0
    k10_count = 0
    for pid, p in pkgs_by_id.items():
        t = p.get("type", "plugin")
        type_counts[t] = type_counts.get(t, 0) + 1
        if pid in repo_ids:
            repo_type_counts[t] = repo_type_counts.get(t, 0) + 1
        else:
            meta_type_counts[t] = meta_type_counts.get(t, 0) + 1
        if t == "plugin":
            vers = p.get("versions", [])
            if any((v.get("runtime") or "").lower() == "ipc" for v in vers):
                ipc_count += 1
            if vers and str(vers[0].get("kicad_version", "")).startswith("10"):
                k10_count += 1

    icons_total = sum(1 for pid in pkgs_by_id if (ICONS_DIR / f"{pid}.png").exists())
    no_icons_total = total_pkgs - icons_total

    # 1. Write data/packages.json & data/packages.csv
    all_records = []
    counts_by_cat = {}
    for c in categories:
        ck = c["key"]
        ids = cat_buckets[ck]
        counts_by_cat[ck] = len(ids)
        for pid in ids:
            rec = pkg_info(pid)
            rec["category_key"] = ck
            rec["category_zh"] = c["title_zh_short"]
            rec["category_en"] = c["title_en"]
            all_records.append(rec)

    json_payload = {
        "metadata_source": "https://gitlab.com/kicad/addons/metadata/-/tree/main/packages",
        "repository_source": "https://gitlab.com/kicad/addons/repository/-/raw/main/packages.json",
        "updated_utc": updated_utc,
        "total_count": total_pkgs,
        "repository_published_count": len(repo_ids),
        "metadata_pending_sync_count": len(extra_ids),
        "icons_count": icons_total,
        "counts_by_type": type_counts,
        "counts_by_category": counts_by_cat,
        "packages": [{k: v for k, v in r.items() if k not in ("runtime_md", "runtime_guide")} for r in all_records],
    }
    (REPO_ROOT / "data" / "packages.json").write_text(
        json.dumps(json_payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )

    csv_cols = [
        "name", "identifier", "type", "category_zh", "category_en",
        "version", "kicad_version", "runtime", "status", "license",
        "author", "url", "icon", "description_zh", "description_en"
    ]
    with open(REPO_ROOT / "data" / "packages.csv", "w", encoding="utf-8-sig", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=csv_cols, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(all_records)

    # 2. Write KiCad_官方套件完整中文說明文件.md
    plugin_cats = [c for c in categories if c["type"] == "plugin"]
    lib_cats = [c for c in categories if c["type"] == "library"]
    theme_cats = [c for c in categories if c["type"] == "colortheme"]

    def format_guide_row(idx: int, pid: str, include_runtime: bool = True) -> str:
        r = pkg_info(pid)
        name = esc(r["name"])
        icon_col = f"![{name}]({r['icon']})" if r["icon"] else "*(無圖示)*"
        name_col = f"**[{name}]({r['url']})**<br>`{pid}`" if r["url"] else f"**{name}**<br>`{pid}`"
        author = esc(r["author"]) or "—"
        lic = esc(r["license"]) or "—"
        if r["version"] == "N/A":
            ver_str = "無可用版本"
            kver_str = "—"
            rt_str = "—"
        else:
            ver_str = f"`{esc(r['version'])}`"
            if r["status"] == "testing":
                ver_str += " *(測試版)*"
            elif r["status"] == "development":
                ver_str += " *(開發版)*"
            kver_str = f"≥ {esc(r['kicad_version'])}" if r["kicad_version"] else "—"
            rt_str = r["runtime_guide"]
        zh = esc(r["description_zh"])
        if include_runtime:
            return f"| {idx} | {icon_col} | {name_col} | {author} | {ver_str} | {kver_str} | {rt_str} | {lic} | {zh} |"
        return f"| {idx} | {icon_col} | {name_col} | {author} | {ver_str} | {kver_str} | {lic} | {zh} |"

    pending_note = f" + **{len(extra_ids)}** 個新合併待排程同步套件" if extra_ids else ""
    doc = []
    doc.append("# KiCad 官方套件與外掛完整中文說明文件（PCM 全收錄指南）\n")
    doc.append("> **資料來源與同步基準**  ")
    doc.append(f"> - **套件清單與提交庫（Metadata）**：[gitlab.com/kicad/addons/metadata](https://gitlab.com/kicad/addons/metadata/-/tree/main/packages)（共 **{total_pkgs}** 個套件目錄，所有申請上架官方 PCM 的套件皆於此提交審核）  ")
    doc.append(f"> - **官方套件庫來源（Repository）**：[gitlab.com/kicad/addons/repository](https://gitlab.com/kicad/addons/repository)（由排程 CI 自動自 Metadata 抓取建置；基準更新時間：`{updated_utc} UTC`，共 **{len(repo_ids)}** 個已發佈套件{pending_note}）\n")
    doc.append("---\n")
    doc.append("## 目錄\n")
    doc.append("1. [官方 PCM 套件生態架構與統計總覽](#一官方-pcm-套件生態架構與統計總覽)")
    doc.append("   - [Metadata 與 Repository 運作機制](#1-metadata-與-repository-運作機制)")
    doc.append("   - [外掛執行架構說明：SWIG 與新一代 IPC API](#2-外掛執行架構說明swig-與新一代-ipc-api)")
    doc.append("   - [收錄套件數量統計與狀態說明](#3-收錄套件數量統計與狀態說明)")
    doc.append("   - [工程師必裝熱門套件速查表（Top Picks）](#4-工程師必裝熱門套件速查表top-picks)")
    h_p1 = f"二、第一部分：功能外掛（Plugins，共 {type_counts['plugin']} 款）"
    h_p2 = f"三、第二部分：元件庫（Libraries，共 {type_counts['library']} 款）"
    h_p3 = f"四、第三部分：配色主題（Color Themes，共 {type_counts['colortheme']} 款）"
    doc.append(f"2. [第一部分：功能外掛（Plugins，共 {type_counts['plugin']} 款）](#{gfm_slug(h_p1)})")
    for c in plugin_cats:
        ids = cat_buckets[c["key"]]
        full_h = f"{c['title_zh_full']}（{len(ids)} 款）"
        doc.append(f"   - [{full_h}](#{gfm_slug(full_h)})")
    doc.append(f"3. [第二部分：元件庫（Libraries，共 {type_counts['library']} 款）](#{gfm_slug(h_p2)})")
    doc.append(f"4. [第三部分：配色主題（Color Themes，共 {type_counts['colortheme']} 款）](#{gfm_slug(h_p3)})")
    doc.append("5. [附錄：PCM 安裝設定指南、常見注意事項與上架流程](#五附錄pcm-安裝設定指南常見注意事項與上架流程)\n")
    doc.append("---\n")
    doc.append("## 一、官方 PCM 套件生態架構與統計總覽\n")
    doc.append("### 1. Metadata 與 Repository 運作機制\n")
    doc.append("KiCad 自 6.0 版起內建 **外掛與內容管理員（Plugin and Content Manager，簡稱 PCM）**，將社群開發的**功能外掛（Plugins）**、**符號／封裝／3D 元件庫（Libraries）**與**配色主題（Color Themes）**納入統一的官方套件生態系。其背後由兩個 GitLab 專案協同運作：\n")
    doc.append("```mermaid\nflowchart LR\n    A[\"套件開發者<br/>打包 ZIP 並上傳至 GitHub/GitLab Releases\"] -->|\"提交 Merge Request<br/>(metadata.json + icon.png)\"| B[\"提交與審核庫<br/>gitlab.com/kicad/addons/metadata\"]\n    B -->|\"CI 自動驗證 Schema / SHA256<br/>與官方團隊人工審核合併\"| C[\"每日排程 CI 自動建置<br/>gitlab.com/kicad/addons/repository\"]\n    C -->|\"產生 packages.json<br/>與 resources.zip\"| D[\"KiCad 內建 PCM 管理員<br/>repository.kicad.org 一鍵安裝更新\"]\n```\n")
    doc.append("- **Metadata 庫（`kicad/addons/metadata`）**：存放每個套件的原始 `metadata.json`（記錄名稱、識別碼、授權、相容版本、下載網址與 SHA-256 雜湊值）與圖示 `icon.png`。**開發者欲新增或更新版本皆須在此提交 Merge Request**，合併後通常需等待至多約一天由排程工作同步至公開套件庫。\n")
    doc.append("- **Repository 庫（`kicad/addons/repository`）**：**不接受直接提交 MR**，完全由排程 CI 自動從 `metadata` 彙整產生供 KiCad 讀取的索引檔（同時維護 Schema v1 的 `packages-v1.json` 與 Schema v2 支援 IPC 外掛的 `packages.json`）與圖示壓縮包 `resources.zip`。\n")
    doc.append("### 2. 外掛執行架構說明：`SWIG` 與新一代 `IPC` API\n")
    doc.append("| 架構標示 | 適用 KiCad 版本 | 運作原理與啟用注意事項 |\n| :--- | :--- | :--- |")
    doc.append("| **`SWIG`** | KiCad 6.0 ～ 10.0 | 傳統內嵌式 Python Action Plugin（`pcbnew` SWIG 綁定），主要運作於 PCB 編輯器內，安裝後無須額外開啟 API 即可直接於工具列點擊執行。官方已規劃在未來主版本逐步淘汰舊式 SWIG 介面。 |")
    doc.append("| **`IPC`** | **KiCad 9.0 / 10.0+** | 新一代跨程序 **IPC API** 架構，穩定性更高且能跨原理圖與 PCB 編輯器雙向通訊。**使用前必須先在 KiCad 主選單開啟：`偏好設定（Preferences） > 外掛（Plugins） > 勾選「啟用 KiCad API（Enable KiCad API）」`**。 |")
    doc.append("| **`IPC` / `SWIG`** | KiCad 6.0 ～ 10.0+ | 套件同時針對新舊版 KiCad 提供雙版本建置包，PCM 會依據您目前執行的 KiCad 版本自動挑選對應架構安裝。 |\n")
    doc.append("### 3. 收錄套件數量統計與狀態說明\n")
    doc.append(f"本文件完整收錄官方兩大庫中**全部 {total_pkgs} 款套件（零遺漏，附 {icons_total} 張官方圖示）**，分類統計如下：\n")
    doc.append("| 套件類型（`type`） | `repository` 已發佈數 | `metadata` 待同步數 | 合計總數 | 備註說明 |")
    doc.append("| :--- | :---: | :---: | :---: | :--- |")
    doc.append(f"| **功能外掛（`plugin`）** | {repo_type_counts['plugin']} | {meta_type_counts['plugin']} | **{type_counts['plugin']}** | 含 **{ipc_count}** 款支援新一代 `IPC` API、**{k10_count}** 款 KiCad 10+ 外掛 |")
    doc.append(f"| **元件庫（`library`）** | {repo_type_counts['library']} | {meta_type_counts['library']} | **{type_counts['library']}** | 涵蓋符號、封裝與 3D 模型庫 |")
    doc.append(f"| **配色主題（`colortheme`）** | {repo_type_counts['colortheme']} | {meta_type_counts['colortheme']} | **{type_counts['colortheme']}** | 涵蓋深色主題與淺色／手繪／印刷主題 |")
    doc.append(f"| **總計** | **{len(repo_ids)}** | **{len(extra_ids)}** | **{total_pkgs}** | 本地完整保存 **{icons_total}** 張官方圖示（其餘 {no_icons_total} 款上游作者未提供圖示） |\n")
    doc.append("### 4. 工程師必裝熱門套件速查表（Top Picks）\n")
    doc.append("| 核心應用場景 | 首選推薦套件 | 一句話亮點 |\n| :--- | :--- | :--- |")
    doc.append("| **手工焊接與打樣對照** | **Interactive Html Bom** / **PCB Assembly Guide** | 互動式網頁高亮對照 BOM 與板面位置，或以 3D 步進引導焊接極性 |")
    doc.append("| **嘉立創（JLCPCB）打板／SMT** | **Fabrication Toolkit** / **Gerber Zipper 2** | 一鍵產出符合板廠規範的 Gerber、鑽孔、BOM 與自動角度校正的 CPL 座標檔 |")
    doc.append("| **自動拼板與生產自動化** | **KiKit**（搭配 **KiKit Library**） / **Export All** | 支援異形板郵票孔、V-Cut、工藝邊拼板與全套文件一鍵輸出 |")
    doc.append("| **組裝圖與技術文件 PDF** | **Board2Pdf** / **Pinout Image Generator** | 自訂圖層與配色的多頁組裝 PDF，以及開發板彩色腳位圖自動繪製 |")
    doc.append("| **多通道重複電路佈局** | **Replicate Layout** / **Layout Clone** | 完成一組子電路佈局走線後，一鍵同步複製到其餘所有相同通道 |")
    doc.append("| **自動佈線與 BGA/QFP 扇出** | **Freerouting** / **KiCad Routing Tools** / **Fanout Tool** | 經典自動佈線、Rust 10 倍速差分對 A* 佈線與高密度 IC 一鍵扇出 |")
    doc.append("| **過孔縫合與射頻屏蔽** | **Via Stitching** / **ViaFence** / **kicad-splitplane** | 接地銅區網格縫合過孔、走線兩側屏蔽過孔護欄與內層多電源平面自動分割 |")
    doc.append("| **阻抗計算與 SI/PI 電磁模擬** | **Z0 Field Solver** / **KiPI** / **Z2Labs EMS** | 本地 2D 場求解器算阻抗線寬、3D 直流壓降／PDN 分析與 openEMS 全波模擬 |")
    doc.append("| **第三方零件匯入與專案打包** | **impart GUI for KiCad** / **Localize Dependencies** | 一鍵匯入 SnapEDA / UltraLibrarian / 立創零件，並將外部庫本地化隨專案攜帶 |")
    doc.append("| **投板前防呆與 DFM 檢查** | **HQ DFM** / **Impedora Board check** / **KiCad Preflight** | 檢查製程最小間距風險、回流路徑不連續、圖板不一致與 BOM 缺漏 |")
    doc.append("| **3D 產品渲染與動畫展示** | **pcb2blender** / **KiPng** / **SpinRender** | 匯出至 Blender 製作商業級寫實渲染，或直接輸出 4K 光追圖與 360° 旋轉動畫 |")
    doc.append("| **AI 輔助硬體設計** | **Copperpour** / **KiCad Pilot (AI Chat)** | 透過 MCP 協定或內嵌側邊欄讓 Claude / Codex / Antigravity 協助繪圖與審查 |\n")
    doc.append("---\n")
    doc.append(f"## {h_p1}\n")
    doc.append("> **閱讀提示**：點擊「套件名稱」可直接前往該開源專案首頁／說明文件；標示為 `IPC` 架構的外掛需在 KiCad 9.0 / 10.0 的 `偏好設定 > 外掛` 中啟用 **KiCad API**。\n")
    for c in plugin_cats:
        ids = cat_buckets[c["key"]]
        doc.append(f"### {c['title_zh_full']}（{len(ids)} 款）\n")
        if c.get("intro_zh"):
            doc.append(f"{c['intro_zh']}\n")
        doc.append("| # | 圖示 | 套件名稱與識別碼（Identifier） | 作者／團隊 | 最新版本 | 最低 KiCad | 架構 | 授權 | 中文功能詳解與適用場景 |")
        doc.append("| :---: | :---: | :--- | :--- | :---: | :---: | :---: | :---: | :--- |")
        for idx, pid in enumerate(ids, 1):
            doc.append(format_guide_row(idx, pid, include_runtime=True))
        doc.append("")
    doc.append("---\n")
    doc.append(f"## {h_p2}\n")
    doc.append("> **使用提示**：透過 PCM 安裝元件庫後，預設會在符號表與封裝表加上 `PCM_` 暱稱前綴（可於 `偏好設定 > 套件與更新` 檢視或調整）。\n")
    for c in lib_cats:
        ids = cat_buckets[c["key"]]
        doc.append(f"### {c['title_zh_full']}（{len(ids)} 款）\n")
        doc.append("| # | 圖示 | 元件庫名稱與識別碼（Identifier） | 作者／團隊 | 最新版本 | 最低 KiCad | 授權 | 中文內容說明與適用對象 |")
        doc.append("| :---: | :---: | :--- | :--- | :---: | :---: | :---: | :--- |")
        for idx, pid in enumerate(ids, 1):
            doc.append(format_guide_row(idx, pid, include_runtime=False))
        doc.append("")
    doc.append("---\n")
    doc.append(f"## {h_p3}\n")
    doc.append("> **套用方式**：於 PCM 安裝主題後，前往原理圖編輯器或 PCB 編輯器的 `偏好設定（Preferences） > 配色（Colors）`，即可在主題清單中一鍵切換。\n")
    for c in theme_cats:
        ids = cat_buckets[c["key"]]
        base_t = re.sub(r"（.*?）$", "", c["title_zh_full"])
        sub_en = "Dark Themes" if c["key"] == "theme_dark" else "Light & Print Themes"
        doc.append(f"### {base_t}（{sub_en}，共 {len(ids)} 款）\n")
        doc.append("| # | 圖示 | 主題名稱與識別碼（Identifier） | 作者 | 最新版本 | 最低 KiCad | 授權 | 視覺風格與配色特色 |")
        doc.append("| :---: | :---: | :--- | :--- | :---: | :---: | :---: | :--- |")
        for idx, pid in enumerate(ids, 1):
            doc.append(format_guide_row(idx, pid, include_runtime=False))
        doc.append("")
    doc.append("---\n")
    doc.append("## 五、附錄：PCM 安裝設定指南、常見注意事項與上架流程\n")
    doc.append("### 1. 如何在 KiCad 安裝、更新與啟用官方套件\n")
    doc.append("1. **開啟管理員**：在 KiCad 專案管理主視窗點擊 **`外掛與內容管理員（Plugin and Content Manager）`** 圖示（或由選單 `工具 > 外掛與內容管理員` 進入）。")
    doc.append("2. **篩選與安裝**：上方分頁可切換 **外掛（Plugins）**、**元件庫（Libraries）** 與 **配色主題（Color Themes）**，輸入關鍵字找到目標套件後點擊 **`安裝（Install）`**，最後點擊右下角 **`套用變更（Apply Pending Changes）`** 即可自動下載並驗證 SHA-256。")
    doc.append("3. **啟用 KiCad 9 / 10 IPC API 外掛**：若安裝的是新一代 `IPC` 架構外掛，請進入 `偏好設定（Preferences） > 外掛（Plugins）`，勾選 **`啟用 KiCad API（Enable KiCad API）`** 後重新啟動編輯器。")
    doc.append("4. **離線手動安裝**：可前往套件專案首頁 Releases 下載 `-pcm.zip` 套件包，再透過 PCM 底部的 **`從檔案安裝（Install from File...）`** 匯入。\n")
    doc.append("### 2. 常見問題與排錯注意事項\n")
    doc.append("- **外部程式依賴**：部分進階模擬或佈線套件需額外安裝外部求解器或執行環境（例如 `Freerouting` v2.6+ 在部分舊環境或獨立執行時使用 Java JRE 25；`Z2Labs EMS` / `kicad2ant` / `LW Antenna Check` 需搭配 **openEMS**；`KiPEX` 需搭配 **FastHenry**；`Xyce Simulation Plugin` 需安裝 **Xyce**）。")
    doc.append("- **跨電腦協作可攜性**：若專案使用了 PCM 第三方元件庫，建議在分享專案前使用 **`Localize Dependencies`** 或 **`Bakery`** 外掛將符號、封裝與 3D 模型一鍵本地化至專案資料夾內。\n")
    doc.append("### 3. 開發者申請上架官方 PCM 套件庫流程摘要\n")
    doc.append("1. 依 [KiCad 官方 Addons 開發文件](https://dev-docs.kicad.org/en/addons/) 建立包含 `metadata.json` 的 ZIP 套件包並發佈至具備直接下載網址的平台（如 GitHub / GitLab Releases）。")
    doc.append("2. Fork 官方提交庫 [`gitlab.com/kicad/addons/metadata`](https://gitlab.com/kicad/addons/metadata)，在 `packages/<套件識別碼>/` 下放入含 `download_url` 與 `download_sha256` 的 `metadata.json` 及 64×64 `icon.png`（可使用 `python tools/packager.py` 驗證）。")
    doc.append("3. 推送分支通過 GitLab CI 自動驗證後提交 **Merge Request**，合併後官方 `repository` 的每日排程 CI 即會自動收錄上線。\n")

    (REPO_ROOT / "KiCad_官方套件完整中文說明文件.md").write_text("\n".join(doc), encoding="utf-8")

    # 3. Write README.md, README.zh-TW.md, README.en.md
    rm = [
        "# KiCad Extensions Catalog | KiCad 官方擴充套件中英雙語彙整（含官方圖示）\n",
        f"完整收錄 **KiCad 官方外掛與內容管理員（PCM）** 提交庫（[metadata](https://gitlab.com/kicad/addons/metadata/-/tree/main/packages)）與套件庫（[repository](https://gitlab.com/kicad/addons/repository)）目前全部 **{total_pkgs}** 款擴充套件（快照基準：`{updated_utc} UTC`，含 **{icons_total} 張官方套件圖示**），提供**繁體中文詳解指南、中英雙語對照總表**與機器可讀資料檔。\n",
        f"A complete bilingual (Traditional Chinese & English) catalog of all **{total_pkgs}** extensions from the official KiCad Plugin and Content Manager (**PCM**) [`metadata`](https://gitlab.com/kicad/addons/metadata/-/tree/main/packages) & [`repository`](https://gitlab.com/kicad/addons/repository) (snapshot: `{updated_utc} UTC`), complete with **{icons_total} official package icons**.\n",
        "## 授權說明 / Licensing\n",
        "- 本目錄的**彙整文字與資料檔**（`README*.md`、`KiCad_官方套件完整中文說明文件.md`、`data/*.json`、`data/packages.csv`、`scripts/*.py`）以 **[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)** 授權分享：可自由引用、改作與商用，使用時請標示出處（建議附上本儲存庫連結）。授權全文見 [`LICENSE.md`](LICENSE.md)。",
        "- 各 KiCad 套件本身的程式碼與資源**不在本授權範圍內**，著作權與授權仍屬各原作者；使用前請依各套件自行聲明的授權辦理（總表中的 License 欄僅為彙整參考）。",
        f"- `icons/` 內的 {icons_total} 張圖示為各上游套件的官方圖案，此處僅作**識別各套件之用途**（nominative use），未主張任何權利；如原作者要求移除，請聯絡維護者，我會配合移除。\n",
        f"The **catalog text and data files** in this repository (`README*.md`, `KiCad_官方套件完整中文說明文件.md`, `data/*.json`, `data/packages.csv`, `scripts/*.py`) are shared under **[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)** — free to quote, adapt and use commercially with attribution; full legal text in [`LICENSE.md`](LICENSE.md). **The listed KiCad packages themselves are not covered**: all rights remain with their original authors, so please follow each package's own license. The {icons_total} images in `icons/` are the upstream packages' official artwork, used here solely to identify them (nominative use); they will be removed on request from the original authors.\n",
        "## 快速導覽 / Quick Navigation\n",
        "- 📜 **[授權 / License（CC BY 4.0）](LICENSE.md)** — 目錄彙整資料採 CC BY 4.0；各套件與官方圖示權利仍屬原作者",
        f"- 📕 **[KiCad 官方套件完整中文說明文件 (`KiCad_官方套件完整中文說明文件.md`)](KiCad_官方套件完整中文說明文件.md)** — **推薦閱讀！** 含 PCM 架構流程圖、`SWIG`/`IPC` 架構解析、12 大場景必裝推薦速查表（Top Picks）、全部 {total_pkgs} 款套件圖示與深度中文解析",
        f"- 📘 **[繁體中文分類目錄 (`README.zh-TW.md`)](README.zh-TW.md)** — 依 {len(categories)} 大細分領域整理全部 {total_pkgs} 款套件（含圖示、版本、架構、授權與繁中說明）",
        "- 📗 **[English Full Categorized Catalog (`README.en.md`)](README.en.md)** — Complete categorized catalog in English with package icons",
        f"- 🖼️ **[套件官方圖示 (`icons/`)](icons/)** — 本地保存全部 {icons_total} 張 64×64 PNG 官方套件圖案",
        "- 📊 **[結構化資料 / Machine-Readable Data]**: [`data/packages.json`](data/packages.json) ｜ [`data/packages.csv`](data/packages.csv)（UTF-8 BOM，Excel 直接開啟不亂碼）",
        "- 🔄 **[自動更新建置腳本 / Build Script]**: [`scripts/build_catalog.py`](scripts/build_catalog.py)\n",
        "## 統計總覽 / Summary Statistics\n",
        "| 類型 / Type | 數量 / Count | 備註 / Notes |",
        "|---|---:|---|",
        f"| **外掛程式 / Plugins** | **{type_counts['plugin']}** | `repository` 已發佈 {repo_type_counts['plugin']} 款 + `metadata` 待同步 {meta_type_counts['plugin']} 款；含 **{ipc_count}** 款支援新一代 `IPC` API、**{k10_count}** 款 KiCad 10+ 專屬外掛 |",
        f"| **元件庫 / Libraries** | **{type_counts['library']}** | 符號、封裝與 3D 模型合集 |",
        f"| **配色主題 / Color Themes** | **{type_counts['colortheme']}** | 深淺色與手繪／印刷配色主題 |",
        f"| **總計 / Total** | **{total_pkgs}** | 內附 **{icons_total}** 張官方套件圖示 |\n",
        "## 分類統計 / Breakdown by Category\n",
        "| # | 繁體中文分類 | English Category | 數量 / Count | 連結 / Links |",
        "|---:|---|---|---:|---|",
    ]
    for i, c in enumerate(categories, 1):
        ck = c["key"]
        rm.append(f"| {i} | {c['title_zh_short']} | {c['title_en']} | {len(cat_buckets[ck])} | [中文](README.zh-TW.md#cat-{ck}) / [EN](README.en.md#cat-{ck}) |")
    rm.extend([
        "",
        "## 如何在 KiCad 中安裝 / How to Install in KiCad\n",
        "1. 開啟 KiCad 主畫面 → 點擊 **Plugin and Content Manager（外掛與內容管理員）**。",
        "2. 切換分頁（`Plugins` / `Libraries` / `Color Themes`），搜尋下表中的套件名稱，按 **Install → Apply Pending Changes**。",
        "3. 若套件標示為 `IPC` API（KiCad 9/10 新架構），請先至 **Preferences → Plugins** 勾選 **Enable KiCad API**。\n",
        "---\n",
        f"## 全部 {total_pkgs} 個擴充套件中英雙語總表 / Full Bilingual Index ({total_pkgs} Packages)\n",
    ])
    for c in categories:
        ids = cat_buckets[c["key"]]
        rm.append(f"### {c['title_zh_short']} / {c['title_en']} ({len(ids)})\n")
        rm.append("| 圖示 | 名稱 / Name | 版本 / Ver | KiCad | API | 繁體中文說明 | English Description |")
        rm.append("|:---:|---|---|---|---|---|---|")
        for pid in ids:
            r = pkg_info(pid)
            ic = f"![{esc(r['name'])}]({r['icon']})" if r["icon"] else "—"
            nm = f"[{esc(r['name'])}]({r['url']})" if r["url"] else esc(r["name"])
            kv = f"{esc(r['kicad_version'])}+" if r["kicad_version"] else "—"
            rm.append(f"| {ic} | {nm} | `{esc(r['version'])}` | {kv} | {r['runtime_md']} | {esc(r['description_zh'])} | {esc(r['description_en'])} |")
        rm.append("")
    (REPO_ROOT / "README.md").write_text("\n".join(rm), encoding="utf-8")

    rzh = [
        "# KiCad 官方擴充套件完整目錄（繁體中文・含圖示）\n",
        "> **語言與文件切換**：繁體中文目錄（本頁）｜ **[完整深度中文指南 (`KiCad_官方套件完整中文說明文件.md`)](KiCad_官方套件完整中文說明文件.md)** ｜ [English (`README.en.md`)](README.en.md) ｜ [雙語總覽 (`README.md`)](README.md) ｜ [JSON](data/packages.json) ｜ [CSV](data/packages.csv)\n",
        f"本清單彙整自 KiCad 官方提交庫（`gitlab.com/kicad/addons/metadata`）與官方套件庫（`gitlab.com/kicad/addons/repository`），資料快照時間：**{updated_utc} UTC**，共收錄 **{total_pkgs}** 款官方套件（附 **{icons_total}** 張官方圖示）：\n",
        f"- **外掛程式（Plugins）**：{type_counts['plugin']} 款（其中 **{ipc_count}** 款支援 KiCad 9/10 新一代 `IPC` API）",
        f"- **元件庫（Libraries）**：{type_counts['library']} 款",
        f"- **配色主題（Color Themes）**：{type_counts['colortheme']} 款\n",
        "## 授權說明\n",
        "- 本目錄的**彙整文字與資料檔**（`README*.md`、`KiCad_官方套件完整中文說明文件.md`、`data/*.json`、`data/packages.csv`、`scripts/*.py`）以 **[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)** 授權分享：可自由引用、改作與商用，使用時請標示出處（建議附上本儲存庫連結）。授權全文見 [`LICENSE.md`](LICENSE.md)。",
        "- 各 KiCad 套件本身的程式碼與資源**不在本授權範圍內**，著作權與授權仍屬各原作者；使用前請依各套件自行聲明的授權辦理（總表中的 License 欄僅為彙整參考）。",
        f"- `icons/` 內的 {icons_total} 張圖示為各上游套件的官方圖案，此處僅作**識別各套件之用途**（nominative use），未主張任何權利；如原作者要求移除，請聯絡維護者，我會配合移除。\n",
        "## 目錄索引\n",
        "| # | 分類（繁體中文） | Category (English) | 數量 |",
        "|---:|---|---|---:|",
    ]
    for i, c in enumerate(categories, 1):
        ck = c["key"]
        rzh.append(f"| {i} | [{c['title_zh_short']}](#cat-{ck}) | {c['title_en']} | {len(cat_buckets[ck])} |")
    rzh.append("\n---\n")
    for c in categories:
        ck = c["key"]
        ids = cat_buckets[ck]
        rzh.append(f"<a id=\"cat-{ck}\"></a>\n## {c['title_zh_short']}（{len(ids)}）\n*{c['title_en']}*\n")
        rzh.append("| 圖示 | 名稱 | 版本 | KiCad | API | 授權 | 作者 | 說明（繁體中文） |")
        rzh.append("|:---:|---|---|---|---|---|---|---|")
        for pid in ids:
            r = pkg_info(pid)
            ic = f"![{esc(r['name'])}]({r['icon']})" if r["icon"] else "—"
            nm = f"**[{esc(r['name'])}]({r['url']})**<br>`{pid}`" if r["url"] else f"**{esc(r['name'])}**<br>`{pid}`"
            kv = f"{esc(r['kicad_version'])}+" if r["kicad_version"] else "—"
            rzh.append(f"| {ic} | {nm} | `{esc(r['version'])}` | {kv} | {r['runtime_md']} | {esc(r['license']) or '—'} | {esc(r['author']) or '—'} | {esc(r['description_zh'])} |")
        rzh.append("")
    (REPO_ROOT / "README.zh-TW.md").write_text("\n".join(rzh), encoding="utf-8")

    ren = [
        "# Official KiCad Extensions & PCM Catalog (English)\n",
        "> **Languages & Guides**: [繁體中文完整指南 (`KiCad_官方套件完整中文說明文件.md`)](KiCad_官方套件完整中文說明文件.md) | [繁體中文目錄 (`README.zh-TW.md`)](README.zh-TW.md) | English (this page) | [Bilingual Overview (`README.md`)](README.md) | [JSON](data/packages.json) | [CSV](data/packages.csv)\n",
        f"Complete catalog aggregated from the official KiCad PCM [`metadata`](https://gitlab.com/kicad/addons/metadata/-/tree/main/packages) and [`repository`](https://gitlab.com/kicad/addons/repository). Snapshot timestamp: **{updated_utc} UTC** — **{total_pkgs}** packages in total (with **{icons_total}** official icons):\n",
        f"- **Plugins**: {type_counts['plugin']} (**{ipc_count}** supporting the modern KiCad 9/10 `IPC` API; **{k10_count}** targeting KiCad 10.0+)",
        f"- **Libraries**: {type_counts['library']}",
        f"- **Color Themes**: {type_counts['colortheme']}\n",
        "## Licensing\n",
        "- **Catalog text and data files** in this repository (`README*.md`, `KiCad_官方套件完整中文說明文件.md`, `data/*.json`, `data/packages.csv`, `scripts/*.py`) are shared under **[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)** — free to quote, reproduce, adapt and use commercially with attribution (a link back to this repository is appreciated). Full legal text: [`LICENSE.md`](LICENSE.md).",
        "- **The listed KiCad packages themselves are not covered by this license**: all rights remain with their original authors, and you must follow each package's own license (the License column in the tables is a compilation reference only).",
        f"- The {icons_total} images in `icons/` are the upstream packages' official artwork, included here solely to identify each package (nominative use); no rights are claimed. They will be removed on request from the original authors — please contact the maintainer.\n",
        "## Category Index\n",
        "| # | Category (English) | 分類（繁體中文） | Count |",
        "|---:|---|---|---:|",
    ]
    for i, c in enumerate(categories, 1):
        ck = c["key"]
        ren.append(f"| {i} | [{c['title_en']}](#cat-{ck}) | {c['title_zh_short']} | {len(cat_buckets[ck])} |")
    ren.append("\n---\n")
    for c in categories:
        ck = c["key"]
        ids = cat_buckets[ck]
        ren.append(f"<a id=\"cat-{ck}\"></a>\n## {c['title_en']} ({len(ids)})\n*{c['title_zh_short']}*\n")
        ren.append("| Icon | Name | Version | KiCad | API | License | Author | Description |")
        ren.append("|:---:|---|---|---|---|---|---|---|")
        for pid in ids:
            r = pkg_info(pid)
            ic = f"![{esc(r['name'])}]({r['icon']})" if r["icon"] else "—"
            nm = f"**[{esc(r['name'])}]({r['url']})**<br>`{pid}`" if r["url"] else f"**{esc(r['name'])}**<br>`{pid}`"
            kv = f"{esc(r['kicad_version'])}+" if r["kicad_version"] else "—"
            ren.append(f"| {ic} | {nm} | `{esc(r['version'])}` | {kv} | {r['runtime_md']} | {esc(r['license']) or '—'} | {esc(r['author']) or '—'} | {esc(r['description_en'])} |")
        ren.append("")
    (REPO_ROOT / "README.en.md").write_text("\n".join(ren), encoding="utf-8")

    print(f"Rebuilt all catalog files successfully ({total_pkgs} packages, {icons_total} icons, snapshot {updated_utc} UTC).")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--fetch", action="store_true", help="Fetch latest upstream packages and icons")
    parser.add_argument("--build", action="store_true", help="Rebuild catalog documents and data files")
    args = parser.parse_args()
    if not args.fetch and not args.build:
        do_fetch()
        return do_build()
    if args.fetch:
        do_fetch()
    if args.build:
        do_build()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
