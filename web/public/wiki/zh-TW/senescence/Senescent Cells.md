---
title: Senescent Cells
description: 因 DNA 損傷、致癌基因活化、氧化壓力或端粒功能障礙而觸發的穩定、實質上不可逆細胞週期停滯細胞，以凋亡抗性與 SASP 為特徵。
created: 2026-07-07
updated: 2026-11-29
tags:
  - biological-process
  - senescence
  - aging
  - apoptosis
  - sasp
aliases:
  - Senescent Cells
  - Cellular Senescence
  - senescent cell
protected: true
---

# Senescent Cells

**Senescent Cells** 指已進入穩定、實質上不可逆 [[Cell Cycle|細胞週期]]停滯狀態的細胞，其回應包括 [[DNA Damage]]、[[Oncogene Activation]]、[[Oxidative Stress|氧化壓力]]或 [[Telomere Attrition]] 在內的各種壓力因子。此狀態最初由 Hayflick 與 Moorhead（1961）描述為複製性衰老，如今被認為是具有腫瘤抑制、發育與病理角色的多面壓力反應。

其特徵為：
- **增殖停滯**：由 [[p53]]/[[p21 CIP1|p21]] 與 [[p16INK4A|p16]]/[[Retinoblastoma Protein|Rb]] 通路強制執行（[[CDKN2A]] 位點居核心）。
- **凋亡抗性**：[[Senescent cell anti-apoptotic pathways|SCAPs]] 上調，包括 [[Bcl-2]] 家族蛋白與 [[PI3K]]/[[Akt]] 存活訊號傳導。
- **SASP**：[[SASP|Senescence-Associated Secretory Phenotype]]——細胞因子（[[IL-6]]、[[IL-1α]]）、趨化因子（[[CCL2]]）、生長因子與蛋白酶（MMPs）的複雜分泌，重塑組織微環境。
- **形態與代謝標記**：肥大扁平形態、SA-β-半乳糖苷酶活性、衰老相關異染色質焦點（SAHF）與粒線體功能障礙。

## 作用機制與訊號傳導

- **停滯強制執行**：DNA 損傷訊號（ATM/ATR → CHK1/2 → p53 → p21）啟動停滯；持續性停滯由 p16/Rb 介導對 E2F 標靶的抑制而鎖定。
- **SASP 誘導**：NF-κB、C/EBPβ 與 cGAS–STING（由 [[Minority MOMP]] 與胞質 [[mtDNA]] 供給）驅動分泌組；[[IL-1α]] 作為頂端 SASP 放大器。
- **存活布線**：SCAPs 提高凋亡閾值，因此經歷 [[Minority MOMP]] 的細胞存活並發出訊號，而非死亡。
- **休眠 vs. 可塑性**：儘管「不可逆」，停滯在特定致癌或重編程條件下可被繞過，此為衰老誘導療法的安全性疑慮。

## 在衰老與生理學中的角色

- **腫瘤抑制**：衰老阻止受損/致癌基因壓力細胞增殖，防止轉化。
- **傷口癒合與發育**：短暫性衰老有助組織修復、纖維化消退與胚胎模式形成。
- **免疫清除**：SASP 招募通常清除衰老細胞的免疫細胞；此監測隨老化衰退而允許累積。

## 病理角色

- 衰老細胞隨年齡累積，有助於 [[Aging|老化]]與年齡相關疾病。
- SASP 驅動慢性發炎（[[Inflammaging]]）、組織功能障礙，並可能在已建立的腫瘤中矛盾地促進 [[Cancer|癌症]]進展。
- 衰老細胞有助於纖維化、代謝功能障礙、骨關節炎與神經退化。

## 治療標靶

- **[[Senolytics|溶衰老藥物]]**：透過失活 SCAPs 選擇性誘導衰老細胞凋亡的藥物（例如 [[Dasatinib]] + [[Quercetin]]、[[Navitoclax]]、[[Fisetin]]）。
- **[[Senomorphic Therapy|衰老形態調節療法]]**：在不殺死細胞下抑制 SASP 的藥物（例如 [[Rapamycin]]、JAK 抑制劑）。

> [!info] 來源：[[_document_ - Acid_ceramidase_modulates_the_lipid_profile_and_ex|Acid ceramidase modulates the lipid profile… (Soriano-Castell et al., 2026)]]
> [[Senescent Cells|衰老細胞]]本質上**比增殖細胞更容易受 [[Ferroptosis|鐵死亡]]影響**：複製性衰老中過度表現的 [[Acid ceramidase]]（ASAH1）使膜 [[Phospholipid|磷脂]]重塑為促鐵死亡、[[PUFA]] 富集的組成。抑制 ACase 可保護年輕與年老細胞免於鐵死亡，且——由於 ACase 抑制劑已存在（例如 ARN14794）——ACase 是可處理的 **[[Senolytic|溶衰老]]/[[Senomorphic|衰老形態]]標靶**，可選擇性消除鐵死亡易感性，同時保留衰老停滯與 [[SASP]] 完整。關鍵地，少數衰老細胞可透過 [[IL-6]]/[[IL-8]] [[Paracrine Senescence|旁分泌]]訊號傳導將此敏感性傳給鄰近細胞。
- **臨床轉譯**：溶衰老藥物試驗正在糖尿病腎病、IPF 與骨關節炎中進行；SASP 因子（IL-6、MMP-9、GM-CSF）作為藥效學生物標記。

> [!info] 來源
> 來源：[[_document_ - Macrophage senescence and senescence-like states in senile osteoporosis cellular cross-talk and therapeutic perspectives - Immunity & Ageing|Zhou et al., 2026, Immunity & Ageing]]
> 衰老或衰老樣巨噬細胞累積於老化骨髓中，並被提出會損害老年性骨質疏鬆症中的 BMSC 骨生成；一般性溶衰老藥物（ABT263/navitoclax、SSK1）與 MDM2 上調可清除衰老細胞，但對衰老巨噬細胞的特異性有限。

## 文件

- [[_document_ - Macrophage senescence and senescence-like states in senile osteoporosis cellular cross-talk and therapeutic perspectives - Immunity & Ageing|Zhou et al., 2026, Immunity & Ageing]]：回顧老年性骨質疏鬆症中的衰老樣巨噬細胞狀態、其對骨免疫微環境重塑的貢獻，以及目前溶衰老策略對巨噬細胞特異性的限制。

列出提及此實體的文件

  - [[_document_ - SASP, senescent cells, grok|SASP, senescent cells, grok]]
    - 深入說明 SASP 通路及其在衰老細胞中的角色。
  - [[_document_ - The-senescence-associated-secretory-phenotype-and-its-physiological-and-pathological-implications|SASP Review 2024]]：該回顧綜合衰老細胞生物學，詳述以 SCAPs 與 SAHF 為特徵的停滯細胞如何透過 NF-κB、C/EBPβ 與 cGAS–STING 產生 SASP。它探討 SASP 驅動的發炎老化在老化、纖維化、癌症與神經退化中的生理與病理意涵，並討論溶衰老與衰老形態調節治療策略。

  - [[_document_ - The Senescence-Associated Secretory Phenotype The Dark Side of Tumor Suppression|SASP: The Dark Side of Tumor Suppression]]
    - 基礎回顧（Coppé 等，2010）詳述衰老細胞的細胞非自主功能：SASP 因子（IL-6、IL-8、VEGF、MMPs）如何重塑組織微環境，以在乳癌、攝護腺癌、胰臟癌與皮膚癌中促進癌細胞增殖、侵襲、血管新生與免疫逃逸。

  - [[_document_ - Fisetin is a senotherapeutic that extends health and lifespan|Fisetin Senotherapeutic & Lifespan]]
    - Fisetin 選擇性清除脂肪組織中的衰老 T、NK、祖細胞與內皮細胞（但非巨噬細胞/樹突細胞）；清除具細胞類型特異性並延長壽命。

  - [[_document_ - Acid_ceramidase_modulates_the_lipid_profile_and_ex|Acid ceramidase modulates the lipid profile… (Soriano-Castell et al., 2026)]]
    - 複製性衰老的 WI-38 成纖維細胞過度表現 [[Acid ceramidase]] 5 至 20 倍；ACase 驅動促鐵死亡膜脂組成，使衰老細胞對 [[Ferroptosis]] 敏感，且獨立於 [[GPX4]]/[[Glutathione|GSH]] 與 [[Iron|鐵]]，並透過 [[IL-6]]/[[IL-8]] [[SASP]] 將敏感性傳給鄰近細胞。

  - [[_document_ - Could this enzyme help remove "zombie" cells from our tissues?|Salk press release — "Could this enzyme help remove 'zombie' cells…"]]
    - 公開摘要將 ACase 框定為清除衰老「殭屍」細胞以支持健康老化的可成藥標靶。

## 連結

- [[Senescence]]——衰老細胞是衰老狀態的主要介導者
- [[SASP|Senescence-Associated Secretory Phenotype]]——衰老細胞產生 SASP
- [[Senescent cell anti-apoptotic pathways|SCAPs]]——賦予凋亡抗性
- [[Apoptosis]]——衰老細胞經由 SCAPs 抗凋亡
- [[Minority MOMP]]——亞致死性粒線體外洩驅動其 SASP
- [[Aging]]——衰老細胞累積驅動老化
- [[Cancer]]——衰老細胞既可抑制也可促進癌症
- [[Senolytics]]——標靶並清除衰老細胞
- [[Senomorphic Therapy]]——調節衰老細胞的 SASP
- [[IL-6]]——核心 SASP 細胞因子；最突出且穩定分泌的 SASP 因子；驅動旁分泌增殖與發炎
- [[IL-8]]——核心 SASP 趨化因子；招募 CXCR2+ 免疫細胞與癌前上皮細胞；促進血管新生
- [[VEGF]]——驅動腫瘤微環境血管新生的 SASP 生長因子；由衰老成纖維細胞分泌以支持腫瘤血管化
- [[MMP1]]——SASP 蛋白酶；降解第一型膠原蛋白，使癌細胞穿過 ECM 侵襲
- [[MMP-3]]——SASP 蛋白酶；裂解 ECM 成分並活化 pro-MMPs；促進組織重塑與癌細胞遷移
- [[MMP-9]]——SASP 蛋白酶；降解基底膜的第四型膠原蛋白；使癌細胞擴散
- [[NF-κB]]——驅動 SASP 基因表現的主轉錄因子；在衰老細胞中受 p53 抑制
- [[p53]]——抑制促發炎 SASP 的腫瘤抑制因子；p53 缺失放大 SASP 並促進癌症進展
- [[DNA Damage]]——持續的 DNA 損傷訊號（ATM/CHK2）是 SASP 誘導的主要觸發因子
- [[Paracrine Senescence]]——衰老細胞透過 SASP 因子將衰老傳播給鄰近細胞
- [[Inflammaging]]——衰老細胞累積驅動慢性年齡相關發炎
- [[Tumor Microenvironment]]——衰老細胞透過 SASP 分泌重塑腫瘤微環境
- [[Breast Cancer]]——乳組織中的衰老成纖維細胞分泌 SASP 因子（IL-6、IL-8、amphiregulin），促進乳癌進展
- [[Prostate Cancer]]——衰老成纖維細胞分泌 CTGF、amphiregulin 與 SDF-1α，促進攝護腺腫瘤生長
- [[Pancreatic Cancer]]——衰老星狀細胞的 SASP 透過 HGF 與 MMPs 促進胰臟癌侵襲
- [[Melanoma]]——衰老角質細胞的 SASP 招募 CXCR2+ 黑素細胞並促進黑色素瘤進展
- [[Acid ceramidase]]——在衰老中過度表現；產生促鐵死亡脂質組成，是可處理的溶衰老標靶（ACase 抑制劑保護細胞免於鐵死亡）
- [[ACSL4]]——在衰老中上調；富集膜 PUFA-PL，並有助於鐵死亡易感性
- [[Ferroptosis]]——衰老細胞本質上對鐵死亡更敏感；ACase/ACSL4 驅動的脂質重塑是其基礎
- [[Phospholipid]]——膜 PL 的 PUFA 含量（由 ACase/ACSL4 塑造）決定衰老細胞的鐵死亡敏感性
- [[PUFA]]——其膜富集使衰老細胞對鐵死亡敏感的可氧化基質
- [[IL-6]] / [[IL-8]]——將 ACase 上調與鐵死亡敏感化傳給鄰近細胞的 SASP 細胞因子

- [[Macrophage Senescence]]——老化骨髓中的衰老先天免疫細胞狀態，並有被提出的骨骼效應

## 連結摘要

  - 新增的連結：[[Senescence]]、[[SASP|Senescence-Associated Secretory Phenotype]]、[[Senescent cell anti-apoptotic pathways|SCAPs]]、[[Apoptosis]]、[[Minority MOMP]]、[[Aging]]、[[Cancer]]、[[Senolytics]]、[[Senomorphic Therapy]]、[[CDKN2A]]、[[IL-1α]]、[[IL-6]]、[[CCL2]]、[[mtDNA]]、[[Acid ceramidase]]、[[ACSL4]]、[[Ferroptosis]]、[[Phospholipid]]、[[PUFA]]、[[GPX4]]、[[Glutathione]]、[[Iron]]、[[IL-8]]、[[Paracrine Senescence]]
  - 值得加強的強連結：Senescent Cells ↔ [[SASP|Senescence-Associated Secretory Phenotype]]、Senescent Cells ↔ [[Senescent cell anti-apoptotic pathways|SCAPs]]、Senescent Cells ↔ [[Aging]]
