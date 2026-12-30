# Official KiCad Extensions & PCM Catalog (English)

> **Languages & Guides**: [繁體中文完整指南 (`KiCad_官方套件完整中文說明文件.md`)](KiCad_官方套件完整中文說明文件.md) | [繁體中文目錄 (`README.zh-TW.md`)](README.zh-TW.md) | English (this page) | [Bilingual Overview (`README.md`)](README.md) | [JSON](data/packages.json) | [CSV](data/packages.csv)

Complete catalog aggregated from the official KiCad PCM [`metadata`](https://gitlab.com/kicad/addons/metadata/-/tree/main/packages) and [`repository`](https://gitlab.com/kicad/addons/repository). Snapshot timestamp: **2026-12-28 11:02:07 UTC** — **176** packages in total (with **164** official icons):

- **Plugins**: 137 (**39** supporting the modern KiCad 9/10 `IPC` API; **39** targeting KiCad 10.0+)
- **Libraries**: 19
- **Color Themes**: 20

## Licensing

- **Catalog text and data files** in this repository (`README*.md`, `KiCad_官方套件完整中文說明文件.md`, `data/*.json`, `data/packages.csv`, `scripts/*.py`) are shared under **[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)** — free to quote, reproduce, adapt and use commercially with attribution (a link back to this repository is appreciated). Full legal text: [`LICENSE.md`](LICENSE.md).
- **The listed KiCad packages themselves are not covered by this license**: all rights remain with their original authors, and you must follow each package's own license (the License column in the tables is a compilation reference only).
- The 164 images in `icons/` are the upstream packages' official artwork, included here solely to identify each package (nominative use); no rights are claimed. They will be removed on request from the original authors — please contact the maintainer.

## Category Index

| # | Category (English) | 分類（繁體中文） | Count |
|---:|---|---|---:|
| 1 | [PCB Fabrication, Quoting & Production Export](#cat-fab_export) | PCB 打板製造、報價下單與生產檔匯出 | 24 |
| 2 | [CNC Milling, Laser Engraving & DIY Prototyping](#cat-cnc_diy) | CNC 雕刻、雷射製板與 DIY 打樣 | 3 |
| 3 | [BOM, Pick-and-Place, Sourcing & Assembly](#cat-bom_sourcing) | BOM 物料清單、座標檔、零件採購與組裝輔助 | 7 |
| 4 | [DFM Analysis, DRC Rules & Pre-flight Checks](#cat-dfm_drc) | DFM 可製造性分析、DRC 規則與投板前檢查 | 7 |
| 5 | [Autorouters, Escape Fanout & Track Editing](#cat-autoroute) | 自動佈線（Autorouter）、扇出（Fanout）與走線編修 | 13 |
| 6 | [Via Stitching, Shielding Fences & Power Planes](#cat-via_copper) | 過孔縫合（Via Stitching）、屏蔽柵欄與銅箔電源層處理 | 10 |
| 7 | [Component Placement, Layout Reuse & Arrays](#cat-placement) | 元件擺放、階層式模組複用與陣列佈局 | 13 |
| 8 | [Keyboards, LED Matrices, Coils, Motors & Meshes](#cat-generators) | 機械鍵盤、LED 陣列、線圈馬達與特殊硬體生成 | 10 |
| 9 | [SPICE, EM/RF Simulation, Impedance & SI/PI](#cat-sim_sipi_rf) | 電路模擬、訊號／電源完整性（SI/PI）、阻抗與射頻天線 | 13 |
| 10 | [Silkscreen, Labels, Pinouts & Documentation](#cat-silk_docs) | 絲印文字編修、標籤藝術、腳位圖與工程文件匯出 | 14 |
| 11 | [3D Rendering, Animation & Vector Artwork](#cat-render_art) | 3D 渲染、影像動畫匯出與跨軟體美術協作 | 7 |
| 12 | [EDA Migration, Part Importers & Localization](#cat-import_localize) | 外部 EDA 專案遷移、第三方元件庫匯入與專案本地化 | 7 |
| 13 | [AI/MCP Copilots, Git & All-in-One Toolkits](#cat-ai_toolkits) | AI 智慧設計助手、版本控制與綜合工具箱 | 9 |
| 14 | [Libraries: General, Beginner & Vendor Collections](#cat-lib_general) | 元件庫：通用精選、創客入門與供應商元件庫 | 6 |
| 15 | [Libraries: Audio, Keyboards, Modules & Edge USB-C](#cat-lib_domain) | 元件庫：特定應用領域硬體庫（音訊、鍵盤滑鼠、模組與板邊 USB-C） | 6 |
| 16 | [Libraries: International Standards & Classic Magazines](#cat-lib_standards) | 元件庫：國際標準、SPICE 模擬與經典電子雜誌風格符號庫 | 4 |
| 17 | [Libraries: Plugin-Companion Footprints](#cat-lib_companion) | 元件庫：外掛工作流配套專用封裝庫 | 3 |
| 18 | [Color Themes: Dark Themes](#cat-theme_dark) | 配色主題：深色配色主題 | 14 |
| 19 | [Color Themes: Light, Hand-Drawn & Print Themes](#cat-theme_light) | 配色主題：淺色、手繪紙筆、復古雜誌與黑白列印主題 | 6 |

---

<a id="cat-fab_export"></a>
## PCB Fabrication, Quoting & Production Export (24)
*PCB 打板製造、報價下單與生產檔匯出*

| Icon | Name | Version | KiCad | API | License | Author | Description |
|:---:|---|---|---|---|---|---|---|
| ![Fabrication Toolkit](icons/com.github.bennymeg.JLC-Plugin-for-KiCad.png) | **[Fabrication Toolkit](https://github.com/bennymeg/JLC-Plugin-for-KiCad)**<br>`com.github.bennymeg.JLC-Plugin-for-KiCad` | `5.3.0` | 6.00+ | SWIG | Apache-2.0 | Benny Megidish | JLC PCB fabrication toolkit Automate PCB fabrication process in conjunction with JLC PCB |
| ![KiKit](icons/com.github.yaqwsx.kikit.png) | **[KiKit](https://github.com/yaqwsx/KiKit)**<br>`com.github.yaqwsx.kikit` | `1.6.0` | 7.0+ | SWIG | MIT | Jan Mrázek | Automation for KiCAD |
| ![Export All](icons/com.github.BPS-Corp.export-all.png) | **[Export All](https://github.com/BPS-Corp/kicad-export-all)**<br>`com.github.BPS-Corp.export-all` | `0.1.2` | 10.0+ | SWIG | GPL-3.0 | BP_Schutte and Claude | One click: schematic + board PDFs, iBOM, STEP, 3D renders and KiKit JLCPCB files, with the issue date updated. |
| ![Gerber Zipper 2](icons/com.github.g200kg.kicad-gerberzipper2.png) | **[Gerber Zipper 2](https://github.com/g200kg/kicad-gerberzipper2)**<br>`com.github.g200kg.kicad-gerberzipper2` | `2.0.7` | 9.0+ | `IPC` | MIT | g200kg | Generate Gerbers/ZIP/BOM/POS for PCB Manufacturers |
| ![gerber to order](icons/com.github.asukiaaa.gerber-to-order.png) | **[gerber to order](https://github.com/asukiaaa/gerber_to_order)**<br>`com.github.asukiaaa.gerber-to-order` | `1.0.12` | 7.0+ | SWIG | MIT | Asuki Kono | Create gerber files for some PCB order services. |
| ![PCBWay Fabrication Toolkit](icons/com.github.pcbway.PCBWay-Fabrication-Toolkit-for-KiCad.png) | **[PCBWay Fabrication Toolkit](https://github.com/pcbway/PCBWay-Fabrication-Toolkit-for-KiCad)**<br>`com.github.pcbway.PCBWay-Fabrication-Toolkit-for-KiCad` | `1.0.5` | 6.00+ | SWIG | MIT | PCBWay.com | Export production files (gerber file, bom file, pnp file) with one click. |
| ![PCBWay Plug-in for KiCad](icons/com.github.pcbway.PCBWay-Plug-in-for-Kicad.png) | **[PCBWay Plug-in for KiCad](https://github.com/pcbway/PCBWay-Plug-in-for-Kicad)**<br>`com.github.pcbway.PCBWay-Plug-in-for-Kicad` | `1.0.5` | 6.00+ | SWIG | MIT | PCBWay.com | Start prototype and assembly by sending files to PCBWay with just one click. |
| ![AISLER Push for KiCad](icons/com.github.aislerhq.PushForKiCad.png) | **[AISLER Push for KiCad](https://github.com/aislerhq/PushForKiCad)**<br>`com.github.aislerhq.PushForKiCad` | `0.2.5` | 9.00+ | SWIG | MIT | AISLER B.V. | Push your layout to AISLER with just one click for instant Powerful Prototyping |
| ![HQ PCB](icons/com.github.Huaqiu-Electronics.kicad-hqpcb-plugin.png) | **[HQ PCB](https://github.com/Huaqiu-Electronics/kicad-hqpcb-plugin.git)**<br>`com.github.Huaqiu-Electronics.kicad-hqpcb-plugin` | `2.0.14` | 7.0+ | SWIG | MIT | Huaqiu | Automatic extract key parameters from pcbnew and get real-time quotation within KiCad |
| ![NextPCB](icons/com.github.Huaqiu-Electronics.kicad-nextpcb-plugin.png) | **[NextPCB](https://github.com/Huaqiu-Electronics/kicad-nextpcb-plugin.git)**<br>`com.github.Huaqiu-Electronics.kicad-nextpcb-plugin` | `2.0.17` | 7.0+ | SWIG | MIT | Huaqiu | Start prototype and assembly by sending files to NextPCB with just one click Automatic extract key parameters from pcbnew and get real-time quotation within KiCad |
| ![AIVON Production Toolkit](icons/com.github.aivon-pcba.Aivon-Fabrication-Toolkit-for-KiCad.png) | **[AIVON Production Toolkit](https://github.com/Aivon-PCBA/Aivon-Fabrication-Toolkit-for-KiCad)**<br>`com.github.aivon-pcba.Aivon-Fabrication-Toolkit-for-KiCad` | `1.0.0` | 6.00+ | SWIG | MIT | Aivon.com | Generate complete PCB manufacturing files from KiCad with one click. |
| ![AIVON Plug-in for KiCad](icons/com.github.aivon-pcba.aivon-plug-in-for-kicad.png) | **[AIVON Plug-in for KiCad](https://github.com/Aivon-PCBA/Aivon-Plug-in-for-Kicad)**<br>`com.github.aivon-pcba.aivon-plug-in-for-kicad` | `1.0.0` | 6.00+ | SWIG | MIT | AIVON.COM | Export manufacturing files and send your PCB project to AIVON for fast online quotation. |
| — | **[LionCircuits Fabrication Export](https://github.com/Murali8051/Lioncircuits-PCB-Toolkit)**<br>`com.github.Murali8051.Lioncircuits-PCB-Toolkit` | `1.0.0` | 7.0+ | SWIG | MIT | LionCircuits | Generate Gerbers, drill files, BOM, position file, IPC-D-356 netlist, and interactive BOM in one click. |
| ![Sierra Quote Plugin](icons/sierra.kicad.order.png) | **[Sierra Quote Plugin](https://www.protoexpress.com/kicad-quote-plugin/)**<br>`sierra.kicad.order` | `4.6` | 6.0.0+ | SWIG | GPL-3.0 | Sierra Circuits | Get an instant quote and order without leaving KiCad. |
| ![SparkFun KiCad CAMmer](icons/com.github.sparkfun.SparkFunKiCadCAMmer.png) | **[SparkFun KiCad CAMmer](https://github.com/sparkfun/SparkFun_KiCad_CAMmer)**<br>`com.github.sparkfun.SparkFunKiCadCAMmer` | `1.2.2` | 7.0+ | SWIG | MIT | SparkFun | SparkFun's simple PCB CAMmer (Gerber generator) for KiCad |
| ![SparkFun KiCad Panelizer](icons/com.github.sparkfun.SparkFunKiCadPanelizer.png) | **[SparkFun KiCad Panelizer](https://github.com/sparkfun/SparkFun_KiCad_Panelizer)**<br>`com.github.sparkfun.SparkFunKiCadPanelizer` | `1.4.3` | 7.0+ | SWIG | MIT | SparkFun | SparkFun's simple PCB panelizer for KiCad |
| ![eC-registration panel & stencil](icons/com.gitlab.open-hardware-designs.kicad-ec-registration.png) | **[eC-registration panel & stencil](https://gitlab.com/Open-Hardware-Designs/kicad-ec-registration)**<br>`com.gitlab.open-hardware-designs.kicad-ec-registration` | `1.3.1` | 8.0+ | SWIG | MIT | Open Hardware Designs | Breakaway frame with Eurocircuits eC-registration holes and matching eC-stencil outline for the eC-stencil-mate / eC-stencil-fix |
| ![Stenchill](icons/com.stenchill.kicad.png) | **[Stenchill](https://www.stenchill.com)**<br>`com.stenchill.kicad` | `26.8.1` | 8.0+ | SWIG | MIT | Thomas COTTARD | Generate 3D-printable solder paste stencils from your PCB. Exports paste layers, sends them to stenchill.com, and saves ready-to-print STL and 3MF files. |
| ![gerber2png Plug-in for KiCad](icons/com.github.fablabkerala.gerber2png-plugin-for-kicad.png) | **[gerber2png Plug-in for KiCad](https://github.com/fablabkerala/Gerber2Png-Plug-in-for-Kicad)**<br>`com.github.fablabkerala.gerber2png-plugin-for-kicad` | `1.1.0` | 6.00+ | SWIG | MIT | gerber2png | Export Gerber and drill files (plus optional netlist, BOM and pick-and-place), then open Gerber2Png in one click. |
| ![NextPCB Plug-in for KiCad](icons/com.gitlab.nextpcbofficial.NextPCB-Plug-in-for-Kicad.png) | **[NextPCB Plug-in for KiCad](https://gitlab.com/nextpcbofficial/NextPCB-Plug-in-for-Kicad)**<br>`com.gitlab.nextpcbofficial.NextPCB-Plug-in-for-Kicad` | `N/A` | — | — | MIT | NextPCB.com | Start prototype and assembly by sending files to NextPCB with just one click. |
| ![NextPCB JP Kicad用プラグイン](icons/com.gitlab.nextpcbofficial.NextPCB-JP-Plug-in-for-Kicad.png) | **[NextPCB JP Kicad用プラグイン](https://gitlab.com/nextpcbofficial/NextPCB-JP-Plug-in-for-Kicad)**<br>`com.gitlab.nextpcbofficial.NextPCB-JP-Plug-in-for-Kicad` | `N/A` | — | — | MIT | jp.nextpcb.com | ワンクリックでファイルをNextPCBに送信し、製造を開始します。 |
| ![PCBGOGO Plug-in for KiCad](icons/com.github.pcbgogo.PCBGOGO-Plug-in-for-Kicad.png) | **[PCBGOGO Plug-in for KiCad](https://github.com/pcbgogodev/PCBGOGO-Plug-in-for-Kicad)**<br>`com.github.pcbgogo.PCBGOGO-Plug-in-for-Kicad` | `N/A` | — | — | MIT | PCBGOGO.com | Start prototype and assembly by sending files to PCBGOGO with just one click. |
| ![KiCad用PCBGOGOプラグイ](icons/com.github.pcbgogo.PCBGOGO-JP-Plug-in-for-Kicad.png) | **[KiCad用PCBGOGOプラグイ](https://github.com/pcbgogodev/PCBGOGO-JP-Plug-in-for-Kicad)**<br>`com.github.pcbgogo.PCBGOGO-JP-Plug-in-for-Kicad` | `N/A` | — | — | MIT | PCBGOGO.jp | PCBGOGOを送信して、基板製造と部品実装サービスを利用しましょう。 |
| ![Ingot](icons/com.github.krishnawa.ingot.png) | **[Ingot](https://github.com/Krishnawa/FORGE/tree/main/ingot)**<br>`com.github.krishnawa.ingot` | `1.4.0` | 9.0+ | `IPC` | MIT | Krishnawa | One click production release: fab, assembly and documentation outputs. |

<a id="cat-cnc_diy"></a>
## CNC Milling, Laser Engraving & DIY Prototyping (3)
*CNC 雕刻、雷射製板與 DIY 打樣*

| Icon | Name | Version | KiCad | API | License | Author | Description |
|:---:|---|---|---|---|---|---|---|
| ![DPS Engraver](icons/com.github.volodask.dps-engraver.png) | **[DPS Engraver](https://github.com/VolodaSk/dps-engraver)**<br>`com.github.volodask.dps-engraver` | `1.85` | 9.0+ | SWIG | GPL-3.0 | Vladimír Zibura | Make PCBs with a diode laser (GRBL) or CNC engraver (FluidNC) straight from KiCad |
| — | **[Kicad2Gcode](https://github.com/andresarmento/kicad2gcode)**<br>`com.github.andresarmento.kicad2gcode` | `1.0.0` | 6.0+ | SWIG | MIT | André Sarmento | Generate GRBL 1.1 G-code for board cutting and drilling directly from the PCB editor. |
| ![Set Hole Diameter](icons/com.github.seigedigital.setholediameterpluginforkicad.png) | **[Set Hole Diameter](https://github.com/seigedigital/setholediameterpluginforkicad)**<br>`com.github.seigedigital.setholediameterpluginforkicad` | `1.0.3` | 8.0+ | SWIG | GPL | Leander Seige (seige.digital GbR) | Sets the hole diameter of all pads in the PCB to a specified value. |

<a id="cat-bom_sourcing"></a>
## BOM, Pick-and-Place, Sourcing & Assembly (7)
*BOM 物料清單、座標檔、零件採購與組裝輔助*

| Icon | Name | Version | KiCad | API | License | Author | Description |
|:---:|---|---|---|---|---|---|---|
| ![Interactive Html Bom](icons/org.openscopeproject.InteractiveHtmlBom.png) | **[Interactive Html Bom](https://openscopeproject.org/InteractiveHtmlBomDemo/)**<br>`org.openscopeproject.InteractiveHtmlBom` | `2.13.0` | 6.0+ | SWIG | MIT | qu1ck | Generate interactive html BOM to assist with manual pcb assembly |
| ![PCB Assembly Guide](icons/com.github.vpkrishnakumar.pcb-assembly-guide.png) | **[PCB Assembly Guide](https://github.com/vpkrishnakumar/pcb-assembly-guide)**<br>`com.github.vpkrishnakumar.pcb-assembly-guide` | `1.1.0` | 8.0+ | SWIG | MIT | vpkrishnakumar | Step-by-step hand-assembly guide for your board, as one web page with a 3D view. |
| ![KiVar](icons/de.markh.kivar.png) | **[KiVar](https://github.com/markh-de/KiVar/blob/main/README.md)**<br>`de.markh.kivar` | `0.5.6` | 8.0+ | SWIG | MIT | Mark Hämmerling | Multi-Scope PCB Assembly Variants |
| ![Component Position Exporter](icons/vn.thanhduongvs.component-position.png) | **[Component Position Exporter](https://github.com/thanhduongvs/kicad-component-position)**<br>`vn.thanhduongvs.component-position` | `1.0.1` | 10.0+ | `IPC` | MIT | Thanh Duong | Generates a Component Position CSV file |
| ![Component Search](icons/com.github.Huaqiu-Electronics.kicad-hqsearch-plugin.png) | **[Component Search](https://github.com/Huaqiu-Electronics/kicad-hqsearch-plugin.git)**<br>`com.github.Huaqiu-Electronics.kicad-hqsearch-plugin` | `1.0.3` | 8.0+ | SWIG | MIT | Huaqiu | One-click search for electronic components |
| — | **[traces](https://github.com/usetraces/traces)**<br>`com.github.usetraces.traces` | `2.0.0` | 10.0+ | SWIG | MIT | traces | Component sourcing, schematic metadata editing, datasheets, and semantic netlist checks. |
| ![KiComLib Client](icons/com.github.heronitec-solutions.kicomlib.png) | **[KiComLib Client](https://github.com/heronitec-solutions/kicomlib)**<br>`com.github.heronitec-solutions.kicomlib` | `2.0.1` | 10.0+ | SWIG | GPL-3.0 | Heronitec Solutions GmbH | Manage part data using an http library |

<a id="cat-dfm_drc"></a>
## DFM Analysis, DRC Rules & Pre-flight Checks (7)
*DFM 可製造性分析、DRC 規則與投板前檢查*

| Icon | Name | Version | KiCad | API | License | Author | Description |
|:---:|---|---|---|---|---|---|---|
| ![HQ DFM](icons/com.github.Huaqiu-Electronics.kicad-hqdfm-plugin.png) | **[HQ DFM](https://github.com/Huaqiu-Electronics/kicad-hqdfm-plugin.git)**<br>`com.github.Huaqiu-Electronics.kicad-hqdfm-plugin` | `3.0.0` | 9.0+ | SWIG | MIT | Huaqiu | HQDFM achieve one-click analysis of potential PCB design hazards. |
| ![Impedora Board check](icons/com.impedora.board-check.png) | **[Impedora Board check](https://impedora.com/board-check/)**<br>`com.impedora.board-check` | `1.4.2` | 7.0+ | SWIG | GPL-3.0 | Impedora | Check impedance, return paths, via stubs and first-board mistakes, inside KiCad |
| ![KiCad Preflight](icons/com.github.RakTikoo.kicad-preflight.png) | **[KiCad Preflight](https://github.com/RakTikoo/kicad-preflight)**<br>`com.github.RakTikoo.kicad-preflight` | `0.7.2` | 7.0+ | SWIG | MIT | RakTikoo | Pre-fab checker: schematic/PCB agreement, BOM sanity and part risk before you order. |
| ![prefab-gate](icons/com.github.danielboston38.prefab-gate.png) | **[prefab-gate](https://github.com/danielboston38/prefab-gate)**<br>`com.github.danielboston38.prefab-gate` | `0.2.0` | 8.0+ | SWIG | MIT | Mark Dymek | Checks your design and refuses to ship a fab package with errors it already knows about. |
| ![VelaTrace](icons/com.github.f-blaze.velatrace.png) | **[VelaTrace](https://github.com/F-Blaze/VelaTrace)**<br>`com.github.f-blaze.velatrace` | `0.2.0` | 10.0+ | `IPC` | MIT | F-Blaze | Checks your KiCad 10 board for small mistakes before you order it, like LEDs with no resistor or mismatched part numbers. Free; the check runs offline. |
| ![Net Class Clearance Matrix (NCCM)](icons/com.github.Mage-Control-Systems-Ltd.NCCM.png) | **[Net Class Clearance Matrix (NCCM)](https://github.com/Mage-Control-Systems-Ltd/NCCM)**<br>`com.github.Mage-Control-Systems-Ltd.NCCM` | `0.1.3` | 9.0+ | `IPC` | GPL-3.0 | Yiannis Michael | Net Class Clearance Matrix. |
| ![KiCAD Testpoints](icons/com.github.TheJigsApp.kicadtestpoints-pcm.png) | **[KiCAD Testpoints](https://github.com/TheJigsApp/kicad-testpoints-pcm)**<br>`com.github.TheJigsApp.kicadtestpoints-pcm` | `0.1.11` | 8.0+ | SWIG | LGPL-3.0 | The JigsApp | Generate testpoint reports |

<a id="cat-autoroute"></a>
## Autorouters, Escape Fanout & Track Editing (13)
*自動佈線（Autorouter）、扇出（Fanout）與走線編修*

| Icon | Name | Version | KiCad | API | License | Author | Description |
|:---:|---|---|---|---|---|---|---|
| ![Freerouting](icons/app.freerouting.kicad-plugin.png) | **[Freerouting](https://github.com/freerouting/freerouting/tree/master/integrations/KiCad)**<br>`app.freerouting.kicad-plugin` | `2.6.0` | 6.0+ | `IPC` / SWIG | GPL-3.0 | Andras Fuchs | Freerouting KiCad integration |
| ![KiCad Routing Tools](icons/com.github.drandyhaas.kicadroutingtools.png) | **[KiCad Routing Tools](https://github.com/drandyhaas/KiCadRoutingTools)**<br>`com.github.drandyhaas.kicadroutingtools` | `0.24.3` | 9.0+ | SWIG | MIT | Andy Haas | Fast Rust-accelerated A* autorouter for KiCad PCBs. |
| ![OrthoRoute](icons/com.github.bbenchoff.orthoroute.png) | **[OrthoRoute](https://github.com/bbenchoff/OrthoRoute)**<br>`com.github.bbenchoff.orthoroute` | `1.0.0` | 10.0+ | `IPC` | MIT | OrthoRoute contributors | GPU-accelerated PCB autorouter using PathFinder negotiated congestion on a Manhattan lattice. |
| ![Tracklayer autorouter](icons/com.github.michaelgaylor.tracklayer.png) | **[Tracklayer autorouter](https://github.com/MichaelGaylor/Tracklayer)**<br>`com.github.michaelgaylor.tracklayer` | `0.2.7` | 9.0+ | `IPC` / SWIG | MIT | Mike Gaylor, Tiggy Engineering | Autoroute the open board: exact-geometry (shape) or grid engine, any number of copper layers. |
| ![Vulcan's Trials](icons/com.infernoembedded.vulcans-trials.png) | **[Vulcan's Trials](https://github.com/InfernoEmbedded/vulcans-trials)**<br>`com.infernoembedded.vulcans-trials` | `1.0.0` | 8.0+ | SWIG | GPL-3.0 | InfernoEmbedded | Vulkan GPU + Multithreaded CPU Auto-Placer and Auto-Router for KiCad |
| ![Fanout Tool](icons/vn.thanhduongvs.fanout-tool.png) | **[Fanout Tool](https://github.com/thanhduongvs/kicad-fanout-tool)**<br>`vn.thanhduongvs.fanout-tool` | `1.0.0` | 10.0+ | `IPC` | MIT | Thanh Duong | Automate escape routing (fanout) for dense IC packages like QFN, QFP, and BGA |
| ![Round Tracks](icons/com.github.mitxela.kicad-round-tracks.png) | **[Round Tracks](https://github.com/mitxela/kicad-round-tracks)**<br>`com.github.mitxela.kicad-round-tracks` | `1.6` | 7.0.1+ | SWIG | Apache-2.0 | mitxela | A subdivision- and/or native arc-based track rounding plugin. |
| ![T-Junction Teardrops](icons/com.github.yuri-ncs.t-junction-teardrops.png) | **[T-Junction Teardrops](https://github.com/yuri-ncs/t-junction-teardrops)**<br>`com.github.yuri-ncs.t-junction-teardrops` | `0.4.4` | 10.0+ | SWIG | MIT | Yuri Neves | Fillets at the corners of T-junctions between tracks |
| ![Cut tracks at line](icons/com.github.tnaegele.kicad-cut-tracks-at-line.png) | **[Cut tracks at line](https://github.com/tnaegele/KiCADCutTracksAtLine)**<br>`com.github.tnaegele.kicad-cut-tracks-at-line` | `1.1` | 8.0+ | SWIG | Apache | Tobias Naegele | Cuts all selected tracks at an intersecting line |
| ![SwapStubs](icons/com.github.MitjaNemec.SwapStubs.png) | **[SwapStubs](https://github.com/MitjaNemec/SwapStubs)**<br>`com.github.MitjaNemec.SwapStubs` | `1.0.8` | 8.0+ | SWIG | GPL-2.0 | Mitja Nemec | Swap stubs |
| ![Oktizer Action Plugin](icons/com.gitlab.mgyger.oktizer.png) | **[Oktizer Action Plugin](https://gitlab.com/mgyger/kicad-addons)**<br>`com.gitlab.mgyger.oktizer` | `0.7.0` | 5.1+ | SWIG | CC0-1.0 | mgyger | Plugin to modify boards to have octagonal looking pads and vias. |
| — | **[Delisted] Length Matching**<br>`vn.onekiwi.length-matching` | `N/A` | — | — | MIT | — | Track Length Calculator |
| ![Trouting](icons/com.github.tommyholt.trouting.png) | **[Trouting](https://github.com/TommyHolt/trouting)**<br>`com.github.tommyholt.trouting` | `0.5.3` | 9.0+ | SWIG | MIT | Tommy Holt | Autorouter: routes every net at once and suggests parts to move when a board won't route. |

<a id="cat-via_copper"></a>
## Via Stitching, Shielding Fences & Power Planes (10)
*過孔縫合（Via Stitching）、屏蔽柵欄與銅箔電源層處理*

| Icon | Name | Version | KiCad | API | License | Author | Description |
|:---:|---|---|---|---|---|---|---|
| ![Via Stitching](icons/com.github.jOaSbA.via-stitching.png) | **[Via Stitching](https://github.com/jOaSbA/via-stitching/issues)**<br>`com.github.jOaSbA.via-stitching` | `4.1.1` | 10.0+ | `IPC` / SWIG | GPL-3.0 | jOaSbA | Stitch copper zones together with a grid of vias on a chosen net |
| ![Via Placement & Editing](icons/com.github.mey-26.kicad-blind-via-stitching.png) | **[Via Placement & Editing](https://github.com/MEY-26/kicad-blind-via-stitching)**<br>`com.github.mey-26.kicad-blind-via-stitching` | `0.1.1` | 10.0+ | `IPC` | MIT | Mehmet Emin Yaman | Preview and place stitching vias, or filter, select, edit and delete existing vias in batches. English/Turkish UI. |
| ![Z2 Via Colino](icons/com.github.z2labs.z2viacolino.png) | **[Z2 Via Colino](https://github.com/z2labs/z2-via-colino)**<br>`com.github.z2labs.z2viacolino` | `0.4.0` | 10.0+ | SWIG | MIT | Z2Labs | DRC-first adaptive via stitching: grid plus gap-only refinement, power-plane protection, drafts to approve before placing. |
| ![ViaStitcher](icons/com.github.weirdgyn.viastitcher.png) | **[ViaStitcher](https://github.com/weirdgyn/viastitcher)**<br>`com.github.weirdgyn.viastitcher` | `0.3.1` | 6.0+ | SWIG | MIT | Michele Santucci | Fill a selected copper zone with a configurable pattern of stitching vias. |
| ![Via Patterns](icons/com.github.adamws.kicad-via-patterns.png) | **[Via Patterns](https://github.com/adamws/kicad-via-patterns/issues)**<br>`com.github.adamws.kicad-via-patterns` | `0.5` | 9.0+ | `IPC` / SWIG | MIT | adamws | Add vias using various patterns |
| ![ViaFence](icons/com.github.ozzysv.viafence.png) | **[ViaFence](https://github.com/ozzysv/ViaFence)**<br>`com.github.ozzysv.viafence` | `2.2.6` | 10.0+ | `IPC` / SWIG | GPL-3.0 | Sergiy Ozymok | Create via fences around copper, along PCB edges and custom graphic contours |
| ![kicad-splitplane](icons/ch.ethz.atuzlak.splitplane.png) | **[kicad-splitplane](https://github.com/atuzlak/kicad-splitplane/issues)**<br>`ch.ethz.atuzlak.splitplane` | `0.12.0` | 9.0+ | `IPC` | MIT | Aleksandar Tuzlak | Split a power layer into one continuous zone per net |
| ![Copper Filler](icons/com.github.kicadlab.CopperFiller.png) | **[Copper Filler](https://github.com/kicadlab/CopperFiller/issues)**<br>`com.github.kicadlab.CopperFiller` | `1.2.0` | 9.0+ | SWIG | MIT | kicadlab | Fill empty spaces with copper pattern on active layer |
| ![Thermal Relief Via](icons/com.github.JohnHryb.ThermalReliefVia.png) | **[Thermal Relief Via](https://github.com/Hrybmo/ThermalReliefVia)**<br>`com.github.JohnHryb.ThermalReliefVia` | `0.1.3` | 7.0+ | SWIG | GPL-2.0 | John Hryb | Replaces selected via(s) with identical footprint to make thermal relief for soldering. |
| ![Pad Pour](icons/com.github.Ktitouche.padpour.png) | **[Pad Pour](https://github.com/Ktitouche/pad-pour/issues)**<br>`com.github.Ktitouche.padpour` | `1.0.0` | 10.0+ | SWIG | MIT | Ktitouche | Copper zone whose outline fits the selected pads |

<a id="cat-placement"></a>
## Component Placement, Layout Reuse & Arrays (13)
*元件擺放、階層式模組複用與陣列佈局*

| Icon | Name | Version | KiCad | API | License | Author | Description |
|:---:|---|---|---|---|---|---|---|
| ![Replicate Layout](icons/com.github.MitjaNemec.ReplicateLayout.png) | **[Replicate Layout](https://github.com/MitjaNemec/ReplicateLayout)**<br>`com.github.MitjaNemec.ReplicateLayout` | `5.0.1` | 10.0+ | SWIG | GPL-2.0 | Mitja Nemec | Replicates layout of one hierarchical sheet to other copies of the same sheet. |
| ![Save/Restore Layout](icons/com.github.MitjaNemec.SaveRestoreLayout.png) | **[Save/Restore Layout](https://github.com/MitjaNemec/SaveRestoreLayout)**<br>`com.github.MitjaNemec.SaveRestoreLayout` | `4.0.0` | 9.0+ | SWIG | GPL-2.0 | Mitja Nemec | The plugin can save and restore partial layout of footprints from one hierarchical sheet |
| ![Layout Clone](icons/com.github.mey-26.kicad-layout-clone.png) | **[Layout Clone](https://github.com/MEY-26/kicad-layout-clone)**<br>`com.github.mey-26.kicad-layout-clone` | `0.3.6` | 10.0+ | `IPC` | MIT | Mehmet Emin Yaman | Copy repeated-circuit placement and project-local footprint edits with explicit PCB selection. English and Turkish UI. |
| ![SubLayout](icons/com.github.ducky64.SubLayout.png) | **[SubLayout](https://github.com/ducky64/SubLayout)**<br>`com.github.ducky64.SubLayout` | `0.2` | 8.0+ | SWIG | BSD-3-Clause | Ducky Lin | A plugin to replicate, load, and save layouts of hierarchical sheets. |
| ![HierarchicalPCB](icons/com.github.gauravmm.hierarchicalpcb.png) | **[HierarchicalPCB](https://github.com/gauravmm/HierarchicalPcb)**<br>`com.github.gauravmm.hierarchicalpcb` | `1.1.0` | 8.0+ | SWIG | MIT | Gaurav Manek | Enforce sub-PCB layouts for sub-schematics |
| ![Project Instances](icons/com.github.officialdyray.projectinstances.png) | **[Project Instances](https://github.com/OfficialDyray/projectinstances)**<br>`com.github.officialdyray.projectinstances` | `1.3.3` | 9.0+ | SWIG | MIT | officialdyray | Import another Kicad project through the use of sheets |
| ![Schematic Blocks Plug-In](icons/com.github.Sajitha-Aldeniya.KiCAD-Schematic-Blocks-Plugin.png) | **[Schematic Blocks Plug-In](https://github.com/Sajitha-Aldeniya/KiCAD-Schematic-Blocks-Plugin)**<br>`com.github.Sajitha-Aldeniya.KiCAD-Schematic-Blocks-Plugin` | `0.1` | 6+ | SWIG | MIT | Sajitha Aldeniya | Save circuits as blocks and reuse them later in different projects or in the same project. |
| ![Place Footprints](icons/com.github.MitjaNemec.PlaceFootprints.png) | **[Place Footprints](https://github.com/MitjaNemec/PlaceFootprints)**<br>`com.github.MitjaNemec.PlaceFootprints` | `5.0.0` | 10.0+ | SWIG | GPL-2.0 | Mitja Nemec | Arrange footprints on a line, circle or grid. |
| ![Place By Sch](icons/com.github.sagarHackeD.PlaceBySchKiCad.png) | **[Place By Sch](https://github.com/sagarHackeD/Place_By_Sch_KiCad)**<br>`com.github.sagarHackeD.PlaceBySchKiCad` | `2.2.0` | 6.0+ | SWIG | GPL-3.0 | Sagar Naik | Plugin to place footprints in PCB from schematic positions. |
| ![Parts Placer](icons/com.github.TheJigsApp.kicad-parts-placer-pcm.png) | **[Parts Placer](https://github.com/TheJigsApp/kicad-parts-placer-pcm)**<br>`com.github.TheJigsApp.kicad-parts-placer-pcm` | `0.1.14` | 8.0+ | SWIG | LGPL-2.1 | The JigsApp | Declaratively place components using a spreadsheet |
| ![PosOrient](icons/com.github.jacmie.PosOrient.png) | **[PosOrient](https://github.com/jacmie/PosOrient)**<br>`com.github.jacmie.PosOrient` | `2.0.0` | 8.0+ | SWIG | GPL-3.0 | jacmie | Positioning & Orientation of footprints in the PCB Editor |
| ![Snap To Grid](icons/com.github.sagarHackeD.SnapToGridKiCAD.png) | **[Snap To Grid](https://github.com/sagarHackeD/Snap_To_Grid_KiCAD)**<br>`com.github.sagarHackeD.SnapToGridKiCAD` | `3.2.0` | 6.0+ | SWIG | GPL-3.0 | Sagar Naik | Snap all selected footprints to the nearest grid point |
| ![Transform It](icons/org.openscopeproject.TransformIt.png) | **[Transform It](https://forum.kicad.info/t/transformit-plugin-batch-scale-mirror-rotate-all-the-things/40336)**<br>`org.openscopeproject.TransformIt` | `1.2` | 7.0+ | SWIG | MIT | qu1ck | Batch resize, scale, mirror graphics, tracks, zones, footprints and other items in the PCB editor. |

<a id="cat-generators"></a>
## Keyboards, LED Matrices, Coils, Motors & Meshes (10)
*機械鍵盤、LED 陣列、線圈馬達與特殊硬體生成*

| Icon | Name | Version | KiCad | API | License | Author | Description |
|:---:|---|---|---|---|---|---|---|
| ![Keyboard footprints placer](icons/com.github.adamws.kicad-kbplacer.png) | **[Keyboard footprints placer](https://github.com/adamws/kicad-kbplacer/issues)**<br>`com.github.adamws.kicad-kbplacer` | `0.20` | 6.0+ | SWIG | GPL-3.0 | adamws | Plugin for mechanical keyboard design |
| ![KLEPlacement](icons/com.github.gauravmm.kleplacement.png) | **[KLEPlacement](https://github.com/gauravmm/KLEPlacement)**<br>`com.github.gauravmm.kleplacement` | `1.0.1` | 7.0+ | SWIG | MIT | Gaurav Manek | Place keys according to a KLE specificaiton |
| — | **[AutoLED](https://github.com/black-ghost-off/AutoLED_kicad_plugin)**<br>`com.github.black-ghost-off.autoled` | `1.0.0` | 7.0+ | SWIG | MIT | black-ghost-off | Place WS2812 / SMD LEDs as a 2D grid inside a shape from an SVG, PNG or BMP image, with schematic, PCB and LED map export. |
| ![KiCoil](icons/de.jaseg.kicoil.png) | **[KiCoil](https://jaseg.de/projects/kicoil)**<br>`de.jaseg.kicoil` | `0.11.1` | 9.00+ | SWIG | Apache-2.0 | jaseg | Planar inductor supporting arbitrary shapes of spiral coils, toroidal coils, and hybrids |
| ![PCB Coil Creator](icons/com.github.DIaLOGIKa-GmbH.kicad-coil-creator.png) | **[PCB Coil Creator](https://github.com/DIaLOGIKa-GmbH/kicad-coil-creator)**<br>`com.github.DIaLOGIKa-GmbH.kicad-coil-creator` | `2.1.3` | 8.00+ | SWIG | GPL-3.0 | Tim Goll & Jonas Wenner, DIaLOGIKa GmbH | Creates single- and multilayer PCB coils for direct placement or as a footprint |
| — | **[KiCAD Coil Generator](https://github.com/SK-Electronics-Consulting/kicad-coil-generators)**<br>`com.github.SK-Electronics-Consulting.kicad-coil-generators` | `1.2.0` | 8.0+ | SWIG | GPL-3.0 | SK Electronics Consulting | Gereates various types of PCB trace inductors |
| ![kimotor](icons/com.github.cooked.kimotor.png) | **[kimotor](https://github.com/cooked/kimotor)**<br>`com.github.cooked.kimotor` | `0.1.2` | 6.0+ | SWIG | GPL-2.0 | Stefano Cottafavi | PCB motor parametric design and layout |
| ![KiMesh](icons/de.jaseg.kimesh.plugin.png) | **[KiMesh](https://jaseg.de/projects/kimesh)**<br>`de.jaseg.kimesh.plugin` | `1.1.0` | 7.99+ | SWIG | GPL-3.0 | jaseg | A security mesh generator for KiCad |
| ![Dial Scale FrontPanel Footprint Wizard](icons/com.github.BatNoize.Dial-Scale-FrontPanel-Footprint-Wizard.png) | **[Dial Scale FrontPanel Footprint Wizard](https://github.com/BatNoize/Dial-Scale-FrontPanel-Footprint-Wizard)**<br>`com.github.BatNoize.Dial-Scale-FrontPanel-Footprint-Wizard` | `0.3.0` | 8.00+ | SWIG | GPL-3.0 | BatNoize | Customized dial scale frontpanel footprints. |
| ![Space-Filling_Curve](icons/com.github.HaydenHu.Space-Filling-Curve.png) | **[Space-Filling_Curve](https://github.com/HaydenHu/Space-Filling-Curve)**<br>`com.github.HaydenHu.Space-Filling-Curve` | `1.0` | 8.0+ | SWIG | GPL-3.0 | Hayden Hu | Generate space-filled curves, square, circle, and rectangular outer contours. |

<a id="cat-sim_sipi_rf"></a>
## SPICE, EM/RF Simulation, Impedance & SI/PI (13)
*電路模擬、訊號／電源完整性（SI/PI）、阻抗與射頻天線*

| Icon | Name | Version | KiCad | API | License | Author | Description |
|:---:|---|---|---|---|---|---|---|
| ![Xyce Simulation Plugin for KiCad](icons/com.github.spice-projects.kicad-xyce-plugin.png) | **[Xyce Simulation Plugin for KiCad](https://github.com/spice-projects/xyce-studio)**<br>`com.github.spice-projects.kicad-xyce-plugin` | `1.4.3` | 10.0+ | SWIG | Apache-2.0 | SPICE Projects | Xyce Simulation Plugin for KiCad |
| — | **[Z0 Field Solver](https://gitlab.com/egloff-studio/z0-field-solver)**<br>`com.gitlab.egloff-studio.z0-field-solver` | `0.3.0` | 10.0+ | `IPC` | GPL-3.0 | Egloff Studio | Deprecated: superseded by Z0 Suite (https://gitlab.com/egloff-studio/z0-suite), which combines the field solver and the board analysis in one plugin. Local 2D field solver: track width and gap for a target impedance, net classes, design rules, routed-track check. UI: English, Deutsch, 中文. |
| — | **[Z0 Wavelab](https://gitlab.com/egloff-studio/z0-wavelab)**<br>`com.gitlab.egloff-studio.z0-wavelab` | `0.4.0` | 10.0+ | `IPC` | GPL-3.0 | Egloff Studio | Deprecated: superseded by Z0 Suite (https://gitlab.com/egloff-studio/z0-suite), which combines the field solver and the board analysis in one plugin. Simulations for routed boards: net check, TDR wave animation, Monte Carlo yield, plane slot 2D. UI: English, Deutsch, 中文. |
| ![KiPI](icons/com.github.drewsum.kipi.png) | **[KiPI](https://github.com/drewsum/KiPI/issues)**<br>`com.github.drewsum.kipi` | `1.0.2` | 9.0.3+ | `IPC` | GPL-3.0 | Drew Maatman | Power Integrity Simulator: DC drop, AC PDN impedance over frequency, and PSU coupled noise, with 3D visualization of the board's real copper. |
| ![kisi – SI/PI checks](icons/com.github.riehlies.kisi.png) | **[kisi – SI/PI checks](https://github.com/riehlies/kisi)**<br>`com.github.riehlies.kisi` | `0.3.1` | 10.0+ | `IPC` | GPL-3.0 | David Riehl | Signal and power integrity checks: opens the board in kisi's viewer in the browser. |
| ![PCB Heatmap](icons/com.github.mey-26.pcb-heatmap.png) | **[PCB Heatmap](https://github.com/MEY-26/pcb-heatmap)**<br>`com.github.mey-26.pcb-heatmap` | `0.4.0` | 10.0+ | SWIG | MIT | Mehmet Emin Yaman | Interactive multilayer DC current, voltage-drop and estimated board-temperature maps. Local KiCad 10 analysis. |
| ![Z2Labs EMS](icons/com.github.z2labs.z2ems.png) | **[Z2Labs EMS](https://github.com/z2labs/z2ems-kicad)**<br>`com.github.z2labs.z2ems` | `0.3.2` | 10.0+ | `IPC` | GPL-3.0 | Zoltan Doczi (Z2Labs) | EM simulation of PCBs in KiCad: ports, stackup, mesh preview, S-parameters, currents and voltages on the board (openEMS-based). |
| ![kicad2ant](icons/com.github.sijah.kicad2ant.png) | **[kicad2ant](https://github.com/sijah/kicad2ant)**<br>`com.github.sijah.kicad2ant` | `2.0.0` | 10.0+ | `IPC` / SWIG | GPL-3.0 | Sijah AK | Simulate the printed antenna of the open board in openEMS: S11, band, gain, pattern. KiCad 10+. |
| ![LW Antenna Check](icons/org.lwtech.lw-antenna-check.png) | **[LW Antenna Check](https://lwtech.org/kicad-plugin)**<br>`org.lwtech.lw-antenna-check` | `1.2.6` | 7.0+ | SWIG | GPL-3.0 | Wattlet AS (lwtech) | Compute the VSWR, efficiency and gain of a PCB antenna. Needs LW RF Studio, a separate download. |
| ![KiPEX: Parasitic Extraction](icons/com.github.tobiglaser.KiPEX.png) | **[KiPEX: Parasitic Extraction](https://github.com/tobiglaser/KiPEX)**<br>`com.github.tobiglaser.KiPEX` | `0.2.2` | 9.0.0+ | `IPC` | GPL-3.0 | Tobias Glaser | FastHenry Interface for RL-Extraction |
| ![Parasitics](icons/com.github.Steffen-W.KiCad-Parasitics.png) | **[Parasitics](https://github.com/Steffen-W/KiCad-Parasitics)**<br>`com.github.Steffen-W.KiCad-Parasitics` | `2026.10.12` | 9.0+ | `IPC` / SWIG | GPL-3.0 | Steffen Wittemeier | Plugin to analyze the wires in the PCB editor. |
| ![RF-Tools](icons/com.github.easyw.kicad-rf-tools.png) | **[RF-Tools](https://github.com/easyw/RF-tools-KiCAD)**<br>`com.github.easyw.kicad-rf-tools` | `1.3.2` | 8.0+ | SWIG | GPL-2.0 | easyw | A suite of kicad pcbnew RF Tools |
| ![Z0 Suite](icons/com.gitlab.egloff-studio.z0-suite.png) | **[Z0 Suite](https://gitlab.com/egloff-studio/z0-suite)**<br>`com.gitlab.egloff-studio.z0-suite` | `0.99.4` | 10.0+ | `IPC` | GPL-3.0 | Egloff Studio | Controlled impedance for KiCad 10 in one window: stackup, target impedance, 2D field solver, track width and diff-pair rules, plus DRC, crosstalk, TDR, eye, plane and PDN checks. 8 UI languages. |

<a id="cat-silk_docs"></a>
## Silkscreen, Labels, Pinouts & Documentation (14)
*絲印文字編修、標籤藝術、腳位圖與工程文件匯出*

| Icon | Name | Version | KiCad | API | License | Author | Description |
|:---:|---|---|---|---|---|---|---|
| ![Auto Silkscreen](icons/com.github.miniprojectdiy.kicad-auto-silkscreen.png) | **[Auto Silkscreen](https://github.com/MiniProjectDIY/kicad-auto-silkscreen)**<br>`com.github.miniprojectdiy.kicad-auto-silkscreen` | `0.19.1` | 10.0+ | `IPC` | MIT | MiniProjectDIY | Auto-place silkscreen reference designators around courtyards (IPC API) |
| ![Silk Reference Tools](icons/com.github.sijah.center-silk-ref.png) | **[Silk Reference Tools](https://github.com/sijah/kicad-silk-ref-center)**<br>`com.github.sijah.center-silk-ref` | `2.1.0` | 9.0+ | `IPC` / SWIG | MIT | Sijah AK | Centers or places, hides/shows, and resizes footprint silkscreen reference designators — one dialog, one undo step. KiCad 9 & 10 (IPC API). |
| ![Footprint Text Tools](icons/com.github.ozzysv.footprinttexttools.png) | **[Footprint Text Tools](https://github.com/ozzysv/Footprint-Text-Tools)**<br>`com.github.ozzysv.footprinttexttools` | `1.0` | 10.0+ | `IPC` | GPL-3.0 | Sergiy Ozymok | Edit footprint text layers, sizes, positions and field visibility. |
| ![TextPostionSize](icons/com.github.HaydenHu.kicad-text-postion-size.png) | **[TextPostionSize](https://github.com/HaydenHu/kicad-text-postion-size)**<br>`com.github.HaydenHu.kicad-text-postion-size` | `1.0` | 8.0+ | SWIG | GPL-3.0 | Hayden Hu | Set properties such as text size and position in batches. |
| ![Bulk hide silkscreen designators](icons/com.github.ulikoehler.kicad-bulk-hide-silkscreen-designators.png) | **[Bulk hide silkscreen designators](https://github.com/ulikoehler/KiCADBulkHideSilkscreenDesignators)**<br>`com.github.ulikoehler.kicad-bulk-hide-silkscreen-designators` | `1.0.0` | 6.0+ | SWIG | CC0-1.0 | Uli Köhler | Hide all silkscreen reference designators for selected footprints |
| ![Hide References](icons/com.github.joelsa.kicad-hide-references-plugin.png) | **[Hide References](https://github.com/joelsa/kicad-hide-references-plugin)**<br>`com.github.joelsa.kicad-hide-references-plugin` | `1.0` | 7.0+ | SWIG | GPL-3.0 | Joel Schulz-Andres | A plugin to toggle visibility of all reference designators |
| ![KiBuzzard](icons/com.github.gregdavill.KiBuzzard.png) | **[KiBuzzard](https://github.com/gregdavill/KiBuzzard)**<br>`com.github.gregdavill.KiBuzzard` | `1.7.0` | 6.0+ | SWIG | MIT | Greg Davill | Custom font label generator |
| ![Kobee Studio](icons/com.github.mrcpuddington.kobeestudio.png) | **[Kobee Studio](https://kobee.com.au)**<br>`com.github.mrcpuddington.kobeestudio` | `1.4.1` | 10.0+ | `IPC` | GPL-2.0 | Corey Busuttil | Create PCB labels, symbols, component callouts, header overlays, QR Codes, and barcodes inside KiCad |
| ![Board2Pdf](icons/com.gitlab.dennevi.Board2Pdf.png) | **[Board2Pdf](https://gitlab.com/dennevi/Board2Pdf)**<br>`com.gitlab.dennevi.Board2Pdf` | `2.0.0` | 9.0.1+ | `IPC` / SWIG | GPL-3.0 | Albin Dennevi | Export a customized pdf of the board |
| ![Pinout Image Generator](icons/com.github.lou270.pinout-image-generator.png) | **[Pinout Image Generator](https://github.com/lou270/pinout-image-generator)**<br>`com.github.lou270.pinout-image-generator` | `1.4.2` | 10.0+ | SWIG | MIT | Louis Barbier | Generate an annotated pinout image from the active board. |
| ![Pinout Generator](icons/com.github.cgrassin.kicad-pinout-generator.png) | **[Pinout Generator](https://github.com/CGrassin/kicad-pinout-generator)**<br>`com.github.cgrassin.kicad-pinout-generator` | `1.2` | 8.0+ | SWIG | MIT | Charles Grassin | Generates pinouts of components from a PCB file to various formats |
| — | **[KiNotes](https://pcbtools.xyz/tools/kinotes)**<br>`com.pcbtools.kinotes` | `1.5.2` | 9.0+ | SWIG | Apache-2.0 | PCBtools.xyz | Engineering notes that live inside KiCad — auto-save, Smart-Link, time tracking |
| ![KiSidian](icons/com.ahmedmikatonik.kisidian.png) | **[KiSidian](https://github.com/Ahmed-mek/KiSidian)**<br>`com.ahmedmikatonik.kisidian` | `1.2.0` | 8.0+ | SWIG | Apache-2.0 | Ahmed Mikatonik | Obsidian-style notes inside KiCad |
| — | **[Breadboard Builder](https://github.com/kerstensrobin/kicad-breadboard)**<br>`com.github.kerstensrobin.kicad-breadboard` | `1.2.21` | 9.0+ | SWIG | GPL-3.0 | Robin Kerstens | Place schematic components on a virtual breadboard and validate wiring against the KiCad netlist. |

<a id="cat-render_art"></a>
## 3D Rendering, Animation & Vector Artwork (7)
*3D 渲染、影像動畫匯出與跨軟體美術協作*

| Icon | Name | Version | KiCad | API | License | Author | Description |
|:---:|---|---|---|---|---|---|---|
| ![pcb2blender](icons/com.github.30350n.pcb2blender.png) | **[pcb2blender](https://github.com/30350n/pcb2blender)**<br>`com.github.30350n.pcb2blender` | `2.17.1` | 9.0+ | SWIG | GPL-3.0 | Bobbe | Export PCB 3D Models from KiCad to Blender |
| ![KiPng](icons/com.max-eelabs.kipng.preview.png) | **[KiPng](https://github.com/max-eelabs/KiPng/issues)**<br>`com.max-eelabs.kipng.preview` | `0.1.2` | 10.0+ | `IPC` | GPL-3.0 | Maxim Pavlov | Requires Enable KiCad API in Preferences > Plugins. Quickly export high-quality 3D renders of your PCB with ready-to-use presets. |
| ![SpinRender](icons/com.alsoknownasfoo.spinrender.png) | **[SpinRender](https://github.com/alsoknownasfoo/SpinRender)**<br>`com.alsoknownasfoo.spinrender` | `0.9.1` | 9.0+ | SWIG | GPL-3.0 | Foo Hoang | KiCad plugin for generating animated PCB renders |
| ![PNG Export](icons/com.github.tobiglaser.KiPNG.png) | **[PNG Export](https://github.com/tobiglaser/KiPNG)**<br>`com.github.tobiglaser.KiPNG` | `1.1.0` | 9.0.0+ | `IPC` | GPL-3.0 | Tobias Glaser | PNG export right from pcbnew with variable viewport and DPI. |
| ![Stretch](icons/com.github.jarrettr.stretch.png) | **[Stretch](https://github.com/JarrettR/Stretch)**<br>`com.github.jarrettr.stretch` | `1.3` | 8.0+ | SWIG | GPL-3.0 | Jarrett Rainier | KiCad to SVG and then back again |
| ![PCB to Fritzing Part](icons/com.github.SteveMayze.pcb2fritzing.png) | **[PCB to Fritzing Part](https://github.com/SteveMayze/KiCad2Fritzing)**<br>`com.github.SteveMayze.pcb2fritzing` | `0.4.2` | 10.0+ | `IPC` | MIT | Steve Mayze | Export KiCad PCB layouts to Fritzing part assets. |
| ![KiLeidoscope](icons/com.github.nvrooijen.kileidoscope.png) | **[KiLeidoscope](https://github.com/nvrooijen/KiLeidoscope)**<br>`com.github.nvrooijen.kileidoscope` | `1.0.3` | 10.0+ | `IPC` | GPL-3.0 | nvrooijen | A real-time bridge automatically updates your board in Blender while you make edits in KiCad. |

<a id="cat-import_localize"></a>
## EDA Migration, Part Importers & Localization (7)
*外部 EDA 專案遷移、第三方元件庫匯入與專案本地化*

| Icon | Name | Version | KiCad | API | License | Author | Description |
|:---:|---|---|---|---|---|---|---|
| ![impart GUI for KiCad](icons/com.github.Steffen-W.impartGUI.png) | **[impart GUI for KiCad](https://github.com/Steffen-W/Import-LIB-KiCad-Plugin)**<br>`com.github.Steffen-W.impartGUI` | `2026.10.12` | 9.0+ | `IPC` / SWIG | GPL-3.0 | Steffen Wittemeier | Import library files from Octopart, Samacsys, Ultralibrarian, Snapeda and EasyEDA |
| ![Library Importer](icons/com.github.mey-26.library-importer.png) | **[Library Importer](https://github.com/MEY-26/kicad-library-importer)**<br>`com.github.mey-26.library-importer` | `0.1.5` | 10.0+ | SWIG | MIT | Mehmet Emin Yaman | Import downloaded KiCad symbols, footprints and 3D models into user libraries. Offline preview and import plan. |
| ![Eagle Exhumer](icons/com.github.z2labs.eagle-exhumer.png) | **[Eagle Exhumer](https://github.com/z2labs/eagle-exhumer)**<br>`com.github.z2labs.eagle-exhumer` | `0.9.21` | 10.0+ | SWIG | GPL-3.0 | Z2Labs | One-click Eagle (.sch/.brd) to KiCad 10 import with KiCad's own importer, automatic repair and strict QC against the Eagle source and Gerbers. |
| — | **[Protel 99SE to KiCad](https://github.com/JMRibault-Perso/Protel-to-KiCad)**<br>`com.github.jmribault-perso.protel-to-kicad` | `0.3.0` | 10.0+ | SWIG | MIT | JMRibault-Perso | Migrate Protel 99SE DDB projects, schematics, symbol libraries, PCBs, and embedded footprints to KiCad. |
| ![Localize Dependencies](icons/com.github.jOaSbA.localize-dependencies.png) | **[Localize Dependencies](https://github.com/jOaSbA/localize-dependencies/issues)**<br>`com.github.jOaSbA.localize-dependencies` | `1.1.0` | 9.0+ | `IPC` | GPL-3.0 | jOaSbA | Copy a project's external symbols, footprints and 3D models into local libraries so it opens on any machine. IPC-based (KiCad 9+) and reversible. |
| ![Bakery](icons/com.github.adrianwest.bakery.png) | **[Bakery](https://github.com/AdrianWest/Bakery)**<br>`com.github.adrianwest.bakery` | `2.2.0` | 10.0+ | SWIG | GPL-3.0 | Adrian West | Localize KiCad symbols, footprints, and 3D models to project libraries |
| ![Archive 3D Models](icons/com.github.MitjaNemec.Archive3DModels.png) | **[Archive 3D Models](https://github.com/MitjaNemec/Archive3DModels)**<br>`com.github.MitjaNemec.Archive3DModels` | `1.0.15` | 6.0+ | SWIG | GPL-2.0 | Mitja Nemec | copies 3D models to the project local subfolder |

<a id="cat-ai_toolkits"></a>
## AI/MCP Copilots, Git & All-in-One Toolkits (9)
*AI 智慧設計助手、版本控制與綜合工具箱*

| Icon | Name | Version | KiCad | API | License | Author | Description |
|:---:|---|---|---|---|---|---|---|
| ![Copperpour](icons/com.github.copperpour.copperpour.png) | **[Copperpour](https://github.com/Copperpour/Copperpour)**<br>`com.github.copperpour.copperpour` | `0.22.3` | 10.0+ | `IPC` | open-source | Copperpour | AI-assisted schematic and PCB design via the Model Context Protocol: Claude and other AI assistants edit, route, review and export KiCad designs. |
| ![KiCad Pilot (AI Chat)](icons/com.github.ssbullock.kicad-pilot.png) | **[KiCad Pilot (AI Chat)](https://github.com/Ssbullock/kicad-pilot)**<br>`com.github.ssbullock.kicad-pilot` | `0.2.0` | 9.0+ | SWIG | MIT | Simon Bullock | Docked AI Chat & 100-tool engineering copilot inside KiCad PCB and Schematic editors. |
| ![PCB Tools](icons/com.jannelectronics.pcb-tools.png) | **[PCB Tools](https://github.com/Jann-Electronics/KicadPCBTools)**<br>`com.jannelectronics.pcb-tools` | `1.2.0` | 10.0+ | `IPC` | MIT | Jann Electronics | Eleven tools for the PCB editor in one window: vias, differential pairs, rounding, rotation, impedance, silkscreen and project export. |
| ![TraceForge](icons/com.github.samuelcicuitstudio.traceforge-kicad.png) | **[TraceForge](https://github.com/SamuelCicuitStudio/traceforge-kicad)**<br>`com.github.samuelcicuitstudio.traceforge-kicad` | `0.18.3` | 10.0+ | SWIG | MIT | Samuel Circuit Studio | Signal paths, PCB tools and deterministic manufacturing packages for KiCad 10 |
| ![HoleFinder](icons/com.github.ozzysv.holefinder.png) | **[HoleFinder](https://github.com/ozzysv/HoleFinder)**<br>`com.github.ozzysv.holefinder` | `1.2` | 10.0+ | `IPC` | GPL-3.0 | Sergiy Ozymok | KiCad 10 IPC plugin for inspecting PCB holes by drill size or net and quickly locating pads and vias. |
| ![Git plugin](icons/com.github.adamws.kicad-git.png) | **[Git plugin](https://github.com/adamws/kicad-git/issues)**<br>`com.github.adamws.kicad-git` | `0.3` | 7.0+ | SWIG | GPL-3.0 | adamws | KiCad plugin for git |
| ![pcb-action-tools](icons/com.github.easyw.kicad-action-tools.png) | **[pcb-action-tools](https://github.com/easyw/kicad-action-tools)**<br>`com.github.easyw.kicad-action-tools` | `1.0.7` | 8.0+ | SWIG | GPL-2.0 | easyw | A suite of kicad pcbnew action plugin tools |
| ![kicad-action-scripts](icons/com.github.jsreynaud.kicad-action-scripts.png) | **[kicad-action-scripts](https://github.com/jsreynaud/kicad-action-scripts)**<br>`com.github.jsreynaud.kicad-action-scripts` | `9.0.7` | 9.0+ | SWIG | GPL-2.0 | jsreynaud | ViaStitching and more tools |
| ![Board Revision Report](icons/com.gitlab.opsfreetools.board-revision-report.png) | **[Board Revision Report](https://opsfreetools.gitlab.io/board-revision-report/)**<br>`com.gitlab.opsfreetools.board-revision-report` | `1.1.0` | 9.0+ | `IPC` | MIT | opsfreetools | Compare two revisions of a board and list every change. |

<a id="cat-lib_general"></a>
## Libraries: General, Beginner & Vendor Collections (6)
*元件庫：通用精選、創客入門與供應商元件庫*

| Icon | Name | Version | KiCad | API | License | Author | Description |
|:---:|---|---|---|---|---|---|---|
| ![SparkFun KiCad Libraries](icons/com.github.sparkfun.SparkFun-KiCad-Libraries.png) | **[SparkFun KiCad Libraries](https://github.com/sparkfun/SparkFun-KiCad-Libraries)**<br>`com.github.sparkfun.SparkFun-KiCad-Libraries` | `10.0.0` | 7.0+ | SWIG | CC-BY-4.0 | SparkFun | SparkFun's Libraries for KiCad |
| ![KiCad FabLib](icons/org.fabcloud.gitlab.electronics.kicad.png) | **[KiCad FabLib](https://gitlab.fabcloud.org/pub/libraries/electronics/kicad)**<br>`org.fabcloud.gitlab.electronics.kicad` | `0.0.3` | 8.0+ | SWIG | CC-BY-4.0 | Krisjanis Rijnieks and Fab Academy Community | KiCad component library compatible with the Fab Inventory |
| ![Alternate Kicad Library](icons/com.github.dawidcislo.alternate-kicad-library.png) | **[Alternate Kicad Library](https://github.com/DawidCislo/Alternate-KiCad-Library)**<br>`com.github.dawidcislo.alternate-kicad-library` | `4.0.1` | 8.0+ | SWIG | CC-BY-SA | Dawid Cisło | Symbol and Footprint library focused on improving schematic and PCB readability and aesthetics, mainly intended for hobbyist use |
| ![Simple Libraries](icons/com.github.Sajitha-Aldeniya.KiCad-Simple-Libraries.png) | **[Simple Libraries](https://github.com/Sajitha-Aldeniya/KiCad-Simple-Libraries)**<br>`com.github.Sajitha-Aldeniya.KiCad-Simple-Libraries` | `0.5` | 7+ | SWIG | CC-BY-SA-4.0 | Sajitha Aldeniya | User-friendly library package for beginners |
| ![SMD Electrónica](icons/ar.com.smdelectronica.libreria.png) | **[SMD Electrónica](https://smdelectronica.com.ar)**<br>`ar.com.smdelectronica.libreria` | `1.0` | 9.0+ | SWIG | CC-BY-SA-4.0 | SMD Electrónica | Componentes de SMD Electrónica con símbolo, huella y modelo 3D |
| ![CB KiCAD Libraries](icons/com.github.circuitbreakersrobotics.CB-KiCAD-Libraries.png) | **[CB KiCAD Libraries](https://github.com/circuitbreakersrobotics/CB_KiCAD_Libraries)**<br>`com.github.circuitbreakersrobotics.CB-KiCAD-Libraries` | `N/A` | — | — | CC-BY-SA-4.0 | CircuitBreakers Robotics | User-friendly library package for beginners by CircuitBreakers Robotics |

<a id="cat-lib_domain"></a>
## Libraries: Audio, Keyboards, Modules & Edge USB-C (6)
*元件庫：特定應用領域硬體庫（音訊、鍵盤滑鼠、模組與板邊 USB-C）*

| Icon | Name | Version | KiCad | API | License | Author | Description |
|:---:|---|---|---|---|---|---|---|
| ![4ms Kicad Libraries](icons/com.github.4ms.4ms-kicad-lib.png) | **[4ms Kicad Libraries](https://github.com/4ms/4ms-kicad-lib)**<br>`com.github.4ms.4ms-kicad-lib` | `1.1.0` | 10.0+ | SWIG | Unlicense | 4ms Company | Kicad symbol and footprint libraries, with a focus on components used in analog and DSP audio. |
| ![Keyswitch Kicad Library](icons/com.github.perigoso.keyswitch-kicad-library.png) | **[Keyswitch Kicad Library](https://github.com/perigoso/keyswitch-kicad-library)**<br>`com.github.perigoso.keyswitch-kicad-library` | `2.4` | 5.1+ | SWIG | CC-BY-SA-4.0 | Rafael Silva (perigoso) | Keyboard switch footprint library |
| ![openinput library](icons/com.github.openinput-fw.openinput-kicad-library.png) | **[openinput library](https://opencollective.com/openinput)**<br>`com.github.openinput-fw.openinput-kicad-library` | `0.3` | 6.0+ | SWIG | CC-BY-4.0 | Rafael Silva (perigoso) | Kicad symbol and footprint library for input device related components. |
| ![KiCad Library for Arduino Modules](icons/com.github.alarm-siren.arduino-kicad-library.png) | **[KiCad Library for Arduino Modules](https://github.com/Alarm-Siren/arduino-kicad-library)**<br>`com.github.alarm-siren.arduino-kicad-library` | `4.2.0` | 6.0+ | SWIG | CC-BY-SA-4.0 | Nicholas Parks Young | KiCad Symbol and Footprint Library for Arduino Modules |
| ![SiFli Library](icons/com.github.OpenSiFli.kicad-libraries.png) | **[SiFli Library](https://github.com/OpenSiFli/kicad-libraries)**<br>`com.github.OpenSiFli.kicad-libraries` | `1.0.0` | 9.0+ | SWIG | CC-BY-SA-4.0 | HalfSweet | This addon contains the Symbols, Footprint, and 3D Models for the SiFli SoC and Modules family. |
| ![PCB Edge USB-C](icons/com.github.anasmalas.pcb-edge-usb-c.png) | **[PCB Edge USB-C](https://github.com/AnasMalas/pcb-edge-usb-c)**<br>`com.github.anasmalas.pcb-edge-usb-c` | `2.0.0` | 10.0+ | SWIG | CC0-1.0 | Anas Malas | KiCad symbols and footprints for a USB Type-C receptacle formed from the PCB edge. Includes 10-, 14-, and 24-contact variants. |

<a id="cat-lib_standards"></a>
## Libraries: International Standards & Classic Magazines (4)
*元件庫：國際標準、SPICE 模擬與經典電子雜誌風格符號庫*

| Icon | Name | Version | KiCad | API | License | Author | Description |
|:---:|---|---|---|---|---|---|---|
| ![Generic Symbol Library](icons/com.gitlab.franzee.kicad-addons.generic.png) | **[Generic Symbol Library](https://gitlab.com/franzee/kicad-addons/)**<br>`com.gitlab.franzee.kicad-addons.generic` | `0.6.0` | 6.0+ | SWIG | CC0-1.0 | franzee | Generic international symbols, intended as building blocks and for SPICE simulation. |
| ![Elektuur Style Symbol Library](icons/com.gitlab.mgyger.elektuur.png) | **[Elektuur Style Symbol Library](https://gitlab.com/mgyger/kicad-addons/)**<br>`com.gitlab.mgyger.elektuur` | `0.7.0` | 7.0+ | SWIG | CC0-1.0 | mgyger | Generic Elektuur style symbols, primarily intended for circuit diagrams used for documentation and SPICE simulation. |
| ![Elektuur Style Symbol Library](icons/com.gitlab.franzee.kicad-addons.elektuur.png) | **[Elektuur Style Symbol Library](https://gitlab.com/franzee/kicad-addons/)**<br>`com.gitlab.franzee.kicad-addons.elektuur` | `0.6.4` | 6.0+ | SWIG | CC0-1.0 | franzee | Generic Elektuur style symbols, primarily intended for circuit diagrams used for documentation and SPICE simulation. |
| ![Nuova Elettronica Symbols Library](icons/com.github.tormyvancool.NuovaElettronica.png) | **[Nuova Elettronica Symbols Library](https://github.com/tormyvancool/NuovaElettronica)**<br>`com.github.tormyvancool.NuovaElettronica` | `2.2` | 9.0+ | SWIG | CC0-1.0 | Tormy Van Cool | Symbols collection similar to the one used by the italian magazine: Nuova Elettronica |

<a id="cat-lib_companion"></a>
## Libraries: Plugin-Companion Footprints (3)
*元件庫：外掛工作流配套專用封裝庫*

| Icon | Name | Version | KiCad | API | License | Author | Description |
|:---:|---|---|---|---|---|---|---|
| ![KiKit Library](icons/com.github.yaqwsx.kikit-library.png) | **[KiKit Library](https://github.com/yaqwsx/KiKit)**<br>`com.github.yaqwsx.kikit-library` | `1.6.0` | 7.0+ | SWIG | MIT | Jan Mrázek | A footprint and schematic library for KiKit annotations. |
| ![KiMesh](icons/de.jaseg.kimesh.footprints.png) | **[KiMesh](https://jaseg.de/projects/kimesh)**<br>`de.jaseg.kimesh.footprints` | `1.1.0` | 7.99+ | SWIG | CERN-OHL | jaseg | A security mesh generator for KiCad |
| ![Kikakuka Footprints](icons/com.github.buganini.kikakuka-footprints.png) | **[Kikakuka Footprints](https://github.com/buganini/Kikakuka)**<br>`com.github.buganini.kikakuka-footprints` | `7.5` | 10.0+ | SWIG | MIT | Buganini Chiu | Footprints used by Kikakuka for couplers, variables, and string templates. |

<a id="cat-theme_dark"></a>
## Color Themes: Dark Themes (14)
*配色主題：深色配色主題*

| Icon | Name | Version | KiCad | API | License | Author | Description |
|:---:|---|---|---|---|---|---|---|
| — | **[KiCadMaxColors](https://github.com/maximekahn/KiCadMaxColors)**<br>`com.maximekahn.kicadmaxcolors` | `1.0.0` | 6.0+ | SWIG | CC0-1.0 | Maxime Kahn | Dark theme for Schematic, PCB and Footprint Editor. |
| ![Tokyo Night](icons/com.github.kevontheweb.tokyo-night-kicad-theme.png) | **[Tokyo Night](https://github.com/kevontheweb/tokyo-night-kicad-theme)**<br>`com.github.kevontheweb.tokyo-night-kicad-theme` | `2025.02.05` | 8.0+ | SWIG | MIT | Kevin | A clean dark theme that celebrates the lights of Downtown Tokyo at night. |
| ![Skyline](icons/com.github.clovergit.kicad-theme-skyline.png) | **[Skyline](https://github.com/clovergit/kicad-theme-skyline)**<br>`com.github.clovergit.kicad-theme-skyline` | `1.0.1` | 7.0+ | SWIG | MIT | CloverGit | A theme that is rich in technology, Inspired by Altium Circuit Studio |
| ![Monokai High Contrast](icons/com.github.74th.kicad-highcontrast-monokai-theme.monokai-high-contrast.png) | **[Monokai High Contrast](https://github.com/74th/kicad-highcontrast-monokai-theme)**<br>`com.github.74th.kicad-highcontrast-monokai-theme.monokai-high-contrast` | `1.0.1` | 6.00+ | SWIG | MIT | Atsushi Morimoto (@74th) | high contrast monokai theme arranged by @74th |
| ![Gruvbox](icons/com.github.alexanderbrevig.kicad-gruvbox-theme.png) | **[Gruvbox](https://github.com/alexanderbrevig/kicad-gruvbox-theme)**<br>`com.github.alexanderbrevig.kicad-gruvbox-theme` | `1.1` | 6+ | SWIG | MIT | Alexander Brevig | A KiCAD adoptation of the Gruvbox theme |
| ![Nord Theme](icons/com.github.pointhi.kicad-color-schemes.nord.png) | **[Nord Theme](https://github.com/pointhi/kicad-color-schemes)**<br>`com.github.pointhi.kicad-color-schemes.nord` | `1.1` | 5.99+ | SWIG | CC0-1.0 | Jordi Pakey-Rodriguez | Designed by @0xdec |
| ![Solarized Dark Theme](icons/com.github.pointhi.kicad-color-schemes.solarized-dark.png) | **[Solarized Dark Theme](https://github.com/pointhi/kicad-color-schemes)**<br>`com.github.pointhi.kicad-color-schemes.solarized-dark` | `1.2` | 5.99+ | SWIG | CC0-1.0 | Thomas Pointhuber | Based on Solarized colorscheme from Ethan Schoonover |
| ![wDark Theme](icons/com.github.pointhi.kicad-color-schemes.wdark.png) | **[wDark Theme](https://github.com/pointhi/kicad-color-schemes)**<br>`com.github.pointhi.kicad-color-schemes.wdark` | `1.0` | 5.99+ | SWIG | CC0-1.0 | Jan Vykydal | Designed by wykys, Inspired by One Dark |
| ![Rosé Pine](icons/com.github.alphaom33.kicad-rose-pine-theme.png) | **[Rosé Pine](https://github.com/alphaom33/kicad-rose-pine-theme)**<br>`com.github.alphaom33.kicad-rose-pine-theme` | `2.0` | 6+ | SWIG | MIT | Matthew Borchert | Rosé Pine in Kicad |
| ![Arcana](icons/net.lethalbit.arcana.png) | **[Arcana](https://github.com/lethalbit/arcana-kicad)**<br>`net.lethalbit.arcana` | `2024.02.25` | 7.0+ | SWIG | CC-BY-NC-SA-4.0 | Aki Van Ness | A dark and vibrant color scheme by @lethalbit |
| ![dragonmux (Dark)](icons/network.dragonmux.dragonmux.png) | **[dragonmux (Dark)](https://github.com/dragonmux/kicad-dragonmux-theme)**<br>`network.dragonmux.dragonmux` | `2025.09.26` | 9.0+ | SWIG | CC0-1.0 | Rachel Mant | dragonmux' dark theme |
| ![Vampire](icons/com.github.2231puppy.kicad-vampire.png) | **[Vampire](https://github.com/2231puppy/kicad-vampire)**<br>`com.github.2231puppy.kicad-vampire` | `0.1` | 7.0+ | SWIG | MIT | 2231puppy | Purple KiCad theme. Forked from Dracula, it's dark. Try it out today! |
| ![Witch Hazel](icons/codes.thea.witchhazel.png) | **[Witch Hazel](https://github.com/theacodes/witchhazel)**<br>`codes.thea.witchhazel` | `2022.11.18` | 6.0+ | SWIG | Apache-2.0 | Alethea Katherine Flowers | Dark theme designed by @theacodes |
| ![Eagle Dark Theme](icons/com.github.pointhi.kicad-color-schemes.eagle-dark.png) | **[Eagle Dark Theme](https://github.com/pointhi/kicad-color-schemes)**<br>`com.github.pointhi.kicad-color-schemes.eagle-dark` | `N/A` | — | — | CC0-1.0 | Rachel Mant | Eagle CAD inspired color theme |

<a id="cat-theme_light"></a>
## Color Themes: Light, Hand-Drawn & Print Themes (6)
*配色主題：淺色、手繪紙筆、復古雜誌與黑白列印主題*

| Icon | Name | Version | KiCad | API | License | Author | Description |
|:---:|---|---|---|---|---|---|---|
| ![wLight Theme](icons/com.github.pointhi.kicad-color-schemes.wlight.png) | **[wLight Theme](https://github.com/pointhi/kicad-color-schemes)**<br>`com.github.pointhi.kicad-color-schemes.wlight` | `1.1` | 5.99+ | SWIG | CC0-1.0 | Jan Vykydal | Designed by wykys, Inspired by Altium |
| ![Solarized Light Theme](icons/com.github.pointhi.kicad-color-schemes.solarized-light.png) | **[Solarized Light Theme](https://github.com/pointhi/kicad-color-schemes)**<br>`com.github.pointhi.kicad-color-schemes.solarized-light` | `1.2` | 5.99+ | SWIG | CC0-1.0 | Thomas Pointhuber | Based on Solarized colorscheme from Ethan Schoonover |
| ![Gruvbox Light](icons/com.github.hza2002.kicad-gruvbox-light-theme.png) | **[Gruvbox Light](https://github.com/hza2002/kicad-gruvbox-light-theme)**<br>`com.github.hza2002.kicad-gruvbox-light-theme` | `1.0` | 6+ | SWIG | MIT | Bill Hu | A KiCAD adoptation of the Gruvbox Light theme |
| ![Hartia Theme](icons/com.gitlab.antto.kicad-themes.hartia.png) | **[Hartia Theme](https://gitlab.com/antto/kicad-themes)**<br>`com.gitlab.antto.kicad-themes.hartia` | `1.1` | 6.0+ | SWIG | CC0-1.0 | Anton Savov | Schematic theme that mimics Pen and Paper |
| ![Nuova Elettronica - Theme](icons/com.github.tormyvancool.NuovaElettronica.Theme.png) | **[Nuova Elettronica - Theme](https://github.com/tormyvancool/NuovaElettronica/tree/main/Theme)**<br>`com.github.tormyvancool.NuovaElettronica.Theme` | `1.0` | 8.0+ | SWIG | CC0-1.0 | Tormy Van Cool | Theme with the colors of the italian former-magazine Nuova Elettronica |
| ![Black-White Theme](icons/com.github.pointhi.kicad-color-schemes.black-white.png) | **[Black-White Theme](https://github.com/pointhi/kicad-color-schemes)**<br>`com.github.pointhi.kicad-color-schemes.black-white` | `1.2` | 5.99+ | SWIG | CC0-1.0 | Thomas Pointhuber | Designed for printing |
