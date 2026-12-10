---
title: RIPK1
description: "RIPK1（受體交互作用絲胺酸／蘇胺酸蛋白激酶 1）是分子量 76 kDa 的激酶與含死亡結構域蛋白質，作為核心分子開關，主導細胞在存活、凋亡與壞死性凋亡之間的命運決定。"
created: 2026-07-04
updated: 2026-12-02
tags:
  - enzyme
aliases: []
---

# RIPK1

RIPK1（受體交互作用絲胺酸／蘇胺酸蛋白激酶 1）是分子量 76 kDa 的訊號蛋白，作為細胞命運決定的主要調控者。透過其支架與激酶活性，RIPK1 決定細胞在面對發炎與感染刺激時，是要存活、進行凋亡，還是執行壞死性凋亡。

## 結構

RIPK1 由三個主要功能結構域組成。N 端激酶結構域催化絲胺酸／蘇胺酸磷酸化，是壞死性凋亡與某些凋亡情境中 RIPK1 依賴性訊號傳導所必需。中間結構域含有一個 RIP 同型交互作用基序（RHIM），可介導與其他含 RHIM 蛋白質（包括 [[RIPK3]] 與 TRIF）的同型交互作用，使訊號複合體得以形成。C 端死亡結構域（DD）則促進與含死亡結構域蛋白質（如 [[TNFR1]]、[[TRADD]]、[[FADD]]）的交互作用，將 RIPK1 拴繫在細胞質膜上的受體複合體。

## 訊號傳導途徑

RIPK1 位於由 [[TNFα]] 結合 [[TNFR1]] 所啟始的訊號級聯頂端。配體結合後，RIPK1 被招募進入複合體 I——一個膜相關的訊號平台，其中亦包含 [[TRADD]]、[[TRAF2]]、[[TRAF5]] 以及 E3 泛素連接酶 cIAP1/cIAP2。在複合體 I 中，cIAP 對 RIPK1 的泛素化促進 IKK 複合體與 TAK1 的招募，進而導致 [[NF-κB]] 活化與促存活基因的轉錄。

當 [[NF-κB]] 訊號受損、或 RIPK1 發生去泛素化時，RIPK1 自複合體 I 解離並組裝成胞質複合體 II。在複合體 IIa 中，RIPK1 作為支架招募 [[FADD]] 與 [[caspase-8]]，促進 caspase-8 的二聚化與活化。活化的 caspase-8 切割下游的執行者 caspase，造成外源性 [[apoptosis]]。若 caspase-8 活性受損——不論是透過藥理抑制、病毒抑制因子或基因剔除——RIPK1 便改與 [[RIPK3]] 透過 RHIM 介導的交互作用結盟。RIPK3 隨後磷酸化 MLKL，使其轉位至細胞質膜執行 [[necroptosis]]，一種裂解性且具免疫原性的細胞死亡形式。

RIPK1 的激酶活性是這些不同結果之間的關鍵開關。當 RIPK1 激酶活性被啟動時，會驅動壞死小體（RIPK1–RIPK3–MLKL）的形成。反之，激酶失活的 RIPK1 仍可作為支架組裝存活或凋亡複合體，凸顯其支架功能與酵素功能之間的區別。

> [!info]
> 來源：[[_document_ - FLIP the Switch Regulation of Apoptosis and Necroptosis by cFLIP|Tsuchiya et al. 2015]]
> RIPK1 是 [[Ripoptosome]] 的必要支架：當 cIAP 介導的泛素化喪失時（基因毒性壓力、Smac 模擬物、TLR3 刺激），其死亡結構域暴露並結合 [[FADD]]，成核形成 2 MDa 的 RIPK1–FADD–caspase-8–[[c-FLIP]] 複合體。Procaspase-8 同源二聚體或 caspase-8/FLIP_L 異源二聚體會切割 RIPK1 以拆解此平台（凋亡或存活）；c-FLIP_S 異源二聚體則無法如此，因此 RIPK1 磷酸化 [[RIPK3]]，細胞預設轉向 [[Necroptosis]]。RIPK3 激酶死亡突變體 D161N 或 RIPK3 抑制劑可阻斷壞死性凋亡，但會將同一平台改向凋亡，此改向又受 FLIP_L 增強——因此 RIPK1 的命運輸出同時取決於 RIPK1–RIPK3–MLKL 軸與 c-FLIP 異構型平衡。

## MAVS 關聯

RIPK1 也透過與 [[MAVS]]（粒線體抗病毒訊號蛋白）的交互作用，參與抗病毒先天免疫。在 [[Retinoic-acid-inducible protein I-like receptor|RIG-I/MDA5]] 途徑中，RIG-I 或 MDA5 偵測到病毒 RNA 後，會觸發 MAVS 在粒線體外膜上聚集。MAVS 招募 RIPK1 以及 TRAF3 與 [[TRAF6]]，以活化 [[IRF3]] 與 [[NF-κB]]，驅動第一型干擾素的產生。這使 RIPK1 位於細胞死亡調控與抗病毒訊號的交會點：在病毒感染期間，RIPK1 可能促進干擾素介導的清除——或者在病毒抑制因子使 caspase-8 失能的情況下，執行壞死性凋亡作為宿主防禦機制。此 MAVS–RIPK1 軸在流感病毒與仙台病毒等 RNA 病毒感染中尤為重要，RIPK1 缺陷會損害干擾素誘導並增加病毒易感性。

## 病理

RIPK1 的功能喪失與功能獲得突變會產生不同的疾病表型。激酶結構域中使 RIPK1 過度活化的雜合突變會導致 CRIA 症候群（抗切割 RIPK1 誘導的自體發炎症候群），這是一種嚴重的自體發炎疾病，特徵為反覆發燒、淋巴結腫大與急性期反應物升高。這些突變阻斷 caspase-8 在 Asp324 處切割 RIPK1，使 RIPK1 鎖定在活化狀態，驅動 [[NF-κB]] 過度活化與發炎細胞激素的產生。針對 RIPK1 的激酶抑制劑已針對 CRIA 症候群及其他 [[inflammation]] 驅動的疾病進入臨床開發。

在神經退化情境中，RIPK1 的活化會促進壞死性凋亡與神經發炎，參與 [[Alzheimer's Disease]]、[[Parkinson's Disease]] 與肌萎縮性脊髓側索硬化症的神經元流失。RIPK1 激酶抑制劑如 necrostatin-1 在臨床前模型中展現神經保護作用，可減少軸突變性與小膠質細胞活化。RIPK1 也介導心臟、腦與腎臟缺血再灌流損傷後的細胞死亡，壞死性凋亡在其中造成組織損傷。RIPK1 廣泛參與無菌性與病原體驅動的 [[inflammation]]，使其成為橫跨多個疾病領域的具吸引力治療標的。

> [!info] 調控全景
> 來源：[[_document_ - Regulatory complexity and therapeutic targeting of the necroptosis network|Niu et al. 2026]]
> RIPK1 的活性由相互對抗的激酶／磷酸酶與泛素寫入酶／擦除酶決定。[[DAPK|DAPK1]] 在 Ser321 處磷酸化 RIPK1 以抑制其促壞死功能；[[ROS]] 透過前饋迴路驅動 RIPK1 自身磷酸化；[[SHP1|PTPN6]] 去磷酸化 RIPK1 的酪胺酸殘基，而 [[PI3K]]/[[Akt]] 途徑抑制其激酶活性。[[TRIM21]] 泛素化 RIPK1 以促進活化，[[CYLD]] 去泛素化以准許壞死小體進入，而 [[OTULIN]]（在壞死性凋亡期間於 Tyr-56 被磷酸化）則對抗 CYLD。磷酸化與泛素化層級彼此交叉調控，因此決定存活或死亡的是整合性的修飾密碼——而非任何單一標記。在 [[ZBP1]] 驅動的壞死性凋亡中，對 RIPK1 的需求具物種差異：RIPK1 在人類細胞中是必需的橋接接頭蛋白，但在小鼠細胞中卻扮演抑制角色。

> [!info] 2014 年的工具試劑故事
> 來源：[[_document_ - Necroptosis (2014), Linkermann, Green|Linkermann & Green, NEJM 2014]]
> [[Necrostatin-1]]（Nec-1）後來被發現與先前報導的吲胺 2,3-雙加氧酶（[[IDO1]]）抑制劑相同；其與 RIPK1 激酶結構域的複合體結構已被解出（Xie et al., *Structure* 2013）。RIPK1 缺陷小鼠會於圍產期死亡，因此在激酶活性未被啟動時，RIPK1 可能扮演壞死性凋亡的*抑制者*——Nec-1 或許正是穩定此抑制狀態。Nec-1 具有非細胞死亡相關的效應（微血管直徑變化），而且**在再灌流後 30 分鐘給予時無法保護腎臟缺血再灌流損傷**，在 RIPK3 剔除有益的模型中甚至可能加速死亡；穩定的第二代抑制劑 [[Necrostatin-1s]] 則避免了 TNF 震盪的加速問題。LUBAC 組件 [[SHARPIN]] 調控 RIPK1 依賴性訊號——SHARPIN 缺失會導致 TNFR1 依賴性的增殖性皮膚炎。

> [!info] PANoptosome 組件
> 來源：[[_document_ - Identification of the PANoptosome Christgen 2020|Christgen et al. 2020]]
> RIPK1 在過度表現 pulldown 中會與 [[NLRP3]]、[[ZBP1]] 與 [[RIPK3]] 共沉澱，而自 TAK1 受抑制（[[5Z-7-oxozeaenol]] + [[LPS]] + zVAD-fmk）的巨噬細胞取得的內源性 RIPK1 pulldown 可回收 [[NLRP3]]、[[ASC]]、[[Caspase-8]] 與 [[FADD]]——這將 RIPK1 定位於 [[PANoptosome]]，與焦亡及凋亡機制並列，而非僅侷限於 [[Necroptosis|壞死小體]]。是支架功能而非必然的激酶活性，將此平台維繫在一起。

## Documents

提及此實體的文件清單

- [[_document_ - Regulatory complexity and therapeutic targeting of the necroptosis network|Niu et al. 2026 Front Immunol]]
  - DAPK1、ROS、PTPN6、PI3K/Akt、TRIM21、CYLD 與 OTULIN 對 RIPK1 的多層級調控；RIPK1 作為壞死性凋亡網路的存活／死亡整合者。
- [[_document_ - Necroptosis (2014), Linkermann, Green|Linkermann & Green 2014 NEJM — Necroptosis]]
  - Nec-1／IDO 的雙重性與已解出的 Nec-1–RIPK1 結構；圍產期 RIPK1-KO 致死性提示 RIPK1 的抑制狀態；腎臟 IRI 中再灌流後 30 分鐘給予 Nec-1 的失敗；SHARPIN/LUBAC 調控。
- [[_document_ - FLIP the Switch Regulation of Apoptosis and Necroptosis by cFLIP|Tsuchiya et al. 2015]]
  - RIPK1 作為 ripoptosome 支架；caspase-8/FLIP_L 介導的 RIPK1 切割作為拆解步驟；c-FLIP_S 依賴的壞死性凋亡改向；RIPK3-D161N 改向凋亡。
- [[_document_ - Identification of the PANoptosome Christgen 2020|Christgen et al. 2020]]
  - RIPK1 是 PANoptosome 的核心組件：它與 NLRP3/ZBP1/RIPK3 共免疫沉澱，且在 TAK1 受抑制的巨噬細胞中與 NLRP3/ASC/caspase-8/FADD 共沉澱。

## 連結

- [[MAVS]]：抗病毒訊號期間，RIPK1 被招募至粒線體上的 MAVS 聚集體，活化 IRF3 與 NF-κB 以產生第一型干擾素。
- [[Apoptosis]]：當 NF-κB 訊號受阻時，RIPK1 在複合體 IIa 中作為 FADD 與 caspase-8 的支架，驅動外源性凋亡。
- [[Necroptosis]]：當 caspase-8 被抑制時，RIPK1 的激酶活性驅動 RIPK3/MLKL 依賴性壞死性凋亡。
- [[Ripoptosome]]：RIPK1 是必要的胞質支架，其暴露的死亡結構域招募 FADD 與 caspase-8/c-FLIP DED 鏈。
- [[c-FLIP]]：Caspase-8/FLIP_L 異源二聚體切割 RIPK1 以拆解 ripoptosome；FLIP_S 異源二聚體無法如此，使壞死性凋亡得以啟動。
- [[NF-κB]]：在複合體 I 中，被泛素化的 RIPK1 招募 IKK 與 TAK1，活化典型 NF-κB 訊號並促進細胞存活。
- [[TNFα]]：TNFα 結合 TNFR1 觸發 RIPK1 的招募與訊號複合體的形成，進而決定細胞命運。
- [[TNFR1]]：RIPK1 透過其 C 端死亡結構域結合 TNFR1，啟動下游訊號級聯。
- [[Inflammation]]：RIPK1 介導的壞死性凋亡與 CRIA 症候群顯示其在無菌性及自體發炎疾病中的關鍵角色。
- [[Retinoic-acid-inducible protein I-like receptor]]：RIG-I/MDA5 感知器活化 MAVS，MAVS 招募 RIPK1 以誘導抗病毒 IFN。
- [[PANoptosome]]：RIPK1 是核心組件，自 TAK1 受抑制的巨噬細胞中與 NLRP3、ASC、caspase-8 及 FADD 一併回收。

## 連結摘要

- 新增連結：[[TRADD]], [[FADD]], [[TRAF2]], [[TRAF5]], [[TRAF6]], [[RIPK3]], [[Caspase-8]], [[MLKL]], [[IRF3]], [[IKK]], [[TAK1]], [[CRIA syndrome]], [[Necrostatin-1]], [[Alzheimer's Disease]], [[Parkinson's Disease]], [[Ischemia-reperfusion injury]]
- 建議建立的新實體註記：[[Necrosome]], [[RHIM domain]], [[TNFR1 complex I]], [[Complex IIa (RIPK1)]], [[cIAP1]], [[cIAP2]]
- 應強化的重點連結：[[RIPK1]] ↔ [[MAVS]], [[RIPK1]] ↔ [[TNFα]], [[RIPK1]] ↔ [[Necroptosis]], [[RIPK1]] ↔ [[NF-κB]]
- 來源補充（2026-09-14）：[[_document_ - Regulatory complexity and therapeutic targeting of the necroptosis network|Niu et al. 2026]] — 對抗性的磷酸化／泛素調控（DAPK1、ROS、PTPN6、PI3K/Akt、TRIM21、CYLD、OTULIN），以及 ZBP1 壞死性凋亡中具物種差異的 RIPK1 角色。新增連結：[[DAPK]], [[SHP1]], [[TRIM21]], [[OTULIN]], [[PI3K]], [[Akt]], [[ZBP1]], [[ROS]]。
- 來源補充（2026-09-14）：[[_document_ - Necroptosis (2014), Linkermann, Green|Linkermann & Green 2014]] — Nec-1 作為 IDO 抑制劑、已解出的 Nec-1–RIPK1 複合體、可能的 RIPK1 抑制狀態穩定化、再灌流後給藥時機的注意事項、SHARPIN/LUBAC 軸。新增連結：[[Necrostatin-1]], [[Necrostatin-1s]], [[IDO1]], [[SHARPIN]], [[NEMO]].
- 來源補充（2026-11-19）：[[_document_ - FLIP the Switch Regulation of Apoptosis and Necroptosis by cFLIP|Tsuchiya et al. 2015]] — RIPK1 作為 ripoptosome 支架、caspase-8/FLIP_L 切割作為拆解步驟、FLIP_S 對壞死性凋亡的改向，以及 RIPK3-D161N 改向凋亡的悖論。新增連結：[[Ripoptosome]]、[[c-FLIP]]。
- 來源補充（2026-12-02）：[[_document_ - Identification of the PANoptosome Christgen 2020|Christgen et al. 2020]] — RIPK1 作為 TAK1 缺失與感染模式中的 PANoptosome 組件。新增連結：[[PANoptosome]]、[[5Z-7-oxozeaenol]]、[[LPS]]。
