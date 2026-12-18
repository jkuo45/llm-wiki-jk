---
title: Mitochondrial mTORC1
description: 據報位於粒線體的 mTORC1 亞細胞池，與溶酶體錨定的池在招募邏輯、局部底物與證據強度上有所區分；在酵母、裂殖酵母與阿拉伯芥中記載充分，在哺乳動物中尚未完全解析，且已證實對溶酶體至粒線體的營養訊號而言並非必需。
protected: false
created: 2026-11-29
updated: 2026-11-29
tags:
  - complex
  - mtor-signaling
  - mitochondria
  - lysosome
url: #
source: #
aliases:
  - mitochondrial mTOR
  - mito-mTORC1
  - mitochondrial mTORC1 pool
---

# Mitochondrial mTORC1（粒線體 mTORC1）

**粒線體 mTORC1**指據報位於粒線體的 mTOR 激酶活性池，與[[mTORC1-Lysosome Compartment|溶酶體錨定的池]]有所區分。兩池共享相同催化亞基與相同核心組裝邏輯（mTOR–Raptor–mLST8–PRAS40–Deptor）；差異在於複合體所在位置、如何被招募、能觸及哪些底物，以及各池由原始數據支持的程度。

## 證據基礎

粒線體 mTOR 池的存在依據品質不勻的證據，哺乳動物文獻弱於真菌與植物文獻。證據強度依循資料庫尺度：Tier 1 = 人類隨機試驗；Tier 2 = 人類世代或死後關聯；Tier 3 = 體內動物，包括非哺乳模式生物；Tier 4 = 體外或離體細胞；Tier 5 = 假設或未檢驗。

- **哺乳動物，細胞株層級（Tier 4）。** Ramanathan 與 Schreiber 報告 mTOR 與外膜蛋白 Bcl-xL 和 VDAC1 形成複合體，Bcl-xL 為體外激酶底物，並顯示抑制 FKBP12/雷帕黴素敏感的 mTOR 亞集，可在 25 分鐘內使白血病細胞由 OXPHOS 轉向糖解（PMID 20080789）。此複合體未被解析為 mTORC1 或 mTORC2，亦未鑑定出 Raptor 依賴的招募機制。
- **哺乳動物，腎上腺皮質模型（Tier 4）。** 在 H295R 人類腎上腺皮質癌細胞中，血管緊張素 II 驅動粒線體分級分離中的 mTORC1/2 路徑蛋白磷酸化：核糖體蛋白 S6、Akt Thr308 與 Ser473、Rictor，以及 GSK3β 的失活，其活化動力學與表皮生長因子不同，且需要醯基-CoA 合成酶 4（PMID 36256598、PMID 36912011）。Rictor 是 mTORC2 亞基，故這些實驗中的粒線體池並未明確歸屬為 mTORC1。
- **裂殖酵母，遺傳層級（Tier 3）。** 在*Schizosaccharomyces pombe*中喪失 mTORC1 亞基 Wat1（mLST8 直系同源物），導致呼吸缺陷、粒線體去極化、ATP 生成減少與粒線體碎片化，相同表型亦見於 tor2-287 催化突變體；Wat1 與 Tor2 與 porin Por1（VDAC 直系同源物）及 ERMES 組分 Mmm1 相互作用，提示一條粒線體–內質網接觸路徑（PMID 37717872）。
- **出芽酵母，回饋層級（Tier 3）。** 在*Saccharomyces cerevisiae*中，粒線體功能障礙提高 TORC1 活性並加速老化，粒線體缺陷突變體的生長大體上對雷帕黴素具抗性，而在該條件下雷帕黴素可延長壽命——即 TORC1–粒線體–TORC1（TOMITO）迴路（PMID 38713053）。
- **阿拉伯芥，遺傳層級（Tier 3）。** RAPTOR1B 同時定位於胞質與粒線體，TORC1 受損的幼苗顯示 ATP 水平降低與肌動蛋白動力學受抑制（PMID 36095209）。
- **哺乳動物，招募的負面約束（Tier 4）。** 將 Ragulator 重新靶向至粒線體表面，會使 Rag GTPases 與 GATOR 複合體重定位至粒線體，但**並不能**使 mTORC1 以營養依賴的方式招募至粒線體，且在缺乏 Rag GTPases 或 Ragulator p18 的細胞中，mTORC1 完全對胺基酸不敏感（PMID 39163330）。此為「正規 Rag 依賴的 mTORC1 是否於粒線體組裝」之主張劃下明確界線。
- **哺乳動物，區室靶向工具（Tier 4）。** 僅限於溶酶體或細胞核的基因編碼 mTORC1 抑制劑，會從同一酶池產生不同輸出，確立 mTORC1 的空間區室化在實驗上可操作（PMID 42135521）。尚不存在等效的粒線體靶向試劑，此為哺乳動物粒線體池仍未解析的主因。

### 粒線體 Rheb 不等於粒線體 mTORC1

粒線體定位的 Rheb 已在神經元中被報告，它經 Tom20 運輸至基質並活化丙酮酸去氫酶；所產生的 PDH 磷酸化、乙醯-CoA 與 ATP 變化，在以遺傳或藥理學手段操縱 mTORC1 時**並不明顯**（PMID 33725483）。因此粒線體 Rheb 池存在且發揮作用，但它並非粒線體 mTORC1 池的證據，兩者不應混為一談。另，粒線體壓力在 *C. elegans* 中活化 v-ATPase/Rheb 依賴的 TORC1 以提高 ATFS-1 轉譯（PMID 36314986），此顯示該路徑中的 TORC1 活性位於粒線體反應的上游，而非位於胞器本身。

## 與溶酶體池的差異要點

| 軸 | 溶酶體池 | 粒線體池 |
| --- | --- | --- |
| 膜錨 | [[Ragulator]]–[[Rag proteins\|Rag]] 繫連至 LAMP1/LAMP2 溶酶體表面 | 無已證實的 Rag 依賴錨；Ragulator 重新靶向未能招募 mTORC1 |
| 活化開關 | 溶酶體表面的 [[Rheb]]-GTP，由 PI3K–Akt–TSC 供給 | 腎上腺皮質細胞中的血管緊張素 II/ACSL4 路徑；無已證實的哺乳動物開關；粒線體[[Rheb]]獨立於 mTORC1 作用 |
| 營養敏感性 | 絕對必需；Rag/Ragulator 獨立細胞對營養盲視 | 未確立；無營養依賴的粒線體招募經證實 |
| 局部底物 | ULK1、TFEB、S6K1、4E-BP1、Lipin-1 | Bcl-xL（體外）；溶酶體路徑中的 [[SOD1]]；無粒線體駐留的正規 mTORC1 底物經確認 |
| 主要輸出 | 生長、轉譯、自噬抑制、溶酶體生物生成 | 代謝重編程、粒線體完整性、分裂、Ca²⁺ 穩態（真菌與植物數據） |
| 胞器訊號傳導方向 | 溶酶體 → 粒線體（NiMA、mitoUPR） | 粒線體 → mTORC1（逆行/TOMITO） |
| 證據強度 | Tier 1–2，可重現 | 真菌與植物中為 Tier 3；哺乳動物細胞株中為 Tier 4；有別的哺乳動物複合體則為 Tier 5 |

## 方法學警示

粒線體分級分離時，溶酶體、內質網與粒線體相關膜會共同純化，而 mTOR 在三者中均豐富。因此僅依賴共同分級分離加免疫印跡的粒線體 mTOR 池證據，弱於對溶酶體池進行的相同檢測——後者可使用獨立的定位錨點（LAMP1、Ragulator、Rag 核苷酸狀態）。此關切被表述為待解的方法學問題，而非已證實的人為偽影。

## 與溶酶體池的關係

兩池並非獨立模組。粒線體狀態透過營養與氧化還原感測回饋至溶酶體池，而溶酶體池透過[[Nutrient-induced Mitochondrial Activity|營養誘導的粒線體活性]]與[[Mitochondrial Unfolded Protein Response|粒線體未折疊蛋白反應]]所列路徑向外傳遞訊號至粒線體。mTORC1 亞基缺失、雷帕黴素處理與[[Rheb]]喪失會同時擾動兩區室，故多數遺傳實驗無法將兩者分開。

近期開發的清晰分離工具是區室限制抑制：靶向溶酶體或細胞核的基因編碼 mTORC1 抑制劑，會從同一酶池產生不同輸出，證明 mTORC1 活性具空間區室化（PMID 42135521）。等效的粒線體靶向試劑尚不存在。

## 文件

- [[_document_ - Mitochondria-lysosome crosstalk in health and disease]] — 在營養誘導的粒線體活性與粒線體未折疊蛋白反應中，區分溶酶體與粒線體 mTORC1。

## 連結

- [[mTORC1]] — 母體複合體；溶酶體池為正規、機制上已解析者。
- [[mTORC1-Lysosome Compartment]] — 與此池相對照的溶酶體訊號傳導平台。
- [[Nutrient-induced Mitochondrial Activity]] — 由溶酶體池而非粒線體 mTORC1 驅動的溶酶體至粒線體訊號。
- [[Mitochondrial Unfolded Protein Response]] — 經溶酶體 mTORC1 透過 ATF4 磷酸化中繼的 mitoUPR 誘導。
- [[Rheb]] — 溶酶體處 mTORC1 的活化劑；神經元中已有報告的粒線體基質池獨立於 mTORC1 作用
- [[Ragulator]] — 溶酶體支架；重新靶向至粒線體未能招募 mTORC1。
- [[Rag proteins]] — 溶酶體處營養依賴招募所必需；無粒線體等效者經證實。
- [[Angiotensin II]] — 透過 ACSL4 在腎上腺皮質細胞中活化粒線體 mTORC1/2 訊號蛋白。
- [[ACSL4]] — 血管緊張素 II 驅動的粒線體 mTOR 反應所必需的脂質活化酶。
- [[Mitochondria]] — 攜帶此池的胞器；亦是流入 TORC1 之逆行輸入的來源。
- [[Lysosome]] — 錨定正規池並作為向外訊號起點的胞器。
- [[Mitochondrial DNA]] — 溶酶體池的合成輸出；其合成受營養刺激的溶酶體 mTORC1 以相反方向調控。
- [[SOD1]] — 營養誘導的粒線體活性路徑中溶酶體 mTORC1 的效應底物。
- [[Rapamycin]] — 別構 mTORC1 抑制劑；對 FRB 結合 mTORC1 的急性選擇性無法區分各池。
- [[Mitophagy]] — 其誘導依賴溶酶體池而非粒線體池的過程。
- [[Aging]] — TOMITO 型回饋將粒線體功能障礙連結至 TORC1 活性與壽命。
- [[Mitochondrial Matrix]] — 已偵測到粒線體運輸的 Rheb 之所在區室
- [[TOM20]] — 粒線體 Rheb 用於基質運輸的受體

## 連結摘要

- 新增連結：[[mTORC1]]、[[mTORC1-Lysosome Compartment]]、[[Nutrient-induced Mitochondrial Activity]]、[[Mitochondrial Unfolded Protein Response]]、[[Rheb]]、[[Ragulator]]、[[Rag proteins]]、[[Angiotensin II]]、[[ACSL4]]、[[Mitochondria]]、[[Lysosome]]、[[Mitochondrial DNA]]、[[SOD1]]、[[Rapamycin]]、[[Mitophagy]]、[[Aging]]、[[Mitochondrial Matrix]]、[[TOM20]]
- 建議建立的新實體筆記：[[TOMITO]]、[[Mitochondria-Associated Membranes]]
- 待強化的強連結：[[Mitochondrial mTORC1]] ↔ [[mTORC1]]、[[Mitochondrial mTORC1]] ↔ [[mTORC1-Lysosome Compartment]]、[[Mitochondrial mTORC1]] ↔ [[Nutrient-induced Mitochondrial Activity]]
