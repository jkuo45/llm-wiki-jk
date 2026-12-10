---
title: mTORC1-Lysosome Compartment
description: 錨定於溶酶體的訊號平台，依胺基酸可用性招募並活化 mTORC1，將營養感知與自噬控制偶聯。
protected: false
created: 2026-07-25
updated: 2026-11-29
tags: [complex, autophagy, nutrient-sensing]
url: #
source: #
aliases: [mTORC1 Lysosome Compartment]
---

### 概述

mTORC1-溶酶體區室是位於溶酶體表面的次細胞訊號平台，mechanistic target of rapamycin complex 1 (mTORC1) 在此依營養可用性被招募、活化並受空間調控。它整合胺基酸感知與 Rheb GTPase 介導的 mTORC1 活化，並作為決定同化生長 (mTORC1 活化) 與分解 [[Autophagy|自噬]] (mTORC1 未活化) 之間抉擇的主要守門者。當胺基酸充足時，mTORC1 對接於溶酶體並驅動生長；當胺基酸稀缺時，此複合體分散，自噬被去抑制。

### 機制／結構

該平台建立在兩個核心成分之上：

- **[[Ragulator]]** — 錨定於溶酶體膜的多蛋白支架，與 Rag GTPases 互動，依胺基酸將 mTORC1 招募至溶酶體表面。它將 Rag–mTORC1 複合體繫於溶酶體，使胺基酸感知匯聚於 Rheb 介導的活化。Ragulator 缺失會破壞營養依賴的 mTORC1 訊號並去抑制自噬，使其成為溶酶體營養偶聯的樞紐。
- **[[Rag proteins]]** — Rag GTPases (RagA/B 與 RagC/D) 以異二聚體形式結合 mTORC1 亞基 Raptor，並促進 mTORC1 重新定位至活化子 Rheb 所在的溶酶體表面。胺基酸充足有利於 Rag 的活化構象，使 mTORC1 定位於活化位置；胺基酸飢餓則使 Rag 失活並分散 mTORC1，去抑制自噬。

> [!info] 胺基酸感知匯聚於溶酶體
> Ragulator–Rag 軸將溶酶體胺基酸偵測轉化為 mTORC1 的空間活化。GATOR 複合體等上游 GAP 與 Ragulator 本身的調控是營養訊號的核心，其破壞是自噬誘導的直接途徑。

### 與粒線體池的對比

此區室並非 mTORC1 活性的唯一位點。在酵母、裂殖酵母與 Arabidopsis 中記載了不同的粒線體池 ([[Mitochondrial mTORC1]])，並在哺乳動物的細胞株中報告，但未證實 Rag 依賴的招募機制：將 Ragulator 重新靶向至粒線體表面會重新定位 Rag 與 GATOR 複合體，卻未能使 mTORC1 受營養調控地招募至粒線體 (PMID 39163330)。因此，此區室的 Rag 依賴性是溶酶體池的定義性約束，而非 mTORC1 在所有作用位置的共性能。

### 在自噬中的作用

此區室是自噬的決定性開關：活化的溶酶體 mTORC1 磷酸化並抑制自噬啟動因子 ULK1，阻斷自噬體形成。飢餓使 Rag 失活，將 mTORC1 移出溶酶體，並解除此抑制，允許自噬通量。因此，mTORC1-溶酶體區室直接將細胞的營養狀態與受損細胞器與蛋白聚集體的自噬清除偶聯。

### 臨床與研究意義

由於此區室的失調促成代謝疾病、癌症與衰老相關的自噬能力喪失，它是主要的治療節點。Ragulator 與 Rag 功能喪失，或藥理學 mTOR 抑制 (如 rapamycin)，會使平衡傾向自噬，對壽命與代謝健康具有影響。主要注意事項是 mTORC1 也調控許多同化過程，因此區室特異性調節優於全面抑制。

## 文件
- 知識圖譜三元組背景 (Ragulator 與 Rag proteins 招募 mTORC1 至溶酶體) 是本筆記的來源材料。
## 連結
- [[Ragulator]]：錨定並招募 Rag–mTORC1 複合體的溶酶體支架。
- [[Rag proteins]]：結合 Raptor 並將 mTORC1 定位至溶酶體的胺基酸感知 GTPases。
- [[Autophagy|自噬]]：溶酶體上的 mTORC1 在營養充足下抑制自噬。
- [[Mitochondrial mTORC1]]：同一複合體的不同池；其招募不依賴定義此區室的 Rag–Ragulator 架構。
- [[Nutrient-induced Mitochondrial Activity]]：由此區室路由至粒線體的輸出。

## 連結摘要
- 新增連結：[[Ragulator]], [[Rag proteins]], [[Autophagy]], [[Mitochondrial mTORC1]], [[Nutrient-induced Mitochondrial Activity]]
- 建議新建的實體筆記：[[Rheb]], [[Raptor]]
- 需強化的強連結：[[mTORC1-Lysosome Compartment]] ↔ [[Autophagy]], [[mTORC1-Lysosome Compartment]] ↔ [[Mitochondrial mTORC1]]
