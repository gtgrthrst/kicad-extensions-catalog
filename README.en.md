# Official KiCad Extensions & PCM Catalog (English)

> **Languages**: [繁體中文 (`README.zh-TW.md`)](README.zh-TW.md) | English (this page) | [Bilingual Overview (`README.md`)](README.md) | [JSON](data/packages.json) | [CSV](data/packages.csv)

Complete catalog aggregated from the official KiCad Plugin and Content Manager (PCM) repository (`https://repository.kicad.org/repository.json`). Snapshot timestamp: **2026-12-04 11:01:48 UTC** — **156** packages in total:

- **Plugins**: 118 (**27** using the modern KiCad 9/10 `IPC` API; **30** targeting KiCad 10.0+)
- **Libraries**: 18
- **Color Themes**: 20

## Category Index

| # | Category (English) | 分類（繁體中文） | Count |
|---:|---|---|---:|
| 1 | [Fabrication, Export, Quoting & DFM](#cat-fab) | 製造檔案匯出、報價與 DFM | 28 |
| 2 | [Autorouting & Fanout](#cat-autoroute) | 自動佈線與逃逸扇出 | 6 |
| 3 | [Placement, Layout & Hierarchical Reuse](#cat-placement) | 佈局、擺放與階層重用 | 13 |
| 4 | [Routing Helpers, Via Stitching & Copper](#cat-routing) | 走線編輯、過孔縫合與銅皮處理 | 15 |
| 5 | [RF, EM, SI/PI, Thermal & Circuit Simulation](#cat-sim) | 射頻、電磁、SI/PI、熱分析與電路模擬 | 12 |
| 6 | [BOM, Sourcing, Variants & Library Management](#cat-bom_lib) | BOM、零件採購、變體與元件庫管理 | 9 |
| 7 | [Documentation, Pinouts & 3D Rendering](#cat-doc_render) | 文件、腳位圖與 3D 渲染視覺化 | 9 |
| 8 | [Silkscreen, Labels, Artwork & Panels](#cat-silk_art) | 絲印、標籤、藝術圖案與面板設計 | 8 |
| 9 | [Keyboards, Coils, Motors & Generators](#cat-special) | 機械鍵盤、線圈、馬達與專用產生器 | 8 |
| 10 | [Workflow, Verification, Importers & Tools](#cat-workflow) | 專案工作流、檢核、匯入轉換與工具 | 10 |
| 11 | [Component Libraries](#cat-library) | 元件庫（符號／封裝／3D） | 18 |
| 12 | [Color Themes](#cat-colortheme) | 配色主題 | 20 |

---

<a id="cat-fab"></a>
## Fabrication, Export, Quoting & DFM (28)
*製造檔案匯出、報價與 DFM*

| Name | Version | KiCad | API | License | Author | Description |
|---|---|---|---|---|---|---|
| [AISLER Push for KiCad](https://github.com/aislerhq/PushForKiCad) | `0.2.5` | 9.00+ | SWIG | MIT | AISLER B.V. | Push your layout to AISLER with just one click for instant Powerful Prototyping |
| [AIVON Plug-in for KiCad](https://github.com/Aivon-PCBA/Aivon-Plug-in-for-Kicad) | `1.0.0` | 6.00+ | SWIG | MIT | AIVON.COM | Export manufacturing files and send your PCB project to AIVON for fast online quotation. |
| [AIVON Production Toolkit](https://github.com/Aivon-PCBA/Aivon-Fabrication-Toolkit-for-KiCad) | `1.0.0` | 6.00+ | SWIG | MIT | Aivon.com | Generate complete PCB manufacturing files from KiCad with one click. |
| [Component Position Exporter](https://github.com/thanhduongvs/kicad-component-position) | `1.0.1` | 10.0+ | `IPC` | MIT | Thanh Duong | Generates a Component Position CSV file |
| [eC-registration panel & stencil](https://gitlab.com/Open-Hardware-Designs/kicad-ec-registration) | `1.3.1` | 8.0+ | SWIG | MIT | Open Hardware Designs | Breakaway frame with Eurocircuits eC-registration holes and matching eC-stencil outline for the eC-stencil-mate / eC-stencil-fix |
| [Fabrication Toolkit](https://github.com/bennymeg/JLC-Plugin-for-KiCad) | `5.3.0` | 6.00+ | SWIG | Apache-2.0 | Benny Megidish | JLC PCB fabrication toolkit Automate PCB fabrication process in conjunction with JLC PCB |
| [gerber to order](https://github.com/asukiaaa/gerber_to_order) | `1.0.12` | 7.0+ | SWIG | MIT | Asuki Kono | Create gerber files for some PCB order services. |
| [Gerber Zipper 2](https://github.com/g200kg/kicad-gerberzipper2) | `2.0.7` | 9.0+ | `IPC` | MIT | g200kg | Generate Gerbers/ZIP/BOM/POS for PCB Manufacturers |
| [gerber2png Plug-in for KiCad](https://github.com/fablabkerala/Gerber2Png-Plug-in-for-Kicad) | `1.1.0` | 6.00+ | SWIG | MIT | gerber2png | Export Gerber and drill files (plus optional netlist, BOM and pick-and-place), then open Gerber2Png in one click. |
| [HQ DFM](https://github.com/Huaqiu-Electronics/kicad-hqdfm-plugin.git) | `3.0.0` | 9.0+ | SWIG | MIT | Huaqiu | HQDFM achieve one-click analysis of potential PCB design hazards. |
| [HQ PCB](https://github.com/Huaqiu-Electronics/kicad-hqpcb-plugin.git) | `2.0.14` | 7.0+ | SWIG | MIT | Huaqiu | Automatic extract key parameters from pcbnew and get real-time quotation within KiCad |
| [KiCAD Testpoints](https://github.com/TheJigsApp/kicad-testpoints-pcm) | `0.1.11` | 8.0+ | SWIG | LGPL-3.0 | The JigsApp | Generate testpoint reports |
| [Kicad2Gcode](https://github.com/andresarmento/kicad2gcode) | `1.0.0` | 6.0+ | SWIG | MIT | André Sarmento | Generate GRBL 1.1 G-code for board cutting and drilling directly from the PCB editor. |
| [KiCad用PCBGOGOプラグイ](https://github.com/pcbgogodev/PCBGOGO-JP-Plug-in-for-Kicad) | `N/A` | - | SWIG | MIT | PCBGOGO.jp | PCBGOGOを送信して、基板製造と部品実装サービスを利用しましょう。 |
| [KiKit](https://github.com/yaqwsx/KiKit) | `1.6.0` | 7.0+ | SWIG | MIT | Jan Mrázek | Automation for KiCAD |
| [LionCircuits Fabrication Export](https://github.com/Murali8051/Lioncircuits-PCB-Toolkit) | `1.0.0` | 7.0–9.99 | SWIG | MIT | LionCircuits | Generate Gerbers, drill files, BOM, position file, IPC-D-356 netlist, and interactive BOM in one click. |
| [NextPCB](https://github.com/Huaqiu-Electronics/kicad-nextpcb-plugin.git) | `2.0.17` | 7.0+ | SWIG | MIT | Huaqiu | Start prototype and assembly by sending files to NextPCB with just one click Automatic extract key parameters from pcbnew and get real-time quotation within KiCad |
| [NextPCB JP Kicad用プラグイン](https://gitlab.com/nextpcbofficial/NextPCB-JP-Plug-in-for-Kicad) | `N/A` | - | SWIG | MIT | jp.nextpcb.com | ワンクリックでファイルをNextPCBに送信し、製造を開始します。 |
| [NextPCB Plug-in for KiCad](https://gitlab.com/nextpcbofficial/NextPCB-Plug-in-for-Kicad) | `N/A` | - | SWIG | MIT | NextPCB.com | Start prototype and assembly by sending files to NextPCB with just one click. |
| [PCBGOGO Plug-in for KiCad](https://github.com/pcbgogodev/PCBGOGO-Plug-in-for-Kicad) | `N/A` | - | SWIG | MIT | PCBGOGO.com | Start prototype and assembly by sending files to PCBGOGO with just one click. |
| [PCBWay Fabrication Toolkit](https://github.com/pcbway/PCBWay-Fabrication-Toolkit-for-KiCad) | `1.0.5` | 6.00+ | SWIG | MIT | PCBWay.com | Export production files (gerber file, bom file, pnp file) with one click. |
| [PCBWay Plug-in for KiCad](https://github.com/pcbway/PCBWay-Plug-in-for-Kicad) | `1.0.5` | 6.00+ | SWIG | MIT | PCBWay.com | Start prototype and assembly by sending files to PCBWay with just one click. |
| [prefab-gate](https://github.com/danielboston38/prefab-gate) | `0.2.0` | 8.0+ | SWIG | MIT | Mark Dymek | Checks your design and refuses to ship a fab package with errors it already knows about. |
| [Set Hole Diameter](https://github.com/seigedigital/setholediameterpluginforkicad) | `1.0.3` | 8.0+ | SWIG | GPL | Leander Seige (seige.digital GbR) | Sets the hole diameter of all pads in the PCB to a specified value. |
| [Sierra Quote Plugin](https://www.protoexpress.com/kicad-quote-plugin/) | `4.6` | 6.0.0+ | SWIG | GPL-3.0 | Sierra Circuits | Get an instant quote and order without leaving KiCad. |
| [SparkFun KiCad CAMmer](https://github.com/sparkfun/SparkFun_KiCad_CAMmer) | `1.2.2` | 7.0+ | SWIG | MIT | SparkFun | SparkFun's simple PCB CAMmer (Gerber generator) for KiCad |
| [SparkFun KiCad Panelizer](https://github.com/sparkfun/SparkFun_KiCad_Panelizer) | `1.4.3` | 7.0+ | SWIG | MIT | SparkFun | SparkFun's simple PCB panelizer for KiCad |
| [Stenchill](https://www.stenchill.com) | `26.8.1` | 8.0+ | SWIG | MIT | Thomas COTTARD | Generate 3D-printable solder paste stencils from your PCB. Exports paste layers, sends them to stenchill.com, and saves ready-to-print STL and 3MF files. |

<a id="cat-autoroute"></a>
## Autorouting & Fanout (6)
*自動佈線與逃逸扇出*

| Name | Version | KiCad | API | License | Author | Description |
|---|---|---|---|---|---|---|
| [Fanout Tool](https://github.com/thanhduongvs/kicad-fanout-tool) | `1.0.0` | 10.0+ | `IPC` | MIT | Thanh Duong | Automate escape routing (fanout) for dense IC packages like QFN, QFP, and BGA |
| [Freerouting](https://github.com/freerouting/freerouting/tree/master/integrations/KiCad) | `2.6.0` | 6.0+ | `IPC` | GPL-3.0 | Andras Fuchs | Freerouting KiCad integration |
| [KiCad Routing Tools](https://github.com/drandyhaas/KiCadRoutingTools) | `0.24.3` | 9.0+ | SWIG | MIT | Andy Haas | Fast Rust-accelerated A* autorouter for KiCad PCBs. |
| [OrthoRoute](https://github.com/bbenchoff/OrthoRoute) | `1.0.0` | 10.0+ | `IPC` | MIT | OrthoRoute contributors | GPU-accelerated PCB autorouter using PathFinder negotiated congestion on a Manhattan lattice. |
| [Tracklayer autorouter](https://github.com/MichaelGaylor/Tracklayer) | `0.2.7` | 9.0+ | `IPC` | MIT | Mike Gaylor, Tiggy Engineering | Autoroute the open board: exact-geometry (shape) or grid engine, any number of copper layers. |
| [Vulcan's Trials](https://github.com/InfernoEmbedded/vulcans-trials) | `1.0.0` | 8.0–10.0 | SWIG | GPL-3.0 | InfernoEmbedded | Vulkan GPU + Multithreaded CPU Auto-Placer and Auto-Router for KiCad |

<a id="cat-placement"></a>
## Placement, Layout & Hierarchical Reuse (13)
*佈局、擺放與階層重用*

| Name | Version | KiCad | API | License | Author | Description |
|---|---|---|---|---|---|---|
| [HierarchicalPCB](https://github.com/gauravmm/HierarchicalPcb) | `1.1.0` | 8.0+ | SWIG | MIT | Gaurav Manek | Enforce sub-PCB layouts for sub-schematics |
| [KLEPlacement](https://github.com/gauravmm/KLEPlacement) | `1.0.1` | 7.0+ | SWIG | MIT | Gaurav Manek | Place keys according to a KLE specificaiton |
| [Layout Clone](https://github.com/MEY-26/kicad-layout-clone) | `0.3.6` | 10.0–10.0 | `IPC` | MIT | Mehmet Emin Yaman | Copy repeated-circuit placement and project-local footprint edits with explicit PCB selection. English and Turkish UI. |
| [Parts Placer](https://github.com/TheJigsApp/kicad-parts-placer-pcm) | `0.1.14` | 8.0+ | SWIG | LGPL-2.1 | The JigsApp | Declaratively place components using a spreadsheet |
| [Place By Sch](https://github.com/sagarHackeD/Place_By_Sch_KiCad) | `2.2.0` | 6.0+ | SWIG | GPL-3.0 | Sagar Naik | Plugin to place footprints in PCB from schematic positions. |
| [Place Footprints](https://github.com/MitjaNemec/PlaceFootprints) | `5.0.0` | 10.0–10.1 | SWIG | GPL-2.0 | Mitja Nemec | Arrange footprints on a line, circle or grid. |
| [PosOrient](https://github.com/jacmie/PosOrient) | `2.0.0` | 8.0+ | SWIG | GPL-3.0 | jacmie | Positioning & Orientation of footprints in the PCB Editor |
| [Project Instances](https://github.com/OfficialDyray/projectinstances) | `1.3.3` | 9.0+ | SWIG | MIT | officialdyray | Import another Kicad project through the use of sheets |
| [Replicate Layout](https://github.com/MitjaNemec/ReplicateLayout) | `5.0.1` | 10.0–10.1 | SWIG | GPL-2.0 | Mitja Nemec | Replicates layout of one hierarchical sheet to other copies of the same sheet. |
| [Save/Restore Layout](https://github.com/MitjaNemec/SaveRestoreLayout) | `4.0.0` | 9.0–9.1 | SWIG | GPL-2.0 | Mitja Nemec | The plugin can save and restore partial layout of footprints from one hierarchical sheet |
| [Snap To Grid](https://github.com/sagarHackeD/Snap_To_Grid_KiCAD) | `3.1.0` | 6.0+ | SWIG | GPL-3.0 | Sagar Naik | Snap all selected footprints to the nearest grid point |
| [SubLayout](https://github.com/ducky64/SubLayout) | `0.2` | 8.0–10.0 | SWIG | BSD-3-Clause | Ducky Lin | A plugin to replicate, load, and save layouts of hierarchical sheets. |
| [Transform It](https://github.com/openscopeproject/TransformIt) | `1.2` | 7.0+ | SWIG | MIT | qu1ck | Batch resize, scale, mirror graphics, tracks, zones, footprints and other items in the PCB editor. |

<a id="cat-routing"></a>
## Routing Helpers, Via Stitching & Copper (15)
*走線編輯、過孔縫合與銅皮處理*

| Name | Version | KiCad | API | License | Author | Description |
|---|---|---|---|---|---|---|
| [Delisted] Length Matching | `N/A` | - | SWIG | MIT |  | Track Length Calculator |
| [Copper Filler](https://github.com/kicadlab/CopperFiller) | `1.2.0` | 9.0+ | SWIG | MIT | kicadlab | Fill empty spaces with copper pattern on active layer |
| [Cut tracks at line](https://github.com/tnaegele/KiCADCutTracksAtLine) | `1.1` | 8.0+ | SWIG | Apache | Tobias Naegele | Cuts all selected tracks at an intersecting line |
| [kicad-action-scripts](https://github.com/jsreynaud/kicad-action-scripts) | `9.0.7` | 9.0–9.0 | SWIG | GPL-2.0 | jsreynaud | ViaStitching and more tools |
| [kicad-splitplane](https://github.com/atuzlak/kicad-splitplane) | `0.8.0` | 9.0+ | `IPC` | MIT | Aleksandar Tuzlak | Split a power layer into one continuous zone per net |
| [Oktizer Action Plugin](https://gitlab.com/mgyger/kicad-addons) | `0.7.0` | 5.1–7.0 | SWIG | CC0-1.0 | mgyger | Plugin to modify boards to have octagonal looking pads and vias. |
| [Round Tracks](https://github.com/mitxela/kicad-round-tracks) | `1.6` | 7.0.1+ | SWIG | Apache-2.0 | mitxela | A subdivision- and/or native arc-based track rounding plugin. |
| [SwapStubs](https://github.com/MitjaNemec/SwapStubs) | `1.0.8` | 8.0–9.1 | SWIG | GPL-2.0 | Mitja Nemec | Swap stubs |
| [T-Junction Teardrops](https://github.com/yuri-ncs/t-junction-teardrops) | `0.4.4` | 10.0+ | SWIG | MIT | Yuri Neves | Fillets at the corners of T-junctions between tracks |
| [Thermal Relief Via](https://github.com/Hrybmo/ThermalReliefVia) | `0.1.3` | 7.0+ | SWIG | GPL-2.0 | John Hryb | Replaces selected via(s) with identical footprint to make thermal relief for soldering. |
| [TraceForge](https://github.com/SamuelCicuitStudio/traceforge-kicad) | `0.12.8` | 10.0–10.0 | SWIG | MIT | Samuel Circuit Studio | Signal paths, PCB tools and deterministic manufacturing packages for KiCad 10 |
| [Via Patterns](https://github.com/adamws/kicad-via-patterns) | `0.5` | 9.0+ | `IPC` | MIT | adamws | Add vias using various patterns |
| [Via Stitching](https://github.com/jOaSbA/via-stitching) | `4.0.0` | 10.0+ | `IPC` | GPL-3.0 | jOaSbA | Stitch copper zones together with a grid of vias on a chosen net |
| [ViaStitcher](https://github.com/weirdgyn/viastitcher) | `0.3.1` | 6.0+ | SWIG | MIT | Michele Santucci | Fill a selected copper zone with a configurable pattern of stitching vias. |
| [Z2 Via Colino](https://github.com/z2labs/z2-via-colino) | `0.4.0` | 10.0+ | SWIG | MIT | Z2Labs | DRC-first adaptive via stitching: grid plus gap-only refinement, power-plane protection, drafts to approve before placing. |

<a id="cat-sim"></a>
## RF, EM, SI/PI, Thermal & Circuit Simulation (12)
*射頻、電磁、SI/PI、熱分析與電路模擬*

| Name | Version | KiCad | API | License | Author | Description |
|---|---|---|---|---|---|---|
| [kicad2ant](https://github.com/sijah/kicad2ant) | `2.0.0` | 10.0+ | `IPC` | GPL-3.0 | Sijah AK | Simulate the printed antenna of the open board in openEMS: S11, band, gain, pattern. KiCad 10+. |
| [KiPI](https://github.com/drewsum/KiPI) | `1.0.2` | 9.0.3+ | `IPC` | GPL-3.0 | Drew Maatman | Power Integrity Simulator: DC drop, AC PDN impedance over frequency, and PSU coupled noise, with 3D visualization of the board's real copper. |
| [kisi – SI/PI checks](https://github.com/riehlies/kisi) | `0.3.1` | 10.0+ | `IPC` | GPL-3.0 | David Riehl | Signal and power integrity checks: opens the board in kisi's viewer in the browser. |
| [LW Antenna Check](https://lwtech.org/kicad-plugin) | `1.2.6` | 7.0+ | SWIG | GPL-3.0 | Wattlet AS (lwtech) | Compute the VSWR, efficiency and gain of a PCB antenna. Needs LW RF Studio, a separate download. |
| [Parasitics](https://github.com/Steffen-W/KiCad-Parasitics) | `2026.10.12` | 9.0+ | `IPC` | GPL-3.0 | Steffen Wittemeier | Plugin to analyze the wires in the PCB editor. |
| [PCB Heatmap](https://github.com/MEY-26/pcb-heatmap) | `0.3.4` | 10.0–10.0 | SWIG | MIT | Mehmet Emin Yaman | Interactive multilayer DC current, voltage-drop and estimated board-temperature maps. Local KiCad 10 analysis. |
| [RF-Tools](https://github.com/easyw/RF-tools-KiCAD) | `1.3.2` | 8.0+ | SWIG | GPL-2.0 | easyw | A suite of kicad pcbnew RF Tools |
| [ViaFence](https://github.com/ozzysv/ViaFence) | `1.1.0` | 9.0–10.0 | SWIG | GPL-3.0 | Sergiy Ozymok | Place via fence along selected tracks for EMI shielding |
| [Xyce Simulation Plugin for KiCad](https://github.com/spice-projects/xyce-studio) | `1.4.3` | 10.0+ | SWIG | Apache-2.0 | SPICE Projects | Xyce Simulation Plugin for KiCad |
| [Z0 Field Solver](https://gitlab.com/egloff-studio/z0-field-solver) | `0.3.0` | 10.0+ | `IPC` | GPL-3.0 | Egloff Studio | Local 2D field solver: read the stackup, solve track width and gap for a target impedance (single-ended and differential), write net classes and design rules, check routed tracks. UI: English, Deutsch, 中文. |
| [Z0 Wavelab](https://gitlab.com/egloff-studio/z0-wavelab) | `0.4.0` | 10.0+ | `IPC` | GPL-3.0 | Egloff Studio | Simulations for routed boards: net check, TDR wave animation, Monte Carlo yield, plane slot 2D. UI: English, Deutsch, 中文. |
| [Z2Labs EMS](https://github.com/z2labs/z2ems-kicad) | `0.3.0` | 10.0+ | `IPC` | GPL-3.0 | Zoltan Doczi (Z2Labs) | EM simulation of PCBs in KiCad: ports, stackup, mesh preview, S-parameters, currents and voltages on the board (openEMS-based). |

<a id="cat-bom_lib"></a>
## BOM, Sourcing, Variants & Library Management (9)
*BOM、零件採購、變體與元件庫管理*

| Name | Version | KiCad | API | License | Author | Description |
|---|---|---|---|---|---|---|
| [Archive 3D Models](https://github.com/MitjaNemec/Archive3DModels) | `1.0.15` | 6.0–9.1 | SWIG | GPL-2.0 | Mitja Nemec | copies 3D models to the project local subfolder |
| [Bakery](https://github.com/AdrianWest/Bakery) | `2.2.0` | 10.0–10.99 | SWIG | GPL-3.0 | Adrian West | Localize KiCad symbols, footprints, and 3D models to project libraries |
| [Component Search](https://github.com/Huaqiu-Electronics/kicad-hqsearch-plugin.git) | `1.0.3` | 8.0+ | SWIG | MIT | Huaqiu | One-click search for electronic components |
| [impart GUI for KiCad](https://github.com/Steffen-W/Import-LIB-KiCad-Plugin) | `2026.10.12` | 9.0+ | `IPC` | GPL-3.0 | Steffen Wittemeier | Import library files from Octopart, Samacsys, Ultralibrarian, Snapeda and EasyEDA |
| [Interactive Html Bom](https://github.com/openscopeproject/InteractiveHtmlBom) | `2.12.0` | 6.0–10 | SWIG | MIT | qu1ck | Generate interactive html BOM to assist with manual pcb assembly |
| [KiComLib Client](https://github.com/heronitec-solutions/kicomlib) | `2.0.1` | 10.0+ | SWIG | GPL-3.0 | Heronitec Solutions GmbH | Manage part data using an http library |
| [KiVar](https://github.com/markh-de/KiVar/blob/main/README.md) | `0.5.6` | 8.0+ | SWIG | MIT | Mark Hämmerling | Multi-Scope PCB Assembly Variants |
| [Localize Dependencies](https://github.com/jOaSbA/localize-dependencies) | `1.0.3` | 10.0+ | `IPC` | GPL-3.0 | jOaSbA | Copy a project's external symbols, footprints and 3D models into local libraries so it opens on any machine. IPC-based (KiCad 10+) and reversible. |
| [traces](https://github.com/usetraces/traces) | `2.0.0` | 10.0–10.0 | SWIG | MIT | traces | Component sourcing, schematic metadata editing, datasheets, and semantic netlist checks. |

<a id="cat-doc_render"></a>
## Documentation, Pinouts & 3D Rendering (9)
*文件、腳位圖與 3D 渲染視覺化*

| Name | Version | KiCad | API | License | Author | Description |
|---|---|---|---|---|---|---|
| [Board2Pdf](https://gitlab.com/dennevi/Board2Pdf) | `1.9.3` | 6.0–10.0 | SWIG | GPL-3.0 | Albin Dennevi | Export a customized pdf of the board |
| [KiPng](https://github.com/max-eelabs/KiPng/issues) | `0.1.2` | 10.0+ | `IPC` | GPL-3.0 | Maxim Pavlov | Requires Enable KiCad API in Preferences > Plugins. Quickly export high-quality 3D renders of your PCB with ready-to-use presets. |
| [PCB Assembly Guide](https://github.com/vpkrishnakumar/pcb-assembly-guide) | `1.0.0` | 8.0+ | SWIG | MIT | vpkrishnakumar | Step-by-step hand-assembly guide for your board, as one web page with a 3D view. |
| [PCB to Fritzing Part](https://github.com/SteveMayze/KiCad2Fritzing) | `0.4.2` | 10.0+ | `IPC` | MIT | Steve Mayze | Export KiCad PCB layouts to Fritzing part assets. |
| [pcb2blender](https://github.com/30350n/pcb2blender) | `2.17.1` | 9.0–9.0 | SWIG | GPL-3.0 | Bobbe | Export PCB 3D Models from KiCad to Blender |
| [Pinout Generator](https://github.com/CGrassin/kicad-pinout-generator) | `1.2` | 8.0+ | SWIG | MIT | Charles Grassin | Generates pinouts of components from a PCB file to various formats |
| [Pinout Image Generator](https://github.com/lou270/pinout-image-generator) | `1.4.0` | 10.0+ | SWIG | MIT | Louis Barbier | Generate an annotated pinout image from the active board. |
| [PNG Export](https://github.com/tobiglaser/KiPNG) | `1.1.0` | 9.0.0+ | `IPC` | GPL-3.0 | Tobias Glaser | PNG export right from pcbnew with variable viewport and DPI. |
| [SpinRender](https://github.com/alsoknownasfoo/SpinRender) | `0.9.1` | 9.0+ | SWIG | GPL-3.0 | Foo Hoang | KiCad plugin for generating animated PCB renders |

<a id="cat-silk_art"></a>
## Silkscreen, Labels, Artwork & Panels (8)
*絲印、標籤、藝術圖案與面板設計*

| Name | Version | KiCad | API | License | Author | Description |
|---|---|---|---|---|---|---|
| [Bulk hide silkscreen designators](https://github.com/ulikoehler/KiCADBulkHideSilkscreenDesignators) | `1.0.0` | 6.0+ | SWIG | CC0-1.0 | Uli Köhler | Hide all silkscreen reference designators for selected footprints |
| [Dial Scale FrontPanel Footprint Wizard](https://github.com/BatNoize/Dial-Scale-FrontPanel-Footprint-Wizard) | `0.2.0` | 8.00+ | SWIG | GPL-3.0 | BatNoize | Customized dial scale frontpanel footprints. |
| [Hide References](https://github.com/joelsa/kicad-hide-references-plugin) | `1.0` | 7.0+ | SWIG | GPL-3.0 | Joel Schulz-Andres | A plugin to toggle visibility of all reference designators |
| [KiBuzzard](https://github.com/gregdavill/KiBuzzard) | `1.7.0` | 6.0+ | SWIG | MIT | Greg Davill | Custom font label generator |
| [Kobee Studio](https://kobee.com.au) | `1.4.1` | 10.0+ | `IPC` | GPL-2.0 | Corey Busuttil | Create PCB labels, symbols, component callouts, header overlays, QR Codes, and barcodes inside KiCad |
| [Silk Reference Tools](https://github.com/sijah/kicad-silk-ref-center) | `2.1.0` | 9.0+ | `IPC` | MIT | Sijah AK | Centers or places, hides/shows, and resizes footprint silkscreen reference designators — one dialog, one undo step. KiCad 9 & 10 (IPC API). |
| [Stretch](https://github.com/JarrettR/Stretch) | `1.3` | 8.0+ | SWIG | GPL-3.0 | Jarrett Rainier | KiCad to SVG and then back again |
| [TextPostionSize](https://github.com/HaydenHu/kicad-text-postion-size) | `1.0` | 8.0+ | SWIG | GPL-3.0 | Hayden Hu | Set properties such as text size and position in batches. |

<a id="cat-special"></a>
## Keyboards, Coils, Motors & Generators (8)
*機械鍵盤、線圈、馬達與專用產生器*

| Name | Version | KiCad | API | License | Author | Description |
|---|---|---|---|---|---|---|
| [AutoLED](https://github.com/black-ghost-off/AutoLED_kicad_plugin) | `1.0.0` | 7.0–10.99 | SWIG | MIT | black-ghost-off | Place WS2812 / SMD LEDs as a 2D grid inside a shape from an SVG, PNG or BMP image, with schematic, PCB and LED map export. |
| [Keyboard footprints placer](https://github.com/adamws/kicad-kbplacer) | `0.20` | 6.0+ | SWIG | GPL-3.0 | adamws | Plugin for mechanical keyboard design |
| [KiCAD Coil Generator](https://github.com/SK-Electronics-Consulting/kicad-coil-generators) | `1.2.0` | 8.0+ | SWIG | GPL-3.0 | SK Electronics Consulting | Gereates various types of PCB trace inductors |
| [KiCoil](https://jaseg.de/projects/kicoil) | `0.11.1` | 9.00+ | SWIG | Apache-2.0 | jaseg | Planar inductor supporting arbitrary shapes of spiral coils, toroidal coils, and hybrids |
| [KiMesh](https://jaseg.de/projects/kimesh) | `1.1.0` | 7.99+ | SWIG | GPL-3.0 | jaseg | A security mesh generator for KiCad |
| [kimotor](https://github.com/cooked/kimotor) | `0.1.2` | 6.0+ | SWIG | GPL-2.0 | Stefano Cottafavi | PCB motor parametric design and layout |
| [PCB Coil Creator](https://github.com/DIaLOGIKa-GmbH/kicad-coil-creator) | `2.1.3` | 8.00+ | SWIG | GPL-3.0 | Tim Goll & Jonas Wenner, DIaLOGIKa GmbH | Creates single- and multilayer PCB coils for direct placement or as a footprint |
| [Space-Filling_Curve](https://github.com/HaydenHu/Space-Filling-Curve) | `1.0` | 8.0+ | SWIG | GPL-3.0 | Hayden Hu | Generate space-filled curves, square, circle, and rectangular outer contours. |

<a id="cat-workflow"></a>
## Workflow, Verification, Importers & Tools (10)
*專案工作流、檢核、匯入轉換與工具*

| Name | Version | KiCad | API | License | Author | Description |
|---|---|---|---|---|---|---|
| [Breadboard Builder](https://github.com/kerstensrobin/kicad-breadboard) | `1.2.21` | 9.0+ | SWIG | GPL-3.0 | Robin Kerstens | Place schematic components on a virtual breadboard and validate wiring against the KiCad netlist. |
| [Eagle Exhumer](https://github.com/z2labs/eagle-exhumer) | `0.9.21` | 10.0+ | SWIG | GPL-3.0 | Z2Labs | One-click Eagle (.sch/.brd) to KiCad 10 import with KiCad's own importer, automatic repair and strict QC against the Eagle source and Gerbers. |
| [Git plugin](https://github.com/adamws/kicad-git) | `0.3` | 7.0+ | SWIG | GPL-3.0 | adamws | KiCad plugin for git |
| [HoleFinder](https://github.com/ozzysv/HoleFinder) | `1.1` | 10.0+ | `IPC` | GPL-3.0 | Sergiy Ozymok | KiCad 10 IPC plugin for inspecting PCB holes by drill size or net and quickly locating pads and vias. |
| [KiNotes](https://pcbtools.xyz/tools/kinotes) | `1.5.2` | 9.0+ | SWIG | Apache-2.0 | PCBtools.xyz | Engineering notes that live inside KiCad — auto-save, Smart-Link, time tracking |
| [KiSidian](https://github.com/Ahmed-mek/KiSidian) | `1.2.0` | 8.0+ | SWIG | Apache-2.0 | Ahmed Mikatonik | Obsidian-style notes inside KiCad |
| [Net Class Clearance Matrix (NCCM)](https://github.com/Mage-Control-Systems-Ltd/NCCM) | `0.1.3` | 9.0+ | `IPC` | GPL-3.0 | Yiannis Michael | Net Class Clearance Matrix. |
| [pcb-action-tools](https://github.com/easyw/kicad-action-tools) | `1.0.7` | 8.0+ | SWIG | GPL-2.0 | easyw | A suite of kicad pcbnew action plugin tools |
| [Schematic Blocks Plug-In](https://github.com/Sajitha-Aldeniya/KiCAD-Schematic-Blocks-Plugin) | `0.1` | 6+ | SWIG | MIT | Sajitha Aldeniya | Save circuits as blocks and reuse them later in different projects or in the same project. |
| [VelaTrace](https://github.com/F-Blaze/VelaTrace) | `0.1.0` | 10.0+ | `IPC` | MIT | F-Blaze | Check your board for small mistakes before you order it: mismatched part numbers, out-of-stock JLCPCB parts, LEDs with no resistor. Free, offline. |

<a id="cat-library"></a>
## Component Libraries (18)
*元件庫（符號／封裝／3D）*

| Name | Version | KiCad | License | Author | Description |
|---|---|---|---|---|---|
| [4ms Kicad Libraries](https://github.com/4ms/4ms-kicad-lib) | `1.1.0` | 10.0+ | Unlicense | 4ms Company | Kicad symbol and footprint libraries, with a focus on components used in analog and DSP audio. |
| [Alternate Kicad Library](https://github.com/DawidCislo/Alternate-KiCad-Library) | `4.0.1` | 8.0+ | CC-BY-SA | Dawid Cisło | Symbol and Footprint library focused on improving schematic and PCB readability and aesthetics, mainly intended for hobbyist use |
| [CB KiCAD Libraries](https://github.com/circuitbreakersrobotics/CB_KiCAD_Libraries) | `N/A` | - | CC-BY-SA-4.0 | CircuitBreakers Robotics | User-friendly library package for beginners by CircuitBreakers Robotics |
| [Elektuur Style Symbol Library](https://gitlab.com/franzee/kicad-addons/) | `0.6.4` | 6.0+ | CC0-1.0 | franzee | Generic Elektuur style symbols, primarily intended for circuit diagrams used for documentation and SPICE simulation. |
| [Elektuur Style Symbol Library](https://gitlab.com/mgyger/kicad-addons/) | `0.7.0` | 7.0+ | CC0-1.0 | mgyger | Generic Elektuur style symbols, primarily intended for circuit diagrams used for documentation and SPICE simulation. |
| [Generic Symbol Library](https://gitlab.com/franzee/kicad-addons/) | `0.6.0` | 6.0+ | CC0-1.0 | franzee | Generic international symbols, intended as building blocks and for SPICE simulation. |
| [Keyswitch Kicad Library](https://github.com/perigoso/keyswitch-kicad-library) | `2.4` | 5.1+ | CC-BY-SA-4.0 | Rafael Silva (perigoso) | Keyboard switch footprint library |
| [KiCad FabLib](https://gitlab.fabcloud.org/pub/libraries/electronics/kicad) | `0.0.3` | 8.0+ | CC-BY-4.0 | Krisjanis Rijnieks and Fab Academy Community | KiCad component library compatible with the Fab Inventory |
| [KiCad Library for Arduino Modules](https://github.com/Alarm-Siren/arduino-kicad-library) | `4.2.0` | 6.0+ | CC-BY-SA-4.0 | Nicholas Parks Young | KiCad Symbol and Footprint Library for Arduino Modules |
| [Kikakuka Footprints](https://github.com/buganini/Kikakuka) | `7.5` | 10.0+ | MIT | Buganini Chiu | Footprints used by Kikakuka for couplers, variables, and string templates. |
| [KiKit Library](https://github.com/yaqwsx/KiKit) | `1.6.0` | 7.0+ | MIT | Jan Mrázek | A footprint and schematic library for KiKit annotations. |
| [KiMesh](https://jaseg.de/projects/kimesh) | `1.1.0` | 7.99+ | CERN-OHL | jaseg | A security mesh generator for KiCad |
| [Nuova Elettronica Symbols Library](https://github.com/tormyvancool/NuovaElettronica) | `2.2` | 9.0+ | CC0-1.0 | Tormy Van Cool | Symbols collection similar to the one used by the italian magazine: Nuova Elettronica |
| [openinput library](https://github.com/openinput-fw/openinput-kicad-library) | `0.3` | 6.0+ | CC-BY-4.0 | Rafael Silva (perigoso) | Kicad symbol and footprint library for input device related components. |
| [SiFli Library](https://github.com/OpenSiFli/kicad-libraries) | `1.0.0` | 9.0+ | CC-BY-SA-4.0 | HalfSweet | This addon contains the Symbols, Footprint, and 3D Models for the SiFli SoC and Modules family. |
| [Simple Libraries](https://github.com/Sajitha-Aldeniya/KiCad-Simple-Libraries) | `0.5` | 7+ | CC-BY-SA-4.0 | Sajitha Aldeniya | User-friendly library package for beginners |
| [SMD Electrónica](https://smdelectronica.com.ar) | `1.0` | 9.0+ | CC-BY-SA-4.0 | SMD Electrónica | Componentes de SMD Electrónica con símbolo, huella y modelo 3D |
| [SparkFun KiCad Libraries](https://github.com/sparkfun/SparkFun-KiCad-Libraries) | `10.0.0` | 7.0+ | CC-BY-4.0 | SparkFun | SparkFun's Libraries for KiCad |

<a id="cat-colortheme"></a>
## Color Themes (20)
*配色主題*

| Name | Version | KiCad | License | Author | Description |
|---|---|---|---|---|---|
| [Arcana](https://github.com/lethalbit/arcana-kicad) | `2024.02.25` | 7.0+ | CC-BY-NC-SA-4.0 | Aki Van Ness | A dark and vibrant color scheme by @lethalbit |
| [Black-White Theme](https://github.com/pointhi/kicad-color-schemes) | `1.2` | 5.99+ | CC0-1.0 | Thomas Pointhuber | Designed for printing |
| [dragonmux (Dark)](https://github.com/dragonmux/kicad-dragonmux-theme) | `2025.09.26` | 9.0+ | CC0-1.0 | Rachel Mant | dragonmux' dark theme |
| [Eagle Dark Theme](https://github.com/pointhi/kicad-color-schemes) | `N/A` | - | CC0-1.0 | Rachel Mant | Eagle CAD inspired color theme |
| [Gruvbox](https://github.com/alexanderbrevig/kicad-gruvbox-theme) | `1.1` | 6+ | MIT | Alexander Brevig | A KiCAD adoptation of the Gruvbox theme |
| [Gruvbox Light](https://github.com/hza2002/kicad-gruvbox-light-theme) | `1.0` | 6+ | MIT | Bill Hu | A KiCAD adoptation of the Gruvbox Light theme |
| [Hartia Theme](https://gitlab.com/antto/kicad-themes) | `1.1` | 6.0+ | CC0-1.0 | Anton Savov | Schematic theme that mimics Pen and Paper |
| [KiCadMaxColors](https://github.com/maximekahn/KiCadMaxColors) | `1.0.0` | 6.0+ | CC0-1.0 | Maxime Kahn | Dark theme for Schematic, PCB and Footprint Editor. |
| [Monokai High Contrast](https://github.com/74th/kicad-highcontrast-monokai-theme) | `1.0.1` | 6.00+ | MIT | Atsushi Morimoto (@74th) | high contrast monokai theme arranged by @74th |
| [Nord Theme](https://github.com/pointhi/kicad-color-schemes) | `1.1` | 5.99+ | CC0-1.0 | Jordi Pakey-Rodriguez | Designed by @0xdec |
| [Nuova Elettronica - Theme](https://github.com/tormyvancool/NuovaElettronica/tree/main/Theme) | `1.0` | 8.0+ | CC0-1.0 | Tormy Van Cool | Theme with the colors of the italian former-magazine Nuova Elettronica |
| [Rosé Pine](https://github.com/alphaom33/kicad-rose-pine-theme) | `1.0` | 6+ | MIT | Matthew Borchert | Rosé Pine in Kicad |
| [Skyline](https://github.com/clovergit/kicad-theme-skyline) | `1.0.1` | 7.0+ | MIT | CloverGit | A theme that is rich in technology, Inspired by Altium Circuit Studio |
| [Solarized Dark Theme](https://github.com/pointhi/kicad-color-schemes) | `1.2` | 5.99+ | CC0-1.0 | Thomas Pointhuber | Based on Solarized colorscheme from Ethan Schoonover |
| [Solarized Light Theme](https://github.com/pointhi/kicad-color-schemes) | `1.2` | 5.99+ | CC0-1.0 | Thomas Pointhuber | Based on Solarized colorscheme from Ethan Schoonover |
| [Tokyo Night](https://github.com/kevontheweb/tokyo-night-kicad-theme) | `2025.02.05` | 8.0+ | MIT | Kevin | A clean dark theme that celebrates the lights of Downtown Tokyo at night. |
| [Vampire](https://github.com/2231puppy/kicad-vampire) | `0.1` | 7.0+ | MIT | 2231puppy | Purple KiCad theme. Forked from Dracula, it's dark. Try it out today! |
| [wDark Theme](https://github.com/pointhi/kicad-color-schemes) | `1.0` | 5.99+ | CC0-1.0 | Jan Vykydal | Designed by wykys, Inspired by One Dark |
| [Witch Hazel](https://github.com/theacodes/witchhazel) | `2022.11.18` | 6.0+ | Apache-2.0 | Alethea Katherine Flowers | Dark theme designed by @theacodes |
| [wLight Theme](https://github.com/pointhi/kicad-color-schemes) | `1.1` | 5.99+ | CC0-1.0 | Jan Vykydal | Designed by wykys, Inspired by Altium |
