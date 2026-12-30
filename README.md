# KiCad Extensions Catalog | KiCad 官方擴充套件中英雙語彙整（含官方圖示）

完整收錄 **KiCad 官方外掛與內容管理員（PCM）** 提交庫（[metadata](https://gitlab.com/kicad/addons/metadata/-/tree/main/packages)）與套件庫（[repository](https://gitlab.com/kicad/addons/repository)）目前全部 **176** 款擴充套件（快照基準：`2026-12-28 11:02:07 UTC`，含 **164 張官方套件圖示**），提供**繁體中文詳解指南、中英雙語對照總表**與機器可讀資料檔。

A complete bilingual (Traditional Chinese & English) catalog of all **176** extensions from the official KiCad Plugin and Content Manager (**PCM**) [`metadata`](https://gitlab.com/kicad/addons/metadata/-/tree/main/packages) & [`repository`](https://gitlab.com/kicad/addons/repository) (snapshot: `2026-12-28 11:02:07 UTC`), complete with **164 official package icons**.

## 授權說明 / Licensing

- 本目錄的**彙整文字與資料檔**（`README*.md`、`KiCad_官方套件完整中文說明文件.md`、`data/*.json`、`data/packages.csv`、`scripts/*.py`）以 **[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)** 授權分享：可自由引用、改作與商用，使用時請標示出處（建議附上本儲存庫連結）。授權全文見 [`LICENSE.md`](LICENSE.md)。
- 各 KiCad 套件本身的程式碼與資源**不在本授權範圍內**，著作權與授權仍屬各原作者；使用前請依各套件自行聲明的授權辦理（總表中的 License 欄僅為彙整參考）。
- `icons/` 內的 164 張圖示為各上游套件的官方圖案，此處僅作**識別各套件之用途**（nominative use），未主張任何權利；如原作者要求移除，請聯絡維護者，我會配合移除。

The **catalog text and data files** in this repository (`README*.md`, `KiCad_官方套件完整中文說明文件.md`, `data/*.json`, `data/packages.csv`, `scripts/*.py`) are shared under **[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)** — free to quote, adapt and use commercially with attribution; full legal text in [`LICENSE.md`](LICENSE.md). **The listed KiCad packages themselves are not covered**: all rights remain with their original authors, so please follow each package's own license. The 164 images in `icons/` are the upstream packages' official artwork, used here solely to identify them (nominative use); they will be removed on request from the original authors.

## 快速導覽 / Quick Navigation

- 📜 **[授權 / License（CC BY 4.0）](LICENSE.md)** — 目錄彙整資料採 CC BY 4.0；各套件與官方圖示權利仍屬原作者
- 📕 **[KiCad 官方套件完整中文說明文件 (`KiCad_官方套件完整中文說明文件.md`)](KiCad_官方套件完整中文說明文件.md)** — **推薦閱讀！** 含 PCM 架構流程圖、`SWIG`/`IPC` 架構解析、12 大場景必裝推薦速查表（Top Picks）、全部 176 款套件圖示與深度中文解析
- 📘 **[繁體中文分類目錄 (`README.zh-TW.md`)](README.zh-TW.md)** — 依 19 大細分領域整理全部 176 款套件（含圖示、版本、架構、授權與繁中說明）
- 📗 **[English Full Categorized Catalog (`README.en.md`)](README.en.md)** — Complete categorized catalog in English with package icons
- 🖼️ **[套件官方圖示 (`icons/`)](icons/)** — 本地保存全部 164 張 64×64 PNG 官方套件圖案
- 📊 **[結構化資料 / Machine-Readable Data]**: [`data/packages.json`](data/packages.json) ｜ [`data/packages.csv`](data/packages.csv)（UTF-8 BOM，Excel 直接開啟不亂碼）
- 🔄 **[自動更新建置腳本 / Build Script]**: [`scripts/build_catalog.py`](scripts/build_catalog.py)

## 統計總覽 / Summary Statistics

| 類型 / Type | 數量 / Count | 備註 / Notes |
|---|---:|---|
| **外掛程式 / Plugins** | **137** | `repository` 已發佈 136 款 + `metadata` 待同步 1 款；含 **39** 款支援新一代 `IPC` API、**39** 款 KiCad 10+ 專屬外掛 |
| **元件庫 / Libraries** | **19** | 符號、封裝與 3D 模型合集 |
| **配色主題 / Color Themes** | **20** | 深淺色與手繪／印刷配色主題 |
| **總計 / Total** | **176** | 內附 **164** 張官方套件圖示 |

## 分類統計 / Breakdown by Category

| # | 繁體中文分類 | English Category | 數量 / Count | 連結 / Links |
|---:|---|---|---:|---|
| 1 | PCB 打板製造、報價下單與生產檔匯出 | PCB Fabrication, Quoting & Production Export | 24 | [中文](README.zh-TW.md#cat-fab_export) / [EN](README.en.md#cat-fab_export) |
| 2 | CNC 雕刻、雷射製板與 DIY 打樣 | CNC Milling, Laser Engraving & DIY Prototyping | 3 | [中文](README.zh-TW.md#cat-cnc_diy) / [EN](README.en.md#cat-cnc_diy) |
| 3 | BOM 物料清單、座標檔、零件採購與組裝輔助 | BOM, Pick-and-Place, Sourcing & Assembly | 7 | [中文](README.zh-TW.md#cat-bom_sourcing) / [EN](README.en.md#cat-bom_sourcing) |
| 4 | DFM 可製造性分析、DRC 規則與投板前檢查 | DFM Analysis, DRC Rules & Pre-flight Checks | 7 | [中文](README.zh-TW.md#cat-dfm_drc) / [EN](README.en.md#cat-dfm_drc) |
| 5 | 自動佈線（Autorouter）、扇出（Fanout）與走線編修 | Autorouters, Escape Fanout & Track Editing | 13 | [中文](README.zh-TW.md#cat-autoroute) / [EN](README.en.md#cat-autoroute) |
| 6 | 過孔縫合（Via Stitching）、屏蔽柵欄與銅箔電源層處理 | Via Stitching, Shielding Fences & Power Planes | 10 | [中文](README.zh-TW.md#cat-via_copper) / [EN](README.en.md#cat-via_copper) |
| 7 | 元件擺放、階層式模組複用與陣列佈局 | Component Placement, Layout Reuse & Arrays | 13 | [中文](README.zh-TW.md#cat-placement) / [EN](README.en.md#cat-placement) |
| 8 | 機械鍵盤、LED 陣列、線圈馬達與特殊硬體生成 | Keyboards, LED Matrices, Coils, Motors & Meshes | 10 | [中文](README.zh-TW.md#cat-generators) / [EN](README.en.md#cat-generators) |
| 9 | 電路模擬、訊號／電源完整性（SI/PI）、阻抗與射頻天線 | SPICE, EM/RF Simulation, Impedance & SI/PI | 13 | [中文](README.zh-TW.md#cat-sim_sipi_rf) / [EN](README.en.md#cat-sim_sipi_rf) |
| 10 | 絲印文字編修、標籤藝術、腳位圖與工程文件匯出 | Silkscreen, Labels, Pinouts & Documentation | 14 | [中文](README.zh-TW.md#cat-silk_docs) / [EN](README.en.md#cat-silk_docs) |
| 11 | 3D 渲染、影像動畫匯出與跨軟體美術協作 | 3D Rendering, Animation & Vector Artwork | 7 | [中文](README.zh-TW.md#cat-render_art) / [EN](README.en.md#cat-render_art) |
| 12 | 外部 EDA 專案遷移、第三方元件庫匯入與專案本地化 | EDA Migration, Part Importers & Localization | 7 | [中文](README.zh-TW.md#cat-import_localize) / [EN](README.en.md#cat-import_localize) |
| 13 | AI 智慧設計助手、版本控制與綜合工具箱 | AI/MCP Copilots, Git & All-in-One Toolkits | 9 | [中文](README.zh-TW.md#cat-ai_toolkits) / [EN](README.en.md#cat-ai_toolkits) |
| 14 | 元件庫：通用精選、創客入門與供應商元件庫 | Libraries: General, Beginner & Vendor Collections | 6 | [中文](README.zh-TW.md#cat-lib_general) / [EN](README.en.md#cat-lib_general) |
| 15 | 元件庫：特定應用領域硬體庫（音訊、鍵盤滑鼠、模組與板邊 USB-C） | Libraries: Audio, Keyboards, Modules & Edge USB-C | 6 | [中文](README.zh-TW.md#cat-lib_domain) / [EN](README.en.md#cat-lib_domain) |
| 16 | 元件庫：國際標準、SPICE 模擬與經典電子雜誌風格符號庫 | Libraries: International Standards & Classic Magazines | 4 | [中文](README.zh-TW.md#cat-lib_standards) / [EN](README.en.md#cat-lib_standards) |
| 17 | 元件庫：外掛工作流配套專用封裝庫 | Libraries: Plugin-Companion Footprints | 3 | [中文](README.zh-TW.md#cat-lib_companion) / [EN](README.en.md#cat-lib_companion) |
| 18 | 配色主題：深色配色主題 | Color Themes: Dark Themes | 14 | [中文](README.zh-TW.md#cat-theme_dark) / [EN](README.en.md#cat-theme_dark) |
| 19 | 配色主題：淺色、手繪紙筆、復古雜誌與黑白列印主題 | Color Themes: Light, Hand-Drawn & Print Themes | 6 | [中文](README.zh-TW.md#cat-theme_light) / [EN](README.en.md#cat-theme_light) |

## 如何在 KiCad 中安裝 / How to Install in KiCad

1. 開啟 KiCad 主畫面 → 點擊 **Plugin and Content Manager（外掛與內容管理員）**。
2. 切換分頁（`Plugins` / `Libraries` / `Color Themes`），搜尋下表中的套件名稱，按 **Install → Apply Pending Changes**。
3. 若套件標示為 `IPC` API（KiCad 9/10 新架構），請先至 **Preferences → Plugins** 勾選 **Enable KiCad API**。

---

## 全部 176 個擴充套件中英雙語總表 / Full Bilingual Index (176 Packages)

### PCB 打板製造、報價下單與生產檔匯出 / PCB Fabrication, Quoting & Production Export (24)

| 圖示 | 名稱 / Name | 版本 / Ver | KiCad | API | 繁體中文說明 | English Description |
|:---:|---|---|---|---|---|---|
| ![Fabrication Toolkit](icons/com.github.bennymeg.JLC-Plugin-for-KiCad.png) | [Fabrication Toolkit](https://github.com/bennymeg/JLC-Plugin-for-KiCad) | `5.3.0` | 6.00+ | SWIG | 嘉立創（JLCPCB）第三方熱門製造工具箱：一鍵匯出符合嘉立創規範的 Gerber、鑽孔檔、BOM 物料表與 SMT 貼片座標檔（CPL），並支援自動／手動補正元件旋轉角度偏移。 | JLC PCB fabrication toolkit Automate PCB fabrication process in conjunction with JLC PCB |
| ![KiKit](icons/com.github.yaqwsx.kikit.png) | [KiKit](https://github.com/yaqwsx/KiKit) | `1.6.0` | 7.0+ | SWIG | 極具代表性的 KiCad 自動化與拼板神器：支援規則與異形板自動拼板（V-Cut、郵票孔、工藝邊）、依各大板廠預設值自動匯出製造檔、多板專案管理與展示頁生成（搭配 CLI 與外掛介面）。 | Automation for KiCAD |
| ![Export All](icons/com.github.BPS-Corp.export-all.png) | [Export All](https://github.com/BPS-Corp/kicad-export-all) | `0.1.2` | 10.0+ | SWIG | 全自動一鍵總匯出工具：點擊一次即可自動更新發佈日期，並同步產出原理圖 PDF、PCB 多視角 PDF（整合 Board2Pdf）、互動式 iBOM、STEP 3D 模型、3D 渲染圖與 KiKit JLCPCB 生產包。 | One click: schematic + board PDFs, iBOM, STEP, 3D renders and KiKit JLCPCB files, with the issue date updated. |
| ![Gerber Zipper 2](icons/com.github.g200kg.kicad-gerberzipper2.png) | [Gerber Zipper 2](https://github.com/g200kg/kicad-gerberzipper2) | `2.0.7` | 9.0+ | `IPC` | 輕量實用的生產打包工具（IPC 架構）：支援針對不同板廠預設規則，一鍵產出 Gerber、鑽孔 ZIP 壓縮包、BOM 與 POS 貼片座標檔。 | Generate Gerbers/ZIP/BOM/POS for PCB Manufacturers |
| ![gerber to order](icons/com.github.asukiaaa.gerber-to-order.png) | [gerber to order](https://github.com/asukiaaa/gerber_to_order) | `1.0.12` | 7.0+ | SWIG | 多板廠 Gerber 打包器：一鍵依常見 PCB 打樣服務商（如 Elecrow、Seeed/FusionPCB、PCBWay、JLCPCB 等）的檔名規範產生專屬 Gerber 壓縮檔。 | Create gerber files for some PCB order services. |
| ![PCBWay Fabrication Toolkit](icons/com.github.pcbway.PCBWay-Fabrication-Toolkit-for-KiCad.png) | [PCBWay Fabrication Toolkit](https://github.com/pcbway/PCBWay-Fabrication-Toolkit-for-KiCad) | `1.0.5` | 6.00+ | SWIG | PCBWay 本地生產檔案工具箱：一鍵在本地匯出符合 PCBWay 製造與 SMT 規範的 Gerber、IPC 網表、完整 BOM 與貼片座標（Pick and Place）壓縮檔。 | Export production files (gerber file, bom file, pnp file) with one click. |
| ![PCBWay Plug-in for KiCad](icons/com.github.pcbway.PCBWay-Plug-in-for-Kicad.png) | [PCBWay Plug-in for KiCad](https://github.com/pcbway/PCBWay-Plug-in-for-Kicad) | `1.0.5` | 6.00+ | SWIG | PCBWay 一鍵下單外掛：自動匯出 Gerber、IPC 網表、BOM 與座標檔並直接上傳至 PCBWay 網站進行打樣與組裝報價。 | Start prototype and assembly by sending files to PCBWay with just one click. |
| ![AISLER Push for KiCad](icons/com.github.aislerhq.PushForKiCad.png) | [AISLER Push for KiCad](https://github.com/aislerhq/PushForKiCad) | `0.2.5` | 9.00+ | SWIG | 歐洲板廠 AISLER 官方直連外掛：一鍵將專案的 Gerber、IPC 網表與物料資訊推送至 AISLER 進行快速打樣與組裝。 | Push your layout to AISLER with just one click for instant Powerful Prototyping |
| ![HQ PCB](icons/com.github.Huaqiu-Electronics.kicad-hqpcb-plugin.png) | [HQ PCB](https://github.com/Huaqiu-Electronics/kicad-hqpcb-plugin.git) | `2.0.14` | 7.0+ | SWIG | 華秋電路（HQ PCB）官方外掛：從 PCB 編輯器自動擷取板層與尺寸參數，在 KiCad 內即時詢價並一鍵匯出 Gerber、IPC 網表、BOM 與座標檔下單。 | Automatic extract key parameters from pcbnew and get real-time quotation within KiCad |
| ![NextPCB](icons/com.github.Huaqiu-Electronics.kicad-nextpcb-plugin.png) | [NextPCB](https://github.com/Huaqiu-Electronics/kicad-nextpcb-plugin.git) | `2.0.17` | 7.0+ | SWIG | NextPCB（華秋海外品牌）一鍵報價與下單外掛：自動擷取板材參數、在 KiCad 內即時報價，並匯出 Gerber、IPC 網表、BOM 與貼片檔送出打樣。 | Start prototype and assembly by sending files to NextPCB with just one click Automatic extract key parameters from pcbnew and get real-time quotation within KiCad |
| ![AIVON Production Toolkit](icons/com.github.aivon-pcba.Aivon-Fabrication-Toolkit-for-KiCad.png) | [AIVON Production Toolkit](https://github.com/Aivon-PCBA/Aivon-Fabrication-Toolkit-for-KiCad) | `1.0.0` | 6.00+ | SWIG | AIVON 本地生產工具箱：一鍵將 Gerber、IPC 網表、BOM 與貼片座標檔打包儲存於本地資料夾，免除手動匯出缺漏風險。 | Generate complete PCB manufacturing files from KiCad with one click. |
| ![AIVON Plug-in for KiCad](icons/com.github.aivon-pcba.aivon-plug-in-for-kicad.png) | [AIVON Plug-in for KiCad](https://github.com/Aivon-PCBA/Aivon-Plug-in-for-Kicad) | `1.0.0` | 6.00+ | SWIG | AIVON 線上下單外掛：自動匯出 PCB 製造與 PCBA 組裝所需完整生產資料，一鍵傳送至 AIVON 線上快速報價。 | Export manufacturing files and send your PCB project to AIVON for fast online quotation. |
| — | [LionCircuits Fabrication Export](https://github.com/Murali8051/Lioncircuits-PCB-Toolkit) | `1.0.0` | 7.0+ | SWIG | LionCircuits 製造匯出工具：一鍵產出符合 LionCircuits 命名規範的 Gerber、Excellon 鑽孔檔、組裝／採購雙版本 BOM、CPL 座標檔、IPC-D-356 測試網表與互動式 HTML BOM。 | Generate Gerbers, drill files, BOM, position file, IPC-D-356 netlist, and interactive BOM in one click. |
| ![Sierra Quote Plugin](icons/sierra.kicad.order.png) | [Sierra Quote Plugin](https://www.protoexpress.com/kicad-quote-plugin/) | `4.6` | 6.0.0+ | SWIG | 美國板廠 Sierra Circuits 即時報價外掛：無須離開 KiCad 或手動轉出檔案，直接於編輯器內取得即時報價並下單。 | Get an instant quote and order without leaving KiCad. |
| ![SparkFun KiCad CAMmer](icons/com.github.sparkfun.SparkFunKiCadCAMmer.png) | [SparkFun KiCad CAMmer](https://github.com/sparkfun/SparkFun_KiCad_CAMmer) | `1.2.2` | 7.0+ | SWIG | SparkFun 出品的極簡 CAM 匯出工具：一鍵產生 PCB 的 Gerber 與鑽孔檔並自動打包為 ZIP。 | SparkFun's simple PCB CAMmer (Gerber generator) for KiCad |
| ![SparkFun KiCad Panelizer](icons/com.github.sparkfun.SparkFunKiCadPanelizer.png) | [SparkFun KiCad Panelizer](https://github.com/sparkfun/SparkFun_KiCad_Panelizer) | `1.4.3` | 7.0+ | SWIG | SparkFun 出品的簡易拼板工具：快速將單片矩形 PCB 複製拼接成帶有 V-Score（V-Cut）分割線的多連板。 | SparkFun's simple PCB panelizer for KiCad |
| ![eC-registration panel & stencil](icons/com.gitlab.open-hardware-designs.kicad-ec-registration.png) | [eC-registration panel & stencil](https://gitlab.com/Open-Hardware-Designs/kicad-ec-registration) | `1.3.1` | 8.0+ | SWIG | Eurocircuits 對位框與鋼網產生器：自動沿真實板框外圍建立可折斷工藝框，加入符合 Eurocircuits `eC-registration` 標準的 Ø3 mm 定位孔與 `eC-stencil` Ø5 mm 鋼網定位輪廓。 | Breakaway frame with Eurocircuits eC-registration holes and matching eC-stencil outline for the eC-stencil-mate / eC-stencil-fix |
| ![Stenchill](icons/com.stenchill.kicad.png) | [Stenchill](https://www.stenchill.com) | `26.8.1` | 8.0+ | SWIG | 3D 列印錫膏鋼網產生器：一鍵匯出助焊膏層（Paste）與板框，支援設定鋼網厚度、焊盤內縮補償與定位卡肩，透過 stenchill.com 產出可直接 3D 列印的 STL 與 3MF 鋼網模型。 | Generate 3D-printable solder paste stencils from your PCB. Exports paste layers, sends them to stenchill.com, and saves ready-to-print STL and 3MF files. |
| ![gerber2png Plug-in for KiCad](icons/com.github.fablabkerala.gerber2png-plugin-for-kicad.png) | [gerber2png Plug-in for KiCad](https://github.com/fablabkerala/Gerber2Png-Plug-in-for-Kicad) | `1.1.0` | 6.00+ | SWIG | 匯出 Gerber 與鑽孔檔（可選 IPC-356 網表、BOM 與座標檔），並一鍵開啟 Gerber2Png 網頁應用程式進行視覺預覽與影像輸出。 | Export Gerber and drill files (plus optional netlist, BOM and pick-and-place), then open Gerber2Png in one click. |
| ![NextPCB Plug-in for KiCad](icons/com.gitlab.nextpcbofficial.NextPCB-Plug-in-for-Kicad.png) | [NextPCB Plug-in for KiCad](https://gitlab.com/nextpcbofficial/NextPCB-Plug-in-for-Kicad) | `N/A` | — | — | NextPCB 舊版一鍵下單外掛（目前官方庫內無活躍發佈版本，建議改用 `NextPCB` 外掛）。 | Start prototype and assembly by sending files to NextPCB with just one click. |
| ![NextPCB JP Kicad用プラグイン](icons/com.gitlab.nextpcbofficial.NextPCB-JP-Plug-in-for-Kicad.png) | [NextPCB JP Kicad用プラグイン](https://gitlab.com/nextpcbofficial/NextPCB-JP-Plug-in-for-Kicad) | `N/A` | — | — | NextPCB 日本站專用下單外掛，支援一鍵匯出製造與 SMT 檔案上傳購物車（目前官方庫內無活躍發佈版本）。 | ワンクリックでファイルをNextPCBに送信し、製造を開始します。 |
| ![PCBGOGO Plug-in for KiCad](icons/com.github.pcbgogo.PCBGOGO-Plug-in-for-Kicad.png) | [PCBGOGO Plug-in for KiCad](https://github.com/pcbgogodev/PCBGOGO-Plug-in-for-Kicad) | `N/A` | — | — | PCBGOGO 一鍵打樣與 SMT 組裝下單外掛（目前官方庫內無活躍發佈版本）。 | Start prototype and assembly by sending files to PCBGOGO with just one click. |
| ![KiCad用PCBGOGOプラグイ](icons/com.github.pcbgogo.PCBGOGO-JP-Plug-in-for-Kicad.png) | [KiCad用PCBGOGOプラグイ](https://github.com/pcbgogodev/PCBGOGO-JP-Plug-in-for-Kicad) | `N/A` | — | — | PCBGOGO 日本站專用一鍵上傳與即時報價外掛（目前官方庫內無活躍發佈版本）。 | PCBGOGOを送信して、基板製造と部品実装サービスを利用しましょう。 |
| ![Ingot](icons/com.github.krishnawa.ingot.png) | [Ingot](https://github.com/Krishnawa/FORGE/tree/main/ingot) | `1.4.0` | 9.0+ | `IPC` | 全自動版本化生產發佈工具（Ingot）：一鍵儲存並建立含版號、日期與 Git 版本的完整發佈資料夾，產出 Gerber/鑽孔 ZIP、分組/JLCPCB/互動式 BOM、貼片座標、網表、IPC-2581/ODB++、STEP、3D 渲染、ERC/DRC 報告與附封面／層疊表／鑽孔表的專業原理圖與組裝製造 PDF。 | One click production release: fab, assembly and documentation outputs. |

### CNC 雕刻、雷射製板與 DIY 打樣 / CNC Milling, Laser Engraving & DIY Prototyping (3)

| 圖示 | 名稱 / Name | 版本 / Ver | KiCad | API | 繁體中文說明 | English Description |
|:---:|---|---|---|---|---|---|
| ![DPS Engraver](icons/com.github.volodask.dps-engraver.png) | [DPS Engraver](https://github.com/VolodaSk/dps-engraver) | `1.85` | 9.0+ | SWIG | 居家自製 PCB 全流程工具：直接從 KiCad 驅動二極體雷射機（GRBL，燒除保護漆隔離線路與開綠漆）或 CNC 雕刻機（FluidNC，V 刀隔離銑削、鑽孔標記與帶連接橋板框切割），支援雙面板定位精靈與 Z 軸探針。 | Make PCBs with a diode laser (GRBL) or CNC engraver (FluidNC) straight from KiCad |
| — | [Kicad2Gcode](https://github.com/andresarmento/kicad2gcode) | `1.0.0` | 6.0+ | SWIG | 免轉 Gerber 的 GRBL 1.1 G-code 產生器：提供雙按鈕直接將板框（Edge.Cuts）轉為多刀深與帶保留橋的銑削路徑，並將通孔焊盤以最近鄰路徑最佳化轉為鑽孔 G-code。 | Generate GRBL 1.1 G-code for board cutting and drilling directly from the PCB editor. |
| ![Set Hole Diameter](icons/com.github.seigedigital.setholediameterpluginforkicad.png) | [Set Hole Diameter](https://github.com/seigedigital/setholediameterpluginforkicad) | `1.0.3` | 8.0+ | SWIG | 批次統一焊盤鑽孔孔徑工具：將全板所有通孔焊盤的孔徑一鍵設為固定值（預設 0.8 mm），專為手工蝕刻與手鑽 PCB 避免蝕刻中心點過大而偏鑽所設計。 | Sets the hole diameter of all pads in the PCB to a specified value. |

### BOM 物料清單、座標檔、零件採購與組裝輔助 / BOM, Pick-and-Place, Sourcing & Assembly (7)

| 圖示 | 名稱 / Name | 版本 / Ver | KiCad | API | 繁體中文說明 | English Description |
|:---:|---|---|---|---|---|---|
| ![Interactive Html Bom](icons/org.openscopeproject.InteractiveHtmlBom.png) | [Interactive Html Bom](https://openscopeproject.org/InteractiveHtmlBomDemo/) | `2.13.0` | 6.0+ | SWIG | KiCad 社群最受歡迎的互動式 HTML BOM（iBOM）外掛：產生單一離線網頁，可雙向高亮對照物料清單與 PCB 正反面元件位置、搜尋篩選並勾選焊接進度，是手工焊接與打樣除錯必備工具。 | Generate interactive html BOM to assist with manual pcb assembly |
| ![PCB Assembly Guide](icons/com.github.vpkrishnakumar.pcb-assembly-guide.png) | [PCB Assembly Guide](https://github.com/vpkrishnakumar/pcb-assembly-guide) | `1.1.0` | 8.0+ | SWIG | 3D 步進式手工焊接導覽產生器：匯出單一 HTML 網頁，以 KiCad 原生 3D 模型逐步引導每次焊接一個零件，自動放大顯示數值與封裝，並以紅點醒目標示二極體陰極、正極與第 1 腳極性。 | Step-by-step hand-assembly guide for your board, as one web page with a 3D view. |
| ![KiVar](icons/de.markh.kivar.png) | [KiVar](https://github.com/markh-de/KiVar/blob/main/README.md) | `0.5.6` | 8.0+ | SWIG | 多維度 PCBA 組裝變體（Assembly Variants）管理工具：依據元件欄位定義的變體規則，一鍵切換不同出貨版本的元件數值、自訂欄位、DNP（不貼件）屬性、錫膏開孔與個別 3D 模型顯示狀態。 | Multi-Scope PCB Assembly Variants |
| ![Component Position Exporter](icons/vn.thanhduongvs.component-position.png) | [Component Position Exporter](https://github.com/thanhduongvs/kicad-component-position) | `1.0.1` | 10.0+ | `IPC` | 元件貼片座標（CSV）匯出工具（IPC 架構）：支援不貼件（DNP）過濾與自然序號排序（Natural Sorting），產出整潔標準的 SMT 座標檔。 | Generates a Component Position CSV file |
| ![Component Search](icons/com.github.Huaqiu-Electronics.kicad-hqsearch-plugin.png) | [Component Search](https://github.com/Huaqiu-Electronics/kicad-hqsearch-plugin.git) | `1.0.3` | 8.0+ | SWIG | 華秋電子零件搜尋引擎：在 KiCad 內一鍵依製造商料號（MPN）或多維度參數查詢即時庫存、價格與供應鏈交期資訊。 | One-click search for electronic components |
| — | [traces](https://github.com/usetraces/traces) | `2.0.0` | 10.0+ | SWIG | 元件選型採購與語意網表檢查整合工具：支援從 JLCPCB/LCSC、Digi-Key、Mouser 搜尋零件、批次編輯原理圖屬性、查閱規格書、匯入符號封裝並執行語意級網表檢查（需搭配本地 traces server）。 | Component sourcing, schematic metadata editing, datasheets, and semantic netlist checks. |
| ![KiComLib Client](icons/com.github.heronitec-solutions.kicomlib.png) | [KiComLib Client](https://github.com/heronitec-solutions/kicomlib) | `2.0.1` | 10.0+ | SWIG | KiComLib 企業零件資料管理客戶端：結合 KiCad HTTP Library 功能與網頁元件管理介面，集中維護製造商料號與代理商訂購編號（需搭配 KiComLibServer 實例）。 | Manage part data using an http library |

### DFM 可製造性分析、DRC 規則與投板前檢查 / DFM Analysis, DRC Rules & Pre-flight Checks (7)

| 圖示 | 名稱 / Name | 版本 / Ver | KiCad | API | 繁體中文說明 | English Description |
|:---:|---|---|---|---|---|---|
| ![HQ DFM](icons/com.github.Huaqiu-Electronics.kicad-hqdfm-plugin.png) | [HQ DFM](https://github.com/Huaqiu-Electronics/kicad-hqdfm-plugin.git) | `3.0.0` | 9.0+ | SWIG | 華秋 HQ DFM 一鍵可製造性風險分析：在 KiCad 內檢查超過 10 類常見製造隱患，包含最小線距、焊盤間距、斷頭線、網格鋪銅、孔徑、孔到板邊距離等製程風險。 | HQDFM achieve one-click analysis of potential PCB design hazards. |
| ![Impedora Board check](icons/com.impedora.board-check.png) | [Impedora Board check](https://impedora.com/board-check/) | `1.4.2` | 7.0+ | SWIG | 離線高階板級檢查工具（補強原生 DRC 盲區）：在編輯器旁即時離線檢查未存檔設計的走線阻抗、回流路徑不連續、過孔殘段（Via Stubs）與常見首版硬體失誤，資料不外傳。 | Check impedance, return paths, via stubs and first-board mistakes, inside KiCad |
| ![KiCad Preflight](icons/com.github.RakTikoo.kicad-preflight.png) | [KiCad Preflight](https://github.com/RakTikoo/kicad-preflight) | `0.7.2` | 7.0+ | SWIG | 投板前飛行檢查（Pre-flight Check）：全面比對原理圖與 PCB 一致性（漏放或封裝不符、重複位號、游離零件）、BOM 合理性（缺料號、數量不符、DNP 錯誤）與離線零件採購風險標記。 | Pre-fab checker: schematic/PCB agreement, BOM sanity and part risk before you order. |
| ![prefab-gate](icons/com.github.danielboston38.prefab-gate.png) | [prefab-gate](https://github.com/danielboston38/prefab-gate) | `0.2.0` | 8.0+ | SWIG | 投板守門員（Pre-fab Gate）：在專案副本上自動重新灌銅並執行 `kicad-cli` DRC 與原理圖一致性比對，將問題分級為「阻斷投板（Blocking）」與「外觀瑕疵（Cosmetic）」，絕不汙染原專案檔案。 | Checks your design and refuses to ship a fab package with errors it already knows about. |
| ![VelaTrace](icons/com.github.f-blaze.velatrace.png) | [VelaTrace](https://github.com/F-Blaze/VelaTrace) | `0.2.0` | 10.0+ | `IPC` | 下單前離線防呆快速檢查（IPC 架構）：約一秒內掃描 KiCad 10 電路板常見小失誤（如 LED 忘記串聯限流電阻、料號與封裝不匹配等），免費且完全離線執行。 | Checks your KiCad 10 board for small mistakes before you order it, like LEDs with no resistor or mismatched part numbers. Free; the check runs offline. |
| ![Net Class Clearance Matrix (NCCM)](icons/com.github.Mage-Control-Systems-Ltd.NCCM.png) | [Net Class Clearance Matrix (NCCM)](https://github.com/Mage-Control-Systems-Ltd/NCCM) | `0.1.3` | 9.0+ | `IPC` | 網路類別間距矩陣（Net Class Clearance Matrix）：提供直覺的二維矩陣表格 GUI，快速設定與自動產生不同 Net Class 之間的自訂安全間距規則（Custom Rules）。 | Net Class Clearance Matrix. |
| ![KiCAD Testpoints](icons/com.github.TheJigsApp.kicadtestpoints-pcm.png) | [KiCAD Testpoints](https://github.com/TheJigsApp/kicad-testpoints-pcm) | `0.1.11` | 8.0+ | SWIG | 測試點報表產生器：讀取焊盤的測試點（Testpoint）製造屬性，自動彙整焊盤編號、網路名稱、電氣特性與板面座標並輸出為標準 JigsApp 試算表報表，方便治具設計。 | Generate testpoint reports |

### 自動佈線（Autorouter）、扇出（Fanout）與走線編修 / Autorouters, Escape Fanout & Track Editing (13)

| 圖示 | 名稱 / Name | 版本 / Ver | KiCad | API | 繁體中文說明 | English Description |
|:---:|---|---|---|---|---|---|
| ![Freerouting](icons/app.freerouting.kicad-plugin.png) | [Freerouting](https://github.com/freerouting/freerouting/tree/master/integrations/KiCad) | `2.6.0` | 6.0+ | `IPC` / SWIG | 經典開源自動佈線器 Freerouting 官方整合外掛：將 PCB 自動匯出並呼叫 Freerouting 進行多層自動走線後導回 KiCad（同時支援 IPC 與 SWIG，新版需安裝 Java JRE 25）。 | Freerouting KiCad integration |
| ![KiCad Routing Tools](icons/com.github.drandyhaas.kicadroutingtools.png) | [KiCad Routing Tools](https://github.com/drandyhaas/KiCadRoutingTools) | `0.24.3` | 9.0+ | SWIG | Rust 原生核心加速的高速 A* 自動佈線工具（比純 Python 快約 10 倍）：支援多層八方向走線、自動打過孔、具姿態感知的差分對自動佈線、拆線重佈（Rip-up & Reroute）與 BGA/QFP 扇出。 | Fast Rust-accelerated A* autorouter for KiCad PCBs. |
| ![OrthoRoute](icons/com.github.bbenchoff.orthoroute.png) | [OrthoRoute](https://github.com/bbenchoff/OrthoRoute) | `1.0.0` | 10.0+ | `IPC` | GPU 加速自動佈線器（IPC 架構）：在曼哈頓網格上採用 PathFinder 協商擁塞演算法，內建互動式檢視器並遵守禁止佈線區（Keepout），支援 NVIDIA CUDA 與 Apple MLX 硬體加速。 | GPU-accelerated PCB autorouter using PathFinder negotiated congestion on a Manhattan lattice. |
| ![Tracklayer autorouter](icons/com.github.michaelgaylor.tracklayer.png) | [Tracklayer autorouter](https://github.com/MichaelGaylor/Tracklayer) | `0.2.7` | 9.0+ | `IPC` / SWIG | 精確幾何與網格雙引擎自動佈線器：支援任意銅層數，其「幾何形狀引擎（Shape Engine）」能精確貼合障礙物安全間距對角穿梭狹窄通道，完成後自動重灌鋪銅且可單步復原（Undo）。 | Autoroute the open board: exact-geometry (shape) or grid engine, any number of copper layers. |
| ![Vulcan's Trials](icons/com.infernoembedded.vulcans-trials.png) | [Vulcan's Trials](https://github.com/InfernoEmbedded/vulcans-trials) | `1.0.0` | 8.0+ | SWIG | Vulkan GPU + 多執行緒 CPU 自動擺放與自動佈線二合一工具：結合具備原理圖拓撲感知的平行回火模擬退火自動擺放（Auto-Placer），以及 Vulkan GPU 加速的動態推擠多層自動佈線器。 | Vulkan GPU + Multithreaded CPU Auto-Placer and Auto-Router for KiCad |
| ![Fanout Tool](icons/vn.thanhduongvs.fanout-tool.png) | [Fanout Tool](https://github.com/thanhduongvs/kicad-fanout-tool) | `1.0.0` | 10.0+ | `IPC` | 高密度 IC 自動扇出（Escape Routing / Fanout）工具（IPC 架構）：針對 SOIC、QFN、QFP 與 BGA 封裝提供三段式走線演算法、交錯排列與完整參數控制，一鍵產出無 DRC 錯誤的扇出走線與過孔。 | Automate escape routing (fanout) for dense IC packages like QFN, QFP, and BGA |
| ![Round Tracks](icons/com.github.mitxela.kicad-round-tracks.png) | [Round Tracks](https://github.com/mitxela/kicad-round-tracks) | `1.6` | 7.0.1+ | SWIG | 走線圓弧化工具：以細分線段或原生圓弧演算法將折線走線平滑圓角化，非常適合軟板（FPC）抗撕裂設計或打造流線型藝術電路板。 | A subdivision- and/or native arc-based track rounding plugin. |
| ![T-Junction Teardrops](icons/com.github.yuri-ncs.t-junction-teardrops.png) | [T-Junction Teardrops](https://github.com/yuri-ncs/t-junction-teardrops) | `0.4.4` | 10.0+ | SWIG | T 型交接處淚滴補強工具：彌補 KiCad 原生僅在線寬變化處加淚滴的限制，自動為同層同網路的 T 型走線轉角填補銅箔圓角（T-junction Teardrops），提升蝕刻與機械可靠度。 | Fillets at the corners of T-junctions between tracks |
| ![Cut tracks at line](icons/com.github.tnaegele.kicad-cut-tracks-at-line.png) | [Cut tracks at line](https://github.com/tnaegele/KiCADCutTracksAtLine) | `1.1` | 8.0+ | SWIG | 走線批次截斷工具：繪製一條輔助參考線，即可將所有選取的走線在與該線相交處精準批次切斷，大幅加速匯流排修線效率。 | Cuts all selected tracks at an intersecting line |
| ![SwapStubs](icons/com.github.MitjaNemec.SwapStubs.png) | [SwapStubs](https://github.com/MitjaNemec/SwapStubs) | `1.0.8` | 8.0+ | SWIG | 引腳飛線與原理圖標籤同步交換工具：在 PCB 佈局時交換兩個引腳的連接飛線，並自動回寫同步對調原理圖上的網路標籤（Net Labels），保持圖板一致（適合 MCU/FPGA 腳位最佳化）。 | Swap stubs |
| ![Oktizer Action Plugin](icons/com.gitlab.mgyger.oktizer.png) | [Oktizer Action Plugin](https://gitlab.com/mgyger/kicad-addons) | `0.7.0` | 5.1+ | SWIG | 復古八角形焊盤與過孔美化工具：透過修改焊盤或疊加銅區產生帶有八角導角外觀的焊盤與過孔，重現經典《Elektuur / Elektor》雜誌電路板風格。 | Plugin to modify boards to have octagonal looking pads and vias. |
| — | [Delisted] Length Matching | `N/A` | — | — | 【已下架 Delisted】走線長度計算與等長輔助工具（目前官方庫已清空版本）。 | Track Length Calculator |
| ![Trouting](icons/com.github.tommyholt.trouting.png) | [Trouting](https://github.com/TommyHolt/trouting) | `0.5.3` | 9.0+ | SWIG | 協商擁塞全板自動佈線與元件移位建議工具（Trouting）：在 PCB 編輯器內同時佈通所有網路並自動將 GND 短線與過孔縫合至鋪銅（支援 Ctrl+Z 復原）；當局部過於擁擠無法佈通時，會自動測試並建議應移動或旋轉哪顆元件以解開死結。 | Autorouter: routes every net at once and suggests parts to move when a board won't route. |

### 過孔縫合（Via Stitching）、屏蔽柵欄與銅箔電源層處理 / Via Stitching, Shielding Fences & Power Planes (10)

| 圖示 | 名稱 / Name | 版本 / Ver | KiCad | API | 繁體中文說明 | English Description |
|:---:|---|---|---|---|---|---|
| ![Via Stitching](icons/com.github.jOaSbA.via-stitching.png) | [Via Stitching](https://github.com/jOaSbA/via-stitching/issues) | `4.1.1` | 10.0+ | `IPC` / SWIG | 跨層鋪銅過孔縫合工具（支援 KiCad 6–10 與 IPC API）：自動在指定網路（如上下層 GND 鋪銅）的重疊區域填入網格縫合過孔，支援通孔、微盲埋孔與安全間距檢查。 | Stitch copper zones together with a grid of vias on a chosen net |
| ![Via Placement & Editing](icons/com.github.mey-26.kicad-blind-via-stitching.png) | [Via Placement & Editing](https://github.com/MEY-26/kicad-blind-via-stitching) | `0.1.1` | 10.0+ | `IPC` | 進階過孔縫合預覽與批次編輯工具（IPC 架構）：依選取銅層跨度自動決定通孔、盲孔、埋孔或微孔，支援方格、交錯、六角蜂巢、外圍護欄等多種排列，並可批次篩選、修改與刪除既有過孔。 | Preview and place stitching vias, or filter, select, edit and delete existing vias in batches. English/Turkish UI. |
| ![Z2 Via Colino](icons/com.github.z2labs.z2viacolino.png) | [Z2 Via Colino](https://github.com/z2labs/z2-via-colino) | `0.4.0` | 10.0+ | SWIG | DRC 優先的自適應智慧過孔縫合工具：先鋪設標準間距網格，再自動針對尚未覆蓋的縫隙以 1/2 與 1/4 間距自適應加密，同時保護內層電源平面不被打斷，並提供草稿預覽確認後再寫入。 | DRC-first adaptive via stitching: grid plus gap-only refinement, power-plane protection, drafts to approve before placing. |
| ![ViaStitcher](icons/com.github.weirdgyn.viastitcher.png) | [ViaStitcher](https://github.com/weirdgyn/viastitcher) | `0.3.1` | 6.0+ | SWIG | 銅區縫合過孔產生器：在選取的鋪銅區內以可調間距、偏移或隨機抖動陣列填入縫合過孔，具備實心銅箔驗證、間距檢查與一鍵清除既有縫合孔功能。 | Fill a selected copper zone with a configurable pattern of stitching vias. |
| ![Via Patterns](icons/com.github.adamws.kicad-via-patterns.png) | [Via Patterns](https://github.com/adamws/kicad-via-patterns/issues) | `0.5` | 9.0+ | `IPC` / SWIG | 多樣化過孔陣列工具（支援 IPC 與 SWIG）：依據多種幾何排列模式快速在板面上批次放置過孔陣列。 | Add vias using various patterns |
| ![ViaFence](icons/com.github.ozzysv.viafence.png) | [ViaFence](https://github.com/ozzysv/ViaFence) | `2.2.6` | 10.0+ | `IPC` / SWIG | 走線屏蔽過孔護欄（Via Fence）產生器：沿選取的走線、圓弧、T 型分支或封閉迴路兩側自動排列接地屏蔽過孔，強化射頻接地、回流控制與 EMI 電磁屏蔽。 | Create via fences around copper, along PCB edges and custom graphic contours |
| ![kicad-splitplane](icons/ch.ethz.atuzlak.splitplane.png) | [kicad-splitplane](https://github.com/atuzlak/kicad-splitplane/issues) | `0.12.0` | 9.0+ | `IPC` | 內層多電源平面自動分割工具（IPC 架構）：當多個電源共用同一內層時，自動依據各電源的過孔與通孔焊盤分佈計算互不重疊、各自連續且避開異網過孔的鋪銅分割區，預覽後單步寫入。 | Split a power layer into one continuous zone per net |
| ![Copper Filler](icons/com.github.kicadlab.CopperFiller.png) | [Copper Filler](https://github.com/kicadlab/CopperFiller/issues) | `1.2.0` | 9.0+ | SWIG | 空白區非導通平衡銅填充工具：自動在當前銅層的空白處填入獨立不導通的平衡銅圖案（Thieving / Dummy Copper），減少蝕刻液消耗並維持多層板壓合與電鍍厚度均勻。 | Fill empty spaces with copper pattern on active layer |
| ![Thermal Relief Via](icons/com.github.JohnHryb.ThermalReliefVia.png) | [Thermal Relief Via](https://github.com/Hrybmo/ThermalReliefVia) | `0.1.3` | 7.0+ | SWIG | 可焊接散熱花焊盤過孔替換工具：將位於大面積鋪銅上的選取過孔替換為相同尺寸的散熱連接（Thermal Relief）封裝並移除原過孔，方便 DIY 板在過孔上焊接跳線或鉚釘而不因散熱過快無法上錫。 | Replaces selected via(s) with identical footprint to make thermal relief for soldering. |
| ![Pad Pour](icons/com.github.Ktitouche.padpour.png) | [Pad Pour](https://github.com/Ktitouche/pad-pour/issues) | `1.0.0` | 10.0+ | SWIG | 焊盤貼合實心鋪銅產生器（Pad Pour，KiCad 10）：選取多個同網路焊盤後，自動依焊盤外輪廓凸包（Convex Hull）建立不超出焊盤外緣的高優先權實心銅區，填滿焊盤間隙以取代粗走線，特別適合大電流低阻抗連接、散熱焊盤與過孔簇導熱。 | Copper zone whose outline fits the selected pads |

### 元件擺放、階層式模組複用與陣列佈局 / Component Placement, Layout Reuse & Arrays (13)

| 圖示 | 名稱 / Name | 版本 / Ver | KiCad | API | 繁體中文說明 | English Description |
|:---:|---|---|---|---|---|---|
| ![Replicate Layout](icons/com.github.MitjaNemec.ReplicateLayout.png) | [Replicate Layout](https://github.com/MitjaNemec/ReplicateLayout) | `5.0.1` | 10.0+ | SWIG | 多通道階層式佈局複製神器：在完成其中一個階層子圖（Hierarchical Sheet）的元件擺放、走線、過孔與鋪銅後，一鍵將相同佈局完整複製到其他所有相同子圖實例（如多聲道音訊、多相電源）。 | Replicates layout of one hierarchical sheet to other copies of the same sheet. |
| ![Save/Restore Layout](icons/com.github.MitjaNemec.SaveRestoreLayout.png) | [Save/Restore Layout](https://github.com/MitjaNemec/SaveRestoreLayout) | `4.0.0` | 9.0+ | SWIG | 跨專案階層子圖佈局存檔與還原工具：將單一階層子圖對應的局部 PCB 佈局匯出儲存為模組片段（Snippet），日後可在採用相同子圖原理圖的其他專案中直接還原重用。 | The plugin can save and restore partial layout of footprints from one hierarchical sheet |
| ![Layout Clone](icons/com.github.mey-26.kicad-layout-clone.png) | [Layout Clone](https://github.com/MEY-26/kicad-layout-clone) | `0.3.6` | 10.0+ | `IPC` | 彈性選取式重複電路複製工具（IPC 架構）：不強制依賴階層子圖，可透過連線拓撲比對或純封裝／數值比對，將錨點相對擺放位置與本地封裝編修精準複製到指定的目標元件群組。 | Copy repeated-circuit placement and project-local footprint edits with explicit PCB selection. English and Turkish UI. |
| ![SubLayout](icons/com.github.ducky64.SubLayout.png) | [SubLayout](https://github.com/ducky64/SubLayout) | `0.2` | 8.0+ | SWIG | 子佈局儲存、載入與通道複製工具：支援階層子圖佈局在同板多通道複製，或另存為獨立 `.kicad_pcb` 檔案分開編輯後再載入（亦相容無原理圖但含階層時間戳的網表流程）。 | A plugin to replicate, load, and save layouts of hierarchical sheets. |
| ![HierarchicalPCB](icons/com.github.gauravmm.hierarchicalpcb.png) | [HierarchicalPCB](https://github.com/gauravmm/HierarchicalPcb) | `1.1.0` | 8.0+ | SWIG | 子原理圖綁定子 PCB 強制同步工具：在子原理圖檔案旁定義對應的子 PCB 佈局檔，外掛會自動將該子佈局傳遞套用至最終總板，最大化硬體模組重用性。 | Enforce sub-PCB layouts for sub-schematics |
| ![Project Instances](icons/com.github.officialdyray.projectinstances.png) | [Project Instances](https://github.com/OfficialDyray/projectinstances) | `1.3.3` | 9.0+ | SWIG | 跨專案實例化重用工具：將另一個獨立 KiCad 子專案的原理圖作為子圖引入主專案，並在主 PCB 上無限次複製該子專案的完整 PCB 佈局。 | Import another Kicad project through the use of sheets |
| ![Schematic Blocks Plug-In](icons/com.github.Sajitha-Aldeniya.KiCAD-Schematic-Blocks-Plugin.png) | [Schematic Blocks Plug-In](https://github.com/Sajitha-Aldeniya/KiCAD-Schematic-Blocks-Plugin) | `0.1` | 6+ | SWIG | 原理圖電路區塊（Schematic Blocks）收藏庫：將常用的原理圖局部電路複製命名並儲存為區塊，方便在同專案或跨專案中隨時貼上重用，大幅縮短繪圖時間。 | Save circuits as blocks and reuse them later in different projects or in the same project. |
| ![Place Footprints](icons/com.github.MitjaNemec.PlaceFootprints.png) | [Place Footprints](https://github.com/MitjaNemec/PlaceFootprints) | `5.0.0` | 10.0+ | SWIG | 封裝幾何陣列排列工具：將連號元件或多個階層子圖的封裝，快速依直線、圓環或矩陣網格整齊排列（如環形時鐘 LED、排針陣列），並確保與原理圖完全同步。 | Arrange footprints on a line, circle or grid. |
| ![Place By Sch](icons/com.github.sagarHackeD.PlaceBySchKiCad.png) | [Place By Sch](https://github.com/sagarHackeD/Place_By_Sch_KiCad) | `2.2.0` | 6.0+ | SWIG | 依原理圖相對位置自動擺放封裝：讀取元件在原理圖上的座標拓撲，自動在 PCB 上按相同邏輯相對位置初步擺放封裝，大幅加速大型電路的初始分群佈局。 | Plugin to place footprints in PCB from schematic positions. |
| ![Parts Placer](icons/com.github.TheJigsApp.kicad-parts-placer-pcm.png) | [Parts Placer](https://github.com/TheJigsApp/kicad-parts-placer-pcm) | `0.1.14` | 8.0+ | SWIG | 試算表宣告式元件精準定位工具：透過試算表批次控制元件的座標移動、旋轉、翻面與鏡射，適合需嚴格受版本控制的機構件對位、固定外型規格板與測試治具陣列。 | Declaratively place components using a spreadsheet |
| ![PosOrient](icons/com.github.jacmie.PosOrient.png) | [PosOrient](https://github.com/jacmie/PosOrient) | `2.0.0` | 8.0+ | SWIG | 封裝座標與角度互動式表格管理器：以資料表雙向連動檢視與批次修改 PCB 上元件或群組的 X/Y 座標與旋轉角度，支援排序與點擊跳轉定位。 | Positioning & Orientation of footprints in the PCB Editor |
| ![Snap To Grid](icons/com.github.sagarHackeD.SnapToGridKiCAD.png) | [Snap To Grid](https://github.com/sagarHackeD/Snap_To_Grid_KiCAD) | `3.2.0` | 6.0+ | SWIG | 批次對齊格點工具：一鍵將所有選取的元件封裝自動吸附對齊至最近的網格點（Grid Point），解決不同公英制混用造成的微小座標偏移。 | Snap all selected footprints to the nearest grid point |
| ![Transform It](icons/org.openscopeproject.TransformIt.png) | [Transform It](https://forum.kicad.info/t/transformit-plugin-batch-scale-mirror-rotate-all-the-things/40336) | `1.2` | 7.0+ | SWIG | 自由變形批次處理工具：如同繪圖軟體的變形工具，支援對 PCB 編輯器中的圖形、走線、鋪銅與封裝進行批次縮放、調整尺寸、旋轉與原地鏡射。 | Batch resize, scale, mirror graphics, tracks, zones, footprints and other items in the PCB editor. |

### 機械鍵盤、LED 陣列、線圈馬達與特殊硬體生成 / Keyboards, LED Matrices, Coils, Motors & Meshes (10)

| 圖示 | 名稱 / Name | 版本 / Ver | KiCad | API | 繁體中文說明 | English Description |
|:---:|---|---|---|---|---|---|
| ![Keyboard footprints placer](icons/com.github.adamws.kicad-kbplacer.png) | [Keyboard footprints placer](https://github.com/adamws/kicad-kbplacer/issues) | `0.20` | 6.0+ | SWIG | 機械鍵盤設計自動化首選外掛：支援讀取 `kle-ng`、`ergogen` 與 `VIA` 等鍵盤配置描述檔，自動完成按鍵軸座、二極體與穩定器的精準擺放、角度旋轉及矩陣走線。 | Plugin for mechanical keyboard design |
| ![KLEPlacement](icons/com.github.gauravmm.kleplacement.png) | [KLEPlacement](https://github.com/gauravmm/KLEPlacement) | `1.0.1` | 7.0+ | SWIG | KLE 鍵盤佈局擺放工具：依據 Keyboard-Layout-Editor（KLE）規格自動擺放按鍵封裝，且僅移動位置不正確的按鍵，方便微調與交換鍵位。 | Place keys according to a KLE specificaiton |
| — | [AutoLED](https://github.com/black-ghost-off/AutoLED_kicad_plugin) | `1.0.0` | 7.0+ | SWIG | 影像形狀 LED 矩陣自動填充器：載入 SVG、PNG、BMP 或 JPG 圖片並二值化後，自動在輪廓內以指定間距鋪滿 WS2812B、SK6812 或 SMD LED 二維陣列，同步輸出原理圖、PCB 與燈珠座標映射表。 | Place WS2812 / SMD LEDs as a 2D grid inside a shape from an SVG, PNG or BMP image, with schematic, PCB and LED map export. |
| ![KiCoil](icons/de.jaseg.kicoil.png) | [KiCoil](https://jaseg.de/projects/kicoil) | `0.11.1` | 9.00+ | SWIG | 任意外型平面電感產生器：支援圓形、矩形、扇形預設與匯入自訂 SVG 輪廓，可產生平面螺旋線圈（Spiral）、環形線圈（Toroid）及其混合過渡型態的封裝。 | Planar inductor supporting arbitrary shapes of spiral coils, toroidal coils, and hybrids |
| ![PCB Coil Creator](icons/com.github.DIaLOGIKa-GmbH.kicad-coil-creator.png) | [PCB Coil Creator](https://github.com/DIaLOGIKa-GmbH/kicad-coil-creator) | `2.1.3` | 8.00+ | SWIG | 單層與多層 PCB 線圈產生器：透過圖形介面設定層數、線寬與幾何尺寸，直接在板面上生成多層平面電感線圈或匯出為封裝，適用於感測器、無線充電與電磁致動設計。 | Creates single- and multilayer PCB coils for direct placement or as a footprint |
| — | [KiCAD Coil Generator](https://github.com/SK-Electronics-Consulting/kicad-coil-generators) | `1.2.0` | 8.0+ | SWIG | PCB 走線電感封裝精靈套件：內建多種封裝產生精靈（Footprint Wizards），可快速參數化生成各類 PCB 平面走線電感。 | Gereates various types of PCB trace inductors |
| ![kimotor](icons/com.github.cooked.kimotor.png) | [kimotor](https://github.com/cooked/kimotor) | `0.1.2` | 6.0+ | SWIG | PCB 定子平面馬達參數化設計工具：協助計算並自動生成印刷電路板無刷平面馬達（PCB Motor）的繞組線圈與定子幾何佈局。 | PCB motor parametric design and layout |
| ![KiMesh](icons/de.jaseg.kimesh.plugin.png) | [KiMesh](https://jaseg.de/projects/kimesh) | `1.1.0` | 7.99+ | SWIG | 硬體防拆安全網格（Tamper-detection Security Mesh）產生器：自動在指定保護區域鋪設兩條以上高密度曲折交織的防拆偵測走線，用於高安全性硬體防物理探測（需搭配 `KiMesh` 封裝庫使用）。 | A security mesh generator for KiCad |
| ![Dial Scale FrontPanel Footprint Wizard](icons/com.github.BatNoize.Dial-Scale-FrontPanel-Footprint-Wizard.png) | [Dial Scale FrontPanel Footprint Wizard](https://github.com/BatNoize/Dial-Scale-FrontPanel-Footprint-Wizard) | `0.3.0` | 8.00+ | SWIG | 旋鈕刻度前面板封裝精靈：參數化定義開孔、主副刻度線、圓弧填充與中心定位輔助圓，快速產出音響、合成器或儀表板的 PCB 前面板旋鈕刻度圖騰。 | Customized dial scale frontpanel footprints. |
| ![Space-Filling_Curve](icons/com.github.HaydenHu.Space-Filling-Curve.png) | [Space-Filling_Curve](https://github.com/HaydenHu/Space-Filling-Curve) | `1.0` | 8.0+ | SWIG | 空間填充曲線產生器：可在方形、圓形或矩形外框內自動生成希爾伯特（Hilbert）、摩爾（Moore）與皮亞諾（Peano）分形空間填充曲線，適用於加熱板、小型分形天線或藝術板。 | Generate space-filled curves, square, circle, and rectangular outer contours. |

### 電路模擬、訊號／電源完整性（SI/PI）、阻抗與射頻天線 / SPICE, EM/RF Simulation, Impedance & SI/PI (13)

| 圖示 | 名稱 / Name | 版本 / Ver | KiCad | API | 繁體中文說明 | English Description |
|:---:|---|---|---|---|---|---|
| ![Xyce Simulation Plugin for KiCad](icons/com.github.spice-projects.kicad-xyce-plugin.png) | [Xyce Simulation Plugin for KiCad](https://github.com/spice-projects/xyce-studio) | `1.4.3` | 10.0+ | SWIG | Sandia 國家實驗室 Xyce 高效能電路模擬整合外掛：直接在 KiCad 原理圖編輯器設定並執行大型平行 SPICE 相容模擬（暫態、交流、直流工作點、雜訊與 FFT 頻譜分析）。 | Xyce Simulation Plugin for KiCad |
| — | [Z0 Field Solver](https://gitlab.com/egloff-studio/z0-field-solver) | `0.3.0` | 10.0+ | `IPC` | 本地 2D 電磁場阻抗求解器（IPC 架構，內建中文介面）：讀取板層疊構，以拉普拉斯方程與高斯積分精確反算單端（Z0）與差分（Zdiff）目標阻抗所需的線寬與線距，自動寫入 Net Class 並檢查已佈走線。 | Deprecated: superseded by Z0 Suite (https://gitlab.com/egloff-studio/z0-suite), which combines the field solver and the board analysis in one plugin. Local 2D field solver: track width and gap for a target impedance, net classes, design rules, routed-track check. UI: English, Deutsch, 中文. |
| — | [Z0 Wavelab](https://gitlab.com/egloff-studio/z0-wavelab) | `0.4.0` | 10.0+ | `IPC` | 已佈線電路板高速訊號實驗室（IPC 架構，內建中文介面）：提供網路長度／換層／直角／差分偏斜檢查、1D TDR 時域反射波傳播動畫（MP4）、製程公差蒙地卡羅良率模擬與參考平面跨分割 2D 分析。 | Deprecated: superseded by Z0 Suite (https://gitlab.com/egloff-studio/z0-suite), which combines the field solver and the board analysis in one plugin. Simulations for routed boards: net check, TDR wave animation, Monte Carlo yield, plane slot 2D. UI: English, Deutsch, 中文. |
| ![KiPI](icons/com.github.drewsum.kipi.png) | [KiPI](https://github.com/drewsum/KiPI/issues) | `1.0.2` | 9.0.3+ | `IPC` | 3D 電源完整性（PI）模擬分析器（IPC 架構）：在真實銅箔 3D 視圖上顯示直流 IR 壓降、電流密度流向箭頭、過孔電流與焦耳熱溫升；並支援交流 PDN 頻域阻抗曲線與去耦電容網路目標阻抗分析。 | Power Integrity Simulator: DC drop, AC PDN impedance over frequency, and PSU coupled noise, with 3D visualization of the board's real copper. |
| ![kisi – SI/PI checks](icons/com.github.riehlies.kisi.png) | [kisi – SI/PI checks](https://github.com/riehlies/kisi) | `0.3.1` | 10.0+ | `IPC` | 訊號與電源完整性（SI/PI）瀏覽器分析工具（IPC 架構）：一鍵在獨立本地網頁檢視器中檢查各 Net Class 走線阻抗、高速介面通道損耗／眼圖／偏斜、串擾（Crosstalk）、穩壓鏈直流壓降與 PDN 阻抗。 | Signal and power integrity checks: opens the board in kisi's viewer in the browser. |
| ![PCB Heatmap](icons/com.github.mey-26.pcb-heatmap.png) | [PCB Heatmap](https://github.com/MEY-26/pcb-heatmap) | `0.4.0` | 10.0+ | SWIG | 多層直流電流、壓降與板面穩態溫度熱力圖分析（KiCad 10 本地運算）：在儲存的 PCB 視圖上指定電壓源、電流負載與元件發熱功率，互動式檢視各層電流密度、壓降、銅損與預估溫度分佈。 | Interactive multilayer DC current, voltage-drop and estimated board-temperature maps. Local KiCad 10 analysis. |
| ![Z2Labs EMS](icons/com.github.z2labs.z2ems.png) | [Z2Labs EMS](https://github.com/z2labs/z2ems-kicad) | `0.3.2` | 10.0+ | `IPC` | PCB 全波電磁模擬外掛（基於 openEMS FDTD，IPC 架構）：直接在 PCB 編輯器選取焊盤定義連接埠、套用板廠層疊（如 JLCPCB 2/4 層預設）、預覽網格，計算 S 參數並視覺化板面電流與電壓分佈。 | EM simulation of PCBs in KiCad: ports, stackup, mesh preview, S-parameters, currents and voltages on the board (openEMS-based). |
| ![kicad2ant](icons/com.github.sijah.kicad2ant.png) | [kicad2ant](https://github.com/sijah/kicad2ant) | `2.0.0` | 10.0+ | `IPC` / SWIG | 板載印刷天線自動電磁模擬（KiCad 10+）：自動讀取天線封裝銅箔、GND 鋪銅過孔、層疊與板框並呼叫 openEMS / Octave 計算 S11 反射係數、輸入阻抗、-10 dB 頻寬、增益與輻射場型。 | Simulate the printed antenna of the open board in openEMS: S11, band, gain, pattern. KiCad 10+. |
| ![LW Antenna Check](icons/org.lwtech.lw-antenna-check.png) | [LW Antenna Check](https://lwtech.org/kicad-plugin) | `1.2.6` | 7.0+ | SWIG | PCB 天線駐波比與效率分析工具：搭配免費的 LW RF Studio（內含 openEMS 求解器），計算當前開啟電路板上天線的 VSWR、輻射效率與增益。 | Compute the VSWR, efficiency and gain of a PCB antenna. Needs LW RF Studio, a separate download. |
| ![KiPEX: Parasitic Extraction](icons/com.github.tobiglaser.KiPEX.png) | [KiPEX: Parasitic Extraction](https://github.com/tobiglaser/KiPEX) | `0.2.2` | 9.0.0+ | `IPC` | PCB 銅箔寄生電阻與電感萃取工具（IPC 架構）：對接 FastHenry 三維場求解器，將選取的網路、焊盤與電流迴路轉為模型進行頻率掃描，呈現 R/L 參數表並匯出可直接模擬的 SPICE 子電路。 | FastHenry Interface for RL-Extraction |
| ![Parasitics](icons/com.github.Steffen-W.KiCad-Parasitics.png) | [Parasitics](https://github.com/Steffen-W/KiCad-Parasitics) | `2026.10.12` | 9.0+ | `IPC` / SWIG | 走線兩點間寄生參數估算工具（支援 IPC 與 SWIG）：在 PCB 上標記兩個焊盤或端點，自動計算該段連線的直流電阻並估算寄生電感值，輔助佈局後模擬。 | Plugin to analyze the wires in the PCB editor. |
| ![RF-Tools](icons/com.github.easyw.kicad-rf-tools.png) | [RF-Tools](https://github.com/easyw/RF-tools-KiCAD) | `1.3.2` | 8.0+ | SWIG | 射頻與微波設計工具組（RF-Tools）：整合走線導圓角、焊盤與走線漸變錐形（Taper）、防焊開窗擴展、精確走線長度計算、屏蔽過孔護欄與走線淨空區產生器。 | A suite of kicad pcbnew RF Tools |
| ![Z0 Suite](icons/com.gitlab.egloff-studio.z0-suite.png) | [Z0 Suite](https://gitlab.com/egloff-studio/z0-suite) | `0.99.4` | 10.0+ | `IPC` | 阻抗控制與高速 SI/PI 全合一工作站（Z0 Suite，KiCad 10，支援 8 國語言介面）：完整整合 Z0 Field Solver 與 Z0 Wavelab，單一視窗讀取板廠層疊、以 2D 場求解器反算單端／差分阻抗線寬並寫入設計規則，同時支援參考平面跨分割、串擾、TDR/眼圖、頻率響應、蒙地卡羅良率、IR 壓降與 PDN 模擬。 | Controlled impedance for KiCad 10 in one window: stackup, target impedance, 2D field solver, track width and diff-pair rules, plus DRC, crosstalk, TDR, eye, plane and PDN checks. 8 UI languages. |

### 絲印文字編修、標籤藝術、腳位圖與工程文件匯出 / Silkscreen, Labels, Pinouts & Documentation (14)

| 圖示 | 名稱 / Name | 版本 / Ver | KiCad | API | 繁體中文說明 | English Description |
|:---:|---|---|---|---|---|---|
| ![Auto Silkscreen](icons/com.github.miniprojectdiy.kicad-auto-silkscreen.png) | [Auto Silkscreen](https://github.com/MiniProjectDIY/kicad-auto-silkscreen) | `0.19.1` | 10.0+ | `IPC` | 智慧絲印位號自動避障擺放（IPC 架構，支援簡中／英文介面）：按上→左→右→下優先順序將位號緊貼元件外框（Courtyard）排列，自動避開焊盤、過孔、板邊與其他絲印，單步即可復原。 | Auto-place silkscreen reference designators around courtyards (IPC API) |
| ![Silk Reference Tools](icons/com.github.sijah.center-silk-ref.png) | [Silk Reference Tools](https://github.com/sijah/kicad-silk-ref-center) | `2.1.0` | 9.0+ | `IPC` / SWIG | 絲印位號批次置中與調整工具（支援 KiCad 9/10 IPC API）：在單一對話框內依萬用字元篩選或選取範圍，批次將位號置中／定位、顯示／隱藏並統一字體大小，所有變更合併為單一復原步驟。 | Centers or places, hides/shows, and resizes footprint silkscreen reference designators — one dialog, one undo step. KiCad 9 & 10 (IPC API). |
| ![Footprint Text Tools](icons/com.github.ozzysv.footprinttexttools.png) | [Footprint Text Tools](https://github.com/ozzysv/Footprint-Text-Tools) | `1.0` | 10.0+ | `IPC` | 封裝文字批次編輯工具（IPC 架構）：針對選取封裝或全板批次調整文字所在圖層、字高尺寸、偏移座標、自訂欄位顯示與背面鏡射對齊（改良自 TextPostionSize）。 | Edit footprint text layers, sizes, positions and field visibility. |
| ![TextPostionSize](icons/com.github.HaydenHu.kicad-text-postion-size.png) | [TextPostionSize](https://github.com/HaydenHu/kicad-text-postion-size) | `1.0` | 8.0+ | SWIG | 文字大小與位置批次設定工具：強化 KiCad 內建文字屬性編輯能力，批次統一多顆元件位號與數值文字的尺寸與相對位置。 | Set properties such as text size and position in batches. |
| ![Bulk hide silkscreen designators](icons/com.github.ulikoehler.kicad-bulk-hide-silkscreen-designators.png) | [Bulk hide silkscreen designators](https://github.com/ulikoehler/KiCADBulkHideSilkscreenDesignators) | `1.0.0` | 6.0+ | SWIG | 選取元件絲印位號快速隱藏工具：一鍵隱藏目前所選取封裝上的所有絲印參考位號（Reference Designators），適合高密度板局部清理。 | Hide all silkscreen reference designators for selected footprints |
| ![Hide References](icons/com.github.joelsa.kicad-hide-references-plugin.png) | [Hide References](https://github.com/joelsa/kicad-hide-references-plugin) | `1.0` | 7.0+ | SWIG | 全板絲印位號一鍵切換顯示／隱藏：單擊按鈕即可隱藏整張 PCB 的所有參考位號；若目前已全部隱藏，再次點擊則全部恢復顯示。 | A plugin to toggle visibility of all reference designators |
| ![KiBuzzard](icons/com.github.gregdavill.KiBuzzard.png) | [KiBuzzard](https://github.com/gregdavill/KiBuzzard) | `1.7.0` | 6.0+ | SWIG | 自訂字型反白標籤貼紙產生器（致敬 Eagle Buzzard）：支援任意 TrueType 字型渲染圓角反白方框、引腳反相標記與上下標符號，產生精美的絲印／銅層標籤封裝。 | Custom font label generator |
| ![Kobee Studio](icons/com.github.mrcpuddington.kobeestudio.png) | [Kobee Studio](https://kobee.com.au) | `1.4.1` | 10.0+ | `IPC` | 多功能 PCB 標示、QR Code 與條碼工作坊（IPC 架構）：在絲印、銅層或防焊層建立可編輯的參數化標籤、常用電子認證／警示圖示、排針功能覆蓋框（Header Overlays）、元件引出標註、自訂 SVG、QR Code 與條碼。 | Create PCB labels, symbols, component callouts, header overlays, QR Codes, and barcodes inside KiCad |
| ![Board2Pdf](icons/com.gitlab.dennevi.Board2Pdf.png) | [Board2Pdf](https://gitlab.com/dennevi/Board2Pdf) | `2.0.0` | 9.0.1+ | `IPC` / SWIG | 高自由度多頁 PCB PDF 匯出工具（支援 IPC 與 SWIG）：可自訂多個頁面範本（自由組合欲顯示的圖層、正反視角與自訂配色），一鍵產出專業的多頁組裝圖與檢視用 PDF 文件。 | Export a customized pdf of the board |
| ![Pinout Image Generator](icons/com.github.lou270.pinout-image-generator.png) | [Pinout Image Generator](https://github.com/lou270/pinout-image-generator) | `1.4.2` | 10.0+ | SWIG | 開發板彩色腳位圖（Pinout Diagram）產生器：自動擷取當前電路板的焊盤位置、網路名稱與 Net Class，在板面俯視渲染圖旁疊加彩色分類功能標籤並輸出精美 SVG/影像（如 Arduino/樹莓派風格腳位卡）。 | Generate an annotated pinout image from the active board. |
| ![Pinout Generator](icons/com.github.cgrassin.kicad-pinout-generator.png) | [Pinout Generator](https://github.com/CGrassin/kicad-pinout-generator) | `1.2` | 8.0+ | SWIG | 軟硬體協同腳位表匯出工具：從 PCB 擷取元件接腳連接資訊，自動轉出為文件表格（Markdown、HTML、CSV、WireViz）或韌體／FPGA 程式碼定義（C/C++ enum 與 `#define`、MicroPython 字典、Xilinx XDC、Microsemi PDC）。 | Generates pinouts of components from a PCB file to various formats |
| — | [KiNotes](https://pcbtools.xyz/tools/kinotes) | `1.5.2` | 9.0+ | SWIG | 內嵌於 KiCad 的智慧工程筆記（KiNotes）：支援自動存檔、工時追蹤與 Smart-Link 智慧連動（點擊筆記中的 `R1`、`U3` 等位號即可直接在圖面上高亮定位該元件），讓設計決策隨專案保存。 | Engineering notes that live inside KiCad — auto-save, Smart-Link, time tracking |
| ![KiSidian](icons/com.ahmedmikatonik.kisidian.png) | [KiSidian](https://github.com/Ahmed-mek/KiSidian) | `1.2.0` | 8.0+ | SWIG | Obsidian 風格專案內嵌 Markdown 筆記本：提供雙欄即時預覽 Markdown 編輯器與深色模式，將硬體設計筆記直接以相對路徑保存在 PCB 專案資料夾內。 | Obsidian-style notes inside KiCad |
| — | [Breadboard Builder](https://github.com/kerstensrobin/kicad-breadboard) | `1.2.21` | 9.0+ | SWIG | 虛擬麵包板接線與網表即時驗證教學工具：專為基礎電子學課程設計，在繪製完原理圖後可於虛擬麵包板上擺放零件與拉杜邦跳線，並即時對照原理圖網表驗證接線是否正確。 | Place schematic components on a virtual breadboard and validate wiring against the KiCad netlist. |

### 3D 渲染、影像動畫匯出與跨軟體美術協作 / 3D Rendering, Animation & Vector Artwork (7)

| 圖示 | 名稱 / Name | 版本 / Ver | KiCad | API | 繁體中文說明 | English Description |
|:---:|---|---|---|---|---|---|
| ![pcb2blender](icons/com.github.30350n.pcb2blender.png) | [pcb2blender](https://github.com/30350n/pcb2blender) | `2.17.1` | 9.0+ | SWIG | KiCad 轉 Blender 電影級產品渲染工作流：一鍵將 PCB 與完整元件色彩材質匯出為 `.pcb3d` 檔，搭配 Blender 外掛即可在幾分鐘內製作逼真的商業級產品渲染圖與動畫。 | Export PCB 3D Models from KiCad to Blender |
| ![KiPng](icons/com.max-eelabs.kipng.preview.png) | [KiPng](https://github.com/max-eelabs/KiPng/issues) | `0.1.2` | 10.0+ | `IPC` | 4K 高畫質 3D 預覽與渲染圖快速匯出（IPC 架構）：支援直接預覽未存檔變更，內建多種防焊綠漆顏色、背景與長寬比預設集，一鍵輸出高達 4K 解析度的光線追蹤或視埠 PNG 渲染圖。 | Requires Enable KiCad API in Preferences > Plugins. Quickly export high-quality 3D renders of your PCB with ready-to-use presets. |
| ![SpinRender](icons/com.alsoknownasfoo.spinrender.png) | [SpinRender](https://github.com/alsoknownasfoo/SpinRender) | `0.9.1` | 9.0+ | SWIG | PCB 3D 旋轉展示動畫產生器：在 KiCad 內透過幾次點擊即可自動渲染電路板 360 度旋轉的展示影片、GIF 動圖或連續影像序列，非常適合專案作品集、群眾募資與社群展示。 | KiCad plugin for generating animated PCB renders |
| ![PNG Export](icons/com.github.tobiglaser.KiPNG.png) | [PNG Export](https://github.com/tobiglaser/KiPNG) | `1.1.0` | 9.0.0+ | `IPC` | 無外部依賴的 2D 視區 PNG 快速匯出工具（IPC 架構）：預設以 `Edge.Cuts` 板框為範圍，亦可先選取任意矩形／圖形作為裁切視區，自訂 DPI 直接從 PCB 編輯器匯出清晰 PNG 圖檔。 | PNG export right from pcbnew with variable viewport and DPI. |
| ![Stretch](icons/com.github.jarrettr.stretch.png) | [Stretch](https://github.com/JarrettR/Stretch) | `1.3` | 8.0+ | SWIG | KiCad ↔ Inkscape SVG 雙向藝術設計橋樑：將佈局匯出為 SVG 至向量繪圖軟體 Inkscape 進行自由曲線走線與藝術排列（如花朵狀排列上千顆 LED），再無損導回 KiCad 繼續修改電氣連接。 | KiCad to SVG and then back again |
| ![PCB to Fritzing Part](icons/com.github.SteveMayze.pcb2fritzing.png) | [PCB to Fritzing Part](https://github.com/SteveMayze/KiCad2Fritzing) | `0.4.2` | 10.0+ | `IPC` | KiCad PCB 轉 Fritzing 零件匯出器（IPC 架構）：自動擷取電路板的封裝、外部焊盤與板框外觀，生成可直接匯入 Fritzing 教學接線圖使用的 `.fzp` 零件檔與多視圖 SVG。 | Export KiCad PCB layouts to Fritzing part assets. |
| ![KiLeidoscope](icons/com.github.nvrooijen.kileidoscope.png) | [KiLeidoscope](https://github.com/nvrooijen/KiLeidoscope) | `1.0.3` | 10.0+ | `IPC` | 【Metadata 新合併・待排程同步至官方庫】KiCad ↔ Blender 即時雙向視覺化與分析橋樑（KiLeidoscope）：在 KiCad 編輯 PCB 時即時自動同步更新 Blender 3D 畫面，並提供剖面檢視、X 光透視、多板機構組裝、軟硬結合板（Rigid-Flex）、鋁基板（IMS）、差分對動態相位分析與 DRC／LLM 審查視覺化。 | A real-time bridge automatically updates your board in Blender while you make edits in KiCad. |

### 外部 EDA 專案遷移、第三方元件庫匯入與專案本地化 / EDA Migration, Part Importers & Localization (7)

| 圖示 | 名稱 / Name | 版本 / Ver | KiCad | API | 繁體中文說明 | English Description |
|:---:|---|---|---|---|---|---|
| ![impart GUI for KiCad](icons/com.github.Steffen-W.impartGUI.png) | [impart GUI for KiCad](https://github.com/Steffen-W/Import-LIB-KiCad-Plugin) | `2026.10.12` | 9.0+ | `IPC` / SWIG | 五大平台第三方元件庫一鍵匯入工具（支援 IPC 與 SWIG）：可將從 Octopart、SamacSys、UltraLibrarian、SnapEDA 與立創 EasyEDA 下載的零件包自動轉換並匯入為 KiCad 符號、封裝與 3D 模型。 | Import library files from Octopart, Samacsys, Ultralibrarian, Snapeda and EasyEDA |
| ![Library Importer](icons/com.github.mey-26.library-importer.png) | [Library Importer](https://github.com/MEY-26/kicad-library-importer) | `0.1.5` | 10.0+ | SWIG | 離線第三方零件包預覽與管理匯入器（KiCad 10）：支援本地 ZIP 或資料夾檢視符號、封裝與內嵌即時 3D 預覽（含 1.6 mm 樣本板），檢查命名衝突並自動備份後安全匯入自訂分類庫。 | Import downloaded KiCad symbols, footprints and 3D models into user libraries. Offline preview and import plan. |
| ![Eagle Exhumer](icons/com.github.z2labs.eagle-exhumer.png) | [Eagle Exhumer](https://github.com/z2labs/eagle-exhumer) | `0.9.21` | 10.0+ | SWIG | Autodesk EAGLE 舊專案一鍵遷移與自動修復品管工具（KiCad 10）：支援 EAGLE 6.x–9.x XML 及 4.x/5.x 二進位 `.sch`/`.brd`，呼叫原生匯入器後自動修補破圖與歷史缺陷，並與原始檔及 Gerber 嚴格比對品管。 | One-click Eagle (.sch/.brd) to KiCad 10 import with KiCad's own importer, automatic repair and strict QC against the Eagle source and Gerbers. |
| — | [Protel 99SE to KiCad](https://github.com/JMRibault-Perso/Protel-to-KiCad) | `0.3.0` | 10.0+ | SWIG | Protel 99SE 老舊專案完整遷移工具（KiCad 10）：可直接解開 Protel 99SE `.ddb` 設計資料庫或獨立檔案，轉換 ASCII／二進位原理圖、PCB 3.0/4.0 圖檔與內嵌符號封裝庫，並產出遷移核對報告。 | Migrate Protel 99SE DDB projects, schematics, symbol libraries, PCBs, and embedded footprints to KiCad. |
| ![Localize Dependencies](icons/com.github.jOaSbA.localize-dependencies.png) | [Localize Dependencies](https://github.com/jOaSbA/localize-dependencies/issues) | `1.1.0` | 9.0+ | `IPC` | 可逆式專案依賴一鍵本地化工具（KiCad 10 IPC 架構）：將所有外部符號、封裝與 3D 模型複製至專案本地庫並更新所有參照，讓原理圖、PCB、3D 檢視與 STEP 匯出在任何未裝第三方庫的電腦皆可正常運作，且支援還原。 | Copy a project's external symbols, footprints and 3D models into local libraries so it opens on any machine. IPC-based (KiCad 9+) and reversible. |
| ![Bakery](icons/com.github.adrianwest.bakery.png) | [Bakery](https://github.com/AdrianWest/Bakery) | `2.2.0` | 10.0+ | SWIG | 專案元件與規格書全面本地化工具（Bakery）：自動將專案用到的全域符號、封裝、3D 模型與 Datasheet 複製到專案專屬本地庫並解除外部依賴，確保長期版本穩定與完整可攜性。 | Localize KiCad symbols, footprints, and 3D models to project libraries |
| ![Archive 3D Models](icons/com.github.MitjaNemec.Archive3DModels.png) | [Archive 3D Models](https://github.com/MitjaNemec/Archive3DModels) | `1.0.15` | 6.0+ | SWIG | 3D 模型本地歸檔工具：自動將電路板所用到的所有外部 3D 模型複製到專案資料夾下的本地子目錄，並重新映射封裝內的模型路徑，確保專案跨電腦開啟不缺模型。 | copies 3D models to the project local subfolder |

### AI 智慧設計助手、版本控制與綜合工具箱 / AI/MCP Copilots, Git & All-in-One Toolkits (9)

| 圖示 | 名稱 / Name | 版本 / Ver | KiCad | API | 繁體中文說明 | English Description |
|:---:|---|---|---|---|---|---|
| ![Copperpour](icons/com.github.copperpour.copperpour.png) | [Copperpour](https://github.com/Copperpour/Copperpour) | `0.22.3` | 10.0+ | `IPC` | 基於 MCP（Model Context Protocol）的 AI 輔助硬體設計平台（IPC 架構）：讓 Claude 等 AI 助手能直接讀寫與操作 KiCad 原理圖編輯、PCB 佈局、本地 Freerouting 佈線、JLCPCB 搜料、ERC/DRC 審查與製造匯出。 | AI-assisted schematic and PCB design via the Model Context Protocol: Claude and other AI assistants edit, route, review and export KiCad designs. |
| ![KiCad Pilot (AI Chat)](icons/com.github.ssbullock.kicad-pilot.png) | [KiCad Pilot (AI Chat)](https://github.com/Ssbullock/kicad-pilot) | `0.2.0` | 9.0+ | SWIG | 內嵌於原理圖與 PCB 編輯器側邊欄的 AI 工程副駕（支援 Claude Code、OpenAI Codex、Antigravity 等）：內建上百項工具，具備類似 Cursor 的即時變更審閱（一鍵接受／退回與原子級回滾）及互動式佈局規劃模式。 | Docked AI Chat & 100-tool engineering copilot inside KiCad PCB and Schematic editors. |
| ![PCB Tools](icons/com.jannelectronics.pcb-tools.png) | [PCB Tools](https://github.com/Jann-Electronics/KicadPCBTools) | `1.2.0` | 10.0+ | `IPC` | 十合一互動預覽 PCB 工具箱（KiCad 10 IPC 架構，完整支援 `Ctrl+Z` 復原）：單一視窗整合過孔縫合、走線伴隨屏蔽孔、整板任意邊水平旋轉、走線圓角、阻抗估算、標籤與專案匯出等十項高頻工具。 | Eleven tools for the PCB editor in one window: vias, differential pairs, rounding, rotation, impedance, silkscreen and project export. |
| ![TraceForge](icons/com.github.samuelcicuitstudio.traceforge-kicad.png) | [TraceForge](https://github.com/SamuelCicuitStudio/traceforge-kicad) | `0.18.3` | 10.0+ | SWIG | 高速訊號與佈局進階瑞士刀（KiCad 10）：整合訊號路徑時序分析、走線清理、圓角化、元件旋轉、絲印自動定位、免原理圖選取式佈局／走線克隆（含旋轉座標轉換與網路重映射）及確定性製造包輸出。 | Signal paths, PCB tools and deterministic manufacturing packages for KiCad 10 |
| ![HoleFinder](icons/com.github.ozzysv.holefinder.png) | [HoleFinder](https://github.com/ozzysv/HoleFinder) | `1.2` | 10.0+ | `IPC` | PCB 鑽孔檢視與閃爍定位工具（KiCad 10 IPC 架構）：依鑽孔尺寸或所屬網路分組列出全板所有通孔焊盤與過孔，點擊項目即可將畫面自動置中並短暫閃爍高亮目標孔位。 | KiCad 10 IPC plugin for inspecting PCB holes by drill size or net and quickly locating pads and vias. |
| ![Git plugin](icons/com.github.adamws.kicad-git.png) | [Git plugin](https://github.com/adamws/kicad-git/issues) | `0.3` | 7.0+ | SWIG | PCB 編輯器內建 Git 版本控制工具：無須切換至終端機，直接從 KiCad PCB 編輯視窗執行常用的 Git 版本控管操作。 | KiCad plugin for git |
| ![pcb-action-tools](icons/com.github.easyw.kicad-action-tools.png) | [pcb-action-tools](https://github.com/easyw/kicad-action-tools) | `1.0.7` | 8.0+ | SWIG | 實用 PCB 動作工具組（pcb-action-tools）：包含焊環寬度檢查器（Annular Ring Checker）、選取封裝對齊格點、製造座標輸出、選取圖形批次搬移圖層，以及缺失 3D 模型檢查功能。 | A suite of kicad pcbnew action plugin tools |
| ![kicad-action-scripts](icons/com.github.jsreynaud.kicad-action-scripts.png) | [kicad-action-scripts](https://github.com/jsreynaud/kicad-action-scripts) | `9.0.7` | 9.0+ | SWIG | 經典 PCB 動作腳本集：提供工具列過孔縫合（Via Stitching）與圓形鋪銅區域建構器（Circular Zone Builder）等實用幾何輔助功能。 | ViaStitching and more tools |
| ![Board Revision Report](icons/com.gitlab.opsfreetools.board-revision-report.png) | [Board Revision Report](https://opsfreetools.gitlab.io/board-revision-report/) | `1.1.0` | 9.0+ | `IPC` | PCB 版本差異比對報告產生器（Board Revision Report）：將當前電路板與 Git 歷史紀錄、KiCad 自動備份壓縮檔或任意舊版 .kicad_pcb 進行全面比對，輸出單頁 HTML 報告，清楚列出受影響的生產檔（裸板／鋼網／BOM／貼片檔）及所有新增、移除、移動或改名之元件與網路焊盤變更。 | Compare two revisions of a board and list every change. |

### 元件庫：通用精選、創客入門與供應商元件庫 / Libraries: General, Beginner & Vendor Collections (6)

| 圖示 | 名稱 / Name | 版本 / Ver | KiCad | API | 繁體中文說明 | English Description |
|:---:|---|---|---|---|---|---|
| ![SparkFun KiCad Libraries](icons/com.github.sparkfun.SparkFun-KiCad-Libraries.png) | [SparkFun KiCad Libraries](https://github.com/sparkfun/SparkFun-KiCad-Libraries) | `10.0.0` | 7.0+ | SWIG | SparkFun 官方精選元件庫：收錄 SparkFun 開發板長年實證常用的各類元件，結合 KiCad 標準零件、SparkFun 專屬優化封裝與開源 3D 模型。 | SparkFun's Libraries for KiCad |
| ![KiCad FabLib](icons/org.fabcloud.gitlab.electronics.kicad.png) | [KiCad FabLib](https://gitlab.fabcloud.org/pub/libraries/electronics/kicad) | `0.0.3` | 8.0+ | SWIG | 全球 Fab Lab 創客實驗室標準庫（KiCad FabLib）：與全球超過 2,000 間 Fab Lab 官方標準庫存（Fab Inventory）進行 1:1 零件映射，方便教學與在地快速打樣。 | KiCad component library compatible with the Fab Inventory |
| ![Alternate Kicad Library](icons/com.github.dawidcislo.alternate-kicad-library.png) | [Alternate Kicad Library](https://github.com/DawidCislo/Alternate-KiCad-Library) | `4.0.1` | 8.0+ | SWIG | 高可讀性美學強化元件庫：專為創客與業餘愛好者打造，重新設計更直覺美觀的原理圖符號與高辨識度 PCB 封裝，提升圖面閱讀體驗。 | Symbol and Footprint library focused on improving schematic and PCB readability and aesthetics, mainly intended for hobbyist use |
| ![Simple Libraries](icons/com.github.Sajitha-Aldeniya.KiCad-Simple-Libraries.png) | [Simple Libraries](https://github.com/Sajitha-Aldeniya/KiCad-Simple-Libraries) | `0.5` | 7+ | SWIG | 新手友善直覺命名元件庫：將常見電阻、電容等基礎零件直接以數值命名（如 `10k`、`100ohm`），降低初學者入門選用符號與封裝的門檻。 | User-friendly library package for beginners |
| ![SMD Electrónica](icons/ar.com.smdelectronica.libreria.png) | [SMD Electrónica](https://smdelectronica.com.ar) | `1.0` | 9.0+ | SWIG | 阿根廷電子零件商 SMD Electrónica 官方整合庫：每顆零件皆已預先綁定原理圖符號、PCB 封裝與 3D 模型（VRML + STEP），涵蓋常用電阻電容、二極體、BJT/MOSFET 等。 | Componentes de SMD Electrónica con símbolo, huella y modelo 3D |
| ![CB KiCAD Libraries](icons/com.github.circuitbreakersrobotics.CB-KiCAD-Libraries.png) | [CB KiCAD Libraries](https://github.com/circuitbreakersrobotics/CB_KiCAD_Libraries) | `N/A` | — | — | CircuitBreakers Robotics 新手入門常用電子零件庫（目前官方庫內無活躍發佈版本）。 | User-friendly library package for beginners by CircuitBreakers Robotics |

### 元件庫：特定應用領域硬體庫（音訊、鍵盤滑鼠、模組與板邊 USB-C） / Libraries: Audio, Keyboards, Modules & Edge USB-C (6)

| 圖示 | 名稱 / Name | 版本 / Ver | KiCad | API | 繁體中文說明 | English Description |
|:---:|---|---|---|---|---|---|
| ![4ms Kicad Libraries](icons/com.github.4ms.4ms-kicad-lib.png) | [4ms Kicad Libraries](https://github.com/4ms/4ms-kicad-lib) | `1.1.0` | 10.0+ | SWIG | 類比與數位音訊（DSP Audio）專業元件庫：由模組化合成器大廠 4ms Company 維護，收錄大量音訊電路專用 IC、電位器、插座符號與封裝，多數符號內建製造商與料號資訊。 | Kicad symbol and footprint libraries, with a focus on components used in analog and DSP audio. |
| ![Keyswitch Kicad Library](icons/com.github.perigoso.keyswitch-kicad-library.png) | [Keyswitch Kicad Library](https://github.com/perigoso/keyswitch-kicad-library) | `2.4` | 5.1+ | SWIG | 機械鍵盤軸體封裝大全：自動生成並涵蓋 Cherry MX（定位板與 PCB 固定）、Alps/Matias、MX+Alps 複合焊盤、凱華 Kailh Choc 矮軸等主流鍵盤軸體封裝。 | Keyboard switch footprint library |
| ![openinput library](icons/com.github.openinput-fw.openinput-kicad-library.png) | [openinput library](https://opencollective.com/openinput) | `0.3` | 6.0+ | SWIG | 開源輸入裝置（電競滑鼠／軌跡球）專用庫：收錄光學追蹤感測器（Optical Sensors）、微動開關與滾輪編碼器等輸入周邊專用符號與封裝。 | Kicad symbol and footprint library for input device related components. |
| ![KiCad Library for Arduino Modules](icons/com.github.alarm-siren.arduino-kicad-library.png) | [KiCad Library for Arduino Modules](https://github.com/Alarm-Siren/arduino-kicad-library) | `4.2.0` | 6.0+ | SWIG | Arduino 開發板模組符號與封裝庫：收錄大多數常見 Arduino 開發板與擴充模組的原理圖符號及母板插槽封裝，方便將 Arduino 直接作為子模組設計於載板上。 | KiCad Symbol and Footprint Library for Arduino Modules |
| ![SiFli Library](icons/com.github.OpenSiFli.kicad-libraries.png) | [SiFli Library](https://github.com/OpenSiFli/kicad-libraries) | `1.0.0` | 9.0+ | SWIG | 思澈科技（SiFli）SoC 與模組官方庫：包含 SiFli 低功耗藍牙／智慧穿戴晶片與模組系列的原理圖符號、依原廠規格書設計的建議焊盤封裝與 3D 模型。 | This addon contains the Symbols, Footprint, and 3D Models for the SiFli SoC and Modules family. |
| ![PCB Edge USB-C](icons/com.github.anasmalas.pcb-edge-usb-c.png) | [PCB Edge USB-C](https://github.com/AnasMalas/pcb-edge-usb-c) | `2.0.0` | 10.0+ | SWIG | 免零件 PCB 板邊直插 USB Type-C 母座庫：利用 0.6 mm 或 0.8 mm 薄型 PCB 板邊金手指直接構成 USB-C 母座，提供 10 腳（純供電）、14 腳（含 USB 2.0 資料）與 24 腳完整版符號與封裝。 | KiCad symbols and footprints for a USB Type-C receptacle formed from the PCB edge. Includes 10-, 14-, and 24-contact variants. |

### 元件庫：國際標準、SPICE 模擬與經典電子雜誌風格符號庫 / Libraries: International Standards & Classic Magazines (4)

| 圖示 | 名稱 / Name | 版本 / Ver | KiCad | API | 繁體中文說明 | English Description |
|:---:|---|---|---|---|---|---|
| ![Generic Symbol Library](icons/com.gitlab.franzee.kicad-addons.generic.png) | [Generic Symbol Library](https://gitlab.com/franzee/kicad-addons/) | `0.6.0` | 6.0+ | SWIG | 國際標準通用積木與 SPICE 模擬符號庫：相容 IEC/IEEE/ANSI/DIN 等多國標準（含美規鋸齒電阻、彎曲電容、線圈電感與邏輯閘符號），適合電路模擬與自建零件基底。 | Generic international symbols, intended as building blocks and for SPICE simulation. |
| ![Elektuur Style Symbol Library](icons/com.gitlab.mgyger.elektuur.png) | [Elektuur Style Symbol Library](https://gitlab.com/mgyger/kicad-addons/) | `0.7.0` | 7.0+ | SWIG | 經典《Elektuur / Elektor》雜誌風格通用符號庫（mgyger 維護 KiCad 7+ 更新版）：針對新版 KiCad 更新的經典雜誌風格電路圖與 SPICE 模擬通用符號及封裝。 | Generic Elektuur style symbols, primarily intended for circuit diagrams used for documentation and SPICE simulation. |
| ![Elektuur Style Symbol Library](icons/com.gitlab.franzee.kicad-addons.elektuur.png) | [Elektuur Style Symbol Library](https://gitlab.com/franzee/kicad-addons/) | `0.6.4` | 6.0+ | SWIG | 經典《Elektuur / Elektor》雜誌風格通用符號庫（franzee 維護版）：重現 1970 末至 1990 初期經典歐系電子雜誌圓潤清晰的電路圖符號，接腳對齊 100 mil 格點，適合技術文件繪製與 SPICE 模擬。 | Generic Elektuur style symbols, primarily intended for circuit diagrams used for documentation and SPICE simulation. |
| ![Nuova Elettronica Symbols Library](icons/com.github.tormyvancool.NuovaElettronica.png) | [Nuova Elettronica Symbols Library](https://github.com/tormyvancool/NuovaElettronica) | `2.2` | 9.0+ | SWIG | 義大利傳奇電子雜誌《Nuova Elettronica》復古符號庫：重現風靡歐洲數十年的經典義大利電子雜誌專屬原理圖符號風格。 | Symbols collection similar to the one used by the italian magazine: Nuova Elettronica |

### 元件庫：外掛工作流配套專用封裝庫 / Libraries: Plugin-Companion Footprints (3)

| 圖示 | 名稱 / Name | 版本 / Ver | KiCad | API | 繁體中文說明 | English Description |
|:---:|---|---|---|---|---|---|
| ![KiKit Library](icons/com.github.yaqwsx.kikit-library.png) | [KiKit Library](https://github.com/yaqwsx/KiKit) | `1.6.0` | 7.0+ | SWIG | KiKit 拼板標註專用符號與封裝庫：提供 KiKit 自動拼板時在板面上放置郵票孔連接橋（Tab）、拼板基準點等標註所需的專用符號與封裝。 | A footprint and schematic library for KiKit annotations. |
| ![KiMesh](icons/de.jaseg.kimesh.footprints.png) | [KiMesh](https://jaseg.de/projects/kimesh) | `1.1.0` | 7.99+ | SWIG | KiMesh 防拆安全網格專用封裝庫：搭配 `KiMesh` 外掛使用的端點與連接封裝套件。 | A security mesh generator for KiCad |
| ![Kikakuka Footprints](icons/com.github.buganini.kikakuka-footprints.png) | [Kikakuka Footprints](https://github.com/buganini/Kikakuka) | `7.5` | 10.0+ | SWIG | Kikakuka 工作流專用封裝庫：提供 FreekiCAD 機構組裝對位用的 `CouplerFixed`、`CouplerMoving`、`CouplerAt` 耦合器封裝，以及製造規劃器用的變數與字串樣板封裝。 | Footprints used by Kikakuka for couplers, variables, and string templates. |

### 配色主題：深色配色主題 / Color Themes: Dark Themes (14)

| 圖示 | 名稱 / Name | 版本 / Ver | KiCad | API | 繁體中文說明 | English Description |
|:---:|---|---|---|---|---|---|
| — | [KiCadMaxColors](https://github.com/maximekahn/KiCadMaxColors) | `1.0.0` | 6.0+ | SWIG | 全編輯器統一深色主題（背景 `#1e1e1e`）：讓原理圖、符號編輯器、PCB 與封裝編輯器擁有完全一致協調的深色調色盤。 | Dark theme for Schematic, PCB and Footprint Editor. |
| ![Tokyo Night](icons/com.github.kevontheweb.tokyo-night-kicad-theme.png) | [Tokyo Night](https://github.com/kevontheweb/tokyo-night-kicad-theme) | `2025.02.05` | 8.0+ | SWIG | 移植自 VS Code 超人氣主題 Tokyo Night：以東京夜景霓虹為靈感的俐落深色配色。 | A clean dark theme that celebrates the lights of Downtown Tokyo at night. |
| ![Skyline](icons/com.github.clovergit.kicad-theme-skyline.png) | [Skyline](https://github.com/clovergit/kicad-theme-skyline) | `1.0.1` | 7.0+ | SWIG | 靈感源自 Altium Circuit Studio 的科技感深色專業主題（Skyline）。 | A theme that is rich in technology, Inspired by Altium Circuit Studio |
| ![Monokai High Contrast](icons/com.github.74th.kicad-highcontrast-monokai-theme.monokai-high-contrast.png) | [Monokai High Contrast](https://github.com/74th/kicad-highcontrast-monokai-theme) | `1.0.1` | 6.00+ | SWIG | 高對比度 Monokai 深色主題：強化走線與不同圖層間的色彩區隔度，降低長時間檢視高密度板的眼部疲勞。 | high contrast monokai theme arranged by @74th |
| ![Gruvbox](icons/com.github.alexanderbrevig.kicad-gruvbox-theme.png) | [Gruvbox](https://github.com/alexanderbrevig/kicad-gruvbox-theme) | `1.1` | 6+ | SWIG | 將程式開發界極受歡迎的復古暖調深色主題 Gruvbox 移植至 KiCad。 | A KiCAD adoptation of the Gruvbox theme |
| ![Nord Theme](icons/com.github.pointhi.kicad-color-schemes.nord.png) | [Nord Theme](https://github.com/pointhi/kicad-color-schemes) | `1.1` | 5.99+ | SWIG | 北歐極簡冷色調 Nord 深色主題：採用低飽和冰藍與灰階基底，視覺柔和舒適。 | Designed by @0xdec |
| ![Solarized Dark Theme](icons/com.github.pointhi.kicad-color-schemes.solarized-dark.png) | [Solarized Dark Theme](https://github.com/pointhi/kicad-color-schemes) | `1.2` | 5.99+ | SWIG | 經典 Solarized Dark 科學護眼深色主題（基於 Ethan Schoonover 色彩規範）。 | Based on Solarized colorscheme from Ethan Schoonover |
| ![wDark Theme](icons/com.github.pointhi.kicad-color-schemes.wdark.png) | [wDark Theme](https://github.com/pointhi/kicad-color-schemes) | `1.0` | 5.99+ | SWIG | 靈感源自 Atom / VS Code One Dark 的均衡深色主題（由 wykys 設計）。 | Designed by wykys, Inspired by One Dark |
| ![Rosé Pine](icons/com.github.alphaom33.kicad-rose-pine-theme.png) | [Rosé Pine](https://github.com/alphaom33/kicad-rose-pine-theme) | `2.0` | 6+ | SWIG | Rosé Pine 極簡低彩度松木玫瑰深色主題：兼具柔和質感與現代極簡風格。 | Rosé Pine in Kicad |
| ![Arcana](icons/net.lethalbit.arcana.png) | [Arcana](https://github.com/lethalbit/arcana-kicad) | `2024.02.25` | 7.0+ | SWIG | 深邃且色彩鮮明飽和高對比的現代深色主題（由 @lethalbit 設計）。 | A dark and vibrant color scheme by @lethalbit |
| ![dragonmux (Dark)](icons/network.dragonmux.dragonmux.png) | [dragonmux (Dark)](https://github.com/dragonmux/kicad-dragonmux-theme) | `2025.09.26` | 9.0+ | SWIG | 專為 KiCad 9+ 打造的柔和沉穩深色配色主題（由 dragonmux 設計）。 | dragonmux' dark theme |
| ![Vampire](icons/com.github.2231puppy.kicad-vampire.png) | [Vampire](https://github.com/2231puppy/kicad-vampire) | `0.1` | 7.0+ | SWIG | Vampire 吸血鬼暗紫粉紅深色主題：衍生自 Dracula（德古拉）配色並加入 PCM 安裝支援。 | Purple KiCad theme. Forked from Dracula, it's dark. Try it out today! |
| ![Witch Hazel](icons/codes.thea.witchhazel.png) | [Witch Hazel](https://github.com/theacodes/witchhazel) | `2022.11.18` | 6.0+ | SWIG | Witch Hazel 夢幻暗紫羅蘭深色主題（由 @theacodes 設計）。 | Dark theme designed by @theacodes |
| ![Eagle Dark Theme](icons/com.github.pointhi.kicad-color-schemes.eagle-dark.png) | [Eagle Dark Theme](https://github.com/pointhi/kicad-color-schemes) | `N/A` | — | — | 致敬經典 Autodesk EAGLE CAD 深色佈局視覺習慣的配色主題（目前官方庫內無活躍發佈版本）。 | Eagle CAD inspired color theme |

### 配色主題：淺色、手繪紙筆、復古雜誌與黑白列印主題 / Color Themes: Light, Hand-Drawn & Print Themes (6)

| 圖示 | 名稱 / Name | 版本 / Ver | KiCad | API | 繁體中文說明 | English Description |
|:---:|---|---|---|---|---|---|
| ![wLight Theme](icons/com.github.pointhi.kicad-color-schemes.wlight.png) | [wLight Theme](https://github.com/pointhi/kicad-color-schemes) | `1.1` | 5.99+ | SWIG | 靈感源自 Altium Designer 經典淺色原理圖風格的明亮主題（由 wykys 設計）。 | Designed by wykys, Inspired by Altium |
| ![Solarized Light Theme](icons/com.github.pointhi.kicad-color-schemes.solarized-light.png) | [Solarized Light Theme](https://github.com/pointhi/kicad-color-schemes) | `1.2` | 5.99+ | SWIG | 經典 Solarized Light 暖白護眼淺色主題（基於 Ethan Schoonover 色彩規範）。 | Based on Solarized colorscheme from Ethan Schoonover |
| ![Gruvbox Light](icons/com.github.hza2002.kicad-gruvbox-light-theme.png) | [Gruvbox Light](https://github.com/hza2002/kicad-gruvbox-light-theme) | `1.0` | 6+ | SWIG | Gruvbox Light 暖米色復古護眼淺色主題，適合明亮環境下繪製原理圖。 | A KiCAD adoptation of the Gruvbox Light theme |
| ![Hartia Theme](icons/com.gitlab.antto.kicad-themes.hartia.png) | [Hartia Theme](https://gitlab.com/antto/kicad-themes) | `1.1` | 6.0+ | SWIG | 紙筆手繪墨水風格原理圖主題（Hartia）：深墨色元件符號、藍墨水走線與數值、紅墨水網路標籤與鮮黃色選取高亮，搭配線條格點宛如工程紙手稿。 | Schematic theme that mimics Pen and Paper |
| ![Nuova Elettronica - Theme](icons/com.github.tormyvancool.NuovaElettronica.Theme.png) | [Nuova Elettronica - Theme](https://github.com/tormyvancool/NuovaElettronica/tree/main/Theme) | `1.0` | 8.0+ | SWIG | 義大利經典電子雜誌《Nuova Elettronica》復古印刷配色主題（推薦搭配同名符號庫使用）。 | Theme with the colors of the italian former-magazine Nuova Elettronica |
| ![Black-White Theme](icons/com.github.pointhi.kicad-color-schemes.black-white.png) | [Black-White Theme](https://github.com/pointhi/kicad-color-schemes) | `1.2` | 5.99+ | SWIG | 黑白高對比列印專用主題：專為黑白雷射列印與技術文件截圖輸出最佳化。 | Designed for printing |
