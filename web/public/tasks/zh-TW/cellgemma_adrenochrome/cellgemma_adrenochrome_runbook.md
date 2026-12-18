---
title: CellGemma × 腎上腺色素（MB/AG）協定操作手冊
description: CellGemma × 腎上腺色素（MB/AG）協定提示詞的操作手冊——每次提示僅一個擾動的限制、檔案與指令配置、固定與假設參數、改變讀出選擇的對照細胞表現發現、組合規則，以及預先註冊的否證條件。
created: 2026-12-06
updated: 2026-12-08
tags: [task-output, cellgemma, adrenochrome, methylene-blue, aminoguanidine, protocol, runbook, transcriptomics]
---

# CellGemma × 腎上腺色素（MB/AG）協定 — 操作手冊

狀態：提示詞已建置並驗證；**本次檢出中尚未執行任何模型推論**（32 GB 統一記憶體、無 CUDA——8B bf16 模型在 8k 生成 token 下於 CPU 不切實際）。生成的提示詞可直接貼入已發布的 Hugging Face Space，並由 `score` 消費輸出。

## 為何此協定不是單一提示詞

CellGemma 每次提示僅接受一個擾動：SMILES 字串，或以其 STRING 句子描述的基因敲低。它沒有藥物組合輸入——報告中的加成性先驗僅適用於組合式 CRISPR——也沒有時間軸（無脈衝、沖洗或序列狀態）。因此「此協定」被近似為冷凍對照細胞上的一組分支（藥劑 × 濃度），之後在基因集層級組合。

## 檔案

| 路徑 | 內容 |
| --- | --- |
| `scripts/analysis/cellgemma_adrenochrome.py` | 提示詞建構器、回應評分器、自我測試 |
| `src/tasks/cellgemma_adrenochrome/prompts/` | 15 則提示詞（5 種藥劑 × 0.1/1/10 µM）+ `manifest.json` |
| `src/tasks/cellgemma_adrenochrome/responses/` | （待建立）模型輸出，每個分支 10 次重複 |

## 指令

```bash
# one-time data (65 MB + 2 × 665 KB)
mkdir -p ~/.cache/cellgemma/decoders/tahoe ~/.cache/cellgemma/decoders/k562
cd ~/.cache/cellgemma
curl -LO https://huggingface.co/google/cellgemma-e4b/resolve/main/controls_sample.json
for d in tahoe k562; do
  curl -L -o decoders/$d/mean_delta_global.json \
    https://huggingface.co/google/cellgemma-e4b/resolve/main/decoders/$d/mean_delta_global.json
done

# build prompts
python3 scripts/analysis/cellgemma_adrenochrome.py emit \
  --out src/tasks/cellgemma_adrenochrome/prompts

# after saving 10 responses per arm as responses/<dataset>/<arm>/r1..r10.txt
python3 scripts/analysis/cellgemma_adrenochrome.py score \
  --repeats-dir src/tasks/cellgemma_adrenochrome/responses/tahoe
```

## 什麼是固定的，什麼是假設

由模型固定：指令前言（逐字）、章節順序、`uM` 單位、前 1,000 名 `Source:` 與 `Mean Global prediction:` 句子、T = 0.7 取樣。

本手冊的假設（記錄於 `manifest.json`）：

- 濃度 0.1 / 1 / 10 µM 是體外階梯，**並非**協定口服 mg/kg 劑量的藥物動力學轉換；
- 每則提示僅一種藥劑；組合是集合層級，而非算術相加；
- 每種藥劑僅單一快照——無持續時間、無沖洗、無重複給藥；
- 第二階段解碼器具資料集特異性；LFC 無法跨資料集比較。

## 改變讀出選擇的發現

預先註冊的 ARE/NRF2 面板大多**落在對照細胞前 1,000 名基因之外**，而那是模型唯一能看見的表現量：

| 基因 | A549 排名 | K562 排名 |
| --- | ---: | ---: |
| TXNRD1 | 146 | 929 |
| GCLC | 2,632 | 10,121 (0) |
| SLC7A11 | 2,983 | 4,602 |
| NQO1 | 3,117 | 3,805 |
| HMOX1 | 3,345 | 17,440 (0) |
| GCLM | 4,140 | 1,803 |
| SRXN1 | 19,305 (0) | 6,017 |
| SERPINE1 | 1 | 10,764 (0) |
| CXCL8 | 7,077 | 9,058 (0) |
| CCL2 | 9,381 (0) | 15,370 (0) |

後果：

1. **這些面板應讀第一階段，而非第二階段。** 依排名排序的 `+GENE / -GENE` 清單可命名 19,881 個基因中的任何一個；解碼器的重建依賴基線表現，而從零基線下調在結構上不可能（soft clamp 將其映射至 ≈0）。
2. **依讀出需求選擇細胞株，而非依便利性。** NQO1 誘導是協定的核心主張，而 A549/K562 的 NQO1 都低於句子門檻。基線 NQO1 高的類肝細胞株，是比便利細胞株更好的測試平台。
3. **在這些細胞中，面板陰性結果不具資訊性**——缺乏預測誘導，與該基因從未可見無從區分。

## 組合規則

對每個面板基因，計算 Z 篩選後有多少分支投 `up`、多少投 `down`（`score` 會在 `protocol_composition` 下印出）。在每個基因旁報告票數；不要跨藥劑加總 LFC。兩個分支一致是弱證據（共享模型假設），報告本身也指出跨篩選的一致可能反映共同誤差。

## 執行前即固定的否證條件

- 任何分支中都沒有面板基因通過 Z 篩選 → 在這些濃度下，此協定沒有轉錄假說；
- 在腎上腺色素或 MB 下，NQO1 被預測為**下調** → 與知識庫的 `NQO1 depends_on Antioxidant Response Element` 鏈矛盾；
- MB 與 AG 分支在 ARE 面板上不一致 → 它們並非作用於單一軸線。

## 未驗證

劑量、持續時間、細胞類型的一般性，以及任何對人體的效應。此協定的腎上腺色素成分在穩定衍生物（carbazochrome、AMM）中，也被 PubChem 繪製為還原型 semicarbazone／guanylhydrazone——該結構是否保留氧化還原循環能力，正是 SMILES 輸入無法告訴模型的事。
