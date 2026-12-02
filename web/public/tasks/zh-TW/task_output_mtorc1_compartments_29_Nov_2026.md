---
title: 溶酶體與粒線體 mTORC1 池——招募、受質、輸出與營養誘導粒線體活性路徑的比較分析
description: 比較溶酶體與粒線體 mTORC1 池在招募邏輯、局部受質、下游輸出與證據層級上的異同，涵蓋酵母、裂殖酵母、阿拉伯芥與哺乳動物模型；並詳述 NiMA 路徑透過 SOD1 Thr40 磷酸化的機制、其 tau 與 TSC 門控，以及其被澱粉樣蛋白-β 寡聚體破壞的過程。
created: 2026-11-29
updated: 2026-11-29
source: src/notes/autophagy/Mitochondrial mTORC1.md; src/notes/autophagy/Nutrient-induced Mitochondrial Activity.md; src/notes/_link/mTORC1.md; src/notes/_link/Mitochondria.md; src/notes/autophagy/Mitochondria-Lysosome Crosstalk.md; src/notes/autophagy/mTORC1-Lysosome Compartment.md; src/notes/autophagy/_document_ - Mitochondria-lysosome crosstalk in health and disease.md; web sources listed in Sources
tags:
  - task-output
  - mtor-signaling
  - mitochondria
  - lysosome
  - neurodegeneration
  - evidence-synthesis
author: []
type: task-output
---

# 溶酶體與粒線體 mTORC1 池——招募、受質、輸出與營養誘導粒線體活性路徑的比較分析

日期：2026 年 11 月

## 範疇與證據層級

本任務比較 [[mTORC1|mTORC1]] 的兩個亞細胞池，它們在知識庫中具有不同的生物學意義：錨定於溶酶體的池，以及報告位於粒線體的池。本任務釐清粒線體池是否驅動溶酶體至粒線體的營養訊號（答案為否），記載兩者分離的招募邏輯，並為每一項主張標明證據層級。

證據層級依知識庫標尺：第 1 級＝人體隨機試驗；第 2 級＝人體世代或屍後關聯；第 3 級＝活體動物，包含非哺乳類模式生物；第 4 級＝體外或離體細胞；第 5 級＝假說或未經檢驗。

初級證據存在於哺乳動物細胞株（第 4 級）、人體阿茲海默症屍後腦組織（第 2 級）、*S. cerevisiae*、*S. pombe* 與 *Arabidopsis*（第 3 級），以及 *C. elegans*（第 3 級）。沒有人體介入性研究將兩個池分開。哺乳動物粒線體池在複合物組成與招募機制層面仍未釐清；溶酶體池則已釐清。

本任務中新增的知識庫實體：[[Mitochondrial mTORC1|粒線體 mTORC1]] 與 [[Nutrient-induced Mitochondrial Activity|營養誘導粒線體活性]]（皆位於 `src/notes/autophagy/`），並與 [[mTORC1|mTORC1]]、[[mTORC1-Lysosome Compartment|mTORC1-溶酶體區室]]、[[Mitochondria|粒線體]]、[[Mitochondria-Lysosome Crosstalk|粒線體-溶酶體串擾]]、[[SOD1|SOD1]]、[[Tau|Tau]]、[[ATF4|ATF4]]、[[Mitochondrial Unfolded Protein Response|粒線體未折疊蛋白反應]]及 [[Alzheimer's Disease|阿茲海默症]] 建立雙向連結。

## 兩個池是什麼

兩個池都是同一個催化複合物——mTOR 激酶與 Raptor、mLST8、PRAS40 及 Deptor——差異在於位置、招募方式、受質可近性與證據強度。此區別並非催化身份的差異，而是脈絡的差異，這也是為什麼同一種藥物（雷帕黴素）與同一亞基缺失會同時擾動兩者。

溶酶體池由 [[Ragulator|Ragulator]]–[[Rag proteins|Rag]] 錨定架構固定：Ragulator（LAMTOR1–5）嵌入溶酶體膜，作為 RagA/B 的 GEF，並將載有 GTP 的 RagA/B 呈現給 Raptor，由 [[Rheb|Rheb]]-GTP 作為活化開關。胺基酸（白胺酸、精胺酸）驅動此過程；GATOR1、GATOR2 與 KICSTOR 對其調控。決定性的限制是：在缺乏 Rag GTP 酶或 Ragulator p18 的細胞中，mTORC1 對胺基酸完全不敏感（PMID 39163330）。

粒線體池沒有已確立的哺乳動物招募機制。其證據基礎為共分層與共免疫沉澱文獻，加上真菌與植物遺傳學。

## 差異要點

| 軸向 | 溶酶體池 | 粒線體池 |
| --- | --- | --- |
| 膜錨定 | Ragulator 嵌入，RagA/B-GTP 作用於 LAMP1/LAMP2 表面的 Raptor | 尚未確立；將 Ragulator 重新導向粒線體並不會招募 mTORC1（PMID 39163330） |
| 活化開關 | 溶酶體表面的 Rheb-GTP，位於 PI3K–Akt–TSC 下游 | 腎上腺皮質細胞中血管緊張素 II 經 ACSL4（PMID 36256598、36912011）；未找到哺乳動物開關 |
| 營養依賴性 | 絕對依賴；缺乏 Rag/Ragulator 時對營養無感 | 尚未確立；未顯示有營養依賴性的粒線體招募 |
| 局部受質 | ULK1 Ser757、TFEB Ser211、S6K1 Thr389、4E-BP1/2/3、Lipin-1 | Bcl-xL 作為體外受質（PMID 20080789）；未確認有粒線體駐留的經典 mTORC1 受質 |
| 主要輸出 | 轉譯、生長、合成代謝、自噬抑制、經 TFEB 的溶酶體生成 | 代謝重編程、粒線體完整性、分裂、Ca²⁺ 穩態（真菌／植物）；白血病細胞中 mTOR 抑制導向糖解 |
| 訊號方向 | 溶酶體 → 粒線體（NiMA；經 ATF4 的 mitoUPR） | 粒線體 → mTORC1（TOMITO 型逆行回饋） |
| 證據層級 | 第 1–2 級 | 第 3 級（真菌、植物、線蟲）；第 4 級（哺乳動物細胞株）；獨立哺乳動物複合物屬第 5 級 |

### 為何現有工具無法將兩個池分開

對 mTORC1 亞基、雷帕黴素與 Rheb 缺失進行遺傳與藥理操作會同時擾動兩個池。唯有區室限定試劑才能乾淨分隔：以基因編碼、導向溶酶體的抑制劑可抑制經典溶酶體 mTORC1 並誘導自噬，而同一構建體導向細胞核時則抑制核內 mTORC1 並揭示非經典轉錄輸出（PMID 42135521）。目前不存在導向粒線體的對應試劑，這是哺乳動物粒線體池仍未釐清的直接原因。

## 粒線體池：有證據支持與不支持之處

**第 4 級支持（哺乳動物細胞株）。** Ramanathan 與 Schreiber 報告 mTOR 與外膜蛋白 Bcl-xL、VDAC1 形成複合物，Bcl-xL 為體外激酶受質；抑制 FKBP12／雷帕黴素敏感 mTOR 亞群後，白血病細胞在 25 分鐘內從氧化磷酸化轉向糖解（PMID 20080789）。該複合物未被解析為 mTORC1 或 mTORC2。在 H295R 腎上腺皮質癌細胞中，血管緊張素 II 驅動粒線體分層 S6、Akt Thr308/Ser473 與 Rictor 磷酸化，粒線體中 GSK3β 失活，其動力學與表皮生長因子不同，且需要醯基-CoA 合成酶 4（PMID 36256598、PMID 36912011）。由於 Rictor 是 mTORC2 亞基，這些資料無法乾淨歸屬於 mTORC1。

**第 3 級支持（真菌、植物）。** 在 *S. pombe* 中刪除 mTORC1 亞基 Wat1（mLST8 同源基因）會造成呼吸缺陷、粒線體去極化、ATP 下降與粒線體碎片化，tor2-287 催化突變體重現相同表型；Wat1 與 Tor2 和孔蛋白 Por1（VDAC 同源基因）及 ERMES 成分 Mmm1 交互作用，指向內質網–粒線體接觸路徑（PMID 37717872）。在 *S. cerevisiae* 中，粒線體功能障礙提高 TORC1 活性並縮短壽命，粒線體缺陷突變體的生長大多對雷帕黴素具抗性，而雷帕黴素在此條件下延長壽命——即 TORC1–粒線體–TORC1（TOMITO）迴路（PMID 38713053）。在 *Arabidopsis* 中，RAPTOR1B 定位於細胞質與粒線體，TORC1 受損的幼苗 ATP 下降且肌動蛋白動態 受抑（PMID 36095209）。

**不支持。** 在哺乳動物中，沒有任何經典 mTORC1 受質被證實由粒線體池磷酸化。哺乳動物粒線體上未找到 Rag 非依賴性活化開關。沒有研究證明粒線體池為某項特定哺乳動物輸出所必需；相較之下，溶酶體池已有此類證明（NiMA、mitoUPR、自噬抑制）。

**明確區分。** 神經元中存在粒線體 Rheb 池，透過 Tom20 運輸至基質並活化丙酮酸去氫酶；其所造成的 PDH 磷酸化、乙醯-CoA 與 ATP 變化，在對 mTORC1 進行遺傳或藥理操作時並未出現（PMID 33725483）。因此粒線體 Rheb 並非粒線體 mTORC1 的證據，兩者不應在方案或筆記中混為一談。

**方法學注意事項（第 5 級，以開放問題陳述）。** 粒線體分層會共純化溶酶體、內質網與粒線體相關膜，而 mTOR 在這三者中皆豐富。僅依賴共分層加上免疫印跡的證據，比溶酶體池的對應分析更弱——後者具備獨立錨點（LAMP1、Ragulator、Rag 核苷酸狀態）。這是一個開放的方法學問題，並非已證明的假象，也是哺乳動物證據中最大的單一缺口。

## NiMA 路徑詳述

[[Nutrient-induced Mitochondrial Activity|營養誘導粒線體活性]]（NiMA）是由溶酶體至粒線體的路徑：胰島素或胺基酸刺激溶酶體 mTORC1 後，提高神經元粒線體活性並調控粒線體 DNA 合成。Norambuena 及其同事定義此路徑，並顯示粒線體 mTORC1 池並非必需：訊號起源於溶酶體，在激酶未作用於粒線體表面的情況下到達粒線體（PMID 30348864）。

### 級聯

1. **觸發。** 胰島素或精胺酸加白胺酸活化溶酶體 mTORC1，以溶酶體導向 mTORC1 報導器（LysoTorcar）在 Thr37/Thr46/Ser65 的磷酸化衡量。ATP 競爭性抑制劑 Torin 1 使基礎報導器磷酸化下降約 70%。
2. **效應器。** mTORC1 在人類 [[SOD1|SOD1]] 的 Thr40 位點磷酸化，下調 SOD1 活性。營養刺激使野生型神經元的 SOD1 活性下降約 60%，tau 基因剔除神經元則下降約 10%。
3. **類核輸出。** SOD1 活性受抑降低 mtDNA 複製：營養刺激後，野生型神經元中 EdU 摻入 mtDNA 下降約 30%（每細胞 16.35 → 11.9 個 foci）。磷酸化無效 Thr40Ala 突變體消除營養敏感性；磷酸化模擬 Thr40Glu 重現營養刺激狀態，使細胞對進一步營養刺激不敏感。
4. **呼吸輸出。** 以 ATN-224 抑制 SOD1，透過雙光子螢光壽命成像在 HEK293 細胞、小鼠神經元與活體小鼠皮質中降低酵素結合 NAD(P)H 比例，並降低神經元培養的耗氧量。活體光聲測量顯示靜脈 O₂ 飽和度上升，氧擷取分率與腦代謝氧消耗率下降。

此路徑不依賴經典 mTORC1 受質 S6K1、4E-BP/eIF4E 與 Bcl-xL，這正是將 SOD1 置於該路徑中的依據。

### 由 tau 與 TSC 定位所進行的門控

- Tau 在營養刺激下降低溶酶體 TSC 含量，提高溶酶體 mTORC1 活性並抑制 SOD1 活性與 mtDNA 合成。tau 基因剔除神經元攜帶約兩倍的複製類核（每細胞 36.4 對 16.35 個 foci），且對營養刺激不敏感。
- 在 tau 基因剔除神經元中重新表現人類 2N4R tau，可恢復基礎類核數與營養敏感性。
- 在 tau 基因剔除神經元中，透過 knockdown TSC2 或 NPRL3（GATOR1）以基因方式提高 mTORC1 活性，使複製類核減少約 50%，回到野生型數值。
- LysoTorcar 報導器顯示，表現 tau 時基礎溶酶體 mTORC1 磷酸化約高出 40%，胰島素或精胺酸／白胺酸刺激後再上升 50%。

### 破壞

- **阿茲海默症（第 4 級細胞、第 2 級人腦）。** 澱粉樣蛋白-β 寡聚體刺激質膜上的 mTORC1 激酶活性，但不刺激溶酶體上的活性，並透過 tau 依賴機制阻斷 NiMA；另有報告將此框架化為 Tau 依賴的 mTORC1 從溶酶體轉位至質膜，其活化驅動細胞週期重新進入與神經元死亡。澱粉樣蛋白-β 寡聚體使野生型神經元的 mtDNA 合成增加約 30%，但對表現 SOD1 Thr40Glu 的神經元無此作用，對 tau 基因剔除神經元則完全無作用。阿茲海默症腦萃取物中的 SOD1 活性比對照組高約 40%（8 名對照、6 名阿茲海默症捐贈者）。
- **結節性硬化症（第 4 級）。** 患者纖維母細胞的 mtDNA 合成對營養刺激無反應；恢復野生型 TSC1 可恢復基礎類核數與營養敏感性。

### 方向性及其解讀意義

營養刺激的溶酶體 mTORC1 活性會**提高**粒線體呼吸活性，同時**降低** mtDNA 合成。兩項輸出方向相反，不可互換作為「粒線體活化」的讀數。任何從單一讀數（類核數、耗氧量或 NAD(P)H 螢光壽命）推斷粒線體活性的方案，都應註明所測量的是哪一條臂。

## 平行路徑：粒線體未折疊蛋白反應

mitoUPR 使用相同的起始溶酶體池，但效應器不同。溶酶體透過 mTORC1 依賴的 [[ATF4|ATF4]] 磷酸化介導 mitoUPR（PMID 37679337）；在 *C. elegans* 中，粒線體壓力刺激 v-ATPase／Rheb 依賴的 TORC1 活化，提高 ATFS-1 轉譯（PMID 36314986）。請注意，該路徑中的 TORC1 活性作用於粒線體反應的上游，而非作用於該胞器。

## 串擾：此軸為一封閉迴路

溶酶體至粒線體方向（NiMA；mitoUPR）與粒線體至溶酶體方向（TOMITO 型逆行回饋，粒線體功能障礙提高 TORC1 活性並縮短壽命）共同使此軸成為封閉的調控迴路。粒線體功能是 TORC1 活性的輸入，而不僅是其輸出。

## 對知識庫方案的意涵

此區分對知識庫的老化與激效研究有實務意涵：

- 抑制溶酶體 mTORC1 的雷帕黴素劑量也會命中任何粒線體池，因此單憑雷帕黴素無法將對粒線體功能的影響歸因於特定池。
- 在粒線體疾病脈絡（Leigh 症候群、frataxin 缺乏）中被描述為「mTORC1 抑制」的介入，作用於溶酶體池——該池才是已記載可門控粒線體功能者；粒線體池不是這些益處的替代解釋。
- 任何意圖透過 NiMA 路徑提高粒線體呼吸的介入，都必須作用於溶酶體 mTORC1 上游，並會同時降低 mtDNA 合成。旨在提高 mtDNA 合成的介入（例如粒線體 DNA 耗竭情境）是與此軸逆向而行，而非順向。

## 開放問題

1. 哺乳動物中是否會在粒線體組裝含 Raptor 與 mLST8 的 mTORC1 複合物？若會，其活化因子為何？目前未找到 Rag 非依賴性的哺乳動物開關。
2. 哪些受質僅能被粒線體池接近？尚無確認；SOD1 路徑屬於溶酶體。
3. 粒線體池在人體疾病中是否重要？沒有人體介入性研究將其單獨分離；第 2 級證據（阿茲海默症腦 SOD1 活性）涉及的是溶酶體路徑。
4. 能否像溶酶體與細胞核那樣，建構區室導向抑制劑或粒線體 mTORC1 報導器（PMID 42135521）？這是解答整個問題的關鍵工具。
5. *S. pombe* Wat1–Por1–Mmm1 交互作用所指向的內質網–粒線體接觸路徑（PMID 37717872）是否在哺乳動物中運作，且是否即為粒線體池組裝之處？

## 來源

知識庫筆記：`src/notes/autophagy/Mitochondrial mTORC1.md`；`src/notes/autophagy/Nutrient-induced Mitochondrial Activity.md`；`src/notes/_link/mTORC1.md`；`src/notes/_link/Mitochondria.md`；`src/notes/_link/SOD1.md`；`src/notes/_link/Tau.md`；`src/notes/_link/ATF4.md`；`src/notes/_link/Mitochondrial Unfolded Protein Response.md`；`src/notes/_link/Alzheimer's Disease.md`；`src/notes/autophagy/Mitochondria-Lysosome Crosstalk.md`；`src/notes/autophagy/mTORC1-Lysosome Compartment.md`；`src/notes/autophagy/_document_ - Mitochondria-lysosome crosstalk in health and disease.md`。

外部文獻：

- PMID 20080789 — Ramanathan A, Schreiber SL. mTOR 對粒線體功能的直接調控。*PNAS* 2009。
- PMID 30348864 — Norambuena A, Wallrabe H, Cao R, 等。一條被澱粉樣蛋白-β 寡聚體破壞的新型溶酶體至粒線體訊號路徑。*EMBO J* 2018。
- PMID 35452786 — Norambuena A, Sun X, Wallrabe H, 等。SOD1 介導溶酶體至粒線體的溝通及其被澱粉樣蛋白-β 寡聚體失調。*Neurobiol Dis* 2022。
- PMID 36256598 — Helfenberger KE, Argentino GF, Benzo Y, 等。血管緊張素 II 在腎上腺皮質細胞中依醯基-CoA 合成酶 4 調控粒線體 mTOR 路徑活性。*Endocrinology* 2022。
- PMID 36912011 — Helfenberger KE, 等。血管緊張素 II 活化的 mTOR 路徑在腎上腺皮質細胞中通過粒線體。*Endocrinology* 2023。
- PMID 39163330 — Valenstein ML, Lalgudi PV, Gu X, 等。Rag-Ragulator 是 mTORC1 營養感知路徑物理架構的核心組織者。*PNAS* 2024。
- PMID 37717872 — Anjum S, Srivastava S, Panigrahi L, 等。*S. pombe* 中 Wat1/mLst8 對粒線體完整性與鈣離子穩態的 TORC1 介導調控。*Int J Biol Macromol* 2023。
- PMID 38713053 — Alfatah M, Lim JJJ, Zhang Y, 等。未表徵酵母基因 YBR238C，粒線體回饋迴路中 TORC1 訊號的效應器。*eLife* 2024。
- PMID 36095209 — Dai L, Wang B, Wang T, 等。TOR 複合物控制 ATP 水位以調節 *Arabidopsis* 中肌動蛋白骨架動態。*PNAS* 2022。
- PMID 33725483 — Yang W, Pang D, Chen M, 等。Rheb 透過不依賴 mTORC1 的 PDH 活化介導神經元活動誘導的粒線體能量代謝。*Dev Cell* 2021。
- PMID 36314986 — Li TY, Gao AW, Li X, 等。*C. elegans* 中 V-ATPase/TORC1 介導的 ATFS-1 轉譯指引粒線體 UPR 活化。*J Cell Biol* 2023。
- PMID 37679337 — Li TY, Wang Q, Gao AW, 等。溶酶體透過 mTORC1 依賴的 ATF4 磷酸化介導粒線體 UPR。*Cell Discov* 2023。
- PMID 42135521 — 基因導向 mTORC1 抑制劑揭示核內 mTORC1 的轉錄控制。*Nat Chem Biol* 2026。
- PMID 24385483 — Betz C, Hall MN. mTOR 在哪裡，它在那裡做什麼？*J Cell Biol* 2013。

## 連結摘要

- 新增連結：[[Mitochondrial mTORC1|粒線體 mTORC1]]、[[Nutrient-induced Mitochondrial Activity|營養誘導粒線體活性]]、[[mTORC1-Lysosome Compartment|mTORC1-溶酶體區室]]、[[SOD1|SOD1]]、[[Tau|Tau]]、[[ATF4|ATF4]]、[[Mitochondrial Unfolded Protein Response|粒線體未折疊蛋白反應]]、[[Mitochondrial DNA|粒線體 DNA]]、[[Mitochondrial Matrix|粒線體基質]]、[[TOM20|TOM20]]、[[Rheb|Rheb]]、[[Ragulator|Ragulator]]、[[Rag proteins|Rag 蛋白]]、[[Angiotensin II|血管緊張素 II]]、[[ACSL4|ACSL4]]、[[Rapamycin|雷帕黴素]]、[[Alzheimer's Disease|阿茲海默症]]、[[Amyloid Beta|澱粉樣蛋白-β]]、[[Oxidative Phosphorylation|氧化磷酸化]]
- 建議加強的連結：[[mTORC1|mTORC1]] ↔ [[Mitochondrial mTORC1|粒線體 mTORC1]]、[[mTORC1|mTORC1]] ↔ [[Nutrient-induced Mitochondrial Activity|營養誘導粒線體活性]]、[[SOD1|SOD1]] ↔ [[Nutrient-induced Mitochondrial Activity|營養誘導粒線體活性]]、[[Mitochondria-Lysosome Crosstalk|粒線體-溶酶體串擾]] ↔ [[Nutrient-induced Mitochondrial Activity|營養誘導粒線體活性]]
- 建議新增實體筆記：[[LysoTorcar|LysoTorcar]]、[[Tuberous sclerosis complex|結節性硬化症複體]]、[[TOMITO|TOMITO]]
