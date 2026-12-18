---
title: PANoptosis
description: 一種先天免疫發炎細胞死亡程序，在同一複合體（PANoptosome）中結合焦亡、凋亡與壞死性凋亡——通常圍繞 ZBP1 或 TAK1 感測組裝，且無法透過阻斷任一單一途徑而代償。
protected: false
created: 2026-08-29
updated: 2026-12-02
tags:
  - biological-process
  - cell-death
  - inflammation
  - innate-immunity
url: #
source: #
aliases:
  - PANoptosome-mediated cell death
  - Pyroptosis-apoptosis-necroptosis
---

# PANoptosis

**PANoptosis** 是一種發炎性程序化細胞死亡典範，其中 [[Pyroptosis]]、[[Apoptosis]] 與 [[Necroptosis]] 的特徵同時發生，並由稱為 **[[PANoptosome]]** 的多蛋白組裝協調。其定義性質為非冗餘性：阻斷任一單一途徑都無法阻止死亡，因為三個死亡臂是共同組裝，而非依序代償。

## PANoptosome

典型組裝由先天免疫感測器成核——經典上為病毒感染期間的 Z-核酸感測器 **[[ZBP1]]**，或 **TAK1** 激酶活性喪失——招募 [[RIPK1]]、[[RIPK3]]、[[Caspase-8]] 與 [[Caspase-1]]（連同 FADD 與 ASC）進入同一複合體。其結果結合了：

- gasdermin 孔洞形成（焦亡臂），
- 執行者 caspase 啟動（凋亡臂），以及
- MLKL 磷酸化與膜破裂（壞死性凋亡臂）。

ZBP1–RIPK3 招募可直接啟動 [[NLRP3]] 發炎體，將 PANoptosis 與干擾素驅動及病毒 DNA 感測背景連結起來；TAK1 抑制（例如經 Yersinia 效應蛋白）將同一複合體轉換為死亡開關。

## 感染模型中的證據

四種病原體——[[Influenza A Virus]]、[[Vesicular Stomatitis Virus]]、*S.* Typhimurium 與 *L. monocytogenes*——各自在同一巨噬細胞群體中啟動焦亡（caspase-1 與 gasdermin D 裂解）、外源性凋亡（caspase-8/3/7 裂解）與壞死性凋亡（MLKL 磷酸化）。遺傳學解析顯示三個死亡臂共同需要：

- 僅喪失焦亡分子（caspase-1/11 或 gasdermin D）可部分保護免於 *S.* Typhimurium；僅喪失 [[MLKL]]、[[RIPK3]] 或 caspase-8 幾乎無效。
- Casp1/11⁻/⁻Ripk3⁻/⁻Casp8⁻/⁻ 巨噬細胞受到保護，免於 *S.* Typhimurium 與 IAV 誘導的死亡；*L. monocytogenes* 與 VSV 的死亡有所減少但未消除，顯示涉及額外途徑（VSV 為內源性 caspase-9 凋亡；*L. monocytogenes* 則未明）。
- *S.* Typhimurium 焦亡不需 [[ZBP1]] 或 [[TAK1]]，因此至少尚有一個調節因子待確認。

## 為何重要

PANoptosis 解釋了既無法由單一途徑阻斷而挽救、亦無法以單一形態充分描述的死亡表型——嚴重的感染性（流感、耶爾辛氏菌）、發炎與缺血再灌注背景。它也解釋了為何抑制各個別死亡臂的藥理學抑制劑（z-VAD、necrostatin-1）在這些情況下無法提供保護，從而促使採用聯合或上游標靶策略。

## 文件

- [[_document_ - Identification of the PANoptosome Christgen 2020|Christgen et al. 2020 Front Cell Infect Microbiol]]
  - 跨四種病原體操作性地定義 PANoptosis 並辨識 PANoptosome；三途徑缺失可保護免於 *S.* Typhimurium 與 IAV，但無法完全保護免於 VSV 或 *L. monocytogenes*。
- [[_document_ - Detailed Overview of PANoptosomes in Cell Death|Detailed Overview of PANoptosomes in Cell Death (Grok export, 2026)]]
  - 感測器–轉接蛋白–效應蛋白架構、ZBP1/AIM2/RIPK1/NLRP12 平台、疾病角色與治療標靶的次級綜述；由模型生成，僅供定位參考。
- [[_document_ - crosstalk_cell_death_mechanisms_s41420-025-02328-9|Crosstalk Among Cell Death Mechanisms (Eskander et al. 2025)]]
  - 在焦亡–凋亡串擾章節引用 PANoptosis 框架（ZBP1/TAK1 作為 NLRP3/焦亡、凋亡與壞死性凋亡的主要調節因子）。
- [[_document_ - Regulatory complexity and therapeutic targeting of the necroptosis network|Niu et al. 2026 Front Immunol]]
  - ZBP1 成核的 PANoptosomes 在病毒感染/細胞因子風暴期間共同啟動 RIPK3/MLKL 壞死性凋亡、caspase-8 凋亡與發炎體驅動的焦亡；AIM2 成核的 PANoptosomes；其在敗血症、IBD 與神經退化中的角色。

## 連結

- [[ZBP1]] — 典型的成核感測器
- [[RIPK1]] / [[RIPK3]] / [[Caspase-8]] — 被招募入 PANoptosome 的共同核心
- [[Caspase-1]] / [[NLRP3]] — 焦亡/發炎體臂
- [[MLKL]] — 壞死性凋亡臂
- [[Pyroptosis]] / [[Apoptosis]] / [[Necroptosis]] — 三個共同執行的程序
- [[TAK1]] — TAK1 活性喪失授權組裝
- [[Inflammation]] — 生理結果；高度受 DAMP/PAMP 驅動
- [[Sirtuin-Caspase Crosstalk]] — PANoptosis 是 caspase 調節開關（caspase-8 恆流器、caspase-1/Parkin）被完全繞過的極限情況

## 連結摘要

- 新增的連結：[[ZBP1]], [[RIPK1]], [[RIPK3]], [[Caspase-8]], [[Caspase-1]], [[NLRP3]], [[MLKL]], [[Pyroptosis]], [[Apoptosis]], [[Necroptosis]], [[Sirtuin-Caspase Crosstalk]], [[Inflammasome]]
- 建議建立的新實體筆記：[[PANoptosome]]（建立於 2026-09-14）, [[TAK1]], [[ASC]]
- 應加強的強連結：[[PANoptosis]] ↔ [[ZBP1]], [[PANoptosis]] ↔ [[RIPK3]], [[PANoptosis]] ↔ [[NLRP3]]
- 來源充實（2026-09-14）：[[_document_ - Regulatory complexity and therapeutic targeting of the necroptosis network|Niu et al. 2026]] — ZBP1 與 AIM2 成核的 PANoptosomes；壞死性凋亡/凋亡/焦亡的共同執行。新增連結：[[PANoptosome]], [[AIM2]].
