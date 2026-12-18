---
title: Nutrient-induced Mitochondrial Activity
description: NiMA 是溶酶體至粒線體的訊號途徑，其中 insulin 或胺基酸刺激溶酶體 mTORC1，提高神經元粒線體活性，並受 mTORC1 催化 SOD1 Thr40 磷酸化的下游調控而設定粒線體 DNA 合成；它會以 tau 依賴方式被 amyloid-beta 寡聚體阻斷。
protected: false
created: 2026-11-29
updated: 2026-11-29
tags:
  - biological-process
  - mitochondria
  - lysosome
  - mtor-signaling
url: #
source: #
aliases:
  - NiMA
  - nutrient-induced mitochondrial activity
---

# Nutrient-induced Mitochondrial Activity

**Nutrient-induced mitochondrial activity (NiMA)** 是細胞器間訊號途徑，其中 insulin 或胺基酸刺激溶酶體 [[mTORC1]] 以提高神經元的粒線體活性，並調控粒線體 DNA 合成。它由 Norambuena 等人（PMID 30348864）定義為有方向的溶酶體至粒線體途徑，且粒線體池的 mTORC1 被證明對此非必需——訊號源自溶酶體，在激酶不作用於粒線體表面的情況下抵達粒線體。

## 機制

證據層級遵循 vault 尺度：Tier 1 = 人類隨機試驗；Tier 2 = 人類世代或死後關聯；Tier 3 = 體內動物，包括非哺乳類模式生物；Tier 4 = 體外或離體細胞；Tier 5 = 假說或未測試。以下所有定量值皆為 Tier 4（小鼠與人類原代細胞），人類 Alzheimer 腦部比較則除外，該者為 Tier 2。

該級聯將營養感測、激酶活性、氧化還原酵素修飾與類核複製連結於單一鏈條：

- **觸發。** Insulin 或 arginine 加 leucine 混合物在神經元中啟動溶酶體 mTORC1，以溶酶體標靶 mTORC1 報告子（LysoTorcar）在 Thr37、Thr46 與 Ser65 的磷酸化測量；ATP 競爭性抑制劑 Torin 1 使報告子的基礎磷酸化下降約 70%。
- **效應底物。** mTORC1 在 Thr40 磷酸化人類 [[SOD1]]，下調 SOD1 活性。營養刺激使野生型神經元的 SOD1 活性下降約 60%，但 tau-knockout 神經元僅下降約 10%。
- **粒線體輸出。** 受抑制的 SOD1 活性降低粒線體類核複製：營養刺激後野生型神經元中，EdU 併入 mtDNA 下降約 30%（16.35 → 11.9 foci per cell）。phospho-null SOD1 Thr40Ala 突變消除了 mtDNA 合成的營養敏感性，而 phosphomimetic Thr40Glu 突變重現了營養刺激狀態。SOD1 抑制（ATN-224）與 SOD1 knockdown 分別使 mtDNA 複製減少約 60% 與 70%。
- **呼吸作用。** 同一軸提高氧化能力：以 ATN-224 抑制 SOD1 可降低雙光子螢光壽命影像所測量的酵素結合 NAD(P)H 分率（於培養細胞與活體小鼠皮質中），並降低神經元培養中的氧耗；體內光聲測量顯示靜脈 O₂ 飽和度增加，氧萃取分率與大腦氧代謝率降低。ATN-224 對呼吸作用的效應方向與僅 SOD1 抑制所預測者相反；作者將其歸因於銅螯合抑制 cytochrome-c oxidase，而非 SOD1 抑制，因此 ATN-224 並非此輸出的乾淨 SOD1-only 探針。

NiMA 獨立於典型的 mTORC1 底物 S6K1、4E-BP/eIF4E 與 Bcl-xL，正是由此將 SOD1 置於該途徑中。

## Tau 與 TSC 定位

該途徑上游由 TSC 複合體在溶酶體上的位置所門控，而非由 mTORC1 含量決定：

- Tau 在營養刺激下減少溶酶體 TSC 含量，提高溶酶體 mTORC1 活性，並抑制 SOD1 活性與 mtDNA 合成。Tau-knockout 神經元的複製中類核數量約為兩倍（36.4 vs. 16.35 foci per cell），且對營養刺激不敏感。
- 在 tau-knockout 神經元中重新表現人類 2N4R tau，可恢復基礎類核數量與營養敏感性。
- 在 tau-knockout 神經元中，透過 knockdown TSC2 或 NPRL3（GATOR1）遺傳學提高 mTORC1 活性，使複製中類核減少約 50%，與野生型值相符。
- LysoTorcar 報告子顯示，表達 tau 時基礎溶酶體 mTORC1 磷酸化約高 40%，insulin 或 arginine/leucine 刺激後再增加 50%。

## 疾病中的破壞

- **Alzheimer's disease.** Amyloid-β 寡聚體刺激質膜處的 mTORC1 激酶活性，但非溶酶體處，並透過 tau 依賴機制阻斷 NiMA；平行報告將此表述為 mTORC1 從溶酶體向質膜的 tau 依賴轉位，其中活化驅動 cell-cycle re-entry 與神經元死亡（Tier 4）。Amyloid-β 寡聚體使野生型神經元的 mtDNA 合成增加約 30%，但在表現 SOD1 Thr40Glu 的神經元中則無此效應，在 tau-knockout 神經元中完全無效。與對照組相比，Alzheimer 腦萃取物中 SOD1 活性約高 40%（8 名對照與 6 名 Alzheimer 捐贈者；Tier 2）。
- **Tuberous sclerosis.** tuberous sclerosis complex 患者來源的纖維母細胞，其 mtDNA 合成對營養刺激不反應；恢復野生型 TSC1 可恢復基礎類核數量與營養敏感性（Tier 4）。

## 方向性

在此途徑中，營養刺激的溶酶體 mTORC1 活性**提高**粒線體呼吸活性，同時**降低** mtDNA 合成。兩項輸出朝相反方向移動，不可互換地作為「粒線體活化」的讀數。呼吸臂證據帶有警語：所使用的藥理學探針（ATN-224）是銅螯合劑，對 cytochrome-c oxidase 具有獨立效應。

## 文件

- [[_document_ - Mitochondria-lysosome crosstalk in health and disease]] — 描述 NiMA 為溶酶體至粒線體訊號途徑，並描述其被 amyloid-β 寡聚體破壞。

## 連結

- [[mTORC1]] — 溶酶體池，其 insulin/胺基酸啟動開啟 NiMA；粒線體池非必需。
- [[SOD1]] — 由 mTORC1 在 Thr40 磷酸化的效應底物；活性與 mtDNA 合成呈反向追蹤。
- [[Mitochondrial DNA]] — 在 NiMA 級聯中受 SOD1 下游調控的合成輸出。
- [[Tau]] — 透過控制溶酶體 TSC 定位門控該途徑；為 amyloid-β 寡聚體效應所必需。
- [[Amyloid Beta]] — 透過 tau 依賴機制阻斷溶酶體 mTORC1 活化與 NiMA。
- [[Alzheimer's Disease]] — NiMA 被破壞且 SOD1 活性升高的疾病背景。
- [[TSC1]] / [[TSC2]] — TSC 複合體的溶酶體定位設定此途徑中的 mTORC1 活性；突變造成對營養不反應的 mtDNA 合成。
- [[Lysosome]] — 訊號的起源細胞器，以及 mTORC1 招募與 TSC 定位的部位。
- [[Mitochondria]] — 接受者細胞器；活性與呼吸隨 NiMA 上升。
- [[Oxidative Phosphorylation]] — SOD1 抑制下游提高的呼吸輸出。
- [[Mitochondrial mTORC1]] — 獨立池；被證明非 NiMA 的驅動者。
- [[Mitochondrial Unfolded Protein Response]] — 經由同一溶酶體 mTORC1 池轉接的平行溶酶體至粒線體途徑。
- [[Rapamycin]] — 抑制起始溶酶體 mTORC1 活性的藥理學手段。
- [[mTORC1-Lysosome Compartment]] — NiMA 所依賴的訊號平台。
- [[Mitochondrial Matrix]] — 複製中類核所在區室。

## 連結摘要

- 新增的連結：[[mTORC1]], [[SOD1]], [[Mitochondrial DNA]], [[Tau]], [[Amyloid Beta]], [[Alzheimer's Disease]], [[TSC1]], [[TSC2]], [[Lysosome]], [[Mitochondria]], [[Oxidative Phosphorylation]], [[Mitochondrial mTORC1]], [[Mitochondrial Unfolded Protein Response]], [[Rapamycin]], [[mTORC1-Lysosome Compartment]], [[Mitochondrial Matrix]]
- 建議建立的新實體筆記：[[LysoTorcar]], [[Tuberous sclerosis complex]]
- 應加強的強連結：[[Nutrient-induced Mitochondrial Activity]] ↔ [[mTORC1]], [[Nutrient-induced Mitochondrial Activity]] ↔ [[SOD1]], [[Nutrient-induced Mitochondrial Activity]] ↔ [[Mitochondrial DNA]]
