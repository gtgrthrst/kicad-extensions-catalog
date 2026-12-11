# KiCad Extensions Catalog | KiCad 官方擴充套件中英雙語彙整

完整收錄 **KiCad 官方外掛與內容管理員（PCM）** 目前的全部 **156** 個擴充套件（資料更新時間：`2026-12-04 11:01:48 UTC`），提供**繁體中文與英文雙語對照**、依功能分類檢索與機器可讀資料檔。

A curated, complete bilingual (Traditional Chinese & English) catalog of all **156** extensions currently published in the **official KiCad Plugin and Content Manager (PCM)** repository (snapshot: `2026-12-04 11:01:48 UTC`).

## 快速導覽 / Quick Navigation

- 📘 **[繁體中文完整分類目錄 (`README.zh-TW.md`)](README.zh-TW.md)** — 依 12 大類別整理全部 156 個套件（含版本、KiCad 支援、IPC/SWIG API、授權與繁體中文說明）
- 📗 **[English Full Categorized Catalog (`README.en.md`)](README.en.md)** — Complete categorized catalog in English
- 📊 **[結構化資料 / Machine-Readable Data]**: [`data/packages.json`](data/packages.json) ｜ [`data/packages.csv`](data/packages.csv)（UTF-8 BOM，Excel 直接開啟不亂碼）
- 🔄 **[自動更新腳本 / Refresh Script]**: [`scripts/fetch_pcm.py`](scripts/fetch_pcm.py)

## 統計總覽 / Summary Statistics

| 類型 / Type | 數量 / Count | 備註 / Notes |
|---|---:|---|
| **外掛程式 / Plugins** | **118** | 含 **27** 個新一代 `IPC` API 外掛、**30** 個 KiCad 10+ 專屬外掛 |
| **元件庫 / Libraries** | **18** | 符號、封裝與 3D 模型合集 |
| **配色主題 / Color Themes** | **20** | 原理圖／PCB 編輯器深淺色主題 |
| **總計 / Total** | **156** | 來源：`https://repository.kicad.org/repository.json` |

## 分類統計 / Breakdown by Category

| # | 繁體中文分類 | English Category | 數量 / Count | 連結 / Links |
|---:|---|---|---:|---|
| 1 | 製造檔案匯出、報價與 DFM | Fabrication, Export, Quoting & DFM | 28 | [中文](README.zh-TW.md#cat-fab) / [EN](README.en.md#cat-fab) |
| 2 | 自動佈線與逃逸扇出 | Autorouting & Fanout | 6 | [中文](README.zh-TW.md#cat-autoroute) / [EN](README.en.md#cat-autoroute) |
| 3 | 佈局、擺放與階層重用 | Placement, Layout & Hierarchical Reuse | 13 | [中文](README.zh-TW.md#cat-placement) / [EN](README.en.md#cat-placement) |
| 4 | 走線編輯、過孔縫合與銅皮處理 | Routing Helpers, Via Stitching & Copper | 15 | [中文](README.zh-TW.md#cat-routing) / [EN](README.en.md#cat-routing) |
| 5 | 射頻、電磁、SI/PI、熱分析與電路模擬 | RF, EM, SI/PI, Thermal & Circuit Simulation | 12 | [中文](README.zh-TW.md#cat-sim) / [EN](README.en.md#cat-sim) |
| 6 | BOM、零件採購、變體與元件庫管理 | BOM, Sourcing, Variants & Library Management | 9 | [中文](README.zh-TW.md#cat-bom_lib) / [EN](README.en.md#cat-bom_lib) |
| 7 | 文件、腳位圖與 3D 渲染視覺化 | Documentation, Pinouts & 3D Rendering | 9 | [中文](README.zh-TW.md#cat-doc_render) / [EN](README.en.md#cat-doc_render) |
| 8 | 絲印、標籤、藝術圖案與面板設計 | Silkscreen, Labels, Artwork & Panels | 8 | [中文](README.zh-TW.md#cat-silk_art) / [EN](README.en.md#cat-silk_art) |
| 9 | 機械鍵盤、線圈、馬達與專用產生器 | Keyboards, Coils, Motors & Generators | 8 | [中文](README.zh-TW.md#cat-special) / [EN](README.en.md#cat-special) |
| 10 | 專案工作流、檢核、匯入轉換與工具 | Workflow, Verification, Importers & Tools | 10 | [中文](README.zh-TW.md#cat-workflow) / [EN](README.en.md#cat-workflow) |
| 11 | 元件庫（符號／封裝／3D） | Component Libraries | 18 | [中文](README.zh-TW.md#cat-library) / [EN](README.en.md#cat-library) |
| 12 | 配色主題 | Color Themes | 20 | [中文](README.zh-TW.md#cat-colortheme) / [EN](README.en.md#cat-colortheme) |

## 如何在 KiCad 中安裝 / How to Install in KiCad

1. 開啟 KiCad 主畫面 → 點擊 **Plugin and Content Manager（外掛與內容管理員）**。
2. 切換分頁（`Plugins` / `Libraries` / `Color Themes`），搜尋下表中的套件名稱，按 **Install → Apply Pending Changes**。
3. 若套件標示為 `IPC` API（KiCad 9/10 新架構），請先至 **Preferences → Plugins** 勾選 **Enable KiCad API**。

*In KiCad, open **Plugin and Content Manager**, search by package name, click **Install → Apply Pending Changes**. For `IPC` plugins, enable **Preferences → Plugins → Enable KiCad API**.*

---

## 全部 156 個擴充套件中英雙語總表 / Full Bilingual Index (156 Packages)

### 製造檔案匯出、報價與 DFM / Fabrication, Export, Quoting & DFM (28)

| 名稱 / Name | 版本 / Ver | KiCad | API | 繁體中文說明 | English Description |
|---|---|---|---|---|---|
| [AISLER Push for KiCad](https://github.com/aislerhq/PushForKiCad) | `0.2.5` | 9.00+ | SWIG | 一鍵將 KiCad 設計推送至德國 AISLER 進行快速打樣與 PCBA 貼片報價。 | Push your layout to AISLER with just one click for instant Powerful Prototyping |
| [AIVON Plug-in for KiCad](https://github.com/Aivon-PCBA/Aivon-Plug-in-for-Kicad) | `1.0.0` | 6.00+ | SWIG | 自動匯出製造檔並一鍵傳送至 AIVON 取得線上 PCB／PCBA 報價。 | Export manufacturing files and send your PCB project to AIVON for fast online quotation. |
| [AIVON Production Toolkit](https://github.com/Aivon-PCBA/Aivon-Fabrication-Toolkit-for-KiCad) | `1.0.0` | 6.00+ | SWIG | 一鍵自動產生完整 PCB 生產所需製造檔案（AIVON 生產工具包）。 | Generate complete PCB manufacturing files from KiCad with one click. |
| [Component Position Exporter](https://github.com/thanhduongvs/kicad-component-position) | `1.0.1` | 10.0+ | `IPC` | 匯出支援 DNP 過濾與自然排序（Natural Sorting）的元件座標（Pick-and-Place）CSV 檔。 | Generates a Component Position CSV file |
| [eC-registration panel & stencil](https://gitlab.com/Open-Hardware-Designs/kicad-ec-registration) | `1.3.1` | 8.0+ | SWIG | 自動加上符合 Eurocircuits eC-registration 規範的郵票邊框、3 mm 定位孔與對應鋼網外框。 | Breakaway frame with Eurocircuits eC-registration holes and matching eC-stencil outline for the eC-stencil-mate / eC-stencil-fix |
| [Fabrication Toolkit](https://github.com/bennymeg/JLC-Plugin-for-KiCad) | `5.3.0` | 6.00+ | SWIG | 嘉立創（JLCPCB）專用一鍵製造檔案工具包，自動輸出合規 Gerber、鑽孔、BOM 與 CPL 貼片座標檔。 | JLC PCB fabrication toolkit Automate PCB fabrication process in conjunction with JLC PCB |
| [gerber to order](https://github.com/asukiaaa/gerber_to_order) | `1.0.12` | 7.0+ | SWIG | 依各家板廠規則一鍵打包可直接下單的 Gerber ZIP 檔案。 | Create gerber files for some PCB order services. |
| [Gerber Zipper 2](https://github.com/g200kg/kicad-gerberzipper2) | `2.0.7` | 9.0+ | `IPC` | 支援多家 PCB 板廠格式，一鍵產生 Gerber、ZIP、BOM 與 POS 座標檔（KiCad 9+）。 | Generate Gerbers/ZIP/BOM/POS for PCB Manufacturers |
| [gerber2png Plug-in for KiCad](https://github.com/fablabkerala/Gerber2Png-Plug-in-for-Kicad) | `1.1.0` | 6.00+ | SWIG | 一鍵匯出 Gerber、鑽孔與選配 BOM/座標檔，並直接開啟 Gerber2Png 網頁預覽與轉圖。 | Export Gerber and drill files (plus optional netlist, BOM and pick-and-place), then open Gerber2Png in one click. |
| [HQ DFM](https://github.com/Huaqiu-Electronics/kicad-hqdfm-plugin.git) | `3.0.0` | 9.0+ | SWIG | 華秋 DFM 一鍵可製造性分析外掛，自動檢查 10 種以上 PCB 潛在製程風險。 | HQDFM achieve one-click analysis of potential PCB design hazards. |
| [HQ PCB](https://github.com/Huaqiu-Electronics/kicad-hqpcb-plugin.git) | `2.0.14` | 7.0+ | SWIG | 華秋 PCB 一鍵擷取板材參數並於 KiCad 內即時取得打樣與貼片報價。 | Automatic extract key parameters from pcbnew and get real-time quotation within KiCad |
| [KiCAD Testpoints](https://github.com/TheJigsApp/kicad-testpoints-pcm) | `0.1.11` | 8.0+ | SWIG | 讀取標記為測試點（Testpoint）的焊盤屬性，自動匯出含座標與網路資訊的測試點報表試算表。 | Generate testpoint reports |
| [Kicad2Gcode](https://github.com/andresarmento/kicad2gcode) | `1.0.0` | 6.0+ | SWIG | 不經 Gerber／Excellon，直接從 PCB 編輯器匯出供 CNC 雕刻機切割外框與鑽孔的 GRBL 1.1 G-code。 | Generate GRBL 1.1 G-code for board cutting and drilling directly from the PCB editor. |
| [KiCad用PCBGOGOプラグイ](https://github.com/pcbgogodev/PCBGOGO-JP-Plug-in-for-Kicad) | `N/A` | - | SWIG | PCBGOGO 日本站一鍵報價下單外掛，自動上傳 PCB 製造檔案計算打樣與貼片價格。 | PCBGOGOを送信して、基板製造と部品実装サービスを利用しましょう。 |
| [KiKit](https://github.com/yaqwsx/KiKit) | `1.6.0` | 7.0+ | SWIG | KiCad 知名自動化工具與外掛，支援不規則／規則拼板（Panelization）、一鍵製造輸出與繪圖自動化。 | Automation for KiCAD |
| [LionCircuits Fabrication Export](https://github.com/Murali8051/Lioncircuits-PCB-Toolkit) | `1.0.0` | 7.0–9.99 | SWIG | 一鍵輸出符合 LionCircuits 命名規範的 Gerber、鑽孔、BOM、座標檔、IPC-D-356 網路表與互動式 BOM。 | Generate Gerbers, drill files, BOM, position file, IPC-D-356 netlist, and interactive BOM in one click. |
| [NextPCB](https://github.com/Huaqiu-Electronics/kicad-nextpcb-plugin.git) | `2.0.17` | 7.0+ | SWIG | NextPCB（華秋國際站）一鍵擷取板材參數並即時取得打樣與 PCBA 線上報價。 | Start prototype and assembly by sending files to NextPCB with just one click Automatic extract key parameters from pcbnew and get real-time quotation within KiCad |
| [NextPCB JP Kicad用プラグイン](https://gitlab.com/nextpcbofficial/NextPCB-JP-Plug-in-for-Kicad) | `N/A` | - | SWIG | NextPCB 日本站一鍵匯出製造檔並線上報價下單外掛。 | ワンクリックでファイルをNextPCBに送信し、製造を開始します。 |
| [NextPCB Plug-in for KiCad](https://gitlab.com/nextpcbofficial/NextPCB-Plug-in-for-Kicad) | `N/A` | - | SWIG | NextPCB 一鍵傳送製造檔案啟動打樣與組裝下單外掛。 | Start prototype and assembly by sending files to NextPCB with just one click. |
| [PCBGOGO Plug-in for KiCad](https://github.com/pcbgogodev/PCBGOGO-Plug-in-for-Kicad) | `N/A` | - | SWIG | PCBGOGO 國際站一鍵傳送設計檔進行打樣與貼片報價下單外掛。 | Start prototype and assembly by sending files to PCBGOGO with just one click. |
| [PCBWay Fabrication Toolkit](https://github.com/pcbway/PCBWay-Fabrication-Toolkit-for-KiCad) | `1.0.5` | 6.00+ | SWIG | PCBWay 製造工具包，一鍵匯出合規 Gerber、BOM 與貼片座標（PNP）檔案至本機。 | Export production files (gerber file, bom file, pnp file) with one click. |
| [PCBWay Plug-in for KiCad](https://github.com/pcbway/PCBWay-Plug-in-for-Kicad) | `1.0.5` | 6.00+ | SWIG | PCBWay 一鍵上傳設計檔直接進行線上打樣與 PCBA 報價下單。 | Start prototype and assembly by sending files to PCBWay with just one click. |
| [prefab-gate](https://github.com/danielboston38/prefab-gate) | `0.2.0` | 8.0+ | SWIG | 下單前自動把關工具：執行 `kicad-cli` DRC、鋪銅重填與原理圖一致性檢查，分類阻斷性錯誤並判定是否可發包。 | Checks your design and refuses to ship a fab package with errors it already knows about. |
| [Set Hole Diameter](https://github.com/seigedigital/setholediameterpluginforkicad) | `1.0.3` | 8.0+ | SWIG | 一鍵將整張 PCB 所有插件焊盤孔徑統一設為指定尺寸（預設 0.8 mm），適合 DIY 鑽孔加工。 | Sets the hole diameter of all pads in the PCB to a specified value. |
| [Sierra Quote Plugin](https://www.protoexpress.com/kicad-quote-plugin/) | `4.6` | 6.0.0+ | SWIG | 美國 Sierra Circuits 一鍵報價下單外掛，免手動輸出製造檔直接於 KiCad 內下單。 | Get an instant quote and order without leaving KiCad. |
| [SparkFun KiCad CAMmer](https://github.com/sparkfun/SparkFun_KiCad_CAMmer) | `1.2.2` | 7.0+ | SWIG | SparkFun 出品的簡潔 CAM 工具，一鍵產生並壓縮 PCB 所需的 Gerber 與鑽孔檔。 | SparkFun's simple PCB CAMmer (Gerber generator) for KiCad |
| [SparkFun KiCad Panelizer](https://github.com/sparkfun/SparkFun_KiCad_Panelizer) | `1.4.3` | 7.0+ | SWIG | SparkFun 出品的簡易拼板工具，快速將單板轉換為含 V-Cut（V-score）分隔線的多聯拼板。 | SparkFun's simple PCB panelizer for KiCad |
| [Stenchill](https://www.stenchill.com) | `26.8.1` | 8.0+ | SWIG | 一鍵匯出錫膏層與板框至 stenchill.com，產生可直接用 3D 列印機列印的 STL／3MF 簡易錫膏鋼網。 | Generate 3D-printable solder paste stencils from your PCB. Exports paste layers, sends them to stenchill.com, and saves ready-to-print STL and 3MF files. |

### 自動佈線與逃逸扇出 / Autorouting & Fanout (6)

| 名稱 / Name | 版本 / Ver | KiCad | API | 繁體中文說明 | English Description |
|---|---|---|---|---|---|
| [Fanout Tool](https://github.com/thanhduongvs/kicad-fanout-tool) | `1.0.0` | 10.0+ | `IPC` | 為 SOIC、QFN、QFP、BGA 等高密度 IC 封裝自動執行逃逸佈線（Fanout）的 KiCad 10 外掛。 | Automate escape routing (fanout) for dense IC packages like QFN, QFP, and BGA |
| [Freerouting](https://github.com/freerouting/freerouting/tree/master/integrations/KiCad) | `2.6.0` | 6.0+ | `IPC` | Freerouting 官方 KiCad 整合外掛（IPC 介面），呼叫強大的開源自動佈線器完成多層板佈線（需 Java JRE 25）。 | Freerouting KiCad integration |
| [KiCad Routing Tools](https://github.com/drandyhaas/KiCadRoutingTools) | `0.24.3` | 9.0+ | SWIG | 以原生 Rust 核心加速的高速 A* 網格自動佈線器（比純 Python 快約 10 倍，支援八方向走線）。 | Fast Rust-accelerated A* autorouter for KiCad PCBs. |
| [OrthoRoute](https://github.com/bbenchoff/OrthoRoute) | `1.0.0` | 10.0+ | `IPC` | KiCad 10 GPU 加速自動佈線器，採用 PathFinder 協商擁塞演算法與曼哈頓網格（支援 CUDA）。 | GPU-accelerated PCB autorouter using PathFinder negotiated congestion on a Manhattan lattice. |
| [Tracklayer autorouter](https://github.com/MichaelGaylor/Tracklayer) | `0.2.7` | 9.0+ | `IPC` | 任意多層板自動佈線器，提供精確幾何（Shape）與網格雙引擎，單一步驟可復原並自動重填鋪銅。 | Autoroute the open board: exact-geometry (shape) or grid engine, any number of copper layers. |
| [Vulcan's Trials](https://github.com/InfernoEmbedded/vulcans-trials) | `1.0.0` | 8.0–10.0 | SWIG | 結合原理圖感知模擬退火自動擺件與 Vulkan GPU 加速多層自動佈線的高效能外掛。 | Vulkan GPU + Multithreaded CPU Auto-Placer and Auto-Router for KiCad |

### 佈局、擺放與階層重用 / Placement, Layout & Hierarchical Reuse (13)

| 名稱 / Name | 版本 / Ver | KiCad | API | 繁體中文說明 | English Description |
|---|---|---|---|---|---|
| [HierarchicalPCB](https://github.com/gauravmm/HierarchicalPcb) | `1.1.0` | 8.0+ | SWIG | 階層式子電路板佈局工具，將子原理圖旁的參考子 PCB 佈局同步套用至主 PCB。 | Enforce sub-PCB layouts for sub-schematics |
| [KLEPlacement](https://github.com/gauravmm/KLEPlacement) | `1.0.1` | 7.0+ | SWIG | 依 Keyboard Layout Editor（KLE）檔案自動精準定位機械鍵盤按鍵封裝。 | Place keys according to a KLE specificaiton |
| [Layout Clone](https://github.com/MEY-26/kicad-layout-clone) | `0.3.6` | 10.0–10.0 | `IPC` | KiCad 10 重複電路佈局與本地封裝編修複製工具，依連接關係精準同步多個重複通道。 | Copy repeated-circuit placement and project-local footprint edits with explicit PCB selection. English and Turkish UI. |
| [Parts Placer](https://github.com/TheJigsApp/kicad-parts-placer-pcm) | `0.1.14` | 8.0+ | SWIG | 透過試算表（CSV/Spreadsheet）以宣告式座標批次翻面、旋轉與精準擺放元件，方便機構件版本控管。 | Declaratively place components using a spreadsheet |
| [Place By Sch](https://github.com/sagarHackeD/Place_By_Sch_KiCad) | `2.2.0` | 6.0+ | SWIG | 依據原理圖上的元件相對位置，自動將 PCB 封裝預先粗排就位以加速佈局。 | Plugin to place footprints in PCB from schematic positions. |
| [Place Footprints](https://github.com/MitjaNemec/PlaceFootprints) | `5.0.0` | 10.0–10.1 | SWIG | 將連續編號或來自多階層子圖的封裝依直線、圓形或矩陣陣列精準排列（支援 KiCad 10）。 | Arrange footprints on a line, circle or grid. |
| [PosOrient](https://github.com/jacmie/PosOrient) | `2.0.0` | 8.0+ | SWIG | 互動式封裝座標與旋轉角度檢視／表格編輯工具，拖曳元件即可即時同步更新座標表。 | Positioning & Orientation of footprints in the PCB Editor |
| [Project Instances](https://github.com/OfficialDyray/projectinstances) | `1.3.3` | 9.0+ | SWIG | 將其他 KiCad 子專案以階層子圖方式匯入並多次複用其完整 PCB 佈局。 | Import another Kicad project through the use of sheets |
| [Replicate Layout](https://github.com/MitjaNemec/ReplicateLayout) | `5.0.1` | 10.0–10.1 | SWIG | 將單一階層子圖完成佈線的 PCB 區域，一鍵完整複製到其餘相同子圖實例（支援 KiCad 10）。 | Replicates layout of one hierarchical sheet to other copies of the same sheet. |
| [Save/Restore Layout](https://github.com/MitjaNemec/SaveRestoreLayout) | `4.0.0` | 9.0–9.1 | SWIG | 將單一階層子圖的局部 PCB 佈局儲存為可重用模組片段（Snippet），方便日後還原至其他專案。 | The plugin can save and restore partial layout of footprints from one hierarchical sheet |
| [Snap To Grid](https://github.com/sagarHackeD/Snap_To_Grid_KiCAD) | `3.1.0` | 6.0+ | SWIG | 將所有已選取的封裝批次對齊至最接近的格點位置。 | Snap all selected footprints to the nearest grid point |
| [SubLayout](https://github.com/ducky64/SubLayout) | `0.2` | 8.0–10.0 | SWIG | 階層子圖佈局複製、儲存與載入外掛，亦支援無原理圖網路表流程的重複通道佈局。 | A plugin to replicate, load, and save layouts of hierarchical sheets. |
| [Transform It](https://github.com/openscopeproject/TransformIt) | `1.2` | 7.0+ | SWIG | 仿繪圖軟體自由變形工具，支援在 PCB 編輯器批次縮放、鏡像與調整圖形、走線、鋪銅與封裝。 | Batch resize, scale, mirror graphics, tracks, zones, footprints and other items in the PCB editor. |

### 走線編輯、過孔縫合與銅皮處理 / Routing Helpers, Via Stitching & Copper (15)

| 名稱 / Name | 版本 / Ver | KiCad | API | 繁體中文說明 | English Description |
|---|---|---|---|---|---|
| [Delisted] Length Matching | `N/A` | - | SWIG | [已下架] 走線長度計算器，用於輔助等長佈線計算。 | Track Length Calculator |
| [Copper Filler](https://github.com/kicadlab/CopperFiller) | `1.2.0` | 9.0+ | SWIG | 在作用中銅層的空白區域自動填入非導通平衡銅塊圖案，改善蝕刻均勻性與減少蝕刻液消耗。 | Fill empty spaces with copper pattern on active layer |
| [Cut tracks at line](https://github.com/tnaegele/KiCADCutTracksAtLine) | `1.1` | 8.0+ | SWIG | 以指定線段作為切線，一次切斷所有與之相交的已選取走線。 | Cuts all selected tracks at an intersecting line |
| [kicad-action-scripts](https://github.com/jsreynaud/kicad-action-scripts) | `9.0.7` | 9.0–9.0 | SWIG | 包含過孔縫合（ViaStitching）與圓形鋪銅區域建立等實用 PCB 動作腳本集合。 | ViaStitching and more tools |
| [kicad-splitplane](https://github.com/atuzlak/kicad-splitplane) | `0.8.0` | 9.0+ | `IPC` | 當多組電源共用同一內層時，依過孔與插件孔位置自動將電源層分割為各網路獨立且連續的銅區。 | Split a power layer into one continuous zone per net |
| [Oktizer Action Plugin](https://gitlab.com/mgyger/kicad-addons) | `0.7.0` | 5.1–7.0 | SWIG | 將焊盤與過孔轉換為八角形倒角（類淚滴補強）外觀的動作外掛。 | Plugin to modify boards to have octagonal looking pads and vias. |
| [Round Tracks](https://github.com/mitxela/kicad-round-tracks) | `1.6` | 7.0.1+ | SWIG | 使用細分或原生圓弧將直角／折線走線平滑圓角化，特別適合軟板（FPC）與美觀走線。 | A subdivision- and/or native arc-based track rounding plugin. |
| [SwapStubs](https://github.com/MitjaNemec/SwapStubs) | `1.0.8` | 8.0–9.1 | SWIG | 交換兩支腳位的飛線連線並同步交換原理圖標籤，保持 PCB 與原理圖完全一致。 | Swap stubs |
| [T-Junction Teardrops](https://github.com/yuri-ncs/t-junction-teardrops) | `0.4.4` | 10.0+ | SWIG | KiCad 10 T 型走線交匯處自動補淚滴圓角（補足原生僅在線寬變化處加淚滴的限制）。 | Fillets at the corners of T-junctions between tracks |
| [Thermal Relief Via](https://github.com/Hrybmo/ThermalReliefVia) | `0.1.3` | 7.0+ | SWIG | 將已選取過孔替換為具熱釋放花焊盤結構的相同封裝，方便 DIY 雙面板手工穿線焊錫。 | Replaces selected via(s) with identical footprint to make thermal relief for soldering. |
| [TraceForge](https://github.com/SamuelCicuitStudio/traceforge-kicad) | `0.12.8` | 10.0–10.0 | SWIG | KiCad 10 綜合工具包：整合訊號路徑時序、走線清理、圓角走線、精確旋轉、過孔縫合／陣列、RF 圍欄、BGA 扇出與製造檔打包。 | Signal paths, PCB tools and deterministic manufacturing packages for KiCad 10 |
| [Via Patterns](https://github.com/adamws/kicad-via-patterns) | `0.5` | 9.0+ | `IPC` | 依多種幾何陣列樣式快速批次擺放過孔。 | Add vias using various patterns |
| [Via Stitching](https://github.com/jOaSbA/via-stitching) | `4.0.0` | 10.0+ | `IPC` | 在指定網路（如頂底層 GND）重疊銅區自動填入整齊的縫合過孔陣列（支援 KiCad 6–10）。 | Stitch copper zones together with a grid of vias on a chosen net |
| [ViaStitcher](https://github.com/weirdgyn/viastitcher) | `0.3.1` | 6.0+ | SWIG | 在選取的鋪銅區域內依可調間距、偏移與淨空規則自動填入縫合過孔網格。 | Fill a selected copper zone with a configurable pattern of stitching vias. |
| [Z2 Via Colino](https://github.com/z2labs/z2-via-colino) | `0.4.0` | 10.0+ | SWIG | KiCad 10 DRC 優先的自適應過孔縫合工具：支援網格加缺口細化、電源層保護與預覽草稿審核。 | DRC-first adaptive via stitching: grid plus gap-only refinement, power-plane protection, drafts to approve before placing. |

### 射頻、電磁、SI/PI、熱分析與電路模擬 / RF, EM, SI/PI, Thermal & Circuit Simulation (12)

| 名稱 / Name | 版本 / Ver | KiCad | API | 繁體中文說明 | English Description |
|---|---|---|---|---|---|
| [kicad2ant](https://github.com/sijah/kicad2ant) | `2.0.0` | 10.0+ | `IPC` | KiCad 10+ 印刷天線模擬外掛，透過 openEMS（FDTD）與 GNU Octave 計算 S11、頻寬、增益與場型。 | Simulate the printed antenna of the open board in openEMS: S11, band, gain, pattern. KiCad 10+. |
| [KiPI](https://github.com/drewsum/KiPI) | `1.0.2` | 9.0.3+ | `IPC` | 電源完整性（PI）模擬器：分析直流壓降（IR Drop）、交流 PDN 阻抗、焦耳發熱與電源耦合雜訊，並以 3D 銅皮視覺化。 | Power Integrity Simulator: DC drop, AC PDN impedance over frequency, and PSU coupled noise, with 3D visualization of the board's real copper. |
| [kisi – SI/PI checks](https://github.com/riehlies/kisi) | `0.3.1` | 10.0+ | `IPC` | KiCad 10 訊號與電源完整性（SI/PI）檢核工具，於瀏覽器檢視各網路阻抗、高速通道損耗／眼圖／偏斜與串擾。 | Signal and power integrity checks: opens the board in kisi's viewer in the browser. |
| [LW Antenna Check](https://lwtech.org/kicad-plugin) | `1.2.6` | 7.0+ | SWIG | PCB 天線效能檢核外掛，透過外部 LW RF Studio 計算天線 VSWR、輻射效率與增益。 | Compute the VSWR, efficiency and gain of a PCB antenna. Needs LW RF Studio, a separate download. |
| [Parasitics](https://github.com/Steffen-W/KiCad-Parasitics) | `2026.10.12` | 9.0+ | `IPC` | PCB 走線寄生參數分析外掛，選取兩點焊盤即可計算該段導線的電阻、電感等寄生特性。 | Plugin to analyze the wires in the PCB editor. |
| [PCB Heatmap](https://github.com/MEY-26/pcb-heatmap) | `0.3.4` | 10.0–10.0 | SWIG | KiCad 10 本機互動式多層直流電流、壓降與板面預估溫度熱圖分析外掛。 | Interactive multilayer DC current, voltage-drop and estimated board-temperature maps. Local KiCad 10 analysis. |
| [RF-Tools](https://github.com/easyw/RF-tools-KiCAD) | `1.3.2` | 8.0+ | SWIG | PCB 射頻設計工具組：含走線導圓角、焊盤／走線漸變（Taper）、防焊開窗擴展、線長計算、過孔圍欄與間距產生器。 | A suite of kicad pcbnew RF Tools |
| [ViaFence](https://github.com/ozzysv/ViaFence) | `1.1.0` | 9.0–10.0 | SWIG | 沿所選走線與圓弧兩側自動建立過孔圍欄（Via Fence），強化 EMI 屏蔽、RF 接地與回流路徑。 | Place via fence along selected tracks for EMI shielding |
| [Xyce Simulation Plugin for KiCad](https://github.com/spice-projects/xyce-studio) | `1.4.3` | 10.0+ | SWIG | 將美國 Sandia 國家實驗室高效能電路模擬器 Xyce 直接整合至 KiCad 10 原理圖編輯器。 | Xyce Simulation Plugin for KiCad |
| [Z0 Field Solver](https://gitlab.com/egloff-studio/z0-field-solver) | `0.3.0` | 10.0+ | `IPC` | KiCad 10 IPC 本機 2D 電磁場求解器：讀取疊層計算單端／差分目標阻抗線寬間距、寫入設計規則並檢查已佈走線（內建繁／簡中、英、德介面）。 | Local 2D field solver: read the stackup, solve track width and gap for a target impedance (single-ended and differential), write net classes and design rules, check routed tracks. UI: English, Deutsch, 中文. |
| [Z0 Wavelab](https://gitlab.com/egloff-studio/z0-wavelab) | `0.4.0` | 10.0+ | `IPC` | KiCad 10 IPC 訊號完整性模擬分析：檢查走線長度／換層／90° 轉角／差分偏斜，並支援 TDR 波形動畫、蒙地卡羅良率與平面開槽分析（內建中文介面）。 | Simulations for routed boards: net check, TDR wave animation, Monte Carlo yield, plane slot 2D. UI: English, Deutsch, 中文. |
| [Z2Labs EMS](https://github.com/z2labs/z2ems-kicad) | `0.3.0` | 10.0+ | `IPC` | KiCad 10 內建 FDTD 全波電磁場模擬外掛（基於 openEMS）：設定埠口與疊層、預覽網格並計算 S 參數與板面電流電壓分佈。 | EM simulation of PCBs in KiCad: ports, stackup, mesh preview, S-parameters, currents and voltages on the board (openEMS-based). |

### BOM、零件採購、變體與元件庫管理 / BOM, Sourcing, Variants & Library Management (9)

| 名稱 / Name | 版本 / Ver | KiCad | API | 繁體中文說明 | English Description |
|---|---|---|---|---|---|
| [Archive 3D Models](https://github.com/MitjaNemec/Archive3DModels) | `1.0.15` | 6.0–9.1 | SWIG | 將所有使用到的 3D 模型複製到專案本地子資料夾並自動重新對應路徑，方便跨電腦搬移。 | copies 3D models to the project local subfolder |
| [Bakery](https://github.com/AdrianWest/Bakery) | `2.2.0` | 10.0–10.99 | SWIG | 將全域符號、封裝、3D 模型與規格書自動本地化至專案專屬元件庫，確保 KiCad 10 專案完全可攜。 | Localize KiCad symbols, footprints, and 3D models to project libraries |
| [Component Search](https://github.com/Huaqiu-Electronics/kicad-hqsearch-plugin.git) | `1.0.3` | 8.0+ | SWIG | 華秋電子一鍵電子元器件多維度搜尋與即時資訊查詢外掛。 | One-click search for electronic components |
| [impart GUI for KiCad](https://github.com/Steffen-W/Import-LIB-KiCad-Plugin) | `2026.10.12` | 9.0+ | `IPC` | 圖形化匯入工具，支援從 Octopart、Samacsys、UltraLibrarian、SnapEDA 與 EasyEDA（立創 EDA）匯入元件庫。 | Import library files from Octopart, Samacsys, Ultralibrarian, Snapeda and EasyEDA |
| [Interactive Html Bom](https://github.com/openscopeproject/InteractiveHtmlBom) | `2.12.0` | 6.0–10 | SWIG | 超熱門互動式 HTML BOM 產生器，在瀏覽器中雙向高亮元件清單與 PCB 位置，大幅加速手工焊接與檢料。 | Generate interactive html BOM to assist with manual pcb assembly |
| [KiComLib Client](https://github.com/heronitec-solutions/kicomlib) | `2.0.1` | 10.0+ | SWIG | 搭配 KiCad HTTP 元件庫運作的網頁端零件資料管理外掛，可維護料號、製造商與供應商訂購編號。 | Manage part data using an http library |
| [KiVar](https://github.com/markh-de/KiVar/blob/main/README.md) | `0.5.6` | 8.0+ | SWIG | 多維度 PCB 組裝變體（Assembly Variants）管理外掛，可依變體批次切換數值、欄位與 DNP 屬性。 | Multi-Scope PCB Assembly Variants |
| [Localize Dependencies](https://github.com/jOaSbA/localize-dependencies) | `1.0.3` | 10.0+ | `IPC` | KiCad 10+ IPC 專案依賴本地化工具（可還原），將外部符號、封裝與 3D 模型收進專案本機庫。 | Copy a project's external symbols, footprints and 3D models into local libraries so it opens on any machine. IPC-based (KiCad 10+) and reversible. |
| [traces](https://github.com/usetraces/traces) | `2.0.0` | 10.0–10.0 | SWIG | KiCad 10 零件採購與檢核助手：整合 JLCPCB/LCSC、Digi-Key、Mouser 查料、編輯原理圖中繼資料、檢視規格書與語意網路表檢查。 | Component sourcing, schematic metadata editing, datasheets, and semantic netlist checks. |

### 文件、腳位圖與 3D 渲染視覺化 / Documentation, Pinouts & 3D Rendering (9)

| 名稱 / Name | 版本 / Ver | KiCad | API | 繁體中文說明 | English Description |
|---|---|---|---|---|---|
| [Board2Pdf](https://gitlab.com/dennevi/Board2Pdf) | `1.9.3` | 6.0–10.0 | SWIG | 透過自訂範本匯出多頁客製化 PCB PDF 文件（可組合不同圖層視圖與色彩模式）。 | Export a customized pdf of the board |
| [KiPng](https://github.com/max-eelabs/KiPng/issues) | `0.1.2` | 10.0+ | `IPC` | 透過 KiCad 10 IPC API 與內建預設場景，快速匯出高品質 PCB 3D 渲染預覽圖。 | Requires Enable KiCad API in Preferences > Plugins. Quickly export high-quality 3D renders of your PCB with ready-to-use presets. |
| [PCB Assembly Guide](https://github.com/vpkrishnakumar/pcb-assembly-guide) | `1.0.0` | 8.0+ | SWIG | 產生單一 HTML 檔的逐步手工焊接指南，整合 KiCad 3D 模型視圖引導逐顆上件。 | Step-by-step hand-assembly guide for your board, as one web page with a 3D view. |
| [PCB to Fritzing Part](https://github.com/SteveMayze/KiCad2Fritzing) | `0.4.2` | 10.0+ | `IPC` | 將 KiCad PCB 佈局（封裝、焊盤與板框）匯出為 Fritzing 相容零件資源檔。 | Export KiCad PCB layouts to Fritzing part assets. |
| [pcb2blender](https://github.com/30350n/pcb2blender) | `2.17.1` | 9.0–9.0 | SWIG | 將 KiCad PCB 3D 模型匯出為 `.pcb3d` 並無縫匯入 Blender，快速製作商業級產品渲染圖。 | Export PCB 3D Models from KiCad to Blender |
| [Pinout Generator](https://github.com/CGrassin/kicad-pinout-generator) | `1.2` | 8.0+ | SWIG | 從 PCB 檔案擷取元件腳位定義，匯出為 Markdown、HTML、CSV、純文字或 WireViz 格式文件。 | Generates pinouts of components from a PCB file to various formats |
| [Pinout Image Generator](https://github.com/lou270/pinout-image-generator) | `1.4.0` | 10.0+ | SWIG | KiCad 10 自動腳位圖產生器，擷取焊盤、網路名與網路類別並疊加於頂視渲染圖輸出彩色標註圖。 | Generate an annotated pinout image from the active board. |
| [PNG Export](https://github.com/tobiglaser/KiPNG) | `1.1.0` | 9.0.0+ | `IPC` | 免外部相依套件，直接於 PCB 編輯器依自訂視窗範圍與 DPI 匯出高解析 PNG 圖檔。 | PNG export right from pcbnew with variable viewport and DPI. |
| [SpinRender](https://github.com/alsoknownasfoo/SpinRender) | `0.9.1` | 9.0+ | SWIG | PCB 旋轉動畫渲染外掛，直接從 KiCad 專案製作高質感展示影片、GIF 與圖片序列。 | KiCad plugin for generating animated PCB renders |

### 絲印、標籤、藝術圖案與面板設計 / Silkscreen, Labels, Artwork & Panels (8)

| 名稱 / Name | 版本 / Ver | KiCad | API | 繁體中文說明 | English Description |
|---|---|---|---|---|---|
| [Bulk hide silkscreen designators](https://github.com/ulikoehler/KiCADBulkHideSilkscreenDesignators) | `1.0.0` | 6.0+ | SWIG | 一鍵批次隱藏所有已選取封裝的絲印位號（Reference Designator）。 | Hide all silkscreen reference designators for selected footprints |
| [Dial Scale FrontPanel Footprint Wizard](https://github.com/BatNoize/Dial-Scale-FrontPanel-Footprint-Wizard) | `0.2.0` | 8.00+ | SWIG | 參數化旋鈕刻度與前面板封裝精靈，可自訂開孔、刻度線與標籤配置。 | Customized dial scale frontpanel footprints. |
| [Hide References](https://github.com/joelsa/kicad-hide-references-plugin) | `1.0` | 7.0+ | SWIG | 一鍵切換整張 PCB 所有元件絲印位號的顯示／隱藏狀態。 | A plugin to toggle visibility of all reference designators |
| [KiBuzzard](https://github.com/gregdavill/KiBuzzard) | `1.7.0` | 6.0+ | SWIG | 自訂 TrueType 字型絲印標籤產生器，可快速建立帶底框的反白字體標籤封裝。 | Custom font label generator |
| [Kobee Studio](https://kobee.com.au) | `1.4.1` | 10.0+ | `IPC` | KiCad 10 PCB 美術與標示工作室，支援參數化標籤、圖示、腳位引線標註、排針覆蓋層、QR Code 與條碼。 | Create PCB labels, symbols, component callouts, header overlays, QR Codes, and barcodes inside KiCad |
| [Silk Reference Tools](https://github.com/sijah/kicad-silk-ref-center) | `2.1.0` | 9.0+ | `IPC` | KiCad 9/10 IPC 絲印位號整理工具：單一對話框與單一步驟復原即可批次置中、移動、顯示／隱藏與調整位號字體大小。 | Centers or places, hides/shows, and resizes footprint silkscreen reference designators — one dialog, one undo step. KiCad 9 & 10 (IPC API). |
| [Stretch](https://github.com/JarrettR/Stretch) | `1.3` | 8.0+ | SWIG | KiCad 與 Inkscape 雙向藝術化 PCB 工作流：匯出至 SVG 自由排布元件與造型後再無縫回寫 KiCad。 | KiCad to SVG and then back again |
| [TextPostionSize](https://github.com/HaydenHu/kicad-text-postion-size) | `1.0` | 8.0+ | SWIG | 批次修改文字大小、位置與屬性的 PCB 文字增強編輯工具。 | Set properties such as text size and position in batches. |

### 機械鍵盤、線圈、馬達與專用產生器 / Keyboards, Coils, Motors & Generators (8)

| 名稱 / Name | 版本 / Ver | KiCad | API | 繁體中文說明 | English Description |
|---|---|---|---|---|---|
| [AutoLED](https://github.com/black-ghost-off/AutoLED_kicad_plugin) | `1.0.0` | 7.0–10.99 | SWIG | 依 SVG/PNG/BMP 圖形輪廓自動將 WS2812／SMD LED 排成 2D 陣列，並輸出原理圖、PCB 與燈珠座標對照表。 | Place WS2812 / SMD LEDs as a 2D grid inside a shape from an SVG, PNG or BMP image, with schematic, PCB and LED map export. |
| [Keyboard footprints placer](https://github.com/adamws/kicad-kbplacer) | `0.20` | 6.0+ | SWIG | 機械鍵盤設計專用外掛，可依 KLE（Keyboard Layout Editor）設定自動擺放按鍵、二極體並完成矩陣佈線。 | Plugin for mechanical keyboard design |
| [KiCAD Coil Generator](https://github.com/SK-Electronics-Consulting/kicad-coil-generators) | `1.2.0` | 8.0+ | SWIG | 多款平面 PCB 走線電感（線圈）參數化封裝精靈集合。 | Gereates various types of PCB trace inductors |
| [KiCoil](https://jaseg.de/projects/kicoil) | `0.11.1` | 9.00+ | SWIG | 平面電感與線圈產生器，支援圓形、矩形、扇形與匯入任意 SVG 輪廓的螺旋／環形線圈封裝。 | Planar inductor supporting arbitrary shapes of spiral coils, toroidal coils, and hybrids |
| [KiMesh](https://jaseg.de/projects/kimesh) | `1.1.0` | 7.99+ | SWIG | 安全防篡改網格（Security Mesh）自動產生器，可在指定區域鋪設高密度防物理拆解偵測走線。 | A security mesh generator for KiCad |
| [kimotor](https://github.com/cooked/kimotor) | `0.1.2` | 6.0+ | SWIG | PCB 定子平面馬達參數化設計與自動佈局外掛。 | PCB motor parametric design and layout |
| [PCB Coil Creator](https://github.com/DIaLOGIKa-GmbH/kicad-coil-creator) | `2.1.3` | 8.00+ | SWIG | 單層與多層 PCB 線圈產生器，可調整層數、線寬與圈數並直接放置或存為封裝。 | Creates single- and multilayer PCB coils for direct placement or as a footprint |
| [Space-Filling_Curve](https://github.com/HaydenHu/Space-Filling-Curve) | `1.0` | 8.0+ | SWIG | 空間填充曲線（Hilbert、Moore、Peano 曲線）走線產生器，支援方形、圓形與矩形外框。 | Generate space-filled curves, square, circle, and rectangular outer contours. |

### 專案工作流、檢核、匯入轉換與工具 / Workflow, Verification, Importers & Tools (10)

| 名稱 / Name | 版本 / Ver | KiCad | API | 繁體中文說明 | English Description |
|---|---|---|---|---|---|
| [Breadboard Builder](https://github.com/kerstensrobin/kicad-breadboard) | `1.2.21` | 9.0+ | SWIG | 教學用虛擬麵包板外掛：將原理圖零件擺上虛擬麵包板並依 KiCad 網路表驗證接線正確性。 | Place schematic components on a virtual breadboard and validate wiring against the KiCad netlist. |
| [Eagle Exhumer](https://github.com/z2labs/eagle-exhumer) | `0.9.21` | 10.0+ | SWIG | 一鍵將舊版 Autodesk EAGLE（4.x–9.x `.sch/.brd`）匯入 KiCad 10，含自動修復與對照來源 Gerber 的嚴格品質檢核。 | One-click Eagle (.sch/.brd) to KiCad 10 import with KiCad's own importer, automatic repair and strict QC against the Eagle source and Gerbers. |
| [Git plugin](https://github.com/adamws/kicad-git) | `0.3` | 7.0+ | SWIG | 直接在 KiCad PCB 編輯器視窗內執行 Git 版本控制操作的外掛。 | KiCad plugin for git |
| [HoleFinder](https://github.com/ozzysv/HoleFinder) | `1.1` | 10.0+ | `IPC` | KiCad 10 IPC 鑽孔檢視外掛，可依孔徑或網路分組查詢所有鑽孔焊盤與過孔並快速定位聚焦。 | KiCad 10 IPC plugin for inspecting PCB holes by drill size or net and quickly locating pads and vias. |
| [KiNotes](https://pcbtools.xyz/tools/kinotes) | `1.5.2` | 9.0+ | SWIG | 內嵌於 KiCad 的工程設計筆記外掛，支援自動儲存、智慧元件連結（Smart-Link）與工時追蹤。 | Engineering notes that live inside KiCad — auto-save, Smart-Link, time tracking |
| [KiSidian](https://github.com/Ahmed-mek/KiSidian) | `1.2.0` | 8.0+ | SWIG | 仿 Obsidian 風格的 KiCad 內建 Markdown 雙欄即時預覽專案筆記外掛。 | Obsidian-style notes inside KiCad |
| [Net Class Clearance Matrix (NCCM)](https://github.com/Mage-Control-Systems-Ltd/NCCM) | `0.1.3` | 9.0+ | `IPC` | 網路類別間距矩陣（Net Class Clearance Matrix）圖形介面，方便批次建立不同網路類之間的自訂間距規則。 | Net Class Clearance Matrix. |
| [pcb-action-tools](https://github.com/easyw/kicad-action-tools) | `1.0.7` | 8.0+ | SWIG | 實用 PCB 動作工具組：含孔環檢查、對齊格點、匯出製造座標、跨層搬移圖形與缺失 3D 模型檢查。 | A suite of kicad pcbnew action plugin tools |
| [Schematic Blocks Plug-In](https://github.com/Sajitha-Aldeniya/KiCAD-Schematic-Blocks-Plugin) | `0.1` | 6+ | SWIG | 將常用原理圖電路存成電路區塊（Schematic Blocks），於同專案或跨專案快速重複呼叫。 | Save circuits as blocks and reuse them later in different projects or in the same project. |
| [VelaTrace](https://github.com/F-Blaze/VelaTrace) | `0.1.0` | 10.0+ | `IPC` | KiCad 10 免費離線下單前快速檢查外掛：秒級抓出料號不符、JLCPCB 缺料、LED 忘加限流電阻等常見小錯。 | Check your board for small mistakes before you order it: mismatched part numbers, out-of-stock JLCPCB parts, LEDs with no resistor. Free, offline. |

### 元件庫（符號／封裝／3D） / Component Libraries (18)

| 名稱 / Name | 版本 / Ver | KiCad | API | 繁體中文說明 | English Description |
|---|---|---|---|---|---|
| [4ms Kicad Libraries](https://github.com/4ms/4ms-kicad-lib) | `1.1.0` | 10.0+ | - | 專注於類比與 DSP 音訊電子零件的 KiCad 符號與封裝庫（適用 KiCad 10+）。 | Kicad symbol and footprint libraries, with a focus on components used in analog and DSP audio. |
| [Alternate Kicad Library](https://github.com/DawidCislo/Alternate-KiCad-Library) | `4.0.1` | 8.0+ | - | 強調原理圖與 PCB 可讀性與美觀度的常用元件庫，特別適合創客與個人專案。 | Symbol and Footprint library focused on improving schematic and PCB readability and aesthetics, mainly intended for hobbyist use |
| [CB KiCAD Libraries](https://github.com/circuitbreakersrobotics/CB_KiCAD_Libraries) | `N/A` | - | - | 由 CircuitBreakers Robotics 整理、面向初學者的常用電子元件庫合集。 | User-friendly library package for beginners by CircuitBreakers Robotics |
| [Elektuur Style Symbol Library](https://gitlab.com/franzee/kicad-addons/) | `0.6.4` | 6.0+ | - | 1970–1990 年代歐洲《Elektuur／Elektor》雜誌風格通用符號庫，適合文件繪圖與 SPICE 模擬（KiCad 6+）。 | Generic Elektuur style symbols, primarily intended for circuit diagrams used for documentation and SPICE simulation. |
| [Elektuur Style Symbol Library](https://gitlab.com/mgyger/kicad-addons/) | `0.7.0` | 7.0+ | - | 《Elektuur／Elektor》雜誌風格通用符號庫（KiCad 7+ 更新版），適合技術文件與 SPICE 模擬。 | Generic Elektuur style symbols, primarily intended for circuit diagrams used for documentation and SPICE simulation. |
| [Generic Symbol Library](https://gitlab.com/franzee/kicad-addons/) | `0.6.0` | 6.0+ | - | 相容 IEC/IEEE/ANSI/DIN 等國際標準的通用符號庫，適合 SPICE 模擬與建構基礎符號。 | Generic international symbols, intended as building blocks and for SPICE simulation. |
| [Keyswitch Kicad Library](https://github.com/perigoso/keyswitch-kicad-library) | `2.4` | 5.1+ | - | 機械鍵盤軸體封裝庫，涵蓋 Cherry MX、Alps/Matias、Kailh Choc 等多款定位板與 PCB 軸座封裝。 | Keyboard switch footprint library |
| [KiCad FabLib](https://gitlab.fabcloud.org/pub/libraries/electronics/kicad) | `0.0.3` | 8.0+ | - | 與全球 Fab Lab 官方物料清單（Fab Inventory）相容的 KiCad 元件庫。 | KiCad component library compatible with the Fab Inventory |
| [KiCad Library for Arduino Modules](https://github.com/Alarm-Siren/arduino-kicad-library) | `4.2.0` | 6.0+ | - | Arduino 各系列開發板與模組的 KiCad 符號與封裝庫。 | KiCad Symbol and Footprint Library for Arduino Modules |
| [Kikakuka Footprints](https://github.com/buganini/Kikakuka) | `7.5` | 10.0+ | - | 搭配 Kikakuka 與 FreekiCAD 機構對位流程使用的耦合器、變數與字串樣板封裝庫。 | Footprints used by Kikakuka for couplers, variables, and string templates. |
| [KiKit Library](https://github.com/yaqwsx/KiKit) | `1.6.0` | 7.0+ | - | 搭配 KiKit 拼板自動化使用的標註符號與郵票孔／折斷邊（Tab）封裝庫。 | A footprint and schematic library for KiKit annotations. |
| [KiMesh](https://jaseg.de/projects/kimesh) | `1.1.0` | 7.99+ | - | 搭配 KiMesh 防篡改安全網格產生器使用的專屬封裝庫。 | A security mesh generator for KiCad |
| [Nuova Elettronica Symbols Library](https://github.com/tormyvancool/NuovaElettronica) | `2.2` | 9.0+ | - | 仿義大利經典雜誌《Nuova Elettronica》繪圖風格的原理圖符號庫。 | Symbols collection similar to the one used by the italian magazine: Nuova Elettronica |
| [openinput library](https://github.com/openinput-fw/openinput-kicad-library) | `0.3` | 6.0+ | - | 專為滑鼠光學追蹤感測器、微動開關等輸入裝置零件整理的符號與封裝庫。 | Kicad symbol and footprint library for input device related components. |
| [SiFli Library](https://github.com/OpenSiFli/kicad-libraries) | `1.0.0` | 9.0+ | - | 思澈科技（SiFli）SoC 與無線模組官方符號、封裝與 3D 模型庫。 | This addon contains the Symbols, Footprint, and 3D Models for the SiFli SoC and Modules family. |
| [Simple Libraries](https://github.com/Sajitha-Aldeniya/KiCad-Simple-Libraries) | `0.5` | 7+ | - | 為電子初學者精簡整理的常用基礎電子元件庫。 | User-friendly library package for beginners |
| [SMD Electrónica](https://smdelectronica.com.ar) | `1.0` | 9.0+ | - | 阿根廷 SMD Electrónica 元件商店官方庫，內含已綁定符號、封裝與 VRML/STEP 3D 模型的常用零件。 | Componentes de SMD Electrónica con símbolo, huella y modelo 3D |
| [SparkFun KiCad Libraries](https://github.com/sparkfun/SparkFun-KiCad-Libraries) | `10.0.0` | 7.0+ | - | SparkFun 官方維護的 KiCad 常用零件符號、特色封裝與開源 3D 模型庫。 | SparkFun's Libraries for KiCad |

### 配色主題 / Color Themes (20)

| 名稱 / Name | 版本 / Ver | KiCad | API | 繁體中文說明 | English Description |
|---|---|---|---|---|---|
| [Arcana](https://github.com/lethalbit/arcana-kicad) | `2024.02.25` | 7.0+ | - | 由 @lethalbit 設計的深色高彩度配色主題。 | A dark and vibrant color scheme by @lethalbit |
| [Black-White Theme](https://github.com/pointhi/kicad-color-schemes) | `1.2` | 5.99+ | - | 專為列印與黑白輸出設計的高對比黑白配色主題。 | Designed for printing |
| [dragonmux (Dark)](https://github.com/dragonmux/kicad-dragonmux-theme) | `2025.09.26` | 9.0+ | - | 由 dragonmux 設計的 KiCad 9+ 深色配色主題。 | dragonmux' dark theme |
| [Eagle Dark Theme](https://github.com/pointhi/kicad-color-schemes) | `N/A` | - | - | 受 Autodesk EAGLE CAD 風格啟發的深色配色主題。 | Eagle CAD inspired color theme |
| [Gruvbox](https://github.com/alexanderbrevig/kicad-gruvbox-theme) | `1.1` | 6+ | - | 改編自經典 Gruvbox 暖色調的 KiCad 深色主題。 | A KiCAD adoptation of the Gruvbox theme |
| [Gruvbox Light](https://github.com/hza2002/kicad-gruvbox-light-theme) | `1.0` | 6+ | - | 改編自經典 Gruvbox 暖色調的 KiCad 淺色主題。 | A KiCAD adoptation of the Gruvbox Light theme |
| [Hartia Theme](https://gitlab.com/antto/kicad-themes) | `1.1` | 6.0+ | - | 仿手繪紙筆風格的原理圖配色主題（深墨符號、藍墨導線、紅墨標籤）。 | Schematic theme that mimics Pen and Paper |
| [KiCadMaxColors](https://github.com/maximekahn/KiCadMaxColors) | `1.0.0` | 6.0+ | - | 統一深色背景（#1e1e1e）的配色主題，涵蓋原理圖、PCB 與封裝編輯器。 | Dark theme for Schematic, PCB and Footprint Editor. |
| [Monokai High Contrast](https://github.com/74th/kicad-highcontrast-monokai-theme) | `1.0.1` | 6.00+ | - | 由 @74th 調校的高對比度 Monokai 深色主題。 | high contrast monokai theme arranged by @74th |
| [Nord Theme](https://github.com/pointhi/kicad-color-schemes) | `1.1` | 5.99+ | - | 基於北歐冷色調 Nord 調色盤的深色主題（由 @0xdec 設計）。 | Designed by @0xdec |
| [Nuova Elettronica - Theme](https://github.com/tormyvancool/NuovaElettronica/tree/main/Theme) | `1.0` | 8.0+ | - | 重現義大利經典電子雜誌《Nuova Elettronica》風格的配色主題。 | Theme with the colors of the italian former-magazine Nuova Elettronica |
| [Rosé Pine](https://github.com/alphaom33/kicad-rose-pine-theme) | `1.0` | 6+ | - | 移植自 Rosé Pine 柔和深色調色盤的 KiCad 主題。 | Rosé Pine in Kicad |
| [Skyline](https://github.com/clovergit/kicad-theme-skyline) | `1.0.1` | 7.0+ | - | 受 Altium Circuit Studio 啟發、富有科技感的配色主題。 | A theme that is rich in technology, Inspired by Altium Circuit Studio |
| [Solarized Dark Theme](https://github.com/pointhi/kicad-color-schemes) | `1.2` | 5.99+ | - | 基於 Ethan Schoonover 經典 Solarized 調色盤的深色主題。 | Based on Solarized colorscheme from Ethan Schoonover |
| [Solarized Light Theme](https://github.com/pointhi/kicad-color-schemes) | `1.2` | 5.99+ | - | 基於 Ethan Schoonover 經典 Solarized 調色盤的淺色主題。 | Based on Solarized colorscheme from Ethan Schoonover |
| [Tokyo Night](https://github.com/kevontheweb/tokyo-night-kicad-theme) | `2025.02.05` | 8.0+ | - | 改編自 VS Code Tokyo Night、呈現東京夜景燈光的簡潔深色主題。 | A clean dark theme that celebrates the lights of Downtown Tokyo at night. |
| [Vampire](https://github.com/2231puppy/kicad-vampire) | `0.1` | 7.0+ | - | 分支自 Dracula 的暗紫色搭配粉紅高亮配色主題。 | Purple KiCad theme. Forked from Dracula, it's dark. Try it out today! |
| [wDark Theme](https://github.com/pointhi/kicad-color-schemes) | `1.0` | 5.99+ | - | 由 wykys 設計、受 One Dark 啟發的深色主題。 | Designed by wykys, Inspired by One Dark |
| [Witch Hazel](https://github.com/theacodes/witchhazel) | `2022.11.18` | 6.0+ | - | 由 @theacodes 設計的深色柔和調色盤主題。 | Dark theme designed by @theacodes |
| [wLight Theme](https://github.com/pointhi/kicad-color-schemes) | `1.1` | 5.99+ | - | 由 wykys 設計、受 Altium 風格啟發的淺色主題。 | Designed by wykys, Inspired by Altium |
