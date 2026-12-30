# KiCad 官方套件與外掛完整中文說明文件（PCM 全收錄指南）

> **資料來源與同步基準**  
> - **套件清單與提交庫（Metadata）**：[gitlab.com/kicad/addons/metadata](https://gitlab.com/kicad/addons/metadata/-/tree/main/packages)（共 **176** 個套件目錄，所有申請上架官方 PCM 的套件皆於此提交審核）  
> - **官方套件庫來源（Repository）**：[gitlab.com/kicad/addons/repository](https://gitlab.com/kicad/addons/repository)（由排程 CI 自動自 Metadata 抓取建置；基準更新時間：`2026-12-28 11:02:07 UTC`，共 **175** 個已發佈套件 + **1** 個新合併待排程同步套件）

---

## 目錄

1. [官方 PCM 套件生態架構與統計總覽](#一官方-pcm-套件生態架構與統計總覽)
   - [Metadata 與 Repository 運作機制](#1-metadata-與-repository-運作機制)
   - [外掛執行架構說明：SWIG 與新一代 IPC API](#2-外掛執行架構說明swig-與新一代-ipc-api)
   - [收錄套件數量統計與狀態說明](#3-收錄套件數量統計與狀態說明)
   - [工程師必裝熱門套件速查表（Top Picks）](#4-工程師必裝熱門套件速查表top-picks)
2. [第一部分：功能外掛（Plugins，共 137 款）](#二第一部分功能外掛plugins共-137-款)
   - [1.1 PCB 打板製造、報價下單與生產檔匯出（24 款）](#11-pcb-打板製造報價下單與生產檔匯出24-款)
   - [1.2 CNC 雕刻、雷射製板與 DIY 打樣（3 款）](#12-cnc-雕刻雷射製板與-diy-打樣3-款)
   - [1.3 BOM 物料清單、座標檔、零件採購與組裝輔助（7 款）](#13-bom-物料清單座標檔零件採購與組裝輔助7-款)
   - [1.4 DFM 可製造性分析、DRC 規則與投板前檢查（7 款）](#14-dfm-可製造性分析drc-規則與投板前檢查7-款)
   - [1.5 自動佈線（Autorouter）、扇出（Fanout）與走線編修（13 款）](#15-自動佈線autorouter扇出fanout與走線編修13-款)
   - [1.6 過孔縫合（Via Stitching）、屏蔽柵欄與銅箔電源層處理（10 款）](#16-過孔縫合via-stitching屏蔽柵欄與銅箔電源層處理10-款)
   - [1.7 元件擺放、階層式模組複用與陣列佈局（13 款）](#17-元件擺放階層式模組複用與陣列佈局13-款)
   - [1.8 機械鍵盤、LED 陣列、線圈馬達與特殊硬體生成（10 款）](#18-機械鍵盤led-陣列線圈馬達與特殊硬體生成10-款)
   - [1.9 電路模擬、訊號／電源完整性（SI/PI）、阻抗與射頻天線（13 款）](#19-電路模擬訊號電源完整性sipi阻抗與射頻天線13-款)
   - [1.10 絲印文字編修、標籤藝術、腳位圖與工程文件匯出（14 款）](#110-絲印文字編修標籤藝術腳位圖與工程文件匯出14-款)
   - [1.11 3D 渲染、影像動畫匯出與跨軟體美術協作（7 款）](#111-3d-渲染影像動畫匯出與跨軟體美術協作7-款)
   - [1.12 外部 EDA 專案遷移、第三方元件庫匯入與專案本地化（7 款）](#112-外部-eda-專案遷移第三方元件庫匯入與專案本地化7-款)
   - [1.13 AI 智慧設計助手、版本控制與綜合工具箱（9 款）](#113-ai-智慧設計助手版本控制與綜合工具箱9-款)
3. [第二部分：元件庫（Libraries，共 19 款）](#三第二部分元件庫libraries共-19-款)
4. [第三部分：配色主題（Color Themes，共 20 款）](#四第三部分配色主題color-themes共-20-款)
5. [附錄：PCM 安裝設定指南、常見注意事項與上架流程](#五附錄pcm-安裝設定指南常見注意事項與上架流程)

---

## 一、官方 PCM 套件生態架構與統計總覽

### 1. Metadata 與 Repository 運作機制

KiCad 自 6.0 版起內建 **外掛與內容管理員（Plugin and Content Manager，簡稱 PCM）**，將社群開發的**功能外掛（Plugins）**、**符號／封裝／3D 元件庫（Libraries）**與**配色主題（Color Themes）**納入統一的官方套件生態系。其背後由兩個 GitLab 專案協同運作：

```mermaid
flowchart LR
    A["套件開發者<br/>打包 ZIP 並上傳至 GitHub/GitLab Releases"] -->|"提交 Merge Request<br/>(metadata.json + icon.png)"| B["提交與審核庫<br/>gitlab.com/kicad/addons/metadata"]
    B -->|"CI 自動驗證 Schema / SHA256<br/>與官方團隊人工審核合併"| C["每日排程 CI 自動建置<br/>gitlab.com/kicad/addons/repository"]
    C -->|"產生 packages.json<br/>與 resources.zip"| D["KiCad 內建 PCM 管理員<br/>repository.kicad.org 一鍵安裝更新"]
```

- **Metadata 庫（`kicad/addons/metadata`）**：存放每個套件的原始 `metadata.json`（記錄名稱、識別碼、授權、相容版本、下載網址與 SHA-256 雜湊值）與圖示 `icon.png`。**開發者欲新增或更新版本皆須在此提交 Merge Request**，合併後通常需等待至多約一天由排程工作同步至公開套件庫。

- **Repository 庫（`kicad/addons/repository`）**：**不接受直接提交 MR**，完全由排程 CI 自動從 `metadata` 彙整產生供 KiCad 讀取的索引檔（同時維護 Schema v1 的 `packages-v1.json` 與 Schema v2 支援 IPC 外掛的 `packages.json`）與圖示壓縮包 `resources.zip`。

### 2. 外掛執行架構說明：`SWIG` 與新一代 `IPC` API

| 架構標示 | 適用 KiCad 版本 | 運作原理與啟用注意事項 |
| :--- | :--- | :--- |
| **`SWIG`** | KiCad 6.0 ～ 10.0 | 傳統內嵌式 Python Action Plugin（`pcbnew` SWIG 綁定），主要運作於 PCB 編輯器內，安裝後無須額外開啟 API 即可直接於工具列點擊執行。官方已規劃在未來主版本逐步淘汰舊式 SWIG 介面。 |
| **`IPC`** | **KiCad 9.0 / 10.0+** | 新一代跨程序 **IPC API** 架構，穩定性更高且能跨原理圖與 PCB 編輯器雙向通訊。**使用前必須先在 KiCad 主選單開啟：`偏好設定（Preferences） > 外掛（Plugins） > 勾選「啟用 KiCad API（Enable KiCad API）」`**。 |
| **`IPC` / `SWIG`** | KiCad 6.0 ～ 10.0+ | 套件同時針對新舊版 KiCad 提供雙版本建置包，PCM 會依據您目前執行的 KiCad 版本自動挑選對應架構安裝。 |

### 3. 收錄套件數量統計與狀態說明

本文件完整收錄官方兩大庫中**全部 176 款套件（零遺漏，附 164 張官方圖示）**，分類統計如下：

| 套件類型（`type`） | `repository` 已發佈數 | `metadata` 待同步數 | 合計總數 | 備註說明 |
| :--- | :---: | :---: | :---: | :--- |
| **功能外掛（`plugin`）** | 136 | 1 | **137** | 含 **39** 款支援新一代 `IPC` API、**39** 款 KiCad 10+ 外掛 |
| **元件庫（`library`）** | 19 | 0 | **19** | 涵蓋符號、封裝與 3D 模型庫 |
| **配色主題（`colortheme`）** | 20 | 0 | **20** | 涵蓋深色主題與淺色／手繪／印刷主題 |
| **總計** | **175** | **1** | **176** | 本地完整保存 **164** 張官方圖示（其餘 12 款上游作者未提供圖示） |

### 4. 工程師必裝熱門套件速查表（Top Picks）

| 核心應用場景 | 首選推薦套件 | 一句話亮點 |
| :--- | :--- | :--- |
| **手工焊接與打樣對照** | **Interactive Html Bom** / **PCB Assembly Guide** | 互動式網頁高亮對照 BOM 與板面位置，或以 3D 步進引導焊接極性 |
| **嘉立創（JLCPCB）打板／SMT** | **Fabrication Toolkit** / **Gerber Zipper 2** | 一鍵產出符合板廠規範的 Gerber、鑽孔、BOM 與自動角度校正的 CPL 座標檔 |
| **自動拼板與生產自動化** | **KiKit**（搭配 **KiKit Library**） / **Export All** | 支援異形板郵票孔、V-Cut、工藝邊拼板與全套文件一鍵輸出 |
| **組裝圖與技術文件 PDF** | **Board2Pdf** / **Pinout Image Generator** | 自訂圖層與配色的多頁組裝 PDF，以及開發板彩色腳位圖自動繪製 |
| **多通道重複電路佈局** | **Replicate Layout** / **Layout Clone** | 完成一組子電路佈局走線後，一鍵同步複製到其餘所有相同通道 |
| **自動佈線與 BGA/QFP 扇出** | **Freerouting** / **KiCad Routing Tools** / **Fanout Tool** | 經典自動佈線、Rust 10 倍速差分對 A* 佈線與高密度 IC 一鍵扇出 |
| **過孔縫合與射頻屏蔽** | **Via Stitching** / **ViaFence** / **kicad-splitplane** | 接地銅區網格縫合過孔、走線兩側屏蔽過孔護欄與內層多電源平面自動分割 |
| **阻抗計算與 SI/PI 電磁模擬** | **Z0 Field Solver** / **KiPI** / **Z2Labs EMS** | 本地 2D 場求解器算阻抗線寬、3D 直流壓降／PDN 分析與 openEMS 全波模擬 |
| **第三方零件匯入與專案打包** | **impart GUI for KiCad** / **Localize Dependencies** | 一鍵匯入 SnapEDA / UltraLibrarian / 立創零件，並將外部庫本地化隨專案攜帶 |
| **投板前防呆與 DFM 檢查** | **HQ DFM** / **Impedora Board check** / **KiCad Preflight** | 檢查製程最小間距風險、回流路徑不連續、圖板不一致與 BOM 缺漏 |
| **3D 產品渲染與動畫展示** | **pcb2blender** / **KiPng** / **SpinRender** | 匯出至 Blender 製作商業級寫實渲染，或直接輸出 4K 光追圖與 360° 旋轉動畫 |
| **AI 輔助硬體設計** | **Copperpour** / **KiCad Pilot (AI Chat)** | 透過 MCP 協定或內嵌側邊欄讓 Claude / Codex / Antigravity 協助繪圖與審查 |

---

## 二、第一部分：功能外掛（Plugins，共 137 款）

> **閱讀提示**：點擊「套件名稱」可直接前往該開源專案首頁／說明文件；標示為 `IPC` 架構的外掛需在 KiCad 9.0 / 10.0 的 `偏好設定 > 外掛` 中啟用 **KiCad API**。

### 1.1 PCB 打板製造、報價下單與生產檔匯出（24 款）

涵蓋嘉立創（JLCPCB）、PCBWay、AISLER、華秋／NextPCB、Eurocircuits 等板廠一鍵匯出下單工具，以及自動拼板（KiKit）、多廠 Gerber 打包與 3D 列印鋼網工具。

| # | 圖示 | 套件名稱與識別碼（Identifier） | 作者／團隊 | 最新版本 | 最低 KiCad | 架構 | 授權 | 中文功能詳解與適用場景 |
| :---: | :---: | :--- | :--- | :---: | :---: | :---: | :---: | :--- |
| 1 | ![Fabrication Toolkit](icons/com.github.bennymeg.JLC-Plugin-for-KiCad.png) | **[Fabrication Toolkit](https://github.com/bennymeg/JLC-Plugin-for-KiCad)**<br>`com.github.bennymeg.JLC-Plugin-for-KiCad` | Benny Megidish | `5.3.0` | ≥ 6.00 | `SWIG` | Apache-2.0 | 嘉立創（JLCPCB）第三方熱門製造工具箱：一鍵匯出符合嘉立創規範的 Gerber、鑽孔檔、BOM 物料表與 SMT 貼片座標檔（CPL），並支援自動／手動補正元件旋轉角度偏移。 |
| 2 | ![KiKit](icons/com.github.yaqwsx.kikit.png) | **[KiKit](https://github.com/yaqwsx/KiKit)**<br>`com.github.yaqwsx.kikit` | Jan Mrázek | `1.6.0` | ≥ 7.0 | `SWIG` | MIT | 極具代表性的 KiCad 自動化與拼板神器：支援規則與異形板自動拼板（V-Cut、郵票孔、工藝邊）、依各大板廠預設值自動匯出製造檔、多板專案管理與展示頁生成（搭配 CLI 與外掛介面）。 |
| 3 | ![Export All](icons/com.github.BPS-Corp.export-all.png) | **[Export All](https://github.com/BPS-Corp/kicad-export-all)**<br>`com.github.BPS-Corp.export-all` | BP_Schutte and Claude | `0.1.2` | ≥ 10.0 | `SWIG` | GPL-3.0 | 全自動一鍵總匯出工具：點擊一次即可自動更新發佈日期，並同步產出原理圖 PDF、PCB 多視角 PDF（整合 Board2Pdf）、互動式 iBOM、STEP 3D 模型、3D 渲染圖與 KiKit JLCPCB 生產包。 |
| 4 | ![Gerber Zipper 2](icons/com.github.g200kg.kicad-gerberzipper2.png) | **[Gerber Zipper 2](https://github.com/g200kg/kicad-gerberzipper2)**<br>`com.github.g200kg.kicad-gerberzipper2` | g200kg | `2.0.7` | ≥ 9.0 | `IPC` | MIT | 輕量實用的生產打包工具（IPC 架構）：支援針對不同板廠預設規則，一鍵產出 Gerber、鑽孔 ZIP 壓縮包、BOM 與 POS 貼片座標檔。 |
| 5 | ![gerber to order](icons/com.github.asukiaaa.gerber-to-order.png) | **[gerber to order](https://github.com/asukiaaa/gerber_to_order)**<br>`com.github.asukiaaa.gerber-to-order` | Asuki Kono | `1.0.12` | ≥ 7.0 | `SWIG` | MIT | 多板廠 Gerber 打包器：一鍵依常見 PCB 打樣服務商（如 Elecrow、Seeed/FusionPCB、PCBWay、JLCPCB 等）的檔名規範產生專屬 Gerber 壓縮檔。 |
| 6 | ![PCBWay Fabrication Toolkit](icons/com.github.pcbway.PCBWay-Fabrication-Toolkit-for-KiCad.png) | **[PCBWay Fabrication Toolkit](https://github.com/pcbway/PCBWay-Fabrication-Toolkit-for-KiCad)**<br>`com.github.pcbway.PCBWay-Fabrication-Toolkit-for-KiCad` | PCBWay.com | `1.0.5` | ≥ 6.00 | `SWIG` | MIT | PCBWay 本地生產檔案工具箱：一鍵在本地匯出符合 PCBWay 製造與 SMT 規範的 Gerber、IPC 網表、完整 BOM 與貼片座標（Pick and Place）壓縮檔。 |
| 7 | ![PCBWay Plug-in for KiCad](icons/com.github.pcbway.PCBWay-Plug-in-for-Kicad.png) | **[PCBWay Plug-in for KiCad](https://github.com/pcbway/PCBWay-Plug-in-for-Kicad)**<br>`com.github.pcbway.PCBWay-Plug-in-for-Kicad` | PCBWay.com | `1.0.5` | ≥ 6.00 | `SWIG` | MIT | PCBWay 一鍵下單外掛：自動匯出 Gerber、IPC 網表、BOM 與座標檔並直接上傳至 PCBWay 網站進行打樣與組裝報價。 |
| 8 | ![AISLER Push for KiCad](icons/com.github.aislerhq.PushForKiCad.png) | **[AISLER Push for KiCad](https://github.com/aislerhq/PushForKiCad)**<br>`com.github.aislerhq.PushForKiCad` | AISLER B.V. | `0.2.5` | ≥ 9.00 | `SWIG` | MIT | 歐洲板廠 AISLER 官方直連外掛：一鍵將專案的 Gerber、IPC 網表與物料資訊推送至 AISLER 進行快速打樣與組裝。 |
| 9 | ![HQ PCB](icons/com.github.Huaqiu-Electronics.kicad-hqpcb-plugin.png) | **[HQ PCB](https://github.com/Huaqiu-Electronics/kicad-hqpcb-plugin.git)**<br>`com.github.Huaqiu-Electronics.kicad-hqpcb-plugin` | Huaqiu | `2.0.14` | ≥ 7.0 | `SWIG` | MIT | 華秋電路（HQ PCB）官方外掛：從 PCB 編輯器自動擷取板層與尺寸參數，在 KiCad 內即時詢價並一鍵匯出 Gerber、IPC 網表、BOM 與座標檔下單。 |
| 10 | ![NextPCB](icons/com.github.Huaqiu-Electronics.kicad-nextpcb-plugin.png) | **[NextPCB](https://github.com/Huaqiu-Electronics/kicad-nextpcb-plugin.git)**<br>`com.github.Huaqiu-Electronics.kicad-nextpcb-plugin` | Huaqiu | `2.0.17` | ≥ 7.0 | `SWIG` | MIT | NextPCB（華秋海外品牌）一鍵報價與下單外掛：自動擷取板材參數、在 KiCad 內即時報價，並匯出 Gerber、IPC 網表、BOM 與貼片檔送出打樣。 |
| 11 | ![AIVON Production Toolkit](icons/com.github.aivon-pcba.Aivon-Fabrication-Toolkit-for-KiCad.png) | **[AIVON Production Toolkit](https://github.com/Aivon-PCBA/Aivon-Fabrication-Toolkit-for-KiCad)**<br>`com.github.aivon-pcba.Aivon-Fabrication-Toolkit-for-KiCad` | Aivon.com | `1.0.0` | ≥ 6.00 | `SWIG` | MIT | AIVON 本地生產工具箱：一鍵將 Gerber、IPC 網表、BOM 與貼片座標檔打包儲存於本地資料夾，免除手動匯出缺漏風險。 |
| 12 | ![AIVON Plug-in for KiCad](icons/com.github.aivon-pcba.aivon-plug-in-for-kicad.png) | **[AIVON Plug-in for KiCad](https://github.com/Aivon-PCBA/Aivon-Plug-in-for-Kicad)**<br>`com.github.aivon-pcba.aivon-plug-in-for-kicad` | AIVON.COM | `1.0.0` | ≥ 6.00 | `SWIG` | MIT | AIVON 線上下單外掛：自動匯出 PCB 製造與 PCBA 組裝所需完整生產資料，一鍵傳送至 AIVON 線上快速報價。 |
| 13 | *(無圖示)* | **[LionCircuits Fabrication Export](https://github.com/Murali8051/Lioncircuits-PCB-Toolkit)**<br>`com.github.Murali8051.Lioncircuits-PCB-Toolkit` | LionCircuits | `1.0.0` | ≥ 7.0 | `SWIG` | MIT | LionCircuits 製造匯出工具：一鍵產出符合 LionCircuits 命名規範的 Gerber、Excellon 鑽孔檔、組裝／採購雙版本 BOM、CPL 座標檔、IPC-D-356 測試網表與互動式 HTML BOM。 |
| 14 | ![Sierra Quote Plugin](icons/sierra.kicad.order.png) | **[Sierra Quote Plugin](https://www.protoexpress.com/kicad-quote-plugin/)**<br>`sierra.kicad.order` | Sierra Circuits | `4.6` | ≥ 6.0.0 | `SWIG` | GPL-3.0 | 美國板廠 Sierra Circuits 即時報價外掛：無須離開 KiCad 或手動轉出檔案，直接於編輯器內取得即時報價並下單。 |
| 15 | ![SparkFun KiCad CAMmer](icons/com.github.sparkfun.SparkFunKiCadCAMmer.png) | **[SparkFun KiCad CAMmer](https://github.com/sparkfun/SparkFun_KiCad_CAMmer)**<br>`com.github.sparkfun.SparkFunKiCadCAMmer` | SparkFun | `1.2.2` | ≥ 7.0 | `SWIG` | MIT | SparkFun 出品的極簡 CAM 匯出工具：一鍵產生 PCB 的 Gerber 與鑽孔檔並自動打包為 ZIP。 |
| 16 | ![SparkFun KiCad Panelizer](icons/com.github.sparkfun.SparkFunKiCadPanelizer.png) | **[SparkFun KiCad Panelizer](https://github.com/sparkfun/SparkFun_KiCad_Panelizer)**<br>`com.github.sparkfun.SparkFunKiCadPanelizer` | SparkFun | `1.4.3` | ≥ 7.0 | `SWIG` | MIT | SparkFun 出品的簡易拼板工具：快速將單片矩形 PCB 複製拼接成帶有 V-Score（V-Cut）分割線的多連板。 |
| 17 | ![eC-registration panel & stencil](icons/com.gitlab.open-hardware-designs.kicad-ec-registration.png) | **[eC-registration panel & stencil](https://gitlab.com/Open-Hardware-Designs/kicad-ec-registration)**<br>`com.gitlab.open-hardware-designs.kicad-ec-registration` | Open Hardware Designs | `1.3.1` | ≥ 8.0 | `SWIG` | MIT | Eurocircuits 對位框與鋼網產生器：自動沿真實板框外圍建立可折斷工藝框，加入符合 Eurocircuits `eC-registration` 標準的 Ø3 mm 定位孔與 `eC-stencil` Ø5 mm 鋼網定位輪廓。 |
| 18 | ![Stenchill](icons/com.stenchill.kicad.png) | **[Stenchill](https://www.stenchill.com)**<br>`com.stenchill.kicad` | Thomas COTTARD | `26.8.1` | ≥ 8.0 | `SWIG` | MIT | 3D 列印錫膏鋼網產生器：一鍵匯出助焊膏層（Paste）與板框，支援設定鋼網厚度、焊盤內縮補償與定位卡肩，透過 stenchill.com 產出可直接 3D 列印的 STL 與 3MF 鋼網模型。 |
| 19 | ![gerber2png Plug-in for KiCad](icons/com.github.fablabkerala.gerber2png-plugin-for-kicad.png) | **[gerber2png Plug-in for KiCad](https://github.com/fablabkerala/Gerber2Png-Plug-in-for-Kicad)**<br>`com.github.fablabkerala.gerber2png-plugin-for-kicad` | gerber2png | `1.1.0` | ≥ 6.00 | `SWIG` | MIT | 匯出 Gerber 與鑽孔檔（可選 IPC-356 網表、BOM 與座標檔），並一鍵開啟 Gerber2Png 網頁應用程式進行視覺預覽與影像輸出。 |
| 20 | ![NextPCB Plug-in for KiCad](icons/com.gitlab.nextpcbofficial.NextPCB-Plug-in-for-Kicad.png) | **[NextPCB Plug-in for KiCad](https://gitlab.com/nextpcbofficial/NextPCB-Plug-in-for-Kicad)**<br>`com.gitlab.nextpcbofficial.NextPCB-Plug-in-for-Kicad` | NextPCB.com | 無可用版本 | — | — | MIT | NextPCB 舊版一鍵下單外掛（目前官方庫內無活躍發佈版本，建議改用 `NextPCB` 外掛）。 |
| 21 | ![NextPCB JP Kicad用プラグイン](icons/com.gitlab.nextpcbofficial.NextPCB-JP-Plug-in-for-Kicad.png) | **[NextPCB JP Kicad用プラグイン](https://gitlab.com/nextpcbofficial/NextPCB-JP-Plug-in-for-Kicad)**<br>`com.gitlab.nextpcbofficial.NextPCB-JP-Plug-in-for-Kicad` | jp.nextpcb.com | 無可用版本 | — | — | MIT | NextPCB 日本站專用下單外掛，支援一鍵匯出製造與 SMT 檔案上傳購物車（目前官方庫內無活躍發佈版本）。 |
| 22 | ![PCBGOGO Plug-in for KiCad](icons/com.github.pcbgogo.PCBGOGO-Plug-in-for-Kicad.png) | **[PCBGOGO Plug-in for KiCad](https://github.com/pcbgogodev/PCBGOGO-Plug-in-for-Kicad)**<br>`com.github.pcbgogo.PCBGOGO-Plug-in-for-Kicad` | PCBGOGO.com | 無可用版本 | — | — | MIT | PCBGOGO 一鍵打樣與 SMT 組裝下單外掛（目前官方庫內無活躍發佈版本）。 |
| 23 | ![KiCad用PCBGOGOプラグイ](icons/com.github.pcbgogo.PCBGOGO-JP-Plug-in-for-Kicad.png) | **[KiCad用PCBGOGOプラグイ](https://github.com/pcbgogodev/PCBGOGO-JP-Plug-in-for-Kicad)**<br>`com.github.pcbgogo.PCBGOGO-JP-Plug-in-for-Kicad` | PCBGOGO.jp | 無可用版本 | — | — | MIT | PCBGOGO 日本站專用一鍵上傳與即時報價外掛（目前官方庫內無活躍發佈版本）。 |
| 24 | ![Ingot](icons/com.github.krishnawa.ingot.png) | **[Ingot](https://github.com/Krishnawa/FORGE/tree/main/ingot)**<br>`com.github.krishnawa.ingot` | Krishnawa | `1.4.0` | ≥ 9.0 | `IPC` | MIT | 全自動版本化生產發佈工具（Ingot）：一鍵儲存並建立含版號、日期與 Git 版本的完整發佈資料夾，產出 Gerber/鑽孔 ZIP、分組/JLCPCB/互動式 BOM、貼片座標、網表、IPC-2581/ODB++、STEP、3D 渲染、ERC/DRC 報告與附封面／層疊表／鑽孔表的專業原理圖與組裝製造 PDF。 |

### 1.2 CNC 雕刻、雷射製板與 DIY 打樣（3 款）

直接由 KiCad 輸出 G-code 或控制雷射／CNC 雕刻機在實驗室與居家環境快速自製單雙面電路板。

| # | 圖示 | 套件名稱與識別碼（Identifier） | 作者／團隊 | 最新版本 | 最低 KiCad | 架構 | 授權 | 中文功能詳解與適用場景 |
| :---: | :---: | :--- | :--- | :---: | :---: | :---: | :---: | :--- |
| 1 | ![DPS Engraver](icons/com.github.volodask.dps-engraver.png) | **[DPS Engraver](https://github.com/VolodaSk/dps-engraver)**<br>`com.github.volodask.dps-engraver` | Vladimír Zibura | `1.85` | ≥ 9.0 | `SWIG` | GPL-3.0 | 居家自製 PCB 全流程工具：直接從 KiCad 驅動二極體雷射機（GRBL，燒除保護漆隔離線路與開綠漆）或 CNC 雕刻機（FluidNC，V 刀隔離銑削、鑽孔標記與帶連接橋板框切割），支援雙面板定位精靈與 Z 軸探針。 |
| 2 | *(無圖示)* | **[Kicad2Gcode](https://github.com/andresarmento/kicad2gcode)**<br>`com.github.andresarmento.kicad2gcode` | André Sarmento | `1.0.0` | ≥ 6.0 | `SWIG` | MIT | 免轉 Gerber 的 GRBL 1.1 G-code 產生器：提供雙按鈕直接將板框（Edge.Cuts）轉為多刀深與帶保留橋的銑削路徑，並將通孔焊盤以最近鄰路徑最佳化轉為鑽孔 G-code。 |
| 3 | ![Set Hole Diameter](icons/com.github.seigedigital.setholediameterpluginforkicad.png) | **[Set Hole Diameter](https://github.com/seigedigital/setholediameterpluginforkicad)**<br>`com.github.seigedigital.setholediameterpluginforkicad` | Leander Seige (seige.digital GbR) | `1.0.3` | ≥ 8.0 | `SWIG` | GPL | 批次統一焊盤鑽孔孔徑工具：將全板所有通孔焊盤的孔徑一鍵設為固定值（預設 0.8 mm），專為手工蝕刻與手鑽 PCB 避免蝕刻中心點過大而偏鑽所設計。 |

### 1.3 BOM 物料清單、座標檔、零件採購與組裝輔助（7 款）

針對打樣手工焊接、SMT 貼片座標、多組裝變體（Variants）與元器件供應鏈搜尋管理。

| # | 圖示 | 套件名稱與識別碼（Identifier） | 作者／團隊 | 最新版本 | 最低 KiCad | 架構 | 授權 | 中文功能詳解與適用場景 |
| :---: | :---: | :--- | :--- | :---: | :---: | :---: | :---: | :--- |
| 1 | ![Interactive Html Bom](icons/org.openscopeproject.InteractiveHtmlBom.png) | **[Interactive Html Bom](https://openscopeproject.org/InteractiveHtmlBomDemo/)**<br>`org.openscopeproject.InteractiveHtmlBom` | qu1ck | `2.13.0` | ≥ 6.0 | `SWIG` | MIT | KiCad 社群最受歡迎的互動式 HTML BOM（iBOM）外掛：產生單一離線網頁，可雙向高亮對照物料清單與 PCB 正反面元件位置、搜尋篩選並勾選焊接進度，是手工焊接與打樣除錯必備工具。 |
| 2 | ![PCB Assembly Guide](icons/com.github.vpkrishnakumar.pcb-assembly-guide.png) | **[PCB Assembly Guide](https://github.com/vpkrishnakumar/pcb-assembly-guide)**<br>`com.github.vpkrishnakumar.pcb-assembly-guide` | vpkrishnakumar | `1.1.0` *(測試版)* | ≥ 8.0 | `SWIG` | MIT | 3D 步進式手工焊接導覽產生器：匯出單一 HTML 網頁，以 KiCad 原生 3D 模型逐步引導每次焊接一個零件，自動放大顯示數值與封裝，並以紅點醒目標示二極體陰極、正極與第 1 腳極性。 |
| 3 | ![KiVar](icons/de.markh.kivar.png) | **[KiVar](https://github.com/markh-de/KiVar/blob/main/README.md)**<br>`de.markh.kivar` | Mark Hämmerling | `0.5.6` | ≥ 8.0 | `SWIG` | MIT | 多維度 PCBA 組裝變體（Assembly Variants）管理工具：依據元件欄位定義的變體規則，一鍵切換不同出貨版本的元件數值、自訂欄位、DNP（不貼件）屬性、錫膏開孔與個別 3D 模型顯示狀態。 |
| 4 | ![Component Position Exporter](icons/vn.thanhduongvs.component-position.png) | **[Component Position Exporter](https://github.com/thanhduongvs/kicad-component-position)**<br>`vn.thanhduongvs.component-position` | Thanh Duong | `1.0.1` | ≥ 10.0 | `IPC` | MIT | 元件貼片座標（CSV）匯出工具（IPC 架構）：支援不貼件（DNP）過濾與自然序號排序（Natural Sorting），產出整潔標準的 SMT 座標檔。 |
| 5 | ![Component Search](icons/com.github.Huaqiu-Electronics.kicad-hqsearch-plugin.png) | **[Component Search](https://github.com/Huaqiu-Electronics/kicad-hqsearch-plugin.git)**<br>`com.github.Huaqiu-Electronics.kicad-hqsearch-plugin` | Huaqiu | `1.0.3` | ≥ 8.0 | `SWIG` | MIT | 華秋電子零件搜尋引擎：在 KiCad 內一鍵依製造商料號（MPN）或多維度參數查詢即時庫存、價格與供應鏈交期資訊。 |
| 6 | *(無圖示)* | **[traces](https://github.com/usetraces/traces)**<br>`com.github.usetraces.traces` | traces | `2.0.0` *(測試版)* | ≥ 10.0 | `SWIG` | MIT | 元件選型採購與語意網表檢查整合工具：支援從 JLCPCB/LCSC、Digi-Key、Mouser 搜尋零件、批次編輯原理圖屬性、查閱規格書、匯入符號封裝並執行語意級網表檢查（需搭配本地 traces server）。 |
| 7 | ![KiComLib Client](icons/com.github.heronitec-solutions.kicomlib.png) | **[KiComLib Client](https://github.com/heronitec-solutions/kicomlib)**<br>`com.github.heronitec-solutions.kicomlib` | Heronitec Solutions GmbH | `2.0.1` | ≥ 10.0 | `SWIG` | GPL-3.0 | KiComLib 企業零件資料管理客戶端：結合 KiCad HTTP Library 功能與網頁元件管理介面，集中維護製造商料號與代理商訂購編號（需搭配 KiComLibServer 實例）。 |

### 1.4 DFM 可製造性分析、DRC 規則與投板前檢查（7 款）

在送廠打板前自動攔截製程風險、原理圖／PCB 不一致、常見電路防呆錯誤與高壓／複雜網路間距規則。

| # | 圖示 | 套件名稱與識別碼（Identifier） | 作者／團隊 | 最新版本 | 最低 KiCad | 架構 | 授權 | 中文功能詳解與適用場景 |
| :---: | :---: | :--- | :--- | :---: | :---: | :---: | :---: | :--- |
| 1 | ![HQ DFM](icons/com.github.Huaqiu-Electronics.kicad-hqdfm-plugin.png) | **[HQ DFM](https://github.com/Huaqiu-Electronics/kicad-hqdfm-plugin.git)**<br>`com.github.Huaqiu-Electronics.kicad-hqdfm-plugin` | Huaqiu | `3.0.0` | ≥ 9.0 | `SWIG` | MIT | 華秋 HQ DFM 一鍵可製造性風險分析：在 KiCad 內檢查超過 10 類常見製造隱患，包含最小線距、焊盤間距、斷頭線、網格鋪銅、孔徑、孔到板邊距離等製程風險。 |
| 2 | ![Impedora Board check](icons/com.impedora.board-check.png) | **[Impedora Board check](https://impedora.com/board-check/)**<br>`com.impedora.board-check` | Impedora | `1.4.2` | ≥ 7.0 | `SWIG` | GPL-3.0 | 離線高階板級檢查工具（補強原生 DRC 盲區）：在編輯器旁即時離線檢查未存檔設計的走線阻抗、回流路徑不連續、過孔殘段（Via Stubs）與常見首版硬體失誤，資料不外傳。 |
| 3 | ![KiCad Preflight](icons/com.github.RakTikoo.kicad-preflight.png) | **[KiCad Preflight](https://github.com/RakTikoo/kicad-preflight)**<br>`com.github.RakTikoo.kicad-preflight` | RakTikoo | `0.7.2` *(測試版)* | ≥ 7.0 | `SWIG` | MIT | 投板前飛行檢查（Pre-flight Check）：全面比對原理圖與 PCB 一致性（漏放或封裝不符、重複位號、游離零件）、BOM 合理性（缺料號、數量不符、DNP 錯誤）與離線零件採購風險標記。 |
| 4 | ![prefab-gate](icons/com.github.danielboston38.prefab-gate.png) | **[prefab-gate](https://github.com/danielboston38/prefab-gate)**<br>`com.github.danielboston38.prefab-gate` | Mark Dymek | `0.2.0` | ≥ 8.0 | `SWIG` | MIT | 投板守門員（Pre-fab Gate）：在專案副本上自動重新灌銅並執行 `kicad-cli` DRC 與原理圖一致性比對，將問題分級為「阻斷投板（Blocking）」與「外觀瑕疵（Cosmetic）」，絕不汙染原專案檔案。 |
| 5 | ![VelaTrace](icons/com.github.f-blaze.velatrace.png) | **[VelaTrace](https://github.com/F-Blaze/VelaTrace)**<br>`com.github.f-blaze.velatrace` | F-Blaze | `0.2.0` | ≥ 10.0 | `IPC` | MIT | 下單前離線防呆快速檢查（IPC 架構）：約一秒內掃描 KiCad 10 電路板常見小失誤（如 LED 忘記串聯限流電阻、料號與封裝不匹配等），免費且完全離線執行。 |
| 6 | ![Net Class Clearance Matrix (NCCM)](icons/com.github.Mage-Control-Systems-Ltd.NCCM.png) | **[Net Class Clearance Matrix (NCCM)](https://github.com/Mage-Control-Systems-Ltd/NCCM)**<br>`com.github.Mage-Control-Systems-Ltd.NCCM` | Yiannis Michael | `0.1.3` | ≥ 9.0 | `IPC` | GPL-3.0 | 網路類別間距矩陣（Net Class Clearance Matrix）：提供直覺的二維矩陣表格 GUI，快速設定與自動產生不同 Net Class 之間的自訂安全間距規則（Custom Rules）。 |
| 7 | ![KiCAD Testpoints](icons/com.github.TheJigsApp.kicadtestpoints-pcm.png) | **[KiCAD Testpoints](https://github.com/TheJigsApp/kicad-testpoints-pcm)**<br>`com.github.TheJigsApp.kicadtestpoints-pcm` | The JigsApp | `0.1.11` | ≥ 8.0 | `SWIG` | LGPL-3.0 | 測試點報表產生器：讀取焊盤的測試點（Testpoint）製造屬性，自動彙整焊盤編號、網路名稱、電氣特性與板面座標並輸出為標準 JigsApp 試算表報表，方便治具設計。 |

### 1.5 自動佈線（Autorouter）、扇出（Fanout）與走線編修（13 款）

從經典 Freerouting 到新一代 Rust / CUDA / Vulkan GPU 加速自動佈線器、高密度 IC 扇出及走線圓弧／淚滴美化。

| # | 圖示 | 套件名稱與識別碼（Identifier） | 作者／團隊 | 最新版本 | 最低 KiCad | 架構 | 授權 | 中文功能詳解與適用場景 |
| :---: | :---: | :--- | :--- | :---: | :---: | :---: | :---: | :--- |
| 1 | ![Freerouting](icons/app.freerouting.kicad-plugin.png) | **[Freerouting](https://github.com/freerouting/freerouting/tree/master/integrations/KiCad)**<br>`app.freerouting.kicad-plugin` | Andras Fuchs | `2.6.0` | ≥ 6.0 | `IPC` / `SWIG` | GPL-3.0 | 經典開源自動佈線器 Freerouting 官方整合外掛：將 PCB 自動匯出並呼叫 Freerouting 進行多層自動走線後導回 KiCad（同時支援 IPC 與 SWIG，新版需安裝 Java JRE 25）。 |
| 2 | ![KiCad Routing Tools](icons/com.github.drandyhaas.kicadroutingtools.png) | **[KiCad Routing Tools](https://github.com/drandyhaas/KiCadRoutingTools)**<br>`com.github.drandyhaas.kicadroutingtools` | Andy Haas | `0.24.3` *(測試版)* | ≥ 9.0 | `SWIG` | MIT | Rust 原生核心加速的高速 A* 自動佈線工具（比純 Python 快約 10 倍）：支援多層八方向走線、自動打過孔、具姿態感知的差分對自動佈線、拆線重佈（Rip-up & Reroute）與 BGA/QFP 扇出。 |
| 3 | ![OrthoRoute](icons/com.github.bbenchoff.orthoroute.png) | **[OrthoRoute](https://github.com/bbenchoff/OrthoRoute)**<br>`com.github.bbenchoff.orthoroute` | OrthoRoute contributors | `1.0.0` | ≥ 10.0 | `IPC` | MIT | GPU 加速自動佈線器（IPC 架構）：在曼哈頓網格上採用 PathFinder 協商擁塞演算法，內建互動式檢視器並遵守禁止佈線區（Keepout），支援 NVIDIA CUDA 與 Apple MLX 硬體加速。 |
| 4 | ![Tracklayer autorouter](icons/com.github.michaelgaylor.tracklayer.png) | **[Tracklayer autorouter](https://github.com/MichaelGaylor/Tracklayer)**<br>`com.github.michaelgaylor.tracklayer` | Mike Gaylor, Tiggy Engineering | `0.2.7` *(測試版)* | ≥ 9.0 | `IPC` / `SWIG` | MIT | 精確幾何與網格雙引擎自動佈線器：支援任意銅層數，其「幾何形狀引擎（Shape Engine）」能精確貼合障礙物安全間距對角穿梭狹窄通道，完成後自動重灌鋪銅且可單步復原（Undo）。 |
| 5 | ![Vulcan's Trials](icons/com.infernoembedded.vulcans-trials.png) | **[Vulcan's Trials](https://github.com/InfernoEmbedded/vulcans-trials)**<br>`com.infernoembedded.vulcans-trials` | InfernoEmbedded | `1.0.0` | ≥ 8.0 | `SWIG` | GPL-3.0 | Vulkan GPU + 多執行緒 CPU 自動擺放與自動佈線二合一工具：結合具備原理圖拓撲感知的平行回火模擬退火自動擺放（Auto-Placer），以及 Vulkan GPU 加速的動態推擠多層自動佈線器。 |
| 6 | ![Fanout Tool](icons/vn.thanhduongvs.fanout-tool.png) | **[Fanout Tool](https://github.com/thanhduongvs/kicad-fanout-tool)**<br>`vn.thanhduongvs.fanout-tool` | Thanh Duong | `1.0.0` | ≥ 10.0 | `IPC` | MIT | 高密度 IC 自動扇出（Escape Routing / Fanout）工具（IPC 架構）：針對 SOIC、QFN、QFP 與 BGA 封裝提供三段式走線演算法、交錯排列與完整參數控制，一鍵產出無 DRC 錯誤的扇出走線與過孔。 |
| 7 | ![Round Tracks](icons/com.github.mitxela.kicad-round-tracks.png) | **[Round Tracks](https://github.com/mitxela/kicad-round-tracks)**<br>`com.github.mitxela.kicad-round-tracks` | mitxela | `1.6` | ≥ 7.0.1 | `SWIG` | Apache-2.0 | 走線圓弧化工具：以細分線段或原生圓弧演算法將折線走線平滑圓角化，非常適合軟板（FPC）抗撕裂設計或打造流線型藝術電路板。 |
| 8 | ![T-Junction Teardrops](icons/com.github.yuri-ncs.t-junction-teardrops.png) | **[T-Junction Teardrops](https://github.com/yuri-ncs/t-junction-teardrops)**<br>`com.github.yuri-ncs.t-junction-teardrops` | Yuri Neves | `0.4.4` | ≥ 10.0 | `SWIG` | MIT | T 型交接處淚滴補強工具：彌補 KiCad 原生僅在線寬變化處加淚滴的限制，自動為同層同網路的 T 型走線轉角填補銅箔圓角（T-junction Teardrops），提升蝕刻與機械可靠度。 |
| 9 | ![Cut tracks at line](icons/com.github.tnaegele.kicad-cut-tracks-at-line.png) | **[Cut tracks at line](https://github.com/tnaegele/KiCADCutTracksAtLine)**<br>`com.github.tnaegele.kicad-cut-tracks-at-line` | Tobias Naegele | `1.1` | ≥ 8.0 | `SWIG` | Apache | 走線批次截斷工具：繪製一條輔助參考線，即可將所有選取的走線在與該線相交處精準批次切斷，大幅加速匯流排修線效率。 |
| 10 | ![SwapStubs](icons/com.github.MitjaNemec.SwapStubs.png) | **[SwapStubs](https://github.com/MitjaNemec/SwapStubs)**<br>`com.github.MitjaNemec.SwapStubs` | Mitja Nemec | `1.0.8` | ≥ 8.0 | `SWIG` | GPL-2.0 | 引腳飛線與原理圖標籤同步交換工具：在 PCB 佈局時交換兩個引腳的連接飛線，並自動回寫同步對調原理圖上的網路標籤（Net Labels），保持圖板一致（適合 MCU/FPGA 腳位最佳化）。 |
| 11 | ![Oktizer Action Plugin](icons/com.gitlab.mgyger.oktizer.png) | **[Oktizer Action Plugin](https://gitlab.com/mgyger/kicad-addons)**<br>`com.gitlab.mgyger.oktizer` | mgyger | `0.7.0` | ≥ 5.1 | `SWIG` | CC0-1.0 | 復古八角形焊盤與過孔美化工具：透過修改焊盤或疊加銅區產生帶有八角導角外觀的焊盤與過孔，重現經典《Elektuur / Elektor》雜誌電路板風格。 |
| 12 | *(無圖示)* | **[Delisted] Length Matching**<br>`vn.onekiwi.length-matching` | — | 無可用版本 | — | — | MIT | 【已下架 Delisted】走線長度計算與等長輔助工具（目前官方庫已清空版本）。 |
| 13 | ![Trouting](icons/com.github.tommyholt.trouting.png) | **[Trouting](https://github.com/TommyHolt/trouting)**<br>`com.github.tommyholt.trouting` | Tommy Holt | `0.5.3` *(測試版)* | ≥ 9.0 | `SWIG` | MIT | 協商擁塞全板自動佈線與元件移位建議工具（Trouting）：在 PCB 編輯器內同時佈通所有網路並自動將 GND 短線與過孔縫合至鋪銅（支援 Ctrl+Z 復原）；當局部過於擁擠無法佈通時，會自動測試並建議應移動或旋轉哪顆元件以解開死結。 |

### 1.6 過孔縫合（Via Stitching）、屏蔽柵欄與銅箔電源層處理（10 款）

強化接地平面低阻抗連接、EMI 射頻過孔護欄、內層多電源自動分割與製程平衡銅填充。

| # | 圖示 | 套件名稱與識別碼（Identifier） | 作者／團隊 | 最新版本 | 最低 KiCad | 架構 | 授權 | 中文功能詳解與適用場景 |
| :---: | :---: | :--- | :--- | :---: | :---: | :---: | :---: | :--- |
| 1 | ![Via Stitching](icons/com.github.jOaSbA.via-stitching.png) | **[Via Stitching](https://github.com/jOaSbA/via-stitching/issues)**<br>`com.github.jOaSbA.via-stitching` | jOaSbA | `4.1.1` | ≥ 10.0 | `IPC` / `SWIG` | GPL-3.0 | 跨層鋪銅過孔縫合工具（支援 KiCad 6–10 與 IPC API）：自動在指定網路（如上下層 GND 鋪銅）的重疊區域填入網格縫合過孔，支援通孔、微盲埋孔與安全間距檢查。 |
| 2 | ![Via Placement & Editing](icons/com.github.mey-26.kicad-blind-via-stitching.png) | **[Via Placement & Editing](https://github.com/MEY-26/kicad-blind-via-stitching)**<br>`com.github.mey-26.kicad-blind-via-stitching` | Mehmet Emin Yaman | `0.1.1` *(測試版)* | ≥ 10.0 | `IPC` | MIT | 進階過孔縫合預覽與批次編輯工具（IPC 架構）：依選取銅層跨度自動決定通孔、盲孔、埋孔或微孔，支援方格、交錯、六角蜂巢、外圍護欄等多種排列，並可批次篩選、修改與刪除既有過孔。 |
| 3 | ![Z2 Via Colino](icons/com.github.z2labs.z2viacolino.png) | **[Z2 Via Colino](https://github.com/z2labs/z2-via-colino)**<br>`com.github.z2labs.z2viacolino` | Z2Labs | `0.4.0` | ≥ 10.0 | `SWIG` | MIT | DRC 優先的自適應智慧過孔縫合工具：先鋪設標準間距網格，再自動針對尚未覆蓋的縫隙以 1/2 與 1/4 間距自適應加密，同時保護內層電源平面不被打斷，並提供草稿預覽確認後再寫入。 |
| 4 | ![ViaStitcher](icons/com.github.weirdgyn.viastitcher.png) | **[ViaStitcher](https://github.com/weirdgyn/viastitcher)**<br>`com.github.weirdgyn.viastitcher` | Michele Santucci | `0.3.1` | ≥ 6.0 | `SWIG` | MIT | 銅區縫合過孔產生器：在選取的鋪銅區內以可調間距、偏移或隨機抖動陣列填入縫合過孔，具備實心銅箔驗證、間距檢查與一鍵清除既有縫合孔功能。 |
| 5 | ![Via Patterns](icons/com.github.adamws.kicad-via-patterns.png) | **[Via Patterns](https://github.com/adamws/kicad-via-patterns/issues)**<br>`com.github.adamws.kicad-via-patterns` | adamws | `0.5` | ≥ 9.0 | `IPC` / `SWIG` | MIT | 多樣化過孔陣列工具（支援 IPC 與 SWIG）：依據多種幾何排列模式快速在板面上批次放置過孔陣列。 |
| 6 | ![ViaFence](icons/com.github.ozzysv.viafence.png) | **[ViaFence](https://github.com/ozzysv/ViaFence)**<br>`com.github.ozzysv.viafence` | Sergiy Ozymok | `2.2.6` | ≥ 10.0 | `IPC` / `SWIG` | GPL-3.0 | 走線屏蔽過孔護欄（Via Fence）產生器：沿選取的走線、圓弧、T 型分支或封閉迴路兩側自動排列接地屏蔽過孔，強化射頻接地、回流控制與 EMI 電磁屏蔽。 |
| 7 | ![kicad-splitplane](icons/ch.ethz.atuzlak.splitplane.png) | **[kicad-splitplane](https://github.com/atuzlak/kicad-splitplane/issues)**<br>`ch.ethz.atuzlak.splitplane` | Aleksandar Tuzlak | `0.12.0` | ≥ 9.0 | `IPC` | MIT | 內層多電源平面自動分割工具（IPC 架構）：當多個電源共用同一內層時，自動依據各電源的過孔與通孔焊盤分佈計算互不重疊、各自連續且避開異網過孔的鋪銅分割區，預覽後單步寫入。 |
| 8 | ![Copper Filler](icons/com.github.kicadlab.CopperFiller.png) | **[Copper Filler](https://github.com/kicadlab/CopperFiller/issues)**<br>`com.github.kicadlab.CopperFiller` | kicadlab | `1.2.0` | ≥ 9.0 | `SWIG` | MIT | 空白區非導通平衡銅填充工具：自動在當前銅層的空白處填入獨立不導通的平衡銅圖案（Thieving / Dummy Copper），減少蝕刻液消耗並維持多層板壓合與電鍍厚度均勻。 |
| 9 | ![Thermal Relief Via](icons/com.github.JohnHryb.ThermalReliefVia.png) | **[Thermal Relief Via](https://github.com/Hrybmo/ThermalReliefVia)**<br>`com.github.JohnHryb.ThermalReliefVia` | John Hryb | `0.1.3` *(測試版)* | ≥ 7.0 | `SWIG` | GPL-2.0 | 可焊接散熱花焊盤過孔替換工具：將位於大面積鋪銅上的選取過孔替換為相同尺寸的散熱連接（Thermal Relief）封裝並移除原過孔，方便 DIY 板在過孔上焊接跳線或鉚釘而不因散熱過快無法上錫。 |
| 10 | ![Pad Pour](icons/com.github.Ktitouche.padpour.png) | **[Pad Pour](https://github.com/Ktitouche/pad-pour/issues)**<br>`com.github.Ktitouche.padpour` | Ktitouche | `1.0.0` | ≥ 10.0 | `SWIG` | MIT | 焊盤貼合實心鋪銅產生器（Pad Pour，KiCad 10）：選取多個同網路焊盤後，自動依焊盤外輪廓凸包（Convex Hull）建立不超出焊盤外緣的高優先權實心銅區，填滿焊盤間隙以取代粗走線，特別適合大電流低阻抗連接、散熱焊盤與過孔簇導熱。 |

### 1.7 元件擺放、階層式模組複用與陣列佈局（13 款）

解決多通道重複電路佈局同步、跨專案佈局片段重用、幾何陣列排佈與試算表精準座標控制。

| # | 圖示 | 套件名稱與識別碼（Identifier） | 作者／團隊 | 最新版本 | 最低 KiCad | 架構 | 授權 | 中文功能詳解與適用場景 |
| :---: | :---: | :--- | :--- | :---: | :---: | :---: | :---: | :--- |
| 1 | ![Replicate Layout](icons/com.github.MitjaNemec.ReplicateLayout.png) | **[Replicate Layout](https://github.com/MitjaNemec/ReplicateLayout)**<br>`com.github.MitjaNemec.ReplicateLayout` | Mitja Nemec | `5.0.1` | ≥ 10.0 | `SWIG` | GPL-2.0 | 多通道階層式佈局複製神器：在完成其中一個階層子圖（Hierarchical Sheet）的元件擺放、走線、過孔與鋪銅後，一鍵將相同佈局完整複製到其他所有相同子圖實例（如多聲道音訊、多相電源）。 |
| 2 | ![Save/Restore Layout](icons/com.github.MitjaNemec.SaveRestoreLayout.png) | **[Save/Restore Layout](https://github.com/MitjaNemec/SaveRestoreLayout)**<br>`com.github.MitjaNemec.SaveRestoreLayout` | Mitja Nemec | `4.0.0` | ≥ 9.0 | `SWIG` | GPL-2.0 | 跨專案階層子圖佈局存檔與還原工具：將單一階層子圖對應的局部 PCB 佈局匯出儲存為模組片段（Snippet），日後可在採用相同子圖原理圖的其他專案中直接還原重用。 |
| 3 | ![Layout Clone](icons/com.github.mey-26.kicad-layout-clone.png) | **[Layout Clone](https://github.com/MEY-26/kicad-layout-clone)**<br>`com.github.mey-26.kicad-layout-clone` | Mehmet Emin Yaman | `0.3.6` *(測試版)* | ≥ 10.0 | `IPC` | MIT | 彈性選取式重複電路複製工具（IPC 架構）：不強制依賴階層子圖，可透過連線拓撲比對或純封裝／數值比對，將錨點相對擺放位置與本地封裝編修精準複製到指定的目標元件群組。 |
| 4 | ![SubLayout](icons/com.github.ducky64.SubLayout.png) | **[SubLayout](https://github.com/ducky64/SubLayout)**<br>`com.github.ducky64.SubLayout` | Ducky Lin | `0.2` *(開發版)* | ≥ 8.0 | `SWIG` | BSD-3-Clause | 子佈局儲存、載入與通道複製工具：支援階層子圖佈局在同板多通道複製，或另存為獨立 `.kicad_pcb` 檔案分開編輯後再載入（亦相容無原理圖但含階層時間戳的網表流程）。 |
| 5 | ![HierarchicalPCB](icons/com.github.gauravmm.hierarchicalpcb.png) | **[HierarchicalPCB](https://github.com/gauravmm/HierarchicalPcb)**<br>`com.github.gauravmm.hierarchicalpcb` | Gaurav Manek | `1.1.0` | ≥ 8.0 | `SWIG` | MIT | 子原理圖綁定子 PCB 強制同步工具：在子原理圖檔案旁定義對應的子 PCB 佈局檔，外掛會自動將該子佈局傳遞套用至最終總板，最大化硬體模組重用性。 |
| 6 | ![Project Instances](icons/com.github.officialdyray.projectinstances.png) | **[Project Instances](https://github.com/OfficialDyray/projectinstances)**<br>`com.github.officialdyray.projectinstances` | officialdyray | `1.3.3` | ≥ 9.0 | `SWIG` | MIT | 跨專案實例化重用工具：將另一個獨立 KiCad 子專案的原理圖作為子圖引入主專案，並在主 PCB 上無限次複製該子專案的完整 PCB 佈局。 |
| 7 | ![Schematic Blocks Plug-In](icons/com.github.Sajitha-Aldeniya.KiCAD-Schematic-Blocks-Plugin.png) | **[Schematic Blocks Plug-In](https://github.com/Sajitha-Aldeniya/KiCAD-Schematic-Blocks-Plugin)**<br>`com.github.Sajitha-Aldeniya.KiCAD-Schematic-Blocks-Plugin` | Sajitha Aldeniya | `0.1` *(測試版)* | ≥ 6 | `SWIG` | MIT | 原理圖電路區塊（Schematic Blocks）收藏庫：將常用的原理圖局部電路複製命名並儲存為區塊，方便在同專案或跨專案中隨時貼上重用，大幅縮短繪圖時間。 |
| 8 | ![Place Footprints](icons/com.github.MitjaNemec.PlaceFootprints.png) | **[Place Footprints](https://github.com/MitjaNemec/PlaceFootprints)**<br>`com.github.MitjaNemec.PlaceFootprints` | Mitja Nemec | `5.0.0` | ≥ 10.0 | `SWIG` | GPL-2.0 | 封裝幾何陣列排列工具：將連號元件或多個階層子圖的封裝，快速依直線、圓環或矩陣網格整齊排列（如環形時鐘 LED、排針陣列），並確保與原理圖完全同步。 |
| 9 | ![Place By Sch](icons/com.github.sagarHackeD.PlaceBySchKiCad.png) | **[Place By Sch](https://github.com/sagarHackeD/Place_By_Sch_KiCad)**<br>`com.github.sagarHackeD.PlaceBySchKiCad` | Sagar Naik | `2.2.0` | ≥ 6.0 | `SWIG` | GPL-3.0 | 依原理圖相對位置自動擺放封裝：讀取元件在原理圖上的座標拓撲，自動在 PCB 上按相同邏輯相對位置初步擺放封裝，大幅加速大型電路的初始分群佈局。 |
| 10 | ![Parts Placer](icons/com.github.TheJigsApp.kicad-parts-placer-pcm.png) | **[Parts Placer](https://github.com/TheJigsApp/kicad-parts-placer-pcm)**<br>`com.github.TheJigsApp.kicad-parts-placer-pcm` | The JigsApp | `0.1.14` | ≥ 8.0 | `SWIG` | LGPL-2.1 | 試算表宣告式元件精準定位工具：透過試算表批次控制元件的座標移動、旋轉、翻面與鏡射，適合需嚴格受版本控制的機構件對位、固定外型規格板與測試治具陣列。 |
| 11 | ![PosOrient](icons/com.github.jacmie.PosOrient.png) | **[PosOrient](https://github.com/jacmie/PosOrient)**<br>`com.github.jacmie.PosOrient` | jacmie | `2.0.0` | ≥ 8.0 | `SWIG` | GPL-3.0 | 封裝座標與角度互動式表格管理器：以資料表雙向連動檢視與批次修改 PCB 上元件或群組的 X/Y 座標與旋轉角度，支援排序與點擊跳轉定位。 |
| 12 | ![Snap To Grid](icons/com.github.sagarHackeD.SnapToGridKiCAD.png) | **[Snap To Grid](https://github.com/sagarHackeD/Snap_To_Grid_KiCAD)**<br>`com.github.sagarHackeD.SnapToGridKiCAD` | Sagar Naik | `3.2.0` | ≥ 6.0 | `SWIG` | GPL-3.0 | 批次對齊格點工具：一鍵將所有選取的元件封裝自動吸附對齊至最近的網格點（Grid Point），解決不同公英制混用造成的微小座標偏移。 |
| 13 | ![Transform It](icons/org.openscopeproject.TransformIt.png) | **[Transform It](https://forum.kicad.info/t/transformit-plugin-batch-scale-mirror-rotate-all-the-things/40336)**<br>`org.openscopeproject.TransformIt` | qu1ck | `1.2` | ≥ 7.0 | `SWIG` | MIT | 自由變形批次處理工具：如同繪圖軟體的變形工具，支援對 PCB 編輯器中的圖形、走線、鋪銅與封裝進行批次縮放、調整尺寸、旋轉與原地鏡射。 |

### 1.8 機械鍵盤、LED 陣列、線圈馬達與特殊硬體生成（10 款）

客製化機械鍵盤自動排鍵走線、圖像式 LED 燈陣、平面電感線圈、PCB 馬達與防拆安全網格。

| # | 圖示 | 套件名稱與識別碼（Identifier） | 作者／團隊 | 最新版本 | 最低 KiCad | 架構 | 授權 | 中文功能詳解與適用場景 |
| :---: | :---: | :--- | :--- | :---: | :---: | :---: | :---: | :--- |
| 1 | ![Keyboard footprints placer](icons/com.github.adamws.kicad-kbplacer.png) | **[Keyboard footprints placer](https://github.com/adamws/kicad-kbplacer/issues)**<br>`com.github.adamws.kicad-kbplacer` | adamws | `0.20` | ≥ 6.0 | `SWIG` | GPL-3.0 | 機械鍵盤設計自動化首選外掛：支援讀取 `kle-ng`、`ergogen` 與 `VIA` 等鍵盤配置描述檔，自動完成按鍵軸座、二極體與穩定器的精準擺放、角度旋轉及矩陣走線。 |
| 2 | ![KLEPlacement](icons/com.github.gauravmm.kleplacement.png) | **[KLEPlacement](https://github.com/gauravmm/KLEPlacement)**<br>`com.github.gauravmm.kleplacement` | Gaurav Manek | `1.0.1` | ≥ 7.0 | `SWIG` | MIT | KLE 鍵盤佈局擺放工具：依據 Keyboard-Layout-Editor（KLE）規格自動擺放按鍵封裝，且僅移動位置不正確的按鍵，方便微調與交換鍵位。 |
| 3 | *(無圖示)* | **[AutoLED](https://github.com/black-ghost-off/AutoLED_kicad_plugin)**<br>`com.github.black-ghost-off.autoled` | black-ghost-off | `1.0.0` | ≥ 7.0 | `SWIG` | MIT | 影像形狀 LED 矩陣自動填充器：載入 SVG、PNG、BMP 或 JPG 圖片並二值化後，自動在輪廓內以指定間距鋪滿 WS2812B、SK6812 或 SMD LED 二維陣列，同步輸出原理圖、PCB 與燈珠座標映射表。 |
| 4 | ![KiCoil](icons/de.jaseg.kicoil.png) | **[KiCoil](https://jaseg.de/projects/kicoil)**<br>`de.jaseg.kicoil` | jaseg | `0.11.1` | ≥ 9.00 | `SWIG` | Apache-2.0 | 任意外型平面電感產生器：支援圓形、矩形、扇形預設與匯入自訂 SVG 輪廓，可產生平面螺旋線圈（Spiral）、環形線圈（Toroid）及其混合過渡型態的封裝。 |
| 5 | ![PCB Coil Creator](icons/com.github.DIaLOGIKa-GmbH.kicad-coil-creator.png) | **[PCB Coil Creator](https://github.com/DIaLOGIKa-GmbH/kicad-coil-creator)**<br>`com.github.DIaLOGIKa-GmbH.kicad-coil-creator` | Tim Goll & Jonas Wenner, DIaLOGIKa GmbH | `2.1.3` | ≥ 8.00 | `SWIG` | GPL-3.0 | 單層與多層 PCB 線圈產生器：透過圖形介面設定層數、線寬與幾何尺寸，直接在板面上生成多層平面電感線圈或匯出為封裝，適用於感測器、無線充電與電磁致動設計。 |
| 6 | *(無圖示)* | **[KiCAD Coil Generator](https://github.com/SK-Electronics-Consulting/kicad-coil-generators)**<br>`com.github.SK-Electronics-Consulting.kicad-coil-generators` | SK Electronics Consulting | `1.2.0` | ≥ 8.0 | `SWIG` | GPL-3.0 | PCB 走線電感封裝精靈套件：內建多種封裝產生精靈（Footprint Wizards），可快速參數化生成各類 PCB 平面走線電感。 |
| 7 | ![kimotor](icons/com.github.cooked.kimotor.png) | **[kimotor](https://github.com/cooked/kimotor)**<br>`com.github.cooked.kimotor` | Stefano Cottafavi | `0.1.2` *(開發版)* | ≥ 6.0 | `SWIG` | GPL-2.0 | PCB 定子平面馬達參數化設計工具：協助計算並自動生成印刷電路板無刷平面馬達（PCB Motor）的繞組線圈與定子幾何佈局。 |
| 8 | ![KiMesh](icons/de.jaseg.kimesh.plugin.png) | **[KiMesh](https://jaseg.de/projects/kimesh)**<br>`de.jaseg.kimesh.plugin` | jaseg | `1.1.0` | ≥ 7.99 | `SWIG` | GPL-3.0 | 硬體防拆安全網格（Tamper-detection Security Mesh）產生器：自動在指定保護區域鋪設兩條以上高密度曲折交織的防拆偵測走線，用於高安全性硬體防物理探測（需搭配 `KiMesh` 封裝庫使用）。 |
| 9 | ![Dial Scale FrontPanel Footprint Wizard](icons/com.github.BatNoize.Dial-Scale-FrontPanel-Footprint-Wizard.png) | **[Dial Scale FrontPanel Footprint Wizard](https://github.com/BatNoize/Dial-Scale-FrontPanel-Footprint-Wizard)**<br>`com.github.BatNoize.Dial-Scale-FrontPanel-Footprint-Wizard` | BatNoize | `0.3.0` | ≥ 8.00 | `SWIG` | GPL-3.0 | 旋鈕刻度前面板封裝精靈：參數化定義開孔、主副刻度線、圓弧填充與中心定位輔助圓，快速產出音響、合成器或儀表板的 PCB 前面板旋鈕刻度圖騰。 |
| 10 | ![Space-Filling_Curve](icons/com.github.HaydenHu.Space-Filling-Curve.png) | **[Space-Filling_Curve](https://github.com/HaydenHu/Space-Filling-Curve)**<br>`com.github.HaydenHu.Space-Filling-Curve` | Hayden Hu | `1.0` | ≥ 8.0 | `SWIG` | GPL-3.0 | 空間填充曲線產生器：可在方形、圓形或矩形外框內自動生成希爾伯特（Hilbert）、摩爾（Moore）與皮亞諾（Peano）分形空間填充曲線，適用於加熱板、小型分形天線或藝術板。 |

### 1.9 電路模擬、訊號／電源完整性（SI/PI）、阻抗與射頻天線（13 款）

整合 Xyce SPICE、openEMS 全波電磁與天線模擬、2D 阻抗場求解器、TDR 反射分析、3D 電源完整性與熱分佈模擬。

| # | 圖示 | 套件名稱與識別碼（Identifier） | 作者／團隊 | 最新版本 | 最低 KiCad | 架構 | 授權 | 中文功能詳解與適用場景 |
| :---: | :---: | :--- | :--- | :---: | :---: | :---: | :---: | :--- |
| 1 | ![Xyce Simulation Plugin for KiCad](icons/com.github.spice-projects.kicad-xyce-plugin.png) | **[Xyce Simulation Plugin for KiCad](https://github.com/spice-projects/xyce-studio)**<br>`com.github.spice-projects.kicad-xyce-plugin` | SPICE Projects | `1.4.3` | ≥ 10.0 | `SWIG` | Apache-2.0 | Sandia 國家實驗室 Xyce 高效能電路模擬整合外掛：直接在 KiCad 原理圖編輯器設定並執行大型平行 SPICE 相容模擬（暫態、交流、直流工作點、雜訊與 FFT 頻譜分析）。 |
| 2 | *(無圖示)* | **[Z0 Field Solver](https://gitlab.com/egloff-studio/z0-field-solver)**<br>`com.gitlab.egloff-studio.z0-field-solver` | Egloff Studio | `0.3.0` | ≥ 10.0 | `IPC` | GPL-3.0 | 本地 2D 電磁場阻抗求解器（IPC 架構，內建中文介面）：讀取板層疊構，以拉普拉斯方程與高斯積分精確反算單端（Z0）與差分（Zdiff）目標阻抗所需的線寬與線距，自動寫入 Net Class 並檢查已佈走線。 |
| 3 | *(無圖示)* | **[Z0 Wavelab](https://gitlab.com/egloff-studio/z0-wavelab)**<br>`com.gitlab.egloff-studio.z0-wavelab` | Egloff Studio | `0.4.0` | ≥ 10.0 | `IPC` | GPL-3.0 | 已佈線電路板高速訊號實驗室（IPC 架構，內建中文介面）：提供網路長度／換層／直角／差分偏斜檢查、1D TDR 時域反射波傳播動畫（MP4）、製程公差蒙地卡羅良率模擬與參考平面跨分割 2D 分析。 |
| 4 | ![KiPI](icons/com.github.drewsum.kipi.png) | **[KiPI](https://github.com/drewsum/KiPI/issues)**<br>`com.github.drewsum.kipi` | Drew Maatman | `1.0.2` | ≥ 9.0.3 | `IPC` | GPL-3.0 | 3D 電源完整性（PI）模擬分析器（IPC 架構）：在真實銅箔 3D 視圖上顯示直流 IR 壓降、電流密度流向箭頭、過孔電流與焦耳熱溫升；並支援交流 PDN 頻域阻抗曲線與去耦電容網路目標阻抗分析。 |
| 5 | ![kisi – SI/PI checks](icons/com.github.riehlies.kisi.png) | **[kisi – SI/PI checks](https://github.com/riehlies/kisi)**<br>`com.github.riehlies.kisi` | David Riehl | `0.3.1` *(測試版)* | ≥ 10.0 | `IPC` | GPL-3.0 | 訊號與電源完整性（SI/PI）瀏覽器分析工具（IPC 架構）：一鍵在獨立本地網頁檢視器中檢查各 Net Class 走線阻抗、高速介面通道損耗／眼圖／偏斜、串擾（Crosstalk）、穩壓鏈直流壓降與 PDN 阻抗。 |
| 6 | ![PCB Heatmap](icons/com.github.mey-26.pcb-heatmap.png) | **[PCB Heatmap](https://github.com/MEY-26/pcb-heatmap)**<br>`com.github.mey-26.pcb-heatmap` | Mehmet Emin Yaman | `0.4.0` *(測試版)* | ≥ 10.0 | `SWIG` | MIT | 多層直流電流、壓降與板面穩態溫度熱力圖分析（KiCad 10 本地運算）：在儲存的 PCB 視圖上指定電壓源、電流負載與元件發熱功率，互動式檢視各層電流密度、壓降、銅損與預估溫度分佈。 |
| 7 | ![Z2Labs EMS](icons/com.github.z2labs.z2ems.png) | **[Z2Labs EMS](https://github.com/z2labs/z2ems-kicad)**<br>`com.github.z2labs.z2ems` | Zoltan Doczi (Z2Labs) | `0.3.2` *(測試版)* | ≥ 10.0 | `IPC` | GPL-3.0 | PCB 全波電磁模擬外掛（基於 openEMS FDTD，IPC 架構）：直接在 PCB 編輯器選取焊盤定義連接埠、套用板廠層疊（如 JLCPCB 2/4 層預設）、預覽網格，計算 S 參數並視覺化板面電流與電壓分佈。 |
| 8 | ![kicad2ant](icons/com.github.sijah.kicad2ant.png) | **[kicad2ant](https://github.com/sijah/kicad2ant)**<br>`com.github.sijah.kicad2ant` | Sijah AK | `2.0.0` | ≥ 10.0 | `IPC` / `SWIG` | GPL-3.0 | 板載印刷天線自動電磁模擬（KiCad 10+）：自動讀取天線封裝銅箔、GND 鋪銅過孔、層疊與板框並呼叫 openEMS / Octave 計算 S11 反射係數、輸入阻抗、-10 dB 頻寬、增益與輻射場型。 |
| 9 | ![LW Antenna Check](icons/org.lwtech.lw-antenna-check.png) | **[LW Antenna Check](https://lwtech.org/kicad-plugin)**<br>`org.lwtech.lw-antenna-check` | Wattlet AS (lwtech) | `1.2.6` | ≥ 7.0 | `SWIG` | GPL-3.0 | PCB 天線駐波比與效率分析工具：搭配免費的 LW RF Studio（內含 openEMS 求解器），計算當前開啟電路板上天線的 VSWR、輻射效率與增益。 |
| 10 | ![KiPEX: Parasitic Extraction](icons/com.github.tobiglaser.KiPEX.png) | **[KiPEX: Parasitic Extraction](https://github.com/tobiglaser/KiPEX)**<br>`com.github.tobiglaser.KiPEX` | Tobias Glaser | `0.2.2` *(測試版)* | ≥ 9.0.0 | `IPC` | GPL-3.0 | PCB 銅箔寄生電阻與電感萃取工具（IPC 架構）：對接 FastHenry 三維場求解器，將選取的網路、焊盤與電流迴路轉為模型進行頻率掃描，呈現 R/L 參數表並匯出可直接模擬的 SPICE 子電路。 |
| 11 | ![Parasitics](icons/com.github.Steffen-W.KiCad-Parasitics.png) | **[Parasitics](https://github.com/Steffen-W/KiCad-Parasitics)**<br>`com.github.Steffen-W.KiCad-Parasitics` | Steffen Wittemeier | `2026.10.12` | ≥ 9.0 | `IPC` / `SWIG` | GPL-3.0 | 走線兩點間寄生參數估算工具（支援 IPC 與 SWIG）：在 PCB 上標記兩個焊盤或端點，自動計算該段連線的直流電阻並估算寄生電感值，輔助佈局後模擬。 |
| 12 | ![RF-Tools](icons/com.github.easyw.kicad-rf-tools.png) | **[RF-Tools](https://github.com/easyw/RF-tools-KiCAD)**<br>`com.github.easyw.kicad-rf-tools` | easyw | `1.3.2` | ≥ 8.0 | `SWIG` | GPL-2.0 | 射頻與微波設計工具組（RF-Tools）：整合走線導圓角、焊盤與走線漸變錐形（Taper）、防焊開窗擴展、精確走線長度計算、屏蔽過孔護欄與走線淨空區產生器。 |
| 13 | ![Z0 Suite](icons/com.gitlab.egloff-studio.z0-suite.png) | **[Z0 Suite](https://gitlab.com/egloff-studio/z0-suite)**<br>`com.gitlab.egloff-studio.z0-suite` | Egloff Studio | `0.99.4` *(測試版)* | ≥ 10.0 | `IPC` | GPL-3.0 | 阻抗控制與高速 SI/PI 全合一工作站（Z0 Suite，KiCad 10，支援 8 國語言介面）：完整整合 Z0 Field Solver 與 Z0 Wavelab，單一視窗讀取板廠層疊、以 2D 場求解器反算單端／差分阻抗線寬並寫入設計規則，同時支援參考平面跨分割、串擾、TDR/眼圖、頻率響應、蒙地卡羅良率、IR 壓降與 PDN 模擬。 |

### 1.10 絲印文字編修、標籤藝術、腳位圖與工程文件匯出（14 款）

自動避障排位號、批次調整文字、產生反白字卡／QR Code、匯出多頁組裝 PDF、彩色腳位卡與專案內嵌筆記。

| # | 圖示 | 套件名稱與識別碼（Identifier） | 作者／團隊 | 最新版本 | 最低 KiCad | 架構 | 授權 | 中文功能詳解與適用場景 |
| :---: | :---: | :--- | :--- | :---: | :---: | :---: | :---: | :--- |
| 1 | ![Auto Silkscreen](icons/com.github.miniprojectdiy.kicad-auto-silkscreen.png) | **[Auto Silkscreen](https://github.com/MiniProjectDIY/kicad-auto-silkscreen)**<br>`com.github.miniprojectdiy.kicad-auto-silkscreen` | MiniProjectDIY | `0.19.1` *(測試版)* | ≥ 10.0 | `IPC` | MIT | 智慧絲印位號自動避障擺放（IPC 架構，支援簡中／英文介面）：按上→左→右→下優先順序將位號緊貼元件外框（Courtyard）排列，自動避開焊盤、過孔、板邊與其他絲印，單步即可復原。 |
| 2 | ![Silk Reference Tools](icons/com.github.sijah.center-silk-ref.png) | **[Silk Reference Tools](https://github.com/sijah/kicad-silk-ref-center)**<br>`com.github.sijah.center-silk-ref` | Sijah AK | `2.1.0` | ≥ 9.0 | `IPC` / `SWIG` | MIT | 絲印位號批次置中與調整工具（支援 KiCad 9/10 IPC API）：在單一對話框內依萬用字元篩選或選取範圍，批次將位號置中／定位、顯示／隱藏並統一字體大小，所有變更合併為單一復原步驟。 |
| 3 | ![Footprint Text Tools](icons/com.github.ozzysv.footprinttexttools.png) | **[Footprint Text Tools](https://github.com/ozzysv/Footprint-Text-Tools)**<br>`com.github.ozzysv.footprinttexttools` | Sergiy Ozymok | `1.0` | ≥ 10.0 | `IPC` | GPL-3.0 | 封裝文字批次編輯工具（IPC 架構）：針對選取封裝或全板批次調整文字所在圖層、字高尺寸、偏移座標、自訂欄位顯示與背面鏡射對齊（改良自 TextPostionSize）。 |
| 4 | ![TextPostionSize](icons/com.github.HaydenHu.kicad-text-postion-size.png) | **[TextPostionSize](https://github.com/HaydenHu/kicad-text-postion-size)**<br>`com.github.HaydenHu.kicad-text-postion-size` | Hayden Hu | `1.0` | ≥ 8.0 | `SWIG` | GPL-3.0 | 文字大小與位置批次設定工具：強化 KiCad 內建文字屬性編輯能力，批次統一多顆元件位號與數值文字的尺寸與相對位置。 |
| 5 | ![Bulk hide silkscreen designators](icons/com.github.ulikoehler.kicad-bulk-hide-silkscreen-designators.png) | **[Bulk hide silkscreen designators](https://github.com/ulikoehler/KiCADBulkHideSilkscreenDesignators)**<br>`com.github.ulikoehler.kicad-bulk-hide-silkscreen-designators` | Uli Köhler | `1.0.0` | ≥ 6.0 | `SWIG` | CC0-1.0 | 選取元件絲印位號快速隱藏工具：一鍵隱藏目前所選取封裝上的所有絲印參考位號（Reference Designators），適合高密度板局部清理。 |
| 6 | ![Hide References](icons/com.github.joelsa.kicad-hide-references-plugin.png) | **[Hide References](https://github.com/joelsa/kicad-hide-references-plugin)**<br>`com.github.joelsa.kicad-hide-references-plugin` | Joel Schulz-Andres | `1.0` | ≥ 7.0 | `SWIG` | GPL-3.0 | 全板絲印位號一鍵切換顯示／隱藏：單擊按鈕即可隱藏整張 PCB 的所有參考位號；若目前已全部隱藏，再次點擊則全部恢復顯示。 |
| 7 | ![KiBuzzard](icons/com.github.gregdavill.KiBuzzard.png) | **[KiBuzzard](https://github.com/gregdavill/KiBuzzard)**<br>`com.github.gregdavill.KiBuzzard` | Greg Davill | `1.7.0` | ≥ 6.0 | `SWIG` | MIT | 自訂字型反白標籤貼紙產生器（致敬 Eagle Buzzard）：支援任意 TrueType 字型渲染圓角反白方框、引腳反相標記與上下標符號，產生精美的絲印／銅層標籤封裝。 |
| 8 | ![Kobee Studio](icons/com.github.mrcpuddington.kobeestudio.png) | **[Kobee Studio](https://kobee.com.au)**<br>`com.github.mrcpuddington.kobeestudio` | Corey Busuttil | `1.4.1` | ≥ 10.0 | `IPC` | GPL-2.0 | 多功能 PCB 標示、QR Code 與條碼工作坊（IPC 架構）：在絲印、銅層或防焊層建立可編輯的參數化標籤、常用電子認證／警示圖示、排針功能覆蓋框（Header Overlays）、元件引出標註、自訂 SVG、QR Code 與條碼。 |
| 9 | ![Board2Pdf](icons/com.gitlab.dennevi.Board2Pdf.png) | **[Board2Pdf](https://gitlab.com/dennevi/Board2Pdf)**<br>`com.gitlab.dennevi.Board2Pdf` | Albin Dennevi | `2.0.0` | ≥ 9.0.1 | `IPC` / `SWIG` | GPL-3.0 | 高自由度多頁 PCB PDF 匯出工具（支援 IPC 與 SWIG）：可自訂多個頁面範本（自由組合欲顯示的圖層、正反視角與自訂配色），一鍵產出專業的多頁組裝圖與檢視用 PDF 文件。 |
| 10 | ![Pinout Image Generator](icons/com.github.lou270.pinout-image-generator.png) | **[Pinout Image Generator](https://github.com/lou270/pinout-image-generator)**<br>`com.github.lou270.pinout-image-generator` | Louis Barbier | `1.4.2` | ≥ 10.0 | `SWIG` | MIT | 開發板彩色腳位圖（Pinout Diagram）產生器：自動擷取當前電路板的焊盤位置、網路名稱與 Net Class，在板面俯視渲染圖旁疊加彩色分類功能標籤並輸出精美 SVG/影像（如 Arduino/樹莓派風格腳位卡）。 |
| 11 | ![Pinout Generator](icons/com.github.cgrassin.kicad-pinout-generator.png) | **[Pinout Generator](https://github.com/CGrassin/kicad-pinout-generator)**<br>`com.github.cgrassin.kicad-pinout-generator` | Charles Grassin | `1.2` | ≥ 8.0 | `SWIG` | MIT | 軟硬體協同腳位表匯出工具：從 PCB 擷取元件接腳連接資訊，自動轉出為文件表格（Markdown、HTML、CSV、WireViz）或韌體／FPGA 程式碼定義（C/C++ enum 與 `#define`、MicroPython 字典、Xilinx XDC、Microsemi PDC）。 |
| 12 | *(無圖示)* | **[KiNotes](https://pcbtools.xyz/tools/kinotes)**<br>`com.pcbtools.kinotes` | PCBtools.xyz | `1.5.2` | ≥ 9.0 | `SWIG` | Apache-2.0 | 內嵌於 KiCad 的智慧工程筆記（KiNotes）：支援自動存檔、工時追蹤與 Smart-Link 智慧連動（點擊筆記中的 `R1`、`U3` 等位號即可直接在圖面上高亮定位該元件），讓設計決策隨專案保存。 |
| 13 | ![KiSidian](icons/com.ahmedmikatonik.kisidian.png) | **[KiSidian](https://github.com/Ahmed-mek/KiSidian)**<br>`com.ahmedmikatonik.kisidian` | Ahmed Mikatonik | `1.2.0` | ≥ 8.0 | `SWIG` | Apache-2.0 | Obsidian 風格專案內嵌 Markdown 筆記本：提供雙欄即時預覽 Markdown 編輯器與深色模式，將硬體設計筆記直接以相對路徑保存在 PCB 專案資料夾內。 |
| 14 | *(無圖示)* | **[Breadboard Builder](https://github.com/kerstensrobin/kicad-breadboard)**<br>`com.github.kerstensrobin.kicad-breadboard` | Robin Kerstens | `1.2.21` | ≥ 9.0 | `SWIG` | GPL-3.0 | 虛擬麵包板接線與網表即時驗證教學工具：專為基礎電子學課程設計，在繪製完原理圖後可於虛擬麵包板上擺放零件與拉杜邦跳線，並即時對照原理圖網表驗證接線是否正確。 |

### 1.11 3D 渲染、影像動畫匯出與跨軟體美術協作（7 款）

製作 Blender 寫實產品渲染、4K 光追預覽圖、360 度旋轉展示影片、Inkscape 雙向向量藝術協作與 Fritzing 零件匯出。

| # | 圖示 | 套件名稱與識別碼（Identifier） | 作者／團隊 | 最新版本 | 最低 KiCad | 架構 | 授權 | 中文功能詳解與適用場景 |
| :---: | :---: | :--- | :--- | :---: | :---: | :---: | :---: | :--- |
| 1 | ![pcb2blender](icons/com.github.30350n.pcb2blender.png) | **[pcb2blender](https://github.com/30350n/pcb2blender)**<br>`com.github.30350n.pcb2blender` | Bobbe | `2.17.1` | ≥ 9.0 | `SWIG` | GPL-3.0 | KiCad 轉 Blender 電影級產品渲染工作流：一鍵將 PCB 與完整元件色彩材質匯出為 `.pcb3d` 檔，搭配 Blender 外掛即可在幾分鐘內製作逼真的商業級產品渲染圖與動畫。 |
| 2 | ![KiPng](icons/com.max-eelabs.kipng.preview.png) | **[KiPng](https://github.com/max-eelabs/KiPng/issues)**<br>`com.max-eelabs.kipng.preview` | Maxim Pavlov | `0.1.2` | ≥ 10.0 | `IPC` | GPL-3.0 | 4K 高畫質 3D 預覽與渲染圖快速匯出（IPC 架構）：支援直接預覽未存檔變更，內建多種防焊綠漆顏色、背景與長寬比預設集，一鍵輸出高達 4K 解析度的光線追蹤或視埠 PNG 渲染圖。 |
| 3 | ![SpinRender](icons/com.alsoknownasfoo.spinrender.png) | **[SpinRender](https://github.com/alsoknownasfoo/SpinRender)**<br>`com.alsoknownasfoo.spinrender` | Foo Hoang | `0.9.1` | ≥ 9.0 | `SWIG` | GPL-3.0 | PCB 3D 旋轉展示動畫產生器：在 KiCad 內透過幾次點擊即可自動渲染電路板 360 度旋轉的展示影片、GIF 動圖或連續影像序列，非常適合專案作品集、群眾募資與社群展示。 |
| 4 | ![PNG Export](icons/com.github.tobiglaser.KiPNG.png) | **[PNG Export](https://github.com/tobiglaser/KiPNG)**<br>`com.github.tobiglaser.KiPNG` | Tobias Glaser | `1.1.0` *(測試版)* | ≥ 9.0.0 | `IPC` | GPL-3.0 | 無外部依賴的 2D 視區 PNG 快速匯出工具（IPC 架構）：預設以 `Edge.Cuts` 板框為範圍，亦可先選取任意矩形／圖形作為裁切視區，自訂 DPI 直接從 PCB 編輯器匯出清晰 PNG 圖檔。 |
| 5 | ![Stretch](icons/com.github.jarrettr.stretch.png) | **[Stretch](https://github.com/JarrettR/Stretch)**<br>`com.github.jarrettr.stretch` | Jarrett Rainier | `1.3` | ≥ 8.0 | `SWIG` | GPL-3.0 | KiCad ↔ Inkscape SVG 雙向藝術設計橋樑：將佈局匯出為 SVG 至向量繪圖軟體 Inkscape 進行自由曲線走線與藝術排列（如花朵狀排列上千顆 LED），再無損導回 KiCad 繼續修改電氣連接。 |
| 6 | ![PCB to Fritzing Part](icons/com.github.SteveMayze.pcb2fritzing.png) | **[PCB to Fritzing Part](https://github.com/SteveMayze/KiCad2Fritzing)**<br>`com.github.SteveMayze.pcb2fritzing` | Steve Mayze | `0.4.2` *(測試版)* | ≥ 10.0 | `IPC` | MIT | KiCad PCB 轉 Fritzing 零件匯出器（IPC 架構）：自動擷取電路板的封裝、外部焊盤與板框外觀，生成可直接匯入 Fritzing 教學接線圖使用的 `.fzp` 零件檔與多視圖 SVG。 |
| 7 | ![KiLeidoscope](icons/com.github.nvrooijen.kileidoscope.png) | **[KiLeidoscope](https://github.com/nvrooijen/KiLeidoscope)**<br>`com.github.nvrooijen.kileidoscope` | nvrooijen | `1.0.3` | ≥ 10.0 | `IPC` | GPL-3.0 | 【Metadata 新合併・待排程同步至官方庫】KiCad ↔ Blender 即時雙向視覺化與分析橋樑（KiLeidoscope）：在 KiCad 編輯 PCB 時即時自動同步更新 Blender 3D 畫面，並提供剖面檢視、X 光透視、多板機構組裝、軟硬結合板（Rigid-Flex）、鋁基板（IMS）、差分對動態相位分析與 DRC／LLM 審查視覺化。 |

### 1.12 外部 EDA 專案遷移、第三方元件庫匯入與專案本地化（7 款）

從 EAGLE / Protel 99SE 遷移舊專案、一鍵匯入五大第三方元件平台零件，以及將符號／封裝／3D 模型打包歸檔至專案本地。

| # | 圖示 | 套件名稱與識別碼（Identifier） | 作者／團隊 | 最新版本 | 最低 KiCad | 架構 | 授權 | 中文功能詳解與適用場景 |
| :---: | :---: | :--- | :--- | :---: | :---: | :---: | :---: | :--- |
| 1 | ![impart GUI for KiCad](icons/com.github.Steffen-W.impartGUI.png) | **[impart GUI for KiCad](https://github.com/Steffen-W/Import-LIB-KiCad-Plugin)**<br>`com.github.Steffen-W.impartGUI` | Steffen Wittemeier | `2026.10.12` | ≥ 9.0 | `IPC` / `SWIG` | GPL-3.0 | 五大平台第三方元件庫一鍵匯入工具（支援 IPC 與 SWIG）：可將從 Octopart、SamacSys、UltraLibrarian、SnapEDA 與立創 EasyEDA 下載的零件包自動轉換並匯入為 KiCad 符號、封裝與 3D 模型。 |
| 2 | ![Library Importer](icons/com.github.mey-26.library-importer.png) | **[Library Importer](https://github.com/MEY-26/kicad-library-importer)**<br>`com.github.mey-26.library-importer` | Mehmet Emin Yaman | `0.1.5` *(測試版)* | ≥ 10.0 | `SWIG` | MIT | 離線第三方零件包預覽與管理匯入器（KiCad 10）：支援本地 ZIP 或資料夾檢視符號、封裝與內嵌即時 3D 預覽（含 1.6 mm 樣本板），檢查命名衝突並自動備份後安全匯入自訂分類庫。 |
| 3 | ![Eagle Exhumer](icons/com.github.z2labs.eagle-exhumer.png) | **[Eagle Exhumer](https://github.com/z2labs/eagle-exhumer)**<br>`com.github.z2labs.eagle-exhumer` | Z2Labs | `0.9.21` *(測試版)* | ≥ 10.0 | `SWIG` | GPL-3.0 | Autodesk EAGLE 舊專案一鍵遷移與自動修復品管工具（KiCad 10）：支援 EAGLE 6.x–9.x XML 及 4.x/5.x 二進位 `.sch`/`.brd`，呼叫原生匯入器後自動修補破圖與歷史缺陷，並與原始檔及 Gerber 嚴格比對品管。 |
| 4 | *(無圖示)* | **[Protel 99SE to KiCad](https://github.com/JMRibault-Perso/Protel-to-KiCad)**<br>`com.github.jmribault-perso.protel-to-kicad` | JMRibault-Perso | `0.3.0` *(測試版)* | ≥ 10.0 | `SWIG` | MIT | Protel 99SE 老舊專案完整遷移工具（KiCad 10）：可直接解開 Protel 99SE `.ddb` 設計資料庫或獨立檔案，轉換 ASCII／二進位原理圖、PCB 3.0/4.0 圖檔與內嵌符號封裝庫，並產出遷移核對報告。 |
| 5 | ![Localize Dependencies](icons/com.github.jOaSbA.localize-dependencies.png) | **[Localize Dependencies](https://github.com/jOaSbA/localize-dependencies/issues)**<br>`com.github.jOaSbA.localize-dependencies` | jOaSbA | `1.1.0` | ≥ 9.0 | `IPC` | GPL-3.0 | 可逆式專案依賴一鍵本地化工具（KiCad 10 IPC 架構）：將所有外部符號、封裝與 3D 模型複製至專案本地庫並更新所有參照，讓原理圖、PCB、3D 檢視與 STEP 匯出在任何未裝第三方庫的電腦皆可正常運作，且支援還原。 |
| 6 | ![Bakery](icons/com.github.adrianwest.bakery.png) | **[Bakery](https://github.com/AdrianWest/Bakery)**<br>`com.github.adrianwest.bakery` | Adrian West | `2.2.0` | ≥ 10.0 | `SWIG` | GPL-3.0 | 專案元件與規格書全面本地化工具（Bakery）：自動將專案用到的全域符號、封裝、3D 模型與 Datasheet 複製到專案專屬本地庫並解除外部依賴，確保長期版本穩定與完整可攜性。 |
| 7 | ![Archive 3D Models](icons/com.github.MitjaNemec.Archive3DModels.png) | **[Archive 3D Models](https://github.com/MitjaNemec/Archive3DModels)**<br>`com.github.MitjaNemec.Archive3DModels` | Mitja Nemec | `1.0.15` | ≥ 6.0 | `SWIG` | GPL-2.0 | 3D 模型本地歸檔工具：自動將電路板所用到的所有外部 3D 模型複製到專案資料夾下的本地子目錄，並重新映射封裝內的模型路徑，確保專案跨電腦開啟不缺模型。 |

### 1.13 AI 智慧設計助手、版本控制與綜合工具箱（9 款）

透過 MCP 與內嵌側邊欄引入 AI 輔助設計審查，以及整合 Git 版本控管、鑽孔定位與多合一高頻率 PCB 編輯工具箱。

| # | 圖示 | 套件名稱與識別碼（Identifier） | 作者／團隊 | 最新版本 | 最低 KiCad | 架構 | 授權 | 中文功能詳解與適用場景 |
| :---: | :---: | :--- | :--- | :---: | :---: | :---: | :---: | :--- |
| 1 | ![Copperpour](icons/com.github.copperpour.copperpour.png) | **[Copperpour](https://github.com/Copperpour/Copperpour)**<br>`com.github.copperpour.copperpour` | Copperpour | `0.22.3` | ≥ 10.0 | `IPC` | open-source | 基於 MCP（Model Context Protocol）的 AI 輔助硬體設計平台（IPC 架構）：讓 Claude 等 AI 助手能直接讀寫與操作 KiCad 原理圖編輯、PCB 佈局、本地 Freerouting 佈線、JLCPCB 搜料、ERC/DRC 審查與製造匯出。 |
| 2 | ![KiCad Pilot (AI Chat)](icons/com.github.ssbullock.kicad-pilot.png) | **[KiCad Pilot (AI Chat)](https://github.com/Ssbullock/kicad-pilot)**<br>`com.github.ssbullock.kicad-pilot` | Simon Bullock | `0.2.0` *(測試版)* | ≥ 9.0 | `SWIG` | MIT | 內嵌於原理圖與 PCB 編輯器側邊欄的 AI 工程副駕（支援 Claude Code、OpenAI Codex、Antigravity 等）：內建上百項工具，具備類似 Cursor 的即時變更審閱（一鍵接受／退回與原子級回滾）及互動式佈局規劃模式。 |
| 3 | ![PCB Tools](icons/com.jannelectronics.pcb-tools.png) | **[PCB Tools](https://github.com/Jann-Electronics/KicadPCBTools)**<br>`com.jannelectronics.pcb-tools` | Jann Electronics | `1.2.0` | ≥ 10.0 | `IPC` | MIT | 十合一互動預覽 PCB 工具箱（KiCad 10 IPC 架構，完整支援 `Ctrl+Z` 復原）：單一視窗整合過孔縫合、走線伴隨屏蔽孔、整板任意邊水平旋轉、走線圓角、阻抗估算、標籤與專案匯出等十項高頻工具。 |
| 4 | ![TraceForge](icons/com.github.samuelcicuitstudio.traceforge-kicad.png) | **[TraceForge](https://github.com/SamuelCicuitStudio/traceforge-kicad)**<br>`com.github.samuelcicuitstudio.traceforge-kicad` | Samuel Circuit Studio | `0.18.3` | ≥ 10.0 | `SWIG` | MIT | 高速訊號與佈局進階瑞士刀（KiCad 10）：整合訊號路徑時序分析、走線清理、圓角化、元件旋轉、絲印自動定位、免原理圖選取式佈局／走線克隆（含旋轉座標轉換與網路重映射）及確定性製造包輸出。 |
| 5 | ![HoleFinder](icons/com.github.ozzysv.holefinder.png) | **[HoleFinder](https://github.com/ozzysv/HoleFinder)**<br>`com.github.ozzysv.holefinder` | Sergiy Ozymok | `1.2` | ≥ 10.0 | `IPC` | GPL-3.0 | PCB 鑽孔檢視與閃爍定位工具（KiCad 10 IPC 架構）：依鑽孔尺寸或所屬網路分組列出全板所有通孔焊盤與過孔，點擊項目即可將畫面自動置中並短暫閃爍高亮目標孔位。 |
| 6 | ![Git plugin](icons/com.github.adamws.kicad-git.png) | **[Git plugin](https://github.com/adamws/kicad-git/issues)**<br>`com.github.adamws.kicad-git` | adamws | `0.3` | ≥ 7.0 | `SWIG` | GPL-3.0 | PCB 編輯器內建 Git 版本控制工具：無須切換至終端機，直接從 KiCad PCB 編輯視窗執行常用的 Git 版本控管操作。 |
| 7 | ![pcb-action-tools](icons/com.github.easyw.kicad-action-tools.png) | **[pcb-action-tools](https://github.com/easyw/kicad-action-tools)**<br>`com.github.easyw.kicad-action-tools` | easyw | `1.0.7` | ≥ 8.0 | `SWIG` | GPL-2.0 | 實用 PCB 動作工具組（pcb-action-tools）：包含焊環寬度檢查器（Annular Ring Checker）、選取封裝對齊格點、製造座標輸出、選取圖形批次搬移圖層，以及缺失 3D 模型檢查功能。 |
| 8 | ![kicad-action-scripts](icons/com.github.jsreynaud.kicad-action-scripts.png) | **[kicad-action-scripts](https://github.com/jsreynaud/kicad-action-scripts)**<br>`com.github.jsreynaud.kicad-action-scripts` | jsreynaud | `9.0.7` | ≥ 9.0 | `SWIG` | GPL-2.0 | 經典 PCB 動作腳本集：提供工具列過孔縫合（Via Stitching）與圓形鋪銅區域建構器（Circular Zone Builder）等實用幾何輔助功能。 |
| 9 | ![Board Revision Report](icons/com.gitlab.opsfreetools.board-revision-report.png) | **[Board Revision Report](https://opsfreetools.gitlab.io/board-revision-report/)**<br>`com.gitlab.opsfreetools.board-revision-report` | opsfreetools | `1.1.0` | ≥ 9.0 | `IPC` | MIT | PCB 版本差異比對報告產生器（Board Revision Report）：將當前電路板與 Git 歷史紀錄、KiCad 自動備份壓縮檔或任意舊版 .kicad_pcb 進行全面比對，輸出單頁 HTML 報告，清楚列出受影響的生產檔（裸板／鋼網／BOM／貼片檔）及所有新增、移除、移動或改名之元件與網路焊盤變更。 |

---

## 三、第二部分：元件庫（Libraries，共 19 款）

> **使用提示**：透過 PCM 安裝元件庫後，預設會在符號表與封裝表加上 `PCM_` 暱稱前綴（可於 `偏好設定 > 套件與更新` 檢視或調整）。

### 2.1 通用精選、創客入門與供應商元件庫（6 款）

| # | 圖示 | 元件庫名稱與識別碼（Identifier） | 作者／團隊 | 最新版本 | 最低 KiCad | 授權 | 中文內容說明與適用對象 |
| :---: | :---: | :--- | :--- | :---: | :---: | :---: | :--- |
| 1 | ![SparkFun KiCad Libraries](icons/com.github.sparkfun.SparkFun-KiCad-Libraries.png) | **[SparkFun KiCad Libraries](https://github.com/sparkfun/SparkFun-KiCad-Libraries)**<br>`com.github.sparkfun.SparkFun-KiCad-Libraries` | SparkFun | `10.0.0` | ≥ 7.0 | CC-BY-4.0 | SparkFun 官方精選元件庫：收錄 SparkFun 開發板長年實證常用的各類元件，結合 KiCad 標準零件、SparkFun 專屬優化封裝與開源 3D 模型。 |
| 2 | ![KiCad FabLib](icons/org.fabcloud.gitlab.electronics.kicad.png) | **[KiCad FabLib](https://gitlab.fabcloud.org/pub/libraries/electronics/kicad)**<br>`org.fabcloud.gitlab.electronics.kicad` | Krisjanis Rijnieks and Fab Academy Community | `0.0.3` | ≥ 8.0 | CC-BY-4.0 | 全球 Fab Lab 創客實驗室標準庫（KiCad FabLib）：與全球超過 2,000 間 Fab Lab 官方標準庫存（Fab Inventory）進行 1:1 零件映射，方便教學與在地快速打樣。 |
| 3 | ![Alternate Kicad Library](icons/com.github.dawidcislo.alternate-kicad-library.png) | **[Alternate Kicad Library](https://github.com/DawidCislo/Alternate-KiCad-Library)**<br>`com.github.dawidcislo.alternate-kicad-library` | Dawid Cisło | `4.0.1` | ≥ 8.0 | CC-BY-SA | 高可讀性美學強化元件庫：專為創客與業餘愛好者打造，重新設計更直覺美觀的原理圖符號與高辨識度 PCB 封裝，提升圖面閱讀體驗。 |
| 4 | ![Simple Libraries](icons/com.github.Sajitha-Aldeniya.KiCad-Simple-Libraries.png) | **[Simple Libraries](https://github.com/Sajitha-Aldeniya/KiCad-Simple-Libraries)**<br>`com.github.Sajitha-Aldeniya.KiCad-Simple-Libraries` | Sajitha Aldeniya | `0.5` *(開發版)* | ≥ 7 | CC-BY-SA-4.0 | 新手友善直覺命名元件庫：將常見電阻、電容等基礎零件直接以數值命名（如 `10k`、`100ohm`），降低初學者入門選用符號與封裝的門檻。 |
| 5 | ![SMD Electrónica](icons/ar.com.smdelectronica.libreria.png) | **[SMD Electrónica](https://smdelectronica.com.ar)**<br>`ar.com.smdelectronica.libreria` | SMD Electrónica | `1.0` | ≥ 9.0 | CC-BY-SA-4.0 | 阿根廷電子零件商 SMD Electrónica 官方整合庫：每顆零件皆已預先綁定原理圖符號、PCB 封裝與 3D 模型（VRML + STEP），涵蓋常用電阻電容、二極體、BJT/MOSFET 等。 |
| 6 | ![CB KiCAD Libraries](icons/com.github.circuitbreakersrobotics.CB-KiCAD-Libraries.png) | **[CB KiCAD Libraries](https://github.com/circuitbreakersrobotics/CB_KiCAD_Libraries)**<br>`com.github.circuitbreakersrobotics.CB-KiCAD-Libraries` | CircuitBreakers Robotics | 無可用版本 | — | CC-BY-SA-4.0 | CircuitBreakers Robotics 新手入門常用電子零件庫（目前官方庫內無活躍發佈版本）。 |

### 2.2 特定應用領域硬體庫（音訊、鍵盤滑鼠、模組與板邊 USB-C）（6 款）

| # | 圖示 | 元件庫名稱與識別碼（Identifier） | 作者／團隊 | 最新版本 | 最低 KiCad | 授權 | 中文內容說明與適用對象 |
| :---: | :---: | :--- | :--- | :---: | :---: | :---: | :--- |
| 1 | ![4ms Kicad Libraries](icons/com.github.4ms.4ms-kicad-lib.png) | **[4ms Kicad Libraries](https://github.com/4ms/4ms-kicad-lib)**<br>`com.github.4ms.4ms-kicad-lib` | 4ms Company | `1.1.0` | ≥ 10.0 | Unlicense | 類比與數位音訊（DSP Audio）專業元件庫：由模組化合成器大廠 4ms Company 維護，收錄大量音訊電路專用 IC、電位器、插座符號與封裝，多數符號內建製造商與料號資訊。 |
| 2 | ![Keyswitch Kicad Library](icons/com.github.perigoso.keyswitch-kicad-library.png) | **[Keyswitch Kicad Library](https://github.com/perigoso/keyswitch-kicad-library)**<br>`com.github.perigoso.keyswitch-kicad-library` | Rafael Silva (perigoso) | `2.4` | ≥ 5.1 | CC-BY-SA-4.0 | 機械鍵盤軸體封裝大全：自動生成並涵蓋 Cherry MX（定位板與 PCB 固定）、Alps/Matias、MX+Alps 複合焊盤、凱華 Kailh Choc 矮軸等主流鍵盤軸體封裝。 |
| 3 | ![openinput library](icons/com.github.openinput-fw.openinput-kicad-library.png) | **[openinput library](https://opencollective.com/openinput)**<br>`com.github.openinput-fw.openinput-kicad-library` | Rafael Silva (perigoso) | `0.3` *(測試版)* | ≥ 6.0 | CC-BY-4.0 | 開源輸入裝置（電競滑鼠／軌跡球）專用庫：收錄光學追蹤感測器（Optical Sensors）、微動開關與滾輪編碼器等輸入周邊專用符號與封裝。 |
| 4 | ![KiCad Library for Arduino Modules](icons/com.github.alarm-siren.arduino-kicad-library.png) | **[KiCad Library for Arduino Modules](https://github.com/Alarm-Siren/arduino-kicad-library)**<br>`com.github.alarm-siren.arduino-kicad-library` | Nicholas Parks Young | `4.2.0` | ≥ 6.0 | CC-BY-SA-4.0 | Arduino 開發板模組符號與封裝庫：收錄大多數常見 Arduino 開發板與擴充模組的原理圖符號及母板插槽封裝，方便將 Arduino 直接作為子模組設計於載板上。 |
| 5 | ![SiFli Library](icons/com.github.OpenSiFli.kicad-libraries.png) | **[SiFli Library](https://github.com/OpenSiFli/kicad-libraries)**<br>`com.github.OpenSiFli.kicad-libraries` | HalfSweet | `1.0.0` | ≥ 9.0 | CC-BY-SA-4.0 | 思澈科技（SiFli）SoC 與模組官方庫：包含 SiFli 低功耗藍牙／智慧穿戴晶片與模組系列的原理圖符號、依原廠規格書設計的建議焊盤封裝與 3D 模型。 |
| 6 | ![PCB Edge USB-C](icons/com.github.anasmalas.pcb-edge-usb-c.png) | **[PCB Edge USB-C](https://github.com/AnasMalas/pcb-edge-usb-c)**<br>`com.github.anasmalas.pcb-edge-usb-c` | Anas Malas | `2.0.0` | ≥ 10.0 | CC0-1.0 | 免零件 PCB 板邊直插 USB Type-C 母座庫：利用 0.6 mm 或 0.8 mm 薄型 PCB 板邊金手指直接構成 USB-C 母座，提供 10 腳（純供電）、14 腳（含 USB 2.0 資料）與 24 腳完整版符號與封裝。 |

### 2.3 國際標準、SPICE 模擬與經典電子雜誌風格符號庫（4 款）

| # | 圖示 | 元件庫名稱與識別碼（Identifier） | 作者／團隊 | 最新版本 | 最低 KiCad | 授權 | 中文內容說明與適用對象 |
| :---: | :---: | :--- | :--- | :---: | :---: | :---: | :--- |
| 1 | ![Generic Symbol Library](icons/com.gitlab.franzee.kicad-addons.generic.png) | **[Generic Symbol Library](https://gitlab.com/franzee/kicad-addons/)**<br>`com.gitlab.franzee.kicad-addons.generic` | franzee | `0.6.0` | ≥ 6.0 | CC0-1.0 | 國際標準通用積木與 SPICE 模擬符號庫：相容 IEC/IEEE/ANSI/DIN 等多國標準（含美規鋸齒電阻、彎曲電容、線圈電感與邏輯閘符號），適合電路模擬與自建零件基底。 |
| 2 | ![Elektuur Style Symbol Library](icons/com.gitlab.mgyger.elektuur.png) | **[Elektuur Style Symbol Library](https://gitlab.com/mgyger/kicad-addons/)**<br>`com.gitlab.mgyger.elektuur` | mgyger | `0.7.0` | ≥ 7.0 | CC0-1.0 | 經典《Elektuur / Elektor》雜誌風格通用符號庫（mgyger 維護 KiCad 7+ 更新版）：針對新版 KiCad 更新的經典雜誌風格電路圖與 SPICE 模擬通用符號及封裝。 |
| 3 | ![Elektuur Style Symbol Library](icons/com.gitlab.franzee.kicad-addons.elektuur.png) | **[Elektuur Style Symbol Library](https://gitlab.com/franzee/kicad-addons/)**<br>`com.gitlab.franzee.kicad-addons.elektuur` | franzee | `0.6.4` | ≥ 6.0 | CC0-1.0 | 經典《Elektuur / Elektor》雜誌風格通用符號庫（franzee 維護版）：重現 1970 末至 1990 初期經典歐系電子雜誌圓潤清晰的電路圖符號，接腳對齊 100 mil 格點，適合技術文件繪製與 SPICE 模擬。 |
| 4 | ![Nuova Elettronica Symbols Library](icons/com.github.tormyvancool.NuovaElettronica.png) | **[Nuova Elettronica Symbols Library](https://github.com/tormyvancool/NuovaElettronica)**<br>`com.github.tormyvancool.NuovaElettronica` | Tormy Van Cool | `2.2` | ≥ 9.0 | CC0-1.0 | 義大利傳奇電子雜誌《Nuova Elettronica》復古符號庫：重現風靡歐洲數十年的經典義大利電子雜誌專屬原理圖符號風格。 |

### 2.4 外掛工作流配套專用封裝庫（3 款）

| # | 圖示 | 元件庫名稱與識別碼（Identifier） | 作者／團隊 | 最新版本 | 最低 KiCad | 授權 | 中文內容說明與適用對象 |
| :---: | :---: | :--- | :--- | :---: | :---: | :---: | :--- |
| 1 | ![KiKit Library](icons/com.github.yaqwsx.kikit-library.png) | **[KiKit Library](https://github.com/yaqwsx/KiKit)**<br>`com.github.yaqwsx.kikit-library` | Jan Mrázek | `1.6.0` | ≥ 7.0 | MIT | KiKit 拼板標註專用符號與封裝庫：提供 KiKit 自動拼板時在板面上放置郵票孔連接橋（Tab）、拼板基準點等標註所需的專用符號與封裝。 |
| 2 | ![KiMesh](icons/de.jaseg.kimesh.footprints.png) | **[KiMesh](https://jaseg.de/projects/kimesh)**<br>`de.jaseg.kimesh.footprints` | jaseg | `1.1.0` | ≥ 7.99 | CERN-OHL | KiMesh 防拆安全網格專用封裝庫：搭配 `KiMesh` 外掛使用的端點與連接封裝套件。 |
| 3 | ![Kikakuka Footprints](icons/com.github.buganini.kikakuka-footprints.png) | **[Kikakuka Footprints](https://github.com/buganini/Kikakuka)**<br>`com.github.buganini.kikakuka-footprints` | Buganini Chiu | `7.5` | ≥ 10.0 | MIT | Kikakuka 工作流專用封裝庫：提供 FreekiCAD 機構組裝對位用的 `CouplerFixed`、`CouplerMoving`、`CouplerAt` 耦合器封裝，以及製造規劃器用的變數與字串樣板封裝。 |

---

## 四、第三部分：配色主題（Color Themes，共 20 款）

> **套用方式**：於 PCM 安裝主題後，前往原理圖編輯器或 PCB 編輯器的 `偏好設定（Preferences） > 配色（Colors）`，即可在主題清單中一鍵切換。

### 3.1 深色配色主題（Dark Themes，共 14 款）

| # | 圖示 | 主題名稱與識別碼（Identifier） | 作者 | 最新版本 | 最低 KiCad | 授權 | 視覺風格與配色特色 |
| :---: | :---: | :--- | :--- | :---: | :---: | :---: | :--- |
| 1 | *(無圖示)* | **[KiCadMaxColors](https://github.com/maximekahn/KiCadMaxColors)**<br>`com.maximekahn.kicadmaxcolors` | Maxime Kahn | `1.0.0` | ≥ 6.0 | CC0-1.0 | 全編輯器統一深色主題（背景 `#1e1e1e`）：讓原理圖、符號編輯器、PCB 與封裝編輯器擁有完全一致協調的深色調色盤。 |
| 2 | ![Tokyo Night](icons/com.github.kevontheweb.tokyo-night-kicad-theme.png) | **[Tokyo Night](https://github.com/kevontheweb/tokyo-night-kicad-theme)**<br>`com.github.kevontheweb.tokyo-night-kicad-theme` | Kevin | `2025.02.05` | ≥ 8.0 | MIT | 移植自 VS Code 超人氣主題 Tokyo Night：以東京夜景霓虹為靈感的俐落深色配色。 |
| 3 | ![Skyline](icons/com.github.clovergit.kicad-theme-skyline.png) | **[Skyline](https://github.com/clovergit/kicad-theme-skyline)**<br>`com.github.clovergit.kicad-theme-skyline` | CloverGit | `1.0.1` | ≥ 7.0 | MIT | 靈感源自 Altium Circuit Studio 的科技感深色專業主題（Skyline）。 |
| 4 | ![Monokai High Contrast](icons/com.github.74th.kicad-highcontrast-monokai-theme.monokai-high-contrast.png) | **[Monokai High Contrast](https://github.com/74th/kicad-highcontrast-monokai-theme)**<br>`com.github.74th.kicad-highcontrast-monokai-theme.monokai-high-contrast` | Atsushi Morimoto (@74th) | `1.0.1` | ≥ 6.00 | MIT | 高對比度 Monokai 深色主題：強化走線與不同圖層間的色彩區隔度，降低長時間檢視高密度板的眼部疲勞。 |
| 5 | ![Gruvbox](icons/com.github.alexanderbrevig.kicad-gruvbox-theme.png) | **[Gruvbox](https://github.com/alexanderbrevig/kicad-gruvbox-theme)**<br>`com.github.alexanderbrevig.kicad-gruvbox-theme` | Alexander Brevig | `1.1` | ≥ 6 | MIT | 將程式開發界極受歡迎的復古暖調深色主題 Gruvbox 移植至 KiCad。 |
| 6 | ![Nord Theme](icons/com.github.pointhi.kicad-color-schemes.nord.png) | **[Nord Theme](https://github.com/pointhi/kicad-color-schemes)**<br>`com.github.pointhi.kicad-color-schemes.nord` | Jordi Pakey-Rodriguez | `1.1` | ≥ 5.99 | CC0-1.0 | 北歐極簡冷色調 Nord 深色主題：採用低飽和冰藍與灰階基底，視覺柔和舒適。 |
| 7 | ![Solarized Dark Theme](icons/com.github.pointhi.kicad-color-schemes.solarized-dark.png) | **[Solarized Dark Theme](https://github.com/pointhi/kicad-color-schemes)**<br>`com.github.pointhi.kicad-color-schemes.solarized-dark` | Thomas Pointhuber | `1.2` | ≥ 5.99 | CC0-1.0 | 經典 Solarized Dark 科學護眼深色主題（基於 Ethan Schoonover 色彩規範）。 |
| 8 | ![wDark Theme](icons/com.github.pointhi.kicad-color-schemes.wdark.png) | **[wDark Theme](https://github.com/pointhi/kicad-color-schemes)**<br>`com.github.pointhi.kicad-color-schemes.wdark` | Jan Vykydal | `1.0` | ≥ 5.99 | CC0-1.0 | 靈感源自 Atom / VS Code One Dark 的均衡深色主題（由 wykys 設計）。 |
| 9 | ![Rosé Pine](icons/com.github.alphaom33.kicad-rose-pine-theme.png) | **[Rosé Pine](https://github.com/alphaom33/kicad-rose-pine-theme)**<br>`com.github.alphaom33.kicad-rose-pine-theme` | Matthew Borchert | `2.0` | ≥ 6 | MIT | Rosé Pine 極簡低彩度松木玫瑰深色主題：兼具柔和質感與現代極簡風格。 |
| 10 | ![Arcana](icons/net.lethalbit.arcana.png) | **[Arcana](https://github.com/lethalbit/arcana-kicad)**<br>`net.lethalbit.arcana` | Aki Van Ness | `2024.02.25` | ≥ 7.0 | CC-BY-NC-SA-4.0 | 深邃且色彩鮮明飽和高對比的現代深色主題（由 @lethalbit 設計）。 |
| 11 | ![dragonmux (Dark)](icons/network.dragonmux.dragonmux.png) | **[dragonmux (Dark)](https://github.com/dragonmux/kicad-dragonmux-theme)**<br>`network.dragonmux.dragonmux` | Rachel Mant | `2025.09.26` | ≥ 9.0 | CC0-1.0 | 專為 KiCad 9+ 打造的柔和沉穩深色配色主題（由 dragonmux 設計）。 |
| 12 | ![Vampire](icons/com.github.2231puppy.kicad-vampire.png) | **[Vampire](https://github.com/2231puppy/kicad-vampire)**<br>`com.github.2231puppy.kicad-vampire` | 2231puppy | `0.1` *(測試版)* | ≥ 7.0 | MIT | Vampire 吸血鬼暗紫粉紅深色主題：衍生自 Dracula（德古拉）配色並加入 PCM 安裝支援。 |
| 13 | ![Witch Hazel](icons/codes.thea.witchhazel.png) | **[Witch Hazel](https://github.com/theacodes/witchhazel)**<br>`codes.thea.witchhazel` | Alethea Katherine Flowers | `2022.11.18` | ≥ 6.0 | Apache-2.0 | Witch Hazel 夢幻暗紫羅蘭深色主題（由 @theacodes 設計）。 |
| 14 | ![Eagle Dark Theme](icons/com.github.pointhi.kicad-color-schemes.eagle-dark.png) | **[Eagle Dark Theme](https://github.com/pointhi/kicad-color-schemes)**<br>`com.github.pointhi.kicad-color-schemes.eagle-dark` | Rachel Mant | 無可用版本 | — | CC0-1.0 | 致敬經典 Autodesk EAGLE CAD 深色佈局視覺習慣的配色主題（目前官方庫內無活躍發佈版本）。 |

### 3.2 淺色、手繪紙筆、復古雜誌與黑白列印主題（Light & Print Themes，共 6 款）

| # | 圖示 | 主題名稱與識別碼（Identifier） | 作者 | 最新版本 | 最低 KiCad | 授權 | 視覺風格與配色特色 |
| :---: | :---: | :--- | :--- | :---: | :---: | :---: | :--- |
| 1 | ![wLight Theme](icons/com.github.pointhi.kicad-color-schemes.wlight.png) | **[wLight Theme](https://github.com/pointhi/kicad-color-schemes)**<br>`com.github.pointhi.kicad-color-schemes.wlight` | Jan Vykydal | `1.1` | ≥ 5.99 | CC0-1.0 | 靈感源自 Altium Designer 經典淺色原理圖風格的明亮主題（由 wykys 設計）。 |
| 2 | ![Solarized Light Theme](icons/com.github.pointhi.kicad-color-schemes.solarized-light.png) | **[Solarized Light Theme](https://github.com/pointhi/kicad-color-schemes)**<br>`com.github.pointhi.kicad-color-schemes.solarized-light` | Thomas Pointhuber | `1.2` | ≥ 5.99 | CC0-1.0 | 經典 Solarized Light 暖白護眼淺色主題（基於 Ethan Schoonover 色彩規範）。 |
| 3 | ![Gruvbox Light](icons/com.github.hza2002.kicad-gruvbox-light-theme.png) | **[Gruvbox Light](https://github.com/hza2002/kicad-gruvbox-light-theme)**<br>`com.github.hza2002.kicad-gruvbox-light-theme` | Bill Hu | `1.0` | ≥ 6 | MIT | Gruvbox Light 暖米色復古護眼淺色主題，適合明亮環境下繪製原理圖。 |
| 4 | ![Hartia Theme](icons/com.gitlab.antto.kicad-themes.hartia.png) | **[Hartia Theme](https://gitlab.com/antto/kicad-themes)**<br>`com.gitlab.antto.kicad-themes.hartia` | Anton Savov | `1.1` | ≥ 6.0 | CC0-1.0 | 紙筆手繪墨水風格原理圖主題（Hartia）：深墨色元件符號、藍墨水走線與數值、紅墨水網路標籤與鮮黃色選取高亮，搭配線條格點宛如工程紙手稿。 |
| 5 | ![Nuova Elettronica - Theme](icons/com.github.tormyvancool.NuovaElettronica.Theme.png) | **[Nuova Elettronica - Theme](https://github.com/tormyvancool/NuovaElettronica/tree/main/Theme)**<br>`com.github.tormyvancool.NuovaElettronica.Theme` | Tormy Van Cool | `1.0` | ≥ 8.0 | CC0-1.0 | 義大利經典電子雜誌《Nuova Elettronica》復古印刷配色主題（推薦搭配同名符號庫使用）。 |
| 6 | ![Black-White Theme](icons/com.github.pointhi.kicad-color-schemes.black-white.png) | **[Black-White Theme](https://github.com/pointhi/kicad-color-schemes)**<br>`com.github.pointhi.kicad-color-schemes.black-white` | Thomas Pointhuber | `1.2` | ≥ 5.99 | CC0-1.0 | 黑白高對比列印專用主題：專為黑白雷射列印與技術文件截圖輸出最佳化。 |

---

## 五、附錄：PCM 安裝設定指南、常見注意事項與上架流程

### 1. 如何在 KiCad 安裝、更新與啟用官方套件

1. **開啟管理員**：在 KiCad 專案管理主視窗點擊 **`外掛與內容管理員（Plugin and Content Manager）`** 圖示（或由選單 `工具 > 外掛與內容管理員` 進入）。
2. **篩選與安裝**：上方分頁可切換 **外掛（Plugins）**、**元件庫（Libraries）** 與 **配色主題（Color Themes）**，輸入關鍵字找到目標套件後點擊 **`安裝（Install）`**，最後點擊右下角 **`套用變更（Apply Pending Changes）`** 即可自動下載並驗證 SHA-256。
3. **啟用 KiCad 9 / 10 IPC API 外掛**：若安裝的是新一代 `IPC` 架構外掛，請進入 `偏好設定（Preferences） > 外掛（Plugins）`，勾選 **`啟用 KiCad API（Enable KiCad API）`** 後重新啟動編輯器。
4. **離線手動安裝**：可前往套件專案首頁 Releases 下載 `-pcm.zip` 套件包，再透過 PCM 底部的 **`從檔案安裝（Install from File...）`** 匯入。

### 2. 常見問題與排錯注意事項

- **外部程式依賴**：部分進階模擬或佈線套件需額外安裝外部求解器或執行環境（例如 `Freerouting` v2.6+ 在部分舊環境或獨立執行時使用 Java JRE 25；`Z2Labs EMS` / `kicad2ant` / `LW Antenna Check` 需搭配 **openEMS**；`KiPEX` 需搭配 **FastHenry**；`Xyce Simulation Plugin` 需安裝 **Xyce**）。
- **跨電腦協作可攜性**：若專案使用了 PCM 第三方元件庫，建議在分享專案前使用 **`Localize Dependencies`** 或 **`Bakery`** 外掛將符號、封裝與 3D 模型一鍵本地化至專案資料夾內。

### 3. 開發者申請上架官方 PCM 套件庫流程摘要

1. 依 [KiCad 官方 Addons 開發文件](https://dev-docs.kicad.org/en/addons/) 建立包含 `metadata.json` 的 ZIP 套件包並發佈至具備直接下載網址的平台（如 GitHub / GitLab Releases）。
2. Fork 官方提交庫 [`gitlab.com/kicad/addons/metadata`](https://gitlab.com/kicad/addons/metadata)，在 `packages/<套件識別碼>/` 下放入含 `download_url` 與 `download_sha256` 的 `metadata.json` 及 64×64 `icon.png`（可使用 `python tools/packager.py` 驗證）。
3. 推送分支通過 GitLab CI 自動驗證後提交 **Merge Request**，合併後官方 `repository` 的每日排程 CI 即會自動收錄上線。
