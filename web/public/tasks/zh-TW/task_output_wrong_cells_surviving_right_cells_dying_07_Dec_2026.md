---
title: "老化中的細胞命運路由：錯誤的細胞存活 vs 正確的細胞死亡"
description: 任務輸出，將老化重新框定為細胞命運的三類路由錯誤（假性存活、假性死亡、錯誤的死亡模式），並納入 2024–2026 年關於 SCAPs、衰老溶解臨床試驗結果、小鼠中壞死性凋亡與鐵死亡抑制、年齡相關胞噬作用下降，以及部分重編程的更新。
created: 2026-12-07
updated: 2026-12-07
tags: [task-output, aging, cell-death, senescence, apoptosis, necrosis, inflammation, senolytics, inflammaging, efferocytosis]
source: src/notes/cell-death/, src/notes/senescence/, src/notes/hormesis/
---

# 老化中的細胞命運路由：錯誤的細胞存活 vs 正確的細胞死亡

編譯於 07_Dec_2026。種子框架來自 07_Dec_2026 的知識庫對話：

> 老化某種程度上是「錯誤的細胞存活」（衰老、癌前）與「正確的細胞死亡」（有絲分裂後實質細胞，伴隨溶裂性發炎）的問題。

本輸出將該句擴展為可檢驗的路由模型，對照知識庫追溯，並以 2024–2026 年文獻與試驗結果更新。

## 摘要

該框架作為 **必要但非充分** 的描述成立。當代文獻帶來三項修正：

1. **有三種錯誤，不是兩種。** 除假性存活與假性死亡外，主要的年齡相關危害常是「正確死亡的錯誤模式」：本應安靜死亡的細胞改以溶裂方式死亡（necroptosis、pyroptosis、ferroptosis、parthanatos），釋放 [[Damage-Associated Molecular Patterns|DAMPs]]。模式是與細胞身分可分離的軸線。
2. **清除是第四個軸。** 即使死亡正確且安靜，當 [[Efferocytosis|胞噬作用]] 失敗時仍會轉為發炎性；而胞噬能力隨年齡下降（MerTK 被切割、TIM-4 喪失、Klf4 與 Drp1 下降）。「移除細胞」與「處置細胞」是不同功能。
3. **每個錯誤類別都帶有相反風險，且依細胞類型而有不同期望方向。** 清除 [[Senescent Cells|衰老細胞]] 是可取的；清除癌前 [[Oncogene-Induced Senescence|OIS]] 細胞卻可能提高癌症風險；抑制 necroptosis 可能損害抗病毒防禦；增強胞噬作用可能促進既有腫瘤生長。因此「調控凋亡與壞死」的單一介入並不構成明確定義。

在檢索到的 2024–2026 年來源中，最直接的證據來自齧齒動物中的 **假性存活／衰老** 與 **錯誤模式／necroptosis-ferroptosis** 錯誤類別；人體方面有 D+Q 於纖維化 MASH 的一項陽性試驗，以及 [[Fisetin|非瑟酮]] 的一項陰性試驗。部分重編程已進入臨床階段（ER-100，第一期安全性），其目標明確指向 [[Rejuvenation|回春]]，但並非細胞死亡介入。

## 錯誤類別

| 錯誤 | 定義 | 細胞示例 | 期望的修正 | 過度修正的風險 |
|---|---|---|---|---|
| **I. 假性存活** | 受損、停滯或危險的細胞持續存在 | [[Senescent Cells\|衰老細胞]]、癌前/OIS、自體反應性淋巴細胞、[[Senescent CD8+ T Cells\|衰老 CD8 T 細胞]] | 誘導 [[Apoptosis\|凋亡]] 或免疫介導的殺傷 | 喪失腫瘤抑制、傷口癒合細胞、發育期衰老細胞 |
| **II. 假性死亡** | 必要且不可替代的細胞死亡 | [[Cardiomyocytes\|心肌細胞]]、[[Dopaminergic Neurons\|多巴胺能神經元]]、足細胞、胰島 β 細胞、幹／前驅細胞池 | 促進存活、修復、粒線體救援 | 受損細胞累積、癌症 |
| **III. 錯誤模式** | 正確的細胞以溶裂、釋放 DAMP 的路徑死亡 | [[Necroptosis]]、[[Pyroptosis]]、[[Ferroptosis]]、[[Parthanatos]] 於肝、腎、腦、脂肪 | 轉向安靜的凋亡，或阻斷溶裂執行者 | 損害宿主防禦、阻斷腫瘤抑制性死亡 |
| **IV. 清除失敗** | 死亡正確，但未處置 | 凋亡細胞 → [[Secondary Necrosis\|繼發性壞死]]；逃避免疫清除的衰老細胞 | 恢復 [[Efferocytosis\|胞噬作用]] 與 [[Immune Surveillance\|免疫監視]] | 增強腫瘤抗原／促腫瘤巨噬細胞的清除 |

**可檢驗的核心預測：** 壽命／健康壽命增益應隨四類錯誤修正的「乘積」而非任一單項縮放。目前小鼠資料與加成性單軸效應一致；尚未檢驗乘積。

## 知識庫基線

- 框架與細胞死亡分類：[[Apoptosis|凋亡]]、[[Necroptosis]]、[[Pyroptosis]]、[[Ferroptosis]]、[[Parthanatos]]、[[Necrosis|壞死]]、[[Secondary Necrosis|繼發性壞死]]、[[PANoptosis]]、[[Regulated Cell Death|受調控細胞死亡]]
- 存活側：[[Senescence|衰老]]、[[SASP]]、[[Senescent Cells|衰老細胞]]、[[Senescent cell anti-apoptotic pathways|SCAPs]]、[[Senolytic Therapy|衰老溶解療法]]、[[Senomorphic Therapy|衰老修飾療法]]、[[Oncogene-Induced Senescence|OIS]]、[[Stem Cell Exhaustion|幹細胞耗竭]]
- 清除側：[[Efferocytosis|胞噬作用]]、[[Inflammaging|發炎老化]]、[[Chronic Inflammation|慢性發炎]]、[[Senescent CD8+ T Cells|衰老 CD8+ T 細胞]]
- 反作用力：[[Hormesis|激效性]]、[[Mitohormesis|粒線體激效]]、[[Autophagy|自噬]]、[[Mitophagy|粒線體自噬]]
- 老化框架：[[Aging|老化]]、[[Hallmarks of Aging|老化特徵]]、[[Healthspan|健康壽命]]
- 先前任務輸出：`task_output_cell_death_quadrants_controlled_inflammatory_lens_04_SEP_2026.md`、`task_output_senescence_organ_dysfunction_scenarios_21_Sep_2026.md`、`task_output_sex_dimorphic_cell_death_05_Sep_2026.md`

知識庫已在兩處陳述此核心不對稱性：[[Apoptosis|凋亡]] 被定義為「不誘導發炎的移除」，而 [[Senolytic Therapy|衰老溶解療法]] 被定義為「使抗凋亡存活路徑失效」，讓已預備的衰老細胞跨越凋亡閾值。因此雙錯誤框架是既有知識庫內容的綜合，而非新機制。

## 假性存活：衰老細胞

### 存活機制

衰老細胞已預備好凋亡（[[BAX]]／[[BAK]] 活性升高、促凋亡 SASP），卻由冗餘的 [[Senescent cell anti-apoptotic pathways|SCAPs]] 維持存活：[[Bcl-2]]／[[Bcl-xL]]／[[Bcl-w]]、[[PI3K]]／[[Akt]]、[[p53]]／p21（p21 抑制 [[Caspase-3]]）、ephrin／dependence receptor／[[Src]]、HSP90、[[HIF-1α]]。由於網絡冗餘且依刺激而異，單一藥物的 [[Senolytics|衰老溶解劑]] 涵蓋範圍狹窄。

### 2024–2026 年更新

- **SCAP 圖譜擴展。** Olascoaga 等人，*FEBS Journal* 2025（[doi:10.1111/febs.17402](https://febs.onlinelibrary.wiley.com/doi/10.1111/febs.17402)）從轉錄體特徵與共表現網絡辨識出約 120 個 SCAP 候選基因，提名 AURKA、[[EGFR]]、[[IRS1]]、[[SMAD4]] 與 [[KRAS]] 為新的存活節點，並以網路藥理學提出超過 600 個候選衰老溶解分子。該工作的關鍵限定是：SCAP 網絡拓撲具組織特異性並隨年齡重塑，因此可預測衰老溶解敏感性並非與細胞類型無關的性質。
- **免疫逃逸是第二層存活機制。** 衰老成纖維細胞表現 [[HLA-E]]，與 NK 及分化 [[CD8 T cells|CD8 T 細胞]] 上的 [[NKG2A]] 結合以抑制殺傷（[Nat Commun 2019](https://www.nature.com/articles/s41467-019-10335-5)）。部分 p16 陽性衰老細胞表現 [[PD-L1]]，而 [[PD-1]] 阻斷可改善小鼠中的清除（[npj Aging 2023](https://www.nature.com/articles/s41514-023-00105-5)）。[[Senescent CD8+ T Cells|衰老 CD8 T 效應記憶細胞]] 本身功能受損，並在老化與疾病中增多（[Turano 等人，bioRxiv 2025](https://www.biorxiv.org/content/10.64898/2025.12.16.694716v1.full.pdf)），因此細胞毒性效應群體與衰老標的群體都隨年齡下降。

### 人體試驗現況（截至 2026 年底）

| 藥物 | 設計 | 結果 | 等級 |
|---|---|---|---|
| [[Dasatinib]] + [[Quercetin]] | 安慰劑對照，纖維化 MASH，n=31 | 達到主要肝切片終點：[[Fibrosis\|纖維化]] 改善 47% vs 7%；D+Q 組不良反應較多 | 第一級（單一、小型） |
| [[Fisetin]] | 安慰劑對照，[[Osteoarthritis\|膝骨關節炎]]，n=75 | 主要結果未報告與安慰劑的差異 | 第一級（陰性） |
| [[Fisetin]] | AFFIRM（NCT03430037）與 AFFIRM-LITE（NCT03675724），虛弱／高齡成人 | 自 2018 年持續進行；尚無結果；預計 2027 | 待定 |
| D+Q / [[Fisetin]] | St. Jude 兒童癌症存活者，n=120（NCT04733534），步行速度 + 血液衰老標記 | 主要完成日期預計 2026 年 12 月 | 待定 |
| Foselutoclax（UBX1325，BCL-xL，玻璃體內注射） | 糖尿病黃斑水腫，n=52 | 試驗追蹤來源報告健康結果相較對照組無優勢 | 第一級（陰性／不明確） |
| [[Navitoclax]] | 血液與老年醫學試驗 | 具標的接合；血小板減少限制長期使用 | 第一級（安全性受限） |

*註：上表試驗結果來自 07_Dec_2026 存取的次級試驗追蹤摘要；本次工作階段未核對原始發表，引用前應先查證。*

**解讀：** 人體證據支持 *標的接合* 與一項疾病特異性的陽性主要終點，而非已測得的 [[Healthspan|健康壽命]] 或 [[Lifespan|壽命]] 效應。尚無人類試驗測量壽命，短期內也無法做到。動物證據（fisetin 延長老年小鼠中位與最大壽命，Yousefzadeh 等人 2018）仍屬第三級。

### 腫瘤抑制的權衡

OIS 是腫瘤進展的屏障，而 OIS 細胞對衰老溶解敏感。清除它們可能移除該屏障（`src/notes/senescence/Oncogene-Induced Senescence.md`）。因此任何廣泛的衰老溶解策略都必須論證組織與細胞類型的選擇性，而不只是效力。

## 假性存活：癌前與免疫細胞

- **癌前細胞** 是死亡對其有利的群體，但理想的死亡常是 *免疫原性* 而非安靜的：[[Calreticulin]] 外露、[[ATP]] 與 [[HMGB1]] 釋放、第一型 [[Interferon|干擾素]]。這是 [[Immunogenic Cell Death|免疫原性細胞死亡]] 的邏輯，也是蒽環類、oxaliplatin 與放射治療誘導抗腫瘤免疫的基礎；它與溶裂性發炎錯誤類別中的一般抗發炎偏好相互張力。
- **自體反應性與耗竭型免疫細胞** 隨 [[Thymic Involution|胸腺退化]] 與反覆抗原暴露而累積。衰老 CD8 T 細胞削弱對基質衰老細胞的清除，形成假性存活與清除失敗之間的正向回饋。

## 假性死亡：有絲分裂後實質細胞

### 機制

有絲分裂後細胞無法依損失比例分裂替代，因此單一死亡事件即為永久。神經元在 [[DNA Damage|DNA 損傷]] 下從 G0 重新進入 [[Cell Cycle|細胞週期]]；以 DNA 含量與 [[CYCLIN B1|cyclin B1]] 測量，皮質神經元約 11.5%、[[Alzheimer's Disease|阿茲海默症]] 中約 20%（[Life 2021 回顧](https://pmc.ncbi.nlm.nih.gov/articles/PMC7998276/)），而此重新進入使它們更易發生凋亡。心肌細胞與足細胞同樣大規模不可再生。

### 介入邏輯

- 在急性損傷中抑制溶裂與 PARP/AIF 軸（[[Parthanatos]]）；在齧齒動物缺血模型中，雌性細胞偏好依賴 caspase 的凋亡，雄性細胞則偏好依賴 PARP-1/AIF 的壞死，因此應依性別分層選擇模式（見 `task_output_sex_dimorphic_cell_death_05_Sep_2026.md`）。
- 恢復品質管制（[[Mitophagy|粒線體自噬]]）與 [[NAD+]] 可用性。
- 回春表觀基因體：Life Biosciences 的 ER-100（AAV2-OSK，玻璃體內注射）於 2026 年 1 月取得美國 FDA 的 IND 許可，於 09_Jun_2026 對首位病患給藥（NCT07290244），並在 2026 年 10 月報告首批第一期資料，描述為安全性與早期功能訊號（[新聞摘要](https://grandpasai.com/research/age-reversal/category/01-epigenetic-reprogramming.html)）。這僅是第一期安全性資料（安全性為第一級；無療效資料）。它也是目前處於臨床階段、明確以回春為目標的主要方法，且並非細胞死亡介入：其理論基礎是恢復表觀遺傳資訊，而非改變死亡路由。

### 注意事項

防止受損的有絲分裂後細胞死亡，可能使它們轉為發炎性或衰老樣狀態，而非恢復功能。期望終點是功能恢復，而非僅是存活；存活標記（例如 [[Annexin V]]−）可以在未達成功能恢復時出現。

## 錯誤模式：溶裂性發炎

### Necroptosis

Mohammed 等人，*GeroScience* 2025（Sathyaseelan／Richardson 團隊）報告，老年 `Mlkl−/−` 或 `Ripk3−/−` 小鼠血漿 [[TNFα]] 與 [[IL-6]] 較低，且短期 [[Necrostatin-1s]] 可降低老年小鼠肝臟的 necroptosis 標記、M1 [[Macrophages|巨噬細胞]] 標記、纖維化與衰老標記（[Semantic Scholar 紀錄](https://www.semanticscholar.org/paper/d229a9659f49f8e3c1126aee6ad95f237c875e05)）。提出的機制是一個循環：necroptotic DAMPs 誘導衰老，SASP 因子則在鄰近細胞誘導 necroptosis。同一論文評估壽命；本次工作階段未從摘要片段核實壽命結果，不應假定為陽性。等級：第三級。

### Ferroptosis

Fang 等人，*Advanced Science* 2025（[PMC12165029](https://pmc.ncbi.nlm.nih.gov/articles/PMC12165029/)）報告，[[Ferrostatin-1]] 與 [[Liproxstatin-1]] 可減輕化學性與複製性誘導的衰老，且 ferrostatin-1 延長 [[C. elegans]] 壽命，並改善早衰與自然老年小鼠的運動功能、組織完整性與認知，六個月治療後無不良反應。作者部分歸因於 [[GPX4]] 上調。在所檢索的來源中，這是 2025 年最直接的哺乳動物健康壽命介入測試。等級：第三級（哺乳動物）、第四級（*C. elegans*）。注意事項：ferroptosis 也具有腫瘤抑制與免疫監視功能，因此慢性抑制在易患癌組織中的安全性仍未被檢驗。

### Pyroptosis 與 parthanatos

兩者皆釋放 [[IL-1β]]／[[IL-18]] 與 DNA 片段，驅動 [[NLRP3]] 與 [[cGAS-STING Pathway]]。[[Estrogen|雌二醇]] 在雌性中抑制 NLRP3–pyroptosis 軸，而 [[Gasdermin D]] 執行者分數在創傷後可能偏向雌性，因此必須分開測量啟動與執行（`src/notes/cell-death/Pyroptosis.md`）。

## 清除失敗

- 老年 [[Macrophages|巨噬細胞]] 的胞噬作用降低：MerTK 被 [[ADAM17]] 切割、TIM-4 經 [[p38 MAPK]] 下調，[[Klf4]] 與 [[DRP1|Drp1]] 活性下降（[Aging Cell 2025，Liu 等人](https://onlinelibrary.wiley.com/doi/full/10.1111/acel.14467)；[Mol Cancer 2025](https://link.springer.com/article/10.1186/s12943-025-02484-7)；[MedComm 2025](https://onlinelibrary.wiley.com/doi/full/10.1002/mco2.70546)）。
- 後果：凋亡細胞進展為 [[Secondary Necrosis|繼發性壞死]]，因此 *同一種* 死亡隨年齡轉為促發炎。這是「促發炎／抗發炎」標籤屬於環境性質、而非僅屬路徑性質的機制原因。
- 衰老細胞上調 [[CD47]] 等「不要吃我」訊號並逃避免疫殺傷，將假性存活與清除失敗耦合。
- 權衡：胞噬作用在腫瘤生物學中被描述為「雙面門神」，因為腫瘤相關巨噬細胞可利用它支持腫瘤生長並抑制抗腫瘤免疫。

## 激效性與全面抑制的代價

激效性介入（[[Exercise|運動]]、[[Caloric Restriction|熱量限制]]、[[Phytochemicals|植物化學物質]]）似乎部分透過短暫的低量 ROS、[[Autophagy|自噬]] 與亞致死壓力訊息起作用（[[Hormesis|激效性]]、[[Mitohormesis|粒線體激效]]、[[Exercise Hormesis|運動激效]]）。全面阻斷 caspase、necroptosis 或 ferroptosis 可能削弱這些適應性益處，這與[[Antioxidant|抗氧化劑]]悖論的邏輯相同：過量抗氧化劑抑制粒線體激效。任何路由介入都需要劑量與工作週期設計，而非持續最大抑制。間歇性給藥已是衰老溶解劑的臨床慣例。

## 路由矩陣

| 細胞群體 | 錯誤 | 期望方向 | 候選槓桿 | 等級 |
|---|---|---|---|---|
| 衰老基質細胞 | I | ↑ 凋亡 | D+Q、fisetin、navitoclax、[[Bcl-xL]] PROTACs | 第一級部分（MASH），其餘第三級 |
| 癌前 / OIS | I | ↑ 免疫原性死亡 | 誘導 ICD 的化療、溶瘤病毒 | 腫瘤學第一級 |
| 衰老 CD8 T 細胞 | I | ↑ 凋亡 | D+Q、PD-1 阻斷 | 第三級 |
| 有絲分裂後神經元 | II | ↓ 死亡 | Caspase/PARP 抑制劑（依性別）、粒線體自噬支持、OSK 重編程 | 第三級；第一級進行中（ER-100 安全性） |
| 心肌細胞、足細胞、β 細胞 | II | ↓ 死亡 | necroptosis/ferroptosis 抑制、粒線體保護 | 第三級 |
| 肝細胞（老年肝） | III | ↓ necroptosis | Nec-1s、RIPK3/MLKL 抑制 | 第三級 |
| 老年腎、腦 | III | ↓ ferroptosis | Fer-1、Lip-1、GPX4 支持 | 第三級 |
| 老年組織中的凋亡細胞 | IV | ↑ 胞噬作用 | MerTK 穩定、抗 ADAM17、TIM-4 支持 | 第三級/第四級 |
| 腫瘤細胞 | I | ↑ 死亡 | ferroptosis 誘導、ICD | 腫瘤學第一級 |

## 限制模型的衝突

1. **腫瘤抑制 vs 衰老溶解。** OIS 清除移除了屏障。
2. **宿主防禦 vs 抗 necroptosis。** Necroptosis 演化為殺死受感染細胞；慢性抑制可能提高病毒風險。
3. **抗發炎 vs 免疫原性治療。** 癌症治療常需要與神經退化治療相反的方向。
4. **胞噬作用 vs 腫瘤生長。** 增強清除可能有利於既有腫瘤。
5. **激效益處 vs 全面抑制。**
6. **性別二型性。** 同一損傷模型中雌性偏向凋亡、雄性偏向 PARP/AIF 壞死，因此固定模式將產生不均衡的效果。
7. **時機。** 發育性與傷口癒合性衰老有益；依 `src/notes/senescence/Senolytics.md`，生命早期的持續清除在雌性小鼠中反而有害（Guo 等人 2023）。

## 相較先前任務輸出的變化

- SCAPs 現被理解為更大、具組織特異性且隨年齡重塑的網絡，而非簡短的 BCL-2 清單。
- 人體衰老溶解資料現包含一項陽性安慰劑對照主要終點（MASH）與一項陰性試驗（fisetin、膝骨關節炎）；先前的任務輸出僅能引用標記層級證據。
- Necroptosis 與 ferroptosis 抑制已從關聯性推進到小鼠中的遺傳／藥理因果，涵蓋發炎與健康壽命。
- 胞噬作用下降現已成為年齡相關免疫極性轉變的機制性、受體層級解釋。
- [[Partial Reprogramming|部分重編程]] 已進入第一期，因此回春現為臨床階段問題，但仍無療效資料。

## 可檢驗的預測

1. 若各軸為乘法關係，將衰老溶解劑與 necroptosis 抑制劑及胞噬作用增強劑合併，應產生大於單軸效應之和的健康壽命效果。目前資料僅支持加成性推論。
2. 模式選擇性介入（[[MLKL]]、[[Gasdermin D|GSDMD]]、[[GPX4]]）應降低發炎老化標記而不減少衰老細胞負擔；衰老溶解劑則應減少負擔，但若未同時恢復清除，細胞激素濃度不會完全正常化。
3. 若表觀遺傳資訊流失是主要驅動因素，短暫 OSK 應在不直接針對死亡路由的情況下減少路由錯誤。若死亡路由是主要驅動因素，OSK 應在溶裂負擔高的組織中失敗。
4. 組織特異性 SCAP 圖譜應比細胞來源更能預測衰老溶解敏感性。此可用配對的離體衰老培養直接檢驗。
5. 依性別分層的終點應顯示：在同一疾病中，caspase 導向療法有利於雌性，PARP/necroptosis 導向療法有利於雄性。

## 開放問題

- 人類的衰老細胞清除是否改變任何硬性功能終點？St. Jude 與 AFFIRM 的結果（2026–2027）是下一批檢驗。
- Necroptosis–衰老循環在人類中是否具因果性，或僅為小鼠肝臟特異性放大？
- 慢性 ferroptosis 抑制是否增加老年哺乳動物的癌症或感染風險？六個月小鼠安全性資料涵蓋暴露與體重，但不包含癌症監視終點。
- 能否在組織限制或間歇性條件下增強胞噬作用而不促進腫瘤生長？
- 「錯誤模式」錯誤應以阻斷執行者治療，或以預防決定模式的上游粒線體／溶酶體功能障礙治療？
- 激效性與路由介入是相加還是相互干擾？
- 性別特異的模式分工在人類是否成立？目前尚無依性別分層的細胞死亡試驗。

## 證據等級

| 主張 | 等級 | 依據 |
|---|---|---|
| 衰老細胞透過 SCAPs 抵抗凋亡並隨年齡累積 | 第三級 | 齧齒動物與人體組織觀察、離體資料的收斂 |
| 衰老溶解劑延長小鼠健康壽命 | 第三級 | 多項齧齒動物研究 |
| D+Q 改善 MASH 纖維化 | 第一級 | 一項小型安慰劑對照試驗（2026） |
| Fisetin 在人類清除衰老細胞 | 第一級（陰性） | 膝骨關節炎陰性試驗；AFFIRM 待定 |
| Necroptosis 驅動老年肝臟發炎 | 第三級 | Mohammed 等人 2025 |
| Ferroptosis 抑制延長健康壽命 | 第三級/第四級 | Fang 等人 2025 |
| 胞噬作用隨年齡下降 | 第三級 | 人類與小鼠巨噬細胞資料、2025 年回顧 |
| 部分重編程在人類具安全性 | 第一級（早期） | ER-100 第一期；僅安全性框架 |
| 部分重編程可逆轉人類老化 | 第五級 | 無療效資料 |

## 參考文獻

- Olascoaga et al. (2025) *FEBS J*. Transcriptomic signatures and network-based methods uncover new SCAPs and senolytics. https://doi.org/10.1111/febs.17402
- Fang et al. (2025) *Adv Sci*. Inhibition of ferroptosis delays aging and extends healthspan across multiple species. https://pmc.ncbi.nlm.nih.gov/articles/PMC12165029/
- Mohammed et al. (2025) *GeroScience*. Impact of Mlkl or Ripk3 deletion on age-associated liver inflammation, metabolic health, and lifespan. https://www.semanticscholar.org/paper/d229a9659f49f8e3c1126aee6ad95f237c875e05
- Liu et al. (2025) *Aging Cell*. Efferocytosis: the Janus-faced gatekeeper of aging and tumor fate. https://doi.org/10.1111/acel.14467
- Efferocytosis in disease therapy (2025) *Mol Cancer*. https://doi.org/10.1186/s12943-025-02484-7
- Efferocytosis in Health and Disease (2025) *MedComm*. https://doi.org/10.1002/mco2.70546
- Pereira et al. (2019) *Nat Commun*. Senescent cells evade immune clearance via HLA-E-mediated NK and CD8+ T cell inhibition. https://doi.org/10.1038/s41467-019-10335-5
- Senescent CD8 T effector memory cells (2025) bioRxiv. https://doi.org/10.64898/2025.12.16.694716
- Post-mitotic brain cell senescence (2021) *Life*. https://pmc.ncbi.nlm.nih.gov/articles/PMC7998276/
- Clinical trial tracking summaries, accessed 07_Dec_2026: https://thelongevityarchive.com/blog/senolytics-2026-evidence ; https://jabbitapp.com/research/senolytics-fisetin-dasatinib-quercetin-longevity-evidence-teardown.html ; https://grandpasai.com/research/age-reversal/category/01-epigenetic-reprogramming.html

## 連結摘要

- 新增實體筆記：[[Immunogenic Cell Death|免疫原性細胞死亡]]（位於 `cell-death/`）。
- 新增連結：[[Damage-Associated Molecular Patterns]]、[[Senescent CD8+ T Cells]]、[[Hallmarks of Aging]]、[[Healthspan]]、[[Lifespan]]、[[Aging]]、[[HLA-E]]、[[NKG2A]]、[[PD-L1]]、[[PD-1]]、[[CD8 T cells]]、[[Dasatinib]]、[[Quercetin]]、[[Fisetin]]、[[Osteoarthritis]]、[[Navitoclax]]、[[Fibrosis]]、[[Calreticulin]]、[[HMGB1]]、[[ATP]]、[[Interferon]]、[[Thymic Involution]]、[[DNA Damage]]、[[Cell Cycle]]、[[Alzheimer's Disease]]、[[CYCLIN B1]]、[[Annexin V]]、[[NAD+]]、[[TNFα]]、[[IL-6]]、[[Necrostatin-1s]]、[[Ferrostatin-1]]、[[Liproxstatin-1]]、[[C. elegans]]、[[GPX4]]、[[IL-1β]]、[[IL-18]]、[[Gasdermin D]]、[[Estrogen]]、[[ADAM17]]、[[p38 MAPK]]、[[Klf4]]、[[DRP1]]、[[CD47]]、[[Exercise]]、[[Caloric Restriction]]、[[Phytochemicals]]、[[Antioxidant]]、[[Partial Reprogramming]]、[[Rejuvenation]]
- 複合概念歸一化至既有母實體，而非建立新筆記：[[Ferroptosis]]（新增老化章節）、[[Efferocytosis]]（新增老化章節）、[[Senescent Cells]] + [[Immune Evasion]]（直接連結；不建立複合筆記）。
- 標準名稱修正：`Senescent CD8 T Cells` → [[Senescent CD8+ T Cells]]。
- 建議強化連結：[[Senolytic Therapy]] ↔ [[Oncogene-Induced Senescence]]（腫瘤抑制權衡）；[[Necroptosis]] ↔ [[SASP]]（雙向循環）；[[Efferocytosis]] ↔ [[Inflammaging]]（清除下降作為極性開關）；[[Ferroptosis]] ↔ [[Healthspan]]
- 注意事項：本輸出的試驗數字來自次級追蹤來源；引用前請對照 ClinicalTrials.gov 與原始發表。
