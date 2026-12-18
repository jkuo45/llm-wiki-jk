---
title: Immunogenic Cell Death
description: 一類功能性調控性細胞死亡，透過表面 calreticulin 暴露、胞外 ATP、HMGB1 釋放與第一型干擾素引發抗原特異性適應性免疫；主要在癌症治療的凋亡與混合死亡中有記載。
protected: false
created: 2026-12-07
updated: 2026-12-07
tags: [biological-process, cell-death, immunology, cancer, innate-immunity]
url: #
source: #
aliases: [ICD, Immunogenic apoptosis]
---

# Immunogenic Cell Death

**Immunogenic cell death (ICD)** 是調控性細胞死亡的功能性分類，其中 死亡細胞 發出足以啟動抗原特異性適應性免疫反應的佐劑訊號與抗原。它以其免疫學結果定義，而非以形態定義：具 ICD 能力的細胞在超微結構上可為凋亡，且裂解性死亡對其既非必要亦非充分。

該領域使用的操作性定義是疫苗接種試驗。注射至免疫完整的宿主的 死亡細胞，應在後續以相同存活腫瘤細胞挑戰時提供保護，且當 [[CD8 T cells]] 被去除時，此保護應喪失。細胞表面暴露的 [[Calreticulin]], 胞外 [[ATP]] 與釋放的 [[HMGB1]] 是相關性生物標記，並非已驗證的替代終點。

## 機制

ICD 同時需要 **抗原性** (腫瘤抗原，理想上為 neoantigens，呈現於 MHC class I) 與 **佐劑性** (使抗原呈現細胞成熟的訊號)。佐劑成分的記載較完整。

### 佐劑訊號

- **Calreticulin 暴露。** 一種 ER 內駐留的伴護蛋白轉位至細胞膜，在此透過 CD91/LRP1 受體充當 [[Dendritic cells|Dendritic Cells]] 的 eat-me 與成熟訊號。轉位依賴 [[Endoplasmic Reticulum Stress]] 與 [[Unfolded Protein Response]] 的 [[PERK]]–eIF2α 臂，部分刺激另有 caspase-8/BAP31 依賴途徑的記載。
- **胞外 ATP。** ATP 由自噬依賴的溶酶體胞吐與 pannexin-1 半通道分泌，作用於樹突細胞的嘌呤受體，並驅動 [[NLRP3]] 依賴的 [[IL-1β]] 成熟，此為小鼠模型中有效 CD8 T 細胞啟動所必需。
- **HMGB1 釋放。** 核蛋白 [[HMGB1]] 在晚期釋放，往往於膜通透化時，並透過樹突細胞上的 TLR4 傳訊。凋亡染色質會保留 HMGB1，除非細胞發生次級壞死，此為體外凋亡讀數可能高估免疫原性原因之一。
- **第一型干擾素。** 由 死亡細胞 與感知細胞產生的 [[Type I Interferon|Type I IFN]] 透過 IFNAR 軸作用，支持樹突細胞成熟與交叉呈現；[[cGAS-STING Pathway]] 與 TLR3 對釋放核酸的感知亦有貢獻。
- **其他 DAMPs。** 核酸、IL-1α 與 annexin A1/FPR1 訊號已被涉及為額外佐劑。

### 抗原處理

樹突細胞吞噬 死亡細胞的 材料、成熟，並在引流淋巴結中將抗原交叉呈現給 CD8 T 細胞。結果為克隆擴增、IFN-γ 產生與記憶。因此 [[Antigen Presentation]] 機制與 neoantigens 的可用性設定了佐劑訊號無法超越的上限。

### 調控檢查點

免疫原性被 [[Efferocytosis]] 與 [[Phosphatidylserine]] 認知、[[Tumor Microenvironment]] 中的 TGF-β 與 IL-10，以及 死亡或旁觀細胞上的 PD-L1 等檢查點配基所抑制。同一死亡可依清除背景與吞噬細胞成熟狀態而具免疫原性或耐受原性。

## 誘導劑與背景

實驗上記載的 ICD 誘導劑包括蒽環類 (doxorubicin, mitoxantrone)、oxaliplatin (與 cisplatin 相對，cisplatin 在這些試驗中一般不具免疫原性)、bortezomib、某些形式的 [[Radiotherapy|放射療法]]、光動力療法、溶瘤病毒與高熱。感染特定病原體與以殺死微生物接種亦可具免疫原性。並非每種誘導相同形態死亡的藥劑皆具 ICD 能力，這顯示決定結果的是應激狀態與發出的訊號，而非死亡路徑名稱。

## 與其他死亡模式的關係

- [[Apoptosis|凋亡]]在有效清除時通常為耐受原性，但一部分凋亡死亡具 ICD 能力。「預設沉默」標籤適用於清除結果，而非凋亡本身。
- [[Necroptosis]], [[Pyroptosis]] 與 [[Ferroptosis]] 具裂解性與發炎性，且發炎性死亡常被假定為具免疫原性。兩者可分離：DAMP 釋放驅動先天 [[Inflammation|發炎]]，而適應性免疫額外需要抗原交叉呈現與適當成熟訊號。壞死凋亡與鐵凋亡的腫瘤細胞死亡在某些模型中可支持抗腫瘤免疫，但直接的疫苗接種試驗證據不如具 ICD 能力的化療完整。
- Dying cells 的 [[Efferocytosis]] 若攝取迅速且吞噬細胞未成熟，可將免疫原性刺激轉為耐受原性。

## 病理學與臨床相關性

在腫瘤學中，ICD 是 [[Chemotherapy|化學療法]]與放射療法產生免疫依賴、遠隔效應的機制之一，亦是細胞毒性治療與檢查點阻斷聯合的理由。部分試驗測量生物標記組合 (表面 calreticulin、胞外 ATP、HMGB1)，但尚無 ICD 生物標記被確立為人類效益的預測終點。在慢性發炎與自體免疫中，當自身抗原在免疫原性背景下呈現時，同一佐劑訊號可促進抗原特異性自體免疫，因此 ICD 並非本質有益。

## 限制與爭議

- 該術語有時被套用於任何裂解性或發炎性死亡，稀釋了其意涵。疫苗接種試驗仍是判別準則。
- 小鼠疫苗接種試驗可能無法轉譯至免疫抑制的人類腫瘤微環境。
- 體外免疫原性試驗省略吞噬細胞、血清因子與完整免疫庫，可能產生不一致結果。
- 人類腫瘤在標準治療期間是否發生具臨床意義的 ICD，對多數治療方案尚未量化。
- 鐵凋亡與焦亡作為 ICD 形式，相對於化療誘導的凋亡仍未充分刻畫。

## 文件

- [[_document_ - Regulatory complexity and therapeutic targeting of the necroptosis network|Niu et al. 2026, necroptosis network review]]：指出壞死凋亡腫瘤細胞釋放的 DAMPs 可促進免疫原性細胞死亡與抗腫瘤免疫，並在治療抗藥性中具背景依賴的雙重作用。
- [[_document_ - Detailed Overview of PANoptosomes in Cell Death|Detailed Overview of PANoptosomes in Cell Death]]：描述癌症具背景依賴性，PANoptosis 在某些情境可促進抗腫瘤免疫與免疫原性細胞死亡，在其他情境則驅動致腫瘤發炎。
- [[_document_ - Necroptosis (2014), Linkermann, Green|Linkermann & Green 2014, Necroptosis]]：包含一節標題為 "Why preserve an immunogenic cell death?"，論述免疫原性死亡模式的演化理由。
- [[_document_ - Ivermectin, a potential anticancer drug derived from an antiparasitic drug|Ivermectin anticancer review]]：報告 ivermectin 增強的 HMGB1 釋放在乳癌微環境中促進免疫細胞介導的免疫原性死亡與發炎反應。

## 連結

- [[Calreticulin]] — 主要的表面佐劑訊號；其 ER 至膜的轉位是最具重現性的 ICD 標記。
- [[ATP]] — 透過嘌呤受體與樹突細胞上的 NLRP3/IL-1β 作用的分泌佐劑。
- [[HMGB1]] — 晚期釋放的核 DAMP，透過 TLR4 傳訊；保留於凋亡染色質，並於次級壞死時釋放。
- [[Type I Interferon]] / [[cGAS-STING Pathway]] — 對釋放核酸的感知，支持樹突細胞活化與交叉啟動。
- [[Dendritic cells|Dendritic Cells]] / [[Antigen Presentation]] / [[CD8 T cells]] — 定義適應性結果的效應軸。
- [[Apoptosis]] — 首次證實 ICD 的形態背景；免疫原性是子集，而非所有凋亡的屬性。
- [[Necroptosis]] / [[Pyroptosis]] / [[Ferroptosis]] — 具背景依賴免疫原性的裂解性發炎死亡。
- [[Efferocytosis]] / [[Phosphatidylserine]] — 可抑制免疫原性的清除訊號。
- [[Tumor Microenvironment]] / [[Cancer]] / [[Chemotherapy]] / [[Radiotherapy]] — 轉譯情境。
- [[Inflammation]] — 對適應性結果必要但不充分的先天後果。

## 連結摘要

- 在 `cell-death/` 新建實體筆記，解析 07_Dec_2026 任務輸出中關於老化細胞命運路由的孤兒連結。
- 新增連結：[[Calreticulin]], [[ATP]], [[HMGB1]], [[Type I Interferon]], [[cGAS-STING Pathway]], [[NLRP3]], [[IL-1β]], [[Endoplasmic Reticulum Stress]], [[Unfolded Protein Response]], [[PERK]], [[Dendritic cells|Dendritic Cells]], [[Antigen Presentation]], [[CD8 T cells]], [[Efferocytosis]], [[Phosphatidylserine]], [[Tumor Microenvironment]], [[Apoptosis]], [[Necroptosis]], [[Pyroptosis]], [[Ferroptosis]], [[Chemotherapy]], [[Radiotherapy]], [[Cancer]], [[Inflammation]]。
- 建議新建的實體筆記：無強制；[[Vaccination Assay]] 與 [[Neoantigens]] 將有助於銳化操作性定義。
- 需強化的強連結：[[Immunogenic Cell Death]] ↔ [[Calreticulin]]；[[Immunogenic Cell Death]] ↔ [[Dendritic cells|Dendritic Cells]]；[[Immunogenic Cell Death]] ↔ [[Efferocytosis]] (免疫原性 vs 耐受原性清除)。
