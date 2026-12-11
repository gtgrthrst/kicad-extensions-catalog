# KiCad 官方擴充套件完整目錄（繁體中文）

> **語言切換**：繁體中文（本頁）｜ [English (`README.en.md`)](README.en.md) ｜ [雙語總覽 (`README.md`)](README.md) ｜ [JSON](data/packages.json) ｜ [CSV](data/packages.csv)

本清單彙整自 KiCad 官方外掛與內容管理員（PCM）儲存庫（`https://repository.kicad.org/repository.json`），資料快照時間：**2026-12-04 11:01:48 UTC**，共收錄 **156** 個官方套件：

- **外掛程式（Plugins）**：118 個（其中 **27** 個已採用 KiCad 9/10 新一代 `IPC` API，**30** 個專為 KiCad 10+ 打造）
- **元件庫（Libraries）**：18 個
- **配色主題（Color Themes）**：20 個

## 目錄索引

| # | 分類（繁體中文） | Category (English) | 數量 |
|---:|---|---|---:|
| 1 | [製造檔案匯出、報價與 DFM](#cat-fab) | Fabrication, Export, Quoting & DFM | 28 |
| 2 | [自動佈線與逃逸扇出](#cat-autoroute) | Autorouting & Fanout | 6 |
| 3 | [佈局、擺放與階層重用](#cat-placement) | Placement, Layout & Hierarchical Reuse | 13 |
| 4 | [走線編輯、過孔縫合與銅皮處理](#cat-routing) | Routing Helpers, Via Stitching & Copper | 15 |
| 5 | [射頻、電磁、SI/PI、熱分析與電路模擬](#cat-sim) | RF, EM, SI/PI, Thermal & Circuit Simulation | 12 |
| 6 | [BOM、零件採購、變體與元件庫管理](#cat-bom_lib) | BOM, Sourcing, Variants & Library Management | 9 |
| 7 | [文件、腳位圖與 3D 渲染視覺化](#cat-doc_render) | Documentation, Pinouts & 3D Rendering | 9 |
| 8 | [絲印、標籤、藝術圖案與面板設計](#cat-silk_art) | Silkscreen, Labels, Artwork & Panels | 8 |
| 9 | [機械鍵盤、線圈、馬達與專用產生器](#cat-special) | Keyboards, Coils, Motors & Generators | 8 |
| 10 | [專案工作流、檢核、匯入轉換與工具](#cat-workflow) | Workflow, Verification, Importers & Tools | 10 |
| 11 | [元件庫（符號／封裝／3D）](#cat-library) | Component Libraries | 18 |
| 12 | [配色主題](#cat-colortheme) | Color Themes | 20 |

---

<a id="cat-fab"></a>
## 製造檔案匯出、報價與 DFM（28）
*Fabrication, Export, Quoting & DFM*

| 名稱 | 版本 | KiCad | API | 授權 | 作者 | 說明（繁體中文） |
|---|---|---|---|---|---|---|
| [AISLER Push for KiCad](https://github.com/aislerhq/PushForKiCad) | `0.2.5` | 9.00+ | SWIG | MIT | AISLER B.V. | 一鍵將 KiCad 設計推送至德國 AISLER 進行快速打樣與 PCBA 貼片報價。 |
| [AIVON Plug-in for KiCad](https://github.com/Aivon-PCBA/Aivon-Plug-in-for-Kicad) | `1.0.0` | 6.00+ | SWIG | MIT | AIVON.COM | 自動匯出製造檔並一鍵傳送至 AIVON 取得線上 PCB／PCBA 報價。 |
| [AIVON Production Toolkit](https://github.com/Aivon-PCBA/Aivon-Fabrication-Toolkit-for-KiCad) | `1.0.0` | 6.00+ | SWIG | MIT | Aivon.com | 一鍵自動產生完整 PCB 生產所需製造檔案（AIVON 生產工具包）。 |
| [Component Position Exporter](https://github.com/thanhduongvs/kicad-component-position) | `1.0.1` | 10.0+ | `IPC` | MIT | Thanh Duong | 匯出支援 DNP 過濾與自然排序（Natural Sorting）的元件座標（Pick-and-Place）CSV 檔。 |
| [eC-registration panel & stencil](https://gitlab.com/Open-Hardware-Designs/kicad-ec-registration) | `1.3.1` | 8.0+ | SWIG | MIT | Open Hardware Designs | 自動加上符合 Eurocircuits eC-registration 規範的郵票邊框、3 mm 定位孔與對應鋼網外框。 |
| [Fabrication Toolkit](https://github.com/bennymeg/JLC-Plugin-for-KiCad) | `5.3.0` | 6.00+ | SWIG | Apache-2.0 | Benny Megidish | 嘉立創（JLCPCB）專用一鍵製造檔案工具包，自動輸出合規 Gerber、鑽孔、BOM 與 CPL 貼片座標檔。 |
| [gerber to order](https://github.com/asukiaaa/gerber_to_order) | `1.0.12` | 7.0+ | SWIG | MIT | Asuki Kono | 依各家板廠規則一鍵打包可直接下單的 Gerber ZIP 檔案。 |
| [Gerber Zipper 2](https://github.com/g200kg/kicad-gerberzipper2) | `2.0.7` | 9.0+ | `IPC` | MIT | g200kg | 支援多家 PCB 板廠格式，一鍵產生 Gerber、ZIP、BOM 與 POS 座標檔（KiCad 9+）。 |
| [gerber2png Plug-in for KiCad](https://github.com/fablabkerala/Gerber2Png-Plug-in-for-Kicad) | `1.1.0` | 6.00+ | SWIG | MIT | gerber2png | 一鍵匯出 Gerber、鑽孔與選配 BOM/座標檔，並直接開啟 Gerber2Png 網頁預覽與轉圖。 |
| [HQ DFM](https://github.com/Huaqiu-Electronics/kicad-hqdfm-plugin.git) | `3.0.0` | 9.0+ | SWIG | MIT | Huaqiu | 華秋 DFM 一鍵可製造性分析外掛，自動檢查 10 種以上 PCB 潛在製程風險。 |
| [HQ PCB](https://github.com/Huaqiu-Electronics/kicad-hqpcb-plugin.git) | `2.0.14` | 7.0+ | SWIG | MIT | Huaqiu | 華秋 PCB 一鍵擷取板材參數並於 KiCad 內即時取得打樣與貼片報價。 |
| [KiCAD Testpoints](https://github.com/TheJigsApp/kicad-testpoints-pcm) | `0.1.11` | 8.0+ | SWIG | LGPL-3.0 | The JigsApp | 讀取標記為測試點（Testpoint）的焊盤屬性，自動匯出含座標與網路資訊的測試點報表試算表。 |
| [Kicad2Gcode](https://github.com/andresarmento/kicad2gcode) | `1.0.0` | 6.0+ | SWIG | MIT | André Sarmento | 不經 Gerber／Excellon，直接從 PCB 編輯器匯出供 CNC 雕刻機切割外框與鑽孔的 GRBL 1.1 G-code。 |
| [KiCad用PCBGOGOプラグイ](https://github.com/pcbgogodev/PCBGOGO-JP-Plug-in-for-Kicad) | `N/A` | - | SWIG | MIT | PCBGOGO.jp | PCBGOGO 日本站一鍵報價下單外掛，自動上傳 PCB 製造檔案計算打樣與貼片價格。 |
| [KiKit](https://github.com/yaqwsx/KiKit) | `1.6.0` | 7.0+ | SWIG | MIT | Jan Mrázek | KiCad 知名自動化工具與外掛，支援不規則／規則拼板（Panelization）、一鍵製造輸出與繪圖自動化。 |
| [LionCircuits Fabrication Export](https://github.com/Murali8051/Lioncircuits-PCB-Toolkit) | `1.0.0` | 7.0–9.99 | SWIG | MIT | LionCircuits | 一鍵輸出符合 LionCircuits 命名規範的 Gerber、鑽孔、BOM、座標檔、IPC-D-356 網路表與互動式 BOM。 |
| [NextPCB](https://github.com/Huaqiu-Electronics/kicad-nextpcb-plugin.git) | `2.0.17` | 7.0+ | SWIG | MIT | Huaqiu | NextPCB（華秋國際站）一鍵擷取板材參數並即時取得打樣與 PCBA 線上報價。 |
| [NextPCB JP Kicad用プラグイン](https://gitlab.com/nextpcbofficial/NextPCB-JP-Plug-in-for-Kicad) | `N/A` | - | SWIG | MIT | jp.nextpcb.com | NextPCB 日本站一鍵匯出製造檔並線上報價下單外掛。 |
| [NextPCB Plug-in for KiCad](https://gitlab.com/nextpcbofficial/NextPCB-Plug-in-for-Kicad) | `N/A` | - | SWIG | MIT | NextPCB.com | NextPCB 一鍵傳送製造檔案啟動打樣與組裝下單外掛。 |
| [PCBGOGO Plug-in for KiCad](https://github.com/pcbgogodev/PCBGOGO-Plug-in-for-Kicad) | `N/A` | - | SWIG | MIT | PCBGOGO.com | PCBGOGO 國際站一鍵傳送設計檔進行打樣與貼片報價下單外掛。 |
| [PCBWay Fabrication Toolkit](https://github.com/pcbway/PCBWay-Fabrication-Toolkit-for-KiCad) | `1.0.5` | 6.00+ | SWIG | MIT | PCBWay.com | PCBWay 製造工具包，一鍵匯出合規 Gerber、BOM 與貼片座標（PNP）檔案至本機。 |
| [PCBWay Plug-in for KiCad](https://github.com/pcbway/PCBWay-Plug-in-for-Kicad) | `1.0.5` | 6.00+ | SWIG | MIT | PCBWay.com | PCBWay 一鍵上傳設計檔直接進行線上打樣與 PCBA 報價下單。 |
| [prefab-gate](https://github.com/danielboston38/prefab-gate) | `0.2.0` | 8.0+ | SWIG | MIT | Mark Dymek | 下單前自動把關工具：執行 `kicad-cli` DRC、鋪銅重填與原理圖一致性檢查，分類阻斷性錯誤並判定是否可發包。 |
| [Set Hole Diameter](https://github.com/seigedigital/setholediameterpluginforkicad) | `1.0.3` | 8.0+ | SWIG | GPL | Leander Seige (seige.digital GbR) | 一鍵將整張 PCB 所有插件焊盤孔徑統一設為指定尺寸（預設 0.8 mm），適合 DIY 鑽孔加工。 |
| [Sierra Quote Plugin](https://www.protoexpress.com/kicad-quote-plugin/) | `4.6` | 6.0.0+ | SWIG | GPL-3.0 | Sierra Circuits | 美國 Sierra Circuits 一鍵報價下單外掛，免手動輸出製造檔直接於 KiCad 內下單。 |
| [SparkFun KiCad CAMmer](https://github.com/sparkfun/SparkFun_KiCad_CAMmer) | `1.2.2` | 7.0+ | SWIG | MIT | SparkFun | SparkFun 出品的簡潔 CAM 工具，一鍵產生並壓縮 PCB 所需的 Gerber 與鑽孔檔。 |
| [SparkFun KiCad Panelizer](https://github.com/sparkfun/SparkFun_KiCad_Panelizer) | `1.4.3` | 7.0+ | SWIG | MIT | SparkFun | SparkFun 出品的簡易拼板工具，快速將單板轉換為含 V-Cut（V-score）分隔線的多聯拼板。 |
| [Stenchill](https://www.stenchill.com) | `26.8.1` | 8.0+ | SWIG | MIT | Thomas COTTARD | 一鍵匯出錫膏層與板框至 stenchill.com，產生可直接用 3D 列印機列印的 STL／3MF 簡易錫膏鋼網。 |

<a id="cat-autoroute"></a>
## 自動佈線與逃逸扇出（6）
*Autorouting & Fanout*

| 名稱 | 版本 | KiCad | API | 授權 | 作者 | 說明（繁體中文） |
|---|---|---|---|---|---|---|
| [Fanout Tool](https://github.com/thanhduongvs/kicad-fanout-tool) | `1.0.0` | 10.0+ | `IPC` | MIT | Thanh Duong | 為 SOIC、QFN、QFP、BGA 等高密度 IC 封裝自動執行逃逸佈線（Fanout）的 KiCad 10 外掛。 |
| [Freerouting](https://github.com/freerouting/freerouting/tree/master/integrations/KiCad) | `2.6.0` | 6.0+ | `IPC` | GPL-3.0 | Andras Fuchs | Freerouting 官方 KiCad 整合外掛（IPC 介面），呼叫強大的開源自動佈線器完成多層板佈線（需 Java JRE 25）。 |
| [KiCad Routing Tools](https://github.com/drandyhaas/KiCadRoutingTools) | `0.24.3` | 9.0+ | SWIG | MIT | Andy Haas | 以原生 Rust 核心加速的高速 A* 網格自動佈線器（比純 Python 快約 10 倍，支援八方向走線）。 |
| [OrthoRoute](https://github.com/bbenchoff/OrthoRoute) | `1.0.0` | 10.0+ | `IPC` | MIT | OrthoRoute contributors | KiCad 10 GPU 加速自動佈線器，採用 PathFinder 協商擁塞演算法與曼哈頓網格（支援 CUDA）。 |
| [Tracklayer autorouter](https://github.com/MichaelGaylor/Tracklayer) | `0.2.7` | 9.0+ | `IPC` | MIT | Mike Gaylor, Tiggy Engineering | 任意多層板自動佈線器，提供精確幾何（Shape）與網格雙引擎，單一步驟可復原並自動重填鋪銅。 |
| [Vulcan's Trials](https://github.com/InfernoEmbedded/vulcans-trials) | `1.0.0` | 8.0–10.0 | SWIG | GPL-3.0 | InfernoEmbedded | 結合原理圖感知模擬退火自動擺件與 Vulkan GPU 加速多層自動佈線的高效能外掛。 |

<a id="cat-placement"></a>
## 佈局、擺放與階層重用（13）
*Placement, Layout & Hierarchical Reuse*

| 名稱 | 版本 | KiCad | API | 授權 | 作者 | 說明（繁體中文） |
|---|---|---|---|---|---|---|
| [HierarchicalPCB](https://github.com/gauravmm/HierarchicalPcb) | `1.1.0` | 8.0+ | SWIG | MIT | Gaurav Manek | 階層式子電路板佈局工具，將子原理圖旁的參考子 PCB 佈局同步套用至主 PCB。 |
| [KLEPlacement](https://github.com/gauravmm/KLEPlacement) | `1.0.1` | 7.0+ | SWIG | MIT | Gaurav Manek | 依 Keyboard Layout Editor（KLE）檔案自動精準定位機械鍵盤按鍵封裝。 |
| [Layout Clone](https://github.com/MEY-26/kicad-layout-clone) | `0.3.6` | 10.0–10.0 | `IPC` | MIT | Mehmet Emin Yaman | KiCad 10 重複電路佈局與本地封裝編修複製工具，依連接關係精準同步多個重複通道。 |
| [Parts Placer](https://github.com/TheJigsApp/kicad-parts-placer-pcm) | `0.1.14` | 8.0+ | SWIG | LGPL-2.1 | The JigsApp | 透過試算表（CSV/Spreadsheet）以宣告式座標批次翻面、旋轉與精準擺放元件，方便機構件版本控管。 |
| [Place By Sch](https://github.com/sagarHackeD/Place_By_Sch_KiCad) | `2.2.0` | 6.0+ | SWIG | GPL-3.0 | Sagar Naik | 依據原理圖上的元件相對位置，自動將 PCB 封裝預先粗排就位以加速佈局。 |
| [Place Footprints](https://github.com/MitjaNemec/PlaceFootprints) | `5.0.0` | 10.0–10.1 | SWIG | GPL-2.0 | Mitja Nemec | 將連續編號或來自多階層子圖的封裝依直線、圓形或矩陣陣列精準排列（支援 KiCad 10）。 |
| [PosOrient](https://github.com/jacmie/PosOrient) | `2.0.0` | 8.0+ | SWIG | GPL-3.0 | jacmie | 互動式封裝座標與旋轉角度檢視／表格編輯工具，拖曳元件即可即時同步更新座標表。 |
| [Project Instances](https://github.com/OfficialDyray/projectinstances) | `1.3.3` | 9.0+ | SWIG | MIT | officialdyray | 將其他 KiCad 子專案以階層子圖方式匯入並多次複用其完整 PCB 佈局。 |
| [Replicate Layout](https://github.com/MitjaNemec/ReplicateLayout) | `5.0.1` | 10.0–10.1 | SWIG | GPL-2.0 | Mitja Nemec | 將單一階層子圖完成佈線的 PCB 區域，一鍵完整複製到其餘相同子圖實例（支援 KiCad 10）。 |
| [Save/Restore Layout](https://github.com/MitjaNemec/SaveRestoreLayout) | `4.0.0` | 9.0–9.1 | SWIG | GPL-2.0 | Mitja Nemec | 將單一階層子圖的局部 PCB 佈局儲存為可重用模組片段（Snippet），方便日後還原至其他專案。 |
| [Snap To Grid](https://github.com/sagarHackeD/Snap_To_Grid_KiCAD) | `3.1.0` | 6.0+ | SWIG | GPL-3.0 | Sagar Naik | 將所有已選取的封裝批次對齊至最接近的格點位置。 |
| [SubLayout](https://github.com/ducky64/SubLayout) | `0.2` | 8.0–10.0 | SWIG | BSD-3-Clause | Ducky Lin | 階層子圖佈局複製、儲存與載入外掛，亦支援無原理圖網路表流程的重複通道佈局。 |
| [Transform It](https://github.com/openscopeproject/TransformIt) | `1.2` | 7.0+ | SWIG | MIT | qu1ck | 仿繪圖軟體自由變形工具，支援在 PCB 編輯器批次縮放、鏡像與調整圖形、走線、鋪銅與封裝。 |

<a id="cat-routing"></a>
## 走線編輯、過孔縫合與銅皮處理（15）
*Routing Helpers, Via Stitching & Copper*

| 名稱 | 版本 | KiCad | API | 授權 | 作者 | 說明（繁體中文） |
|---|---|---|---|---|---|---|
| [Delisted] Length Matching | `N/A` | - | SWIG | MIT |  | [已下架] 走線長度計算器，用於輔助等長佈線計算。 |
| [Copper Filler](https://github.com/kicadlab/CopperFiller) | `1.2.0` | 9.0+ | SWIG | MIT | kicadlab | 在作用中銅層的空白區域自動填入非導通平衡銅塊圖案，改善蝕刻均勻性與減少蝕刻液消耗。 |
| [Cut tracks at line](https://github.com/tnaegele/KiCADCutTracksAtLine) | `1.1` | 8.0+ | SWIG | Apache | Tobias Naegele | 以指定線段作為切線，一次切斷所有與之相交的已選取走線。 |
| [kicad-action-scripts](https://github.com/jsreynaud/kicad-action-scripts) | `9.0.7` | 9.0–9.0 | SWIG | GPL-2.0 | jsreynaud | 包含過孔縫合（ViaStitching）與圓形鋪銅區域建立等實用 PCB 動作腳本集合。 |
| [kicad-splitplane](https://github.com/atuzlak/kicad-splitplane) | `0.8.0` | 9.0+ | `IPC` | MIT | Aleksandar Tuzlak | 當多組電源共用同一內層時，依過孔與插件孔位置自動將電源層分割為各網路獨立且連續的銅區。 |
| [Oktizer Action Plugin](https://gitlab.com/mgyger/kicad-addons) | `0.7.0` | 5.1–7.0 | SWIG | CC0-1.0 | mgyger | 將焊盤與過孔轉換為八角形倒角（類淚滴補強）外觀的動作外掛。 |
| [Round Tracks](https://github.com/mitxela/kicad-round-tracks) | `1.6` | 7.0.1+ | SWIG | Apache-2.0 | mitxela | 使用細分或原生圓弧將直角／折線走線平滑圓角化，特別適合軟板（FPC）與美觀走線。 |
| [SwapStubs](https://github.com/MitjaNemec/SwapStubs) | `1.0.8` | 8.0–9.1 | SWIG | GPL-2.0 | Mitja Nemec | 交換兩支腳位的飛線連線並同步交換原理圖標籤，保持 PCB 與原理圖完全一致。 |
| [T-Junction Teardrops](https://github.com/yuri-ncs/t-junction-teardrops) | `0.4.4` | 10.0+ | SWIG | MIT | Yuri Neves | KiCad 10 T 型走線交匯處自動補淚滴圓角（補足原生僅在線寬變化處加淚滴的限制）。 |
| [Thermal Relief Via](https://github.com/Hrybmo/ThermalReliefVia) | `0.1.3` | 7.0+ | SWIG | GPL-2.0 | John Hryb | 將已選取過孔替換為具熱釋放花焊盤結構的相同封裝，方便 DIY 雙面板手工穿線焊錫。 |
| [TraceForge](https://github.com/SamuelCicuitStudio/traceforge-kicad) | `0.12.8` | 10.0–10.0 | SWIG | MIT | Samuel Circuit Studio | KiCad 10 綜合工具包：整合訊號路徑時序、走線清理、圓角走線、精確旋轉、過孔縫合／陣列、RF 圍欄、BGA 扇出與製造檔打包。 |
| [Via Patterns](https://github.com/adamws/kicad-via-patterns) | `0.5` | 9.0+ | `IPC` | MIT | adamws | 依多種幾何陣列樣式快速批次擺放過孔。 |
| [Via Stitching](https://github.com/jOaSbA/via-stitching) | `4.0.0` | 10.0+ | `IPC` | GPL-3.0 | jOaSbA | 在指定網路（如頂底層 GND）重疊銅區自動填入整齊的縫合過孔陣列（支援 KiCad 6–10）。 |
| [ViaStitcher](https://github.com/weirdgyn/viastitcher) | `0.3.1` | 6.0+ | SWIG | MIT | Michele Santucci | 在選取的鋪銅區域內依可調間距、偏移與淨空規則自動填入縫合過孔網格。 |
| [Z2 Via Colino](https://github.com/z2labs/z2-via-colino) | `0.4.0` | 10.0+ | SWIG | MIT | Z2Labs | KiCad 10 DRC 優先的自適應過孔縫合工具：支援網格加缺口細化、電源層保護與預覽草稿審核。 |

<a id="cat-sim"></a>
## 射頻、電磁、SI/PI、熱分析與電路模擬（12）
*RF, EM, SI/PI, Thermal & Circuit Simulation*

| 名稱 | 版本 | KiCad | API | 授權 | 作者 | 說明（繁體中文） |
|---|---|---|---|---|---|---|
| [kicad2ant](https://github.com/sijah/kicad2ant) | `2.0.0` | 10.0+ | `IPC` | GPL-3.0 | Sijah AK | KiCad 10+ 印刷天線模擬外掛，透過 openEMS（FDTD）與 GNU Octave 計算 S11、頻寬、增益與場型。 |
| [KiPI](https://github.com/drewsum/KiPI) | `1.0.2` | 9.0.3+ | `IPC` | GPL-3.0 | Drew Maatman | 電源完整性（PI）模擬器：分析直流壓降（IR Drop）、交流 PDN 阻抗、焦耳發熱與電源耦合雜訊，並以 3D 銅皮視覺化。 |
| [kisi – SI/PI checks](https://github.com/riehlies/kisi) | `0.3.1` | 10.0+ | `IPC` | GPL-3.0 | David Riehl | KiCad 10 訊號與電源完整性（SI/PI）檢核工具，於瀏覽器檢視各網路阻抗、高速通道損耗／眼圖／偏斜與串擾。 |
| [LW Antenna Check](https://lwtech.org/kicad-plugin) | `1.2.6` | 7.0+ | SWIG | GPL-3.0 | Wattlet AS (lwtech) | PCB 天線效能檢核外掛，透過外部 LW RF Studio 計算天線 VSWR、輻射效率與增益。 |
| [Parasitics](https://github.com/Steffen-W/KiCad-Parasitics) | `2026.10.12` | 9.0+ | `IPC` | GPL-3.0 | Steffen Wittemeier | PCB 走線寄生參數分析外掛，選取兩點焊盤即可計算該段導線的電阻、電感等寄生特性。 |
| [PCB Heatmap](https://github.com/MEY-26/pcb-heatmap) | `0.3.4` | 10.0–10.0 | SWIG | MIT | Mehmet Emin Yaman | KiCad 10 本機互動式多層直流電流、壓降與板面預估溫度熱圖分析外掛。 |
| [RF-Tools](https://github.com/easyw/RF-tools-KiCAD) | `1.3.2` | 8.0+ | SWIG | GPL-2.0 | easyw | PCB 射頻設計工具組：含走線導圓角、焊盤／走線漸變（Taper）、防焊開窗擴展、線長計算、過孔圍欄與間距產生器。 |
| [ViaFence](https://github.com/ozzysv/ViaFence) | `1.1.0` | 9.0–10.0 | SWIG | GPL-3.0 | Sergiy Ozymok | 沿所選走線與圓弧兩側自動建立過孔圍欄（Via Fence），強化 EMI 屏蔽、RF 接地與回流路徑。 |
| [Xyce Simulation Plugin for KiCad](https://github.com/spice-projects/xyce-studio) | `1.4.3` | 10.0+ | SWIG | Apache-2.0 | SPICE Projects | 將美國 Sandia 國家實驗室高效能電路模擬器 Xyce 直接整合至 KiCad 10 原理圖編輯器。 |
| [Z0 Field Solver](https://gitlab.com/egloff-studio/z0-field-solver) | `0.3.0` | 10.0+ | `IPC` | GPL-3.0 | Egloff Studio | KiCad 10 IPC 本機 2D 電磁場求解器：讀取疊層計算單端／差分目標阻抗線寬間距、寫入設計規則並檢查已佈走線（內建繁／簡中、英、德介面）。 |
| [Z0 Wavelab](https://gitlab.com/egloff-studio/z0-wavelab) | `0.4.0` | 10.0+ | `IPC` | GPL-3.0 | Egloff Studio | KiCad 10 IPC 訊號完整性模擬分析：檢查走線長度／換層／90° 轉角／差分偏斜，並支援 TDR 波形動畫、蒙地卡羅良率與平面開槽分析（內建中文介面）。 |
| [Z2Labs EMS](https://github.com/z2labs/z2ems-kicad) | `0.3.0` | 10.0+ | `IPC` | GPL-3.0 | Zoltan Doczi (Z2Labs) | KiCad 10 內建 FDTD 全波電磁場模擬外掛（基於 openEMS）：設定埠口與疊層、預覽網格並計算 S 參數與板面電流電壓分佈。 |

<a id="cat-bom_lib"></a>
## BOM、零件採購、變體與元件庫管理（9）
*BOM, Sourcing, Variants & Library Management*

| 名稱 | 版本 | KiCad | API | 授權 | 作者 | 說明（繁體中文） |
|---|---|---|---|---|---|---|
| [Archive 3D Models](https://github.com/MitjaNemec/Archive3DModels) | `1.0.15` | 6.0–9.1 | SWIG | GPL-2.0 | Mitja Nemec | 將所有使用到的 3D 模型複製到專案本地子資料夾並自動重新對應路徑，方便跨電腦搬移。 |
| [Bakery](https://github.com/AdrianWest/Bakery) | `2.2.0` | 10.0–10.99 | SWIG | GPL-3.0 | Adrian West | 將全域符號、封裝、3D 模型與規格書自動本地化至專案專屬元件庫，確保 KiCad 10 專案完全可攜。 |
| [Component Search](https://github.com/Huaqiu-Electronics/kicad-hqsearch-plugin.git) | `1.0.3` | 8.0+ | SWIG | MIT | Huaqiu | 華秋電子一鍵電子元器件多維度搜尋與即時資訊查詢外掛。 |
| [impart GUI for KiCad](https://github.com/Steffen-W/Import-LIB-KiCad-Plugin) | `2026.10.12` | 9.0+ | `IPC` | GPL-3.0 | Steffen Wittemeier | 圖形化匯入工具，支援從 Octopart、Samacsys、UltraLibrarian、SnapEDA 與 EasyEDA（立創 EDA）匯入元件庫。 |
| [Interactive Html Bom](https://github.com/openscopeproject/InteractiveHtmlBom) | `2.12.0` | 6.0–10 | SWIG | MIT | qu1ck | 超熱門互動式 HTML BOM 產生器，在瀏覽器中雙向高亮元件清單與 PCB 位置，大幅加速手工焊接與檢料。 |
| [KiComLib Client](https://github.com/heronitec-solutions/kicomlib) | `2.0.1` | 10.0+ | SWIG | GPL-3.0 | Heronitec Solutions GmbH | 搭配 KiCad HTTP 元件庫運作的網頁端零件資料管理外掛，可維護料號、製造商與供應商訂購編號。 |
| [KiVar](https://github.com/markh-de/KiVar/blob/main/README.md) | `0.5.6` | 8.0+ | SWIG | MIT | Mark Hämmerling | 多維度 PCB 組裝變體（Assembly Variants）管理外掛，可依變體批次切換數值、欄位與 DNP 屬性。 |
| [Localize Dependencies](https://github.com/jOaSbA/localize-dependencies) | `1.0.3` | 10.0+ | `IPC` | GPL-3.0 | jOaSbA | KiCad 10+ IPC 專案依賴本地化工具（可還原），將外部符號、封裝與 3D 模型收進專案本機庫。 |
| [traces](https://github.com/usetraces/traces) | `2.0.0` | 10.0–10.0 | SWIG | MIT | traces | KiCad 10 零件採購與檢核助手：整合 JLCPCB/LCSC、Digi-Key、Mouser 查料、編輯原理圖中繼資料、檢視規格書與語意網路表檢查。 |

<a id="cat-doc_render"></a>
## 文件、腳位圖與 3D 渲染視覺化（9）
*Documentation, Pinouts & 3D Rendering*

| 名稱 | 版本 | KiCad | API | 授權 | 作者 | 說明（繁體中文） |
|---|---|---|---|---|---|---|
| [Board2Pdf](https://gitlab.com/dennevi/Board2Pdf) | `1.9.3` | 6.0–10.0 | SWIG | GPL-3.0 | Albin Dennevi | 透過自訂範本匯出多頁客製化 PCB PDF 文件（可組合不同圖層視圖與色彩模式）。 |
| [KiPng](https://github.com/max-eelabs/KiPng/issues) | `0.1.2` | 10.0+ | `IPC` | GPL-3.0 | Maxim Pavlov | 透過 KiCad 10 IPC API 與內建預設場景，快速匯出高品質 PCB 3D 渲染預覽圖。 |
| [PCB Assembly Guide](https://github.com/vpkrishnakumar/pcb-assembly-guide) | `1.0.0` | 8.0+ | SWIG | MIT | vpkrishnakumar | 產生單一 HTML 檔的逐步手工焊接指南，整合 KiCad 3D 模型視圖引導逐顆上件。 |
| [PCB to Fritzing Part](https://github.com/SteveMayze/KiCad2Fritzing) | `0.4.2` | 10.0+ | `IPC` | MIT | Steve Mayze | 將 KiCad PCB 佈局（封裝、焊盤與板框）匯出為 Fritzing 相容零件資源檔。 |
| [pcb2blender](https://github.com/30350n/pcb2blender) | `2.17.1` | 9.0–9.0 | SWIG | GPL-3.0 | Bobbe | 將 KiCad PCB 3D 模型匯出為 `.pcb3d` 並無縫匯入 Blender，快速製作商業級產品渲染圖。 |
| [Pinout Generator](https://github.com/CGrassin/kicad-pinout-generator) | `1.2` | 8.0+ | SWIG | MIT | Charles Grassin | 從 PCB 檔案擷取元件腳位定義，匯出為 Markdown、HTML、CSV、純文字或 WireViz 格式文件。 |
| [Pinout Image Generator](https://github.com/lou270/pinout-image-generator) | `1.4.0` | 10.0+ | SWIG | MIT | Louis Barbier | KiCad 10 自動腳位圖產生器，擷取焊盤、網路名與網路類別並疊加於頂視渲染圖輸出彩色標註圖。 |
| [PNG Export](https://github.com/tobiglaser/KiPNG) | `1.1.0` | 9.0.0+ | `IPC` | GPL-3.0 | Tobias Glaser | 免外部相依套件，直接於 PCB 編輯器依自訂視窗範圍與 DPI 匯出高解析 PNG 圖檔。 |
| [SpinRender](https://github.com/alsoknownasfoo/SpinRender) | `0.9.1` | 9.0+ | SWIG | GPL-3.0 | Foo Hoang | PCB 旋轉動畫渲染外掛，直接從 KiCad 專案製作高質感展示影片、GIF 與圖片序列。 |

<a id="cat-silk_art"></a>
## 絲印、標籤、藝術圖案與面板設計（8）
*Silkscreen, Labels, Artwork & Panels*

| 名稱 | 版本 | KiCad | API | 授權 | 作者 | 說明（繁體中文） |
|---|---|---|---|---|---|---|
| [Bulk hide silkscreen designators](https://github.com/ulikoehler/KiCADBulkHideSilkscreenDesignators) | `1.0.0` | 6.0+ | SWIG | CC0-1.0 | Uli Köhler | 一鍵批次隱藏所有已選取封裝的絲印位號（Reference Designator）。 |
| [Dial Scale FrontPanel Footprint Wizard](https://github.com/BatNoize/Dial-Scale-FrontPanel-Footprint-Wizard) | `0.2.0` | 8.00+ | SWIG | GPL-3.0 | BatNoize | 參數化旋鈕刻度與前面板封裝精靈，可自訂開孔、刻度線與標籤配置。 |
| [Hide References](https://github.com/joelsa/kicad-hide-references-plugin) | `1.0` | 7.0+ | SWIG | GPL-3.0 | Joel Schulz-Andres | 一鍵切換整張 PCB 所有元件絲印位號的顯示／隱藏狀態。 |
| [KiBuzzard](https://github.com/gregdavill/KiBuzzard) | `1.7.0` | 6.0+ | SWIG | MIT | Greg Davill | 自訂 TrueType 字型絲印標籤產生器，可快速建立帶底框的反白字體標籤封裝。 |
| [Kobee Studio](https://kobee.com.au) | `1.4.1` | 10.0+ | `IPC` | GPL-2.0 | Corey Busuttil | KiCad 10 PCB 美術與標示工作室，支援參數化標籤、圖示、腳位引線標註、排針覆蓋層、QR Code 與條碼。 |
| [Silk Reference Tools](https://github.com/sijah/kicad-silk-ref-center) | `2.1.0` | 9.0+ | `IPC` | MIT | Sijah AK | KiCad 9/10 IPC 絲印位號整理工具：單一對話框與單一步驟復原即可批次置中、移動、顯示／隱藏與調整位號字體大小。 |
| [Stretch](https://github.com/JarrettR/Stretch) | `1.3` | 8.0+ | SWIG | GPL-3.0 | Jarrett Rainier | KiCad 與 Inkscape 雙向藝術化 PCB 工作流：匯出至 SVG 自由排布元件與造型後再無縫回寫 KiCad。 |
| [TextPostionSize](https://github.com/HaydenHu/kicad-text-postion-size) | `1.0` | 8.0+ | SWIG | GPL-3.0 | Hayden Hu | 批次修改文字大小、位置與屬性的 PCB 文字增強編輯工具。 |

<a id="cat-special"></a>
## 機械鍵盤、線圈、馬達與專用產生器（8）
*Keyboards, Coils, Motors & Generators*

| 名稱 | 版本 | KiCad | API | 授權 | 作者 | 說明（繁體中文） |
|---|---|---|---|---|---|---|
| [AutoLED](https://github.com/black-ghost-off/AutoLED_kicad_plugin) | `1.0.0` | 7.0–10.99 | SWIG | MIT | black-ghost-off | 依 SVG/PNG/BMP 圖形輪廓自動將 WS2812／SMD LED 排成 2D 陣列，並輸出原理圖、PCB 與燈珠座標對照表。 |
| [Keyboard footprints placer](https://github.com/adamws/kicad-kbplacer) | `0.20` | 6.0+ | SWIG | GPL-3.0 | adamws | 機械鍵盤設計專用外掛，可依 KLE（Keyboard Layout Editor）設定自動擺放按鍵、二極體並完成矩陣佈線。 |
| [KiCAD Coil Generator](https://github.com/SK-Electronics-Consulting/kicad-coil-generators) | `1.2.0` | 8.0+ | SWIG | GPL-3.0 | SK Electronics Consulting | 多款平面 PCB 走線電感（線圈）參數化封裝精靈集合。 |
| [KiCoil](https://jaseg.de/projects/kicoil) | `0.11.1` | 9.00+ | SWIG | Apache-2.0 | jaseg | 平面電感與線圈產生器，支援圓形、矩形、扇形與匯入任意 SVG 輪廓的螺旋／環形線圈封裝。 |
| [KiMesh](https://jaseg.de/projects/kimesh) | `1.1.0` | 7.99+ | SWIG | GPL-3.0 | jaseg | 安全防篡改網格（Security Mesh）自動產生器，可在指定區域鋪設高密度防物理拆解偵測走線。 |
| [kimotor](https://github.com/cooked/kimotor) | `0.1.2` | 6.0+ | SWIG | GPL-2.0 | Stefano Cottafavi | PCB 定子平面馬達參數化設計與自動佈局外掛。 |
| [PCB Coil Creator](https://github.com/DIaLOGIKa-GmbH/kicad-coil-creator) | `2.1.3` | 8.00+ | SWIG | GPL-3.0 | Tim Goll & Jonas Wenner, DIaLOGIKa GmbH | 單層與多層 PCB 線圈產生器，可調整層數、線寬與圈數並直接放置或存為封裝。 |
| [Space-Filling_Curve](https://github.com/HaydenHu/Space-Filling-Curve) | `1.0` | 8.0+ | SWIG | GPL-3.0 | Hayden Hu | 空間填充曲線（Hilbert、Moore、Peano 曲線）走線產生器，支援方形、圓形與矩形外框。 |

<a id="cat-workflow"></a>
## 專案工作流、檢核、匯入轉換與工具（10）
*Workflow, Verification, Importers & Tools*

| 名稱 | 版本 | KiCad | API | 授權 | 作者 | 說明（繁體中文） |
|---|---|---|---|---|---|---|
| [Breadboard Builder](https://github.com/kerstensrobin/kicad-breadboard) | `1.2.21` | 9.0+ | SWIG | GPL-3.0 | Robin Kerstens | 教學用虛擬麵包板外掛：將原理圖零件擺上虛擬麵包板並依 KiCad 網路表驗證接線正確性。 |
| [Eagle Exhumer](https://github.com/z2labs/eagle-exhumer) | `0.9.21` | 10.0+ | SWIG | GPL-3.0 | Z2Labs | 一鍵將舊版 Autodesk EAGLE（4.x–9.x `.sch/.brd`）匯入 KiCad 10，含自動修復與對照來源 Gerber 的嚴格品質檢核。 |
| [Git plugin](https://github.com/adamws/kicad-git) | `0.3` | 7.0+ | SWIG | GPL-3.0 | adamws | 直接在 KiCad PCB 編輯器視窗內執行 Git 版本控制操作的外掛。 |
| [HoleFinder](https://github.com/ozzysv/HoleFinder) | `1.1` | 10.0+ | `IPC` | GPL-3.0 | Sergiy Ozymok | KiCad 10 IPC 鑽孔檢視外掛，可依孔徑或網路分組查詢所有鑽孔焊盤與過孔並快速定位聚焦。 |
| [KiNotes](https://pcbtools.xyz/tools/kinotes) | `1.5.2` | 9.0+ | SWIG | Apache-2.0 | PCBtools.xyz | 內嵌於 KiCad 的工程設計筆記外掛，支援自動儲存、智慧元件連結（Smart-Link）與工時追蹤。 |
| [KiSidian](https://github.com/Ahmed-mek/KiSidian) | `1.2.0` | 8.0+ | SWIG | Apache-2.0 | Ahmed Mikatonik | 仿 Obsidian 風格的 KiCad 內建 Markdown 雙欄即時預覽專案筆記外掛。 |
| [Net Class Clearance Matrix (NCCM)](https://github.com/Mage-Control-Systems-Ltd/NCCM) | `0.1.3` | 9.0+ | `IPC` | GPL-3.0 | Yiannis Michael | 網路類別間距矩陣（Net Class Clearance Matrix）圖形介面，方便批次建立不同網路類之間的自訂間距規則。 |
| [pcb-action-tools](https://github.com/easyw/kicad-action-tools) | `1.0.7` | 8.0+ | SWIG | GPL-2.0 | easyw | 實用 PCB 動作工具組：含孔環檢查、對齊格點、匯出製造座標、跨層搬移圖形與缺失 3D 模型檢查。 |
| [Schematic Blocks Plug-In](https://github.com/Sajitha-Aldeniya/KiCAD-Schematic-Blocks-Plugin) | `0.1` | 6+ | SWIG | MIT | Sajitha Aldeniya | 將常用原理圖電路存成電路區塊（Schematic Blocks），於同專案或跨專案快速重複呼叫。 |
| [VelaTrace](https://github.com/F-Blaze/VelaTrace) | `0.1.0` | 10.0+ | `IPC` | MIT | F-Blaze | KiCad 10 免費離線下單前快速檢查外掛：秒級抓出料號不符、JLCPCB 缺料、LED 忘加限流電阻等常見小錯。 |

<a id="cat-library"></a>
## 元件庫（符號／封裝／3D）（18）
*Component Libraries*

| 名稱 | 版本 | KiCad | 授權 | 作者 | 說明（繁體中文） |
|---|---|---|---|---|---|
| [4ms Kicad Libraries](https://github.com/4ms/4ms-kicad-lib) | `1.1.0` | 10.0+ | Unlicense | 4ms Company | 專注於類比與 DSP 音訊電子零件的 KiCad 符號與封裝庫（適用 KiCad 10+）。 |
| [Alternate Kicad Library](https://github.com/DawidCislo/Alternate-KiCad-Library) | `4.0.1` | 8.0+ | CC-BY-SA | Dawid Cisło | 強調原理圖與 PCB 可讀性與美觀度的常用元件庫，特別適合創客與個人專案。 |
| [CB KiCAD Libraries](https://github.com/circuitbreakersrobotics/CB_KiCAD_Libraries) | `N/A` | - | CC-BY-SA-4.0 | CircuitBreakers Robotics | 由 CircuitBreakers Robotics 整理、面向初學者的常用電子元件庫合集。 |
| [Elektuur Style Symbol Library](https://gitlab.com/franzee/kicad-addons/) | `0.6.4` | 6.0+ | CC0-1.0 | franzee | 1970–1990 年代歐洲《Elektuur／Elektor》雜誌風格通用符號庫，適合文件繪圖與 SPICE 模擬（KiCad 6+）。 |
| [Elektuur Style Symbol Library](https://gitlab.com/mgyger/kicad-addons/) | `0.7.0` | 7.0+ | CC0-1.0 | mgyger | 《Elektuur／Elektor》雜誌風格通用符號庫（KiCad 7+ 更新版），適合技術文件與 SPICE 模擬。 |
| [Generic Symbol Library](https://gitlab.com/franzee/kicad-addons/) | `0.6.0` | 6.0+ | CC0-1.0 | franzee | 相容 IEC/IEEE/ANSI/DIN 等國際標準的通用符號庫，適合 SPICE 模擬與建構基礎符號。 |
| [Keyswitch Kicad Library](https://github.com/perigoso/keyswitch-kicad-library) | `2.4` | 5.1+ | CC-BY-SA-4.0 | Rafael Silva (perigoso) | 機械鍵盤軸體封裝庫，涵蓋 Cherry MX、Alps/Matias、Kailh Choc 等多款定位板與 PCB 軸座封裝。 |
| [KiCad FabLib](https://gitlab.fabcloud.org/pub/libraries/electronics/kicad) | `0.0.3` | 8.0+ | CC-BY-4.0 | Krisjanis Rijnieks and Fab Academy Community | 與全球 Fab Lab 官方物料清單（Fab Inventory）相容的 KiCad 元件庫。 |
| [KiCad Library for Arduino Modules](https://github.com/Alarm-Siren/arduino-kicad-library) | `4.2.0` | 6.0+ | CC-BY-SA-4.0 | Nicholas Parks Young | Arduino 各系列開發板與模組的 KiCad 符號與封裝庫。 |
| [Kikakuka Footprints](https://github.com/buganini/Kikakuka) | `7.5` | 10.0+ | MIT | Buganini Chiu | 搭配 Kikakuka 與 FreekiCAD 機構對位流程使用的耦合器、變數與字串樣板封裝庫。 |
| [KiKit Library](https://github.com/yaqwsx/KiKit) | `1.6.0` | 7.0+ | MIT | Jan Mrázek | 搭配 KiKit 拼板自動化使用的標註符號與郵票孔／折斷邊（Tab）封裝庫。 |
| [KiMesh](https://jaseg.de/projects/kimesh) | `1.1.0` | 7.99+ | CERN-OHL | jaseg | 搭配 KiMesh 防篡改安全網格產生器使用的專屬封裝庫。 |
| [Nuova Elettronica Symbols Library](https://github.com/tormyvancool/NuovaElettronica) | `2.2` | 9.0+ | CC0-1.0 | Tormy Van Cool | 仿義大利經典雜誌《Nuova Elettronica》繪圖風格的原理圖符號庫。 |
| [openinput library](https://github.com/openinput-fw/openinput-kicad-library) | `0.3` | 6.0+ | CC-BY-4.0 | Rafael Silva (perigoso) | 專為滑鼠光學追蹤感測器、微動開關等輸入裝置零件整理的符號與封裝庫。 |
| [SiFli Library](https://github.com/OpenSiFli/kicad-libraries) | `1.0.0` | 9.0+ | CC-BY-SA-4.0 | HalfSweet | 思澈科技（SiFli）SoC 與無線模組官方符號、封裝與 3D 模型庫。 |
| [Simple Libraries](https://github.com/Sajitha-Aldeniya/KiCad-Simple-Libraries) | `0.5` | 7+ | CC-BY-SA-4.0 | Sajitha Aldeniya | 為電子初學者精簡整理的常用基礎電子元件庫。 |
| [SMD Electrónica](https://smdelectronica.com.ar) | `1.0` | 9.0+ | CC-BY-SA-4.0 | SMD Electrónica | 阿根廷 SMD Electrónica 元件商店官方庫，內含已綁定符號、封裝與 VRML/STEP 3D 模型的常用零件。 |
| [SparkFun KiCad Libraries](https://github.com/sparkfun/SparkFun-KiCad-Libraries) | `10.0.0` | 7.0+ | CC-BY-4.0 | SparkFun | SparkFun 官方維護的 KiCad 常用零件符號、特色封裝與開源 3D 模型庫。 |

<a id="cat-colortheme"></a>
## 配色主題（20）
*Color Themes*

| 名稱 | 版本 | KiCad | 授權 | 作者 | 說明（繁體中文） |
|---|---|---|---|---|---|
| [Arcana](https://github.com/lethalbit/arcana-kicad) | `2024.02.25` | 7.0+ | CC-BY-NC-SA-4.0 | Aki Van Ness | 由 @lethalbit 設計的深色高彩度配色主題。 |
| [Black-White Theme](https://github.com/pointhi/kicad-color-schemes) | `1.2` | 5.99+ | CC0-1.0 | Thomas Pointhuber | 專為列印與黑白輸出設計的高對比黑白配色主題。 |
| [dragonmux (Dark)](https://github.com/dragonmux/kicad-dragonmux-theme) | `2025.09.26` | 9.0+ | CC0-1.0 | Rachel Mant | 由 dragonmux 設計的 KiCad 9+ 深色配色主題。 |
| [Eagle Dark Theme](https://github.com/pointhi/kicad-color-schemes) | `N/A` | - | CC0-1.0 | Rachel Mant | 受 Autodesk EAGLE CAD 風格啟發的深色配色主題。 |
| [Gruvbox](https://github.com/alexanderbrevig/kicad-gruvbox-theme) | `1.1` | 6+ | MIT | Alexander Brevig | 改編自經典 Gruvbox 暖色調的 KiCad 深色主題。 |
| [Gruvbox Light](https://github.com/hza2002/kicad-gruvbox-light-theme) | `1.0` | 6+ | MIT | Bill Hu | 改編自經典 Gruvbox 暖色調的 KiCad 淺色主題。 |
| [Hartia Theme](https://gitlab.com/antto/kicad-themes) | `1.1` | 6.0+ | CC0-1.0 | Anton Savov | 仿手繪紙筆風格的原理圖配色主題（深墨符號、藍墨導線、紅墨標籤）。 |
| [KiCadMaxColors](https://github.com/maximekahn/KiCadMaxColors) | `1.0.0` | 6.0+ | CC0-1.0 | Maxime Kahn | 統一深色背景（#1e1e1e）的配色主題，涵蓋原理圖、PCB 與封裝編輯器。 |
| [Monokai High Contrast](https://github.com/74th/kicad-highcontrast-monokai-theme) | `1.0.1` | 6.00+ | MIT | Atsushi Morimoto (@74th) | 由 @74th 調校的高對比度 Monokai 深色主題。 |
| [Nord Theme](https://github.com/pointhi/kicad-color-schemes) | `1.1` | 5.99+ | CC0-1.0 | Jordi Pakey-Rodriguez | 基於北歐冷色調 Nord 調色盤的深色主題（由 @0xdec 設計）。 |
| [Nuova Elettronica - Theme](https://github.com/tormyvancool/NuovaElettronica/tree/main/Theme) | `1.0` | 8.0+ | CC0-1.0 | Tormy Van Cool | 重現義大利經典電子雜誌《Nuova Elettronica》風格的配色主題。 |
| [Rosé Pine](https://github.com/alphaom33/kicad-rose-pine-theme) | `1.0` | 6+ | MIT | Matthew Borchert | 移植自 Rosé Pine 柔和深色調色盤的 KiCad 主題。 |
| [Skyline](https://github.com/clovergit/kicad-theme-skyline) | `1.0.1` | 7.0+ | MIT | CloverGit | 受 Altium Circuit Studio 啟發、富有科技感的配色主題。 |
| [Solarized Dark Theme](https://github.com/pointhi/kicad-color-schemes) | `1.2` | 5.99+ | CC0-1.0 | Thomas Pointhuber | 基於 Ethan Schoonover 經典 Solarized 調色盤的深色主題。 |
| [Solarized Light Theme](https://github.com/pointhi/kicad-color-schemes) | `1.2` | 5.99+ | CC0-1.0 | Thomas Pointhuber | 基於 Ethan Schoonover 經典 Solarized 調色盤的淺色主題。 |
| [Tokyo Night](https://github.com/kevontheweb/tokyo-night-kicad-theme) | `2025.02.05` | 8.0+ | MIT | Kevin | 改編自 VS Code Tokyo Night、呈現東京夜景燈光的簡潔深色主題。 |
| [Vampire](https://github.com/2231puppy/kicad-vampire) | `0.1` | 7.0+ | MIT | 2231puppy | 分支自 Dracula 的暗紫色搭配粉紅高亮配色主題。 |
| [wDark Theme](https://github.com/pointhi/kicad-color-schemes) | `1.0` | 5.99+ | CC0-1.0 | Jan Vykydal | 由 wykys 設計、受 One Dark 啟發的深色主題。 |
| [Witch Hazel](https://github.com/theacodes/witchhazel) | `2022.11.18` | 6.0+ | Apache-2.0 | Alethea Katherine Flowers | 由 @theacodes 設計的深色柔和調色盤主題。 |
| [wLight Theme](https://github.com/pointhi/kicad-color-schemes) | `1.1` | 5.99+ | CC0-1.0 | Jan Vykydal | 由 wykys 設計、受 Altium 風格啟發的淺色主題。 |
