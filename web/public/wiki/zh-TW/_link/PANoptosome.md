---
title: PANoptosome
description: PANoptosome 是共同組裝焦亡、凋亡與壞死性凋亡的多蛋白複合體——由 ZBP1、AIM2 或 TAK1 喪失等感測器所成核——產生單一路徑抑制劑無法阻斷的 PANoptosis。
protected: false
created: 2026-09-14
updated: 2026-12-02
tags: [protein-complex, cell-death, inflammation, innate-immunity]
url: #
source: #
aliases: [PANoptosome complex]
---

# PANoptosome

**PANoptosome** 是協調 [[PANoptosis]] 的超分子訊號複合體——同時執行 [[Pyroptosis|焦亡]]、[[Apoptosis|凋亡]]與[[Necroptosis|壞死性凋亡]]。其定義特徵是非冗餘性：由於三條致死支路共同組裝於同一平台，阻斷任一單一通路並不能阻止死亡。

## 組成與成核

- **共同核心：** [[RIPK1]]、[[RIPK3]]、[[FADD]] 與 [[Caspase-8]] — 死亡受體/壞死小體機制。
- **焦亡支路：** [[Caspase-1]]、[[NLRP3]] 與 ASC（PYCARD）；gasdermin 孔洞形成。
- **凋亡支路：** caspase-8 依賴的執行 caspase。
- **壞死性凋亡支路：** RIPK3 磷酸化的 [[MLKL]] 與膜破裂。

成核由先天免疫感測器觸發：
- **[[ZBP1]]** 感測病毒/內源性 Z-核酸，並在病毒感染或細胞因子風暴期間組裝 PANoptosome，直接將 ZBP1–RIPK3 軸與共同活化的死亡連接起來。
- **[[AIM2]]** 對不同病原體成核 PANoptosome。
- **[[TAK1]]** 激酶活性喪失（例如透過 *Yersinia* 效應物）將同一訊號平台轉化為死亡開關。
- 細胞因子、細菌成分與病毒核酸均可作為上游觸發物。

> [!info] 來源
> 來源：[[_document_ - Regulatory complexity and therapeutic targeting of the necroptosis network|Niu et al. 2026]]
> 該回顧將 PANoptosome 界定為細胞死亡交互作用成為整合網路、而非平行通路的節點：ZBP1 成核的複合體同時活化 RIPK3/MLKL 壞死性凋亡、caspase-8 依賴的凋亡，以及 inflammasome 驅動的焦亡。PANoptosis 與細菌性敗血症、發炎性腸病及神經退化疾病有關。

## 組裝證據（Christgen 2020）

該複合體已透過共同免疫沉澱以生物化學方式解析（Christgen et al. 2020）：

- **過度表現系統（HEK293T）** — FLAG-[[NLRP3]] 拉下個別回收 [[ZBP1]]、[[RIPK3]] 與 [[RIPK1]]；在表現全部三條支路的細胞中，[[RIPK3]] 拉下以單一複合體回收 [[Caspase-8]]、[[ASC]]、[[RIPK1]]、[[NLRP3]] 與 [[ZBP1]]。
- **內源性系統（BMDM）** — [[TAK1]] 抑制（[[5Z-7-oxozeaenol]]）加上 [[LPS]] 殺死野生型、但不殺死 Ripk3⁻/⁻Casp8⁻/⁻ 或 Casp1/11⁻/⁻Ripk3⁻/⁻Casp8⁻/⁻巨噬細胞。由於快速死亡/蛋白水解破壞了複合體，需要泛 caspase 抑制劑 zVAD-fmk；隨後 [[RIPK1]] 或 [[ASC]] 拉下回收 RIPK1、NLRP3、ASC、caspase-8 與 [[FADD]]。
- **刺激依賴性** — IAV、VSV、*S.* Typhimurium 與 *L. monocytogenes* 各自活化全部三條支路，但作者提出 PANoptosome 組成隨觸發感測器而變，同時使用一組保守的同型交互作用 domain（[[Death Domain|DEATH]]、[[Death Effector Domain|DED]]、[[CARD]]、[[Pyrin Domain|PYRIN]]、[[RHIM]]）作為組裝界面。
- **輔助因子** — [[Caspase-6]] 透過促進 ZBP1 PANoptosome 內的 ZBP1–RIPK3 交互作用來促進 IAV 誘導的 PANoptosis；其在其他刺激中的作用未經檢驗。

> [!warning] 警告
> 並非每個 PANoptosome 都依賴 TAK1 或 ZBP1：*S.* Typhimurium 獨立於兩者活化焦亡，顯示至少存在一個未知的上游調控因子。

## 情境特異平台

不同感測器成核組成不同的 PANoptosome，其共同核心為 NLRP3、ASC、caspase-1、caspase-8、RIPK1 與 RIPK3：

- **ZBP1-PANoptosome** — IAV、核輸出抑制加上 IFN、病毒 Z-核酸；加入 caspase-6 作為支架。
- **AIM2-PANoptosome** — HSV-1、*Francisella novicida*、其他胞質 DNA；AIM2 協調 pyrin 與 ZBP1 感測。
- **RIPK1-PANoptosome** — *Yersinia* 感染或 [[TAK1]] 抑制加上 LPS。
- **NLRP12-PANoptosome** — 溶血情境下的血基質加上 PAMP。

這些組成來自不同研究與刺激，不應解讀為單一共識；NLRC5 與 JAK/STAT–[[IRF1]]–[[iNOS]]–NO 路徑是額外的、證據較弱的觸發物。

## 治療意涵

由於各支路共同組裝，單一路徑抑制劑（[[Z-VAD-FMK]]、[[Necrostatin-1]]）在 PANoptosis 情境中往往失效。預期有效的干預需要標靶共同的上游感測器（例如 [[ZBP1]]、[[AIM2]]）或核心平台成分，而非個別的死亡執行物。

## 文件

- [[_document_ - Identification of the PANoptosome Christgen 2020|Christgen et al. 2020 Front Cell Infect Microbiol]]
  - 共同免疫沉澱定義 PANoptosome：NLRP3/ASC/caspase-1、caspase-8/FADD、RIPK1/RIPK3 與 ZBP1 同處於一個複合體，在 IAV、VSV、*S.* Typhimurium 或 *L. monocytogenes* 感染後組裝，且僅在以 zVAD-fmk 阻斷 caspase 時才能從 TAK1 受抑的巨噬細胞中回收。
- [[_document_ - Detailed Overview of PANoptosomes in Cell Death|Detailed Overview of PANoptosomes in Cell Death (Grok export, 2026)]]
  - 次級綜合，列出 ZBP1-、AIM2-、RIPK1- 與 NLRP12-PANoptosome、感測器–配接蛋白–效應物架構、疾病關聯與治療選項；由模型生成，故成分列表應視為暫定。
- [[_document_ - Regulatory complexity and therapeutic targeting of the necroptosis network|Niu et al. 2026 Front Immunol]]
  - 描述 ZBP1 與 AIM2 成核的 PANoptosome 同時活化壞死性凋亡、凋亡與焦亡；PANoptosis 見於敗血症、IBD 與神經退化。
- [[PANoptosis]]（實體筆記）
  - 定義 PANoptosis 與 PANoptosome；ZBP1/TAK1 成核與非冗餘性。

## 連結

- [[PANoptosis]] — 該複合體所執行的死亡典範。
- [[ZBP1]] — 典範成核感測器（病毒 Z-核酸）。
- [[AIM2]] — 替代成核感測器。
- [[RIPK1]] / [[RIPK3]] / [[FADD]] / [[Caspase-8]] — 共同核心成分。
- [[Caspase-1]] / [[NLRP3]] / [[ASC]] — 焦亡支路。
- [[MLKL]] — 壞死性凋亡支路。
- [[TAK1]] — 其喪失許可 PANoptosome 組裝。
- [[CARD]] / [[Pyrin Domain]] / [[Death Domain]] / [[Death Effector Domain]] / [[RHIM]] — 將平台維繫在一起的同型交互作用模組。
- [[Caspase-6]] — ZBP1 PANoptosome 的輔助因子。
- [[Inflammation]] — 生理輸出；由 DAMP/PAMP 驅動。

## 連結摘要

- 位於 `src/notes/_link/` 的新實體筆記，解析來自 [[PANoptosis]] 的孤立 [[PANoptosome]] 連結（共同：細胞死亡／先天免疫／發炎）。
- 新增的連結：[[PANoptosis]]、[[Pyroptosis]]、[[Apoptosis]]、[[Necroptosis]]、[[ZBP1]]、[[AIM2]]、[[RIPK1]]、[[RIPK3]]、[[FADD]]、[[Caspase-8]]、[[Caspase-1]]、[[NLRP3]]、[[ASC]]、[[MLKL]]、[[TAK1]]、[[Inflammation]]、[[Z-VAD-FMK]]、[[Necrostatin-1]]。
- 建議建立的新實體筆記：[[ASC]]（待確認），若孤立稽核標記之。
- 待強化的強連結：[[PANoptosome]] ↔ [[ZBP1]]、[[PANoptosome]] ↔ [[PANoptosis]]。
- 來源強化（2026-12-02）：[[_document_ - Identification of the PANoptosome Christgen 2020|Christgen et al. 2020]] — 該複合體的首次生物化學定義（NLRP3/ZBP1/RIPK3/RIPK1/caspase-8/ASC/FADD）、四種病原觸發物、依賴 zVAD 回收內源性平台，以及以 domain 為基礎的組裝。新增連結：[[CARD]]、[[Pyrin Domain]]、[[Death Domain]]、[[Death Effector Domain]]、[[Caspase-6]]、[[5Z-7-oxozeaenol]]。
