# 🔍 Monitor Supply Chain

[English Version](#english-version) | [中文版](#中文版)

---

## English Version

Supply chain ransomware monitoring tool — automatically compares your supplier list against the latest ransomware victim data and sends real-time alerts.

### 📋 Overview

This project retrieves the latest ransomware incident data via the [RansomLook API](https://www.ransomlook.io/) and performs **Fuzzy Matching** against a custom supplier list. If it detects that a supplier may have suffered a ransomware attack, it instantly generates an alert report.

It is suitable for enterprise security teams to conduct continuous threat monitoring of their supply chains.

### ✨ Features

- **Automated Monitoring**: Fetches recent ransomware incidents from the RansomLook API.
- **Fuzzy Matching**: Uses [TheFuzz](https://github.com/seatgeek/thefuzz) to perform fuzzy matching of supplier names, tolerating spelling variations.
- **Multi-language Support**: Supplier lists support multi-language names including English, Chinese, etc.
- **Alert Output**: Outputs matching results to the terminal and automatically saves alert logs to the `alert/` directory.
- **Multiple Supplier Lists**: Supports managing multiple supplier lists to monitor different supply chains separately.

### 🏗️ Architecture

```text
monitor-supply-chain/
├── monitor.py          # Core monitoring logic
├── main.py             # Entry point (for development)
├── supplier/           # Supplier list directory (not tracked by version control)
│   └── *.txt           # Each file represents a group of monitored targets
├── alert/              # Alert output directory (not tracked by version control)
│   └── alert_YYYY-MM-DD_<name>.txt
├── pyproject.toml      # Project configuration and dependencies
└── .python-version     # Python version setting
```

### 🚀 Quick Start

#### Prerequisites

- Python >= 3.12
- [uv](https://docs.astral.sh/uv/) package manager (recommended)

#### Installation

```bash
# Install dependencies using uv
uv sync
```

#### Creating Supplier Lists

Create a text file in the `supplier/` directory, with one supplier name per line:

```bash
mkdir -p supplier
```

```text
# supplier/my-suppliers.txt
# Supports English and Chinese names, one per line
taiwan
taiwanese
taipei
```

> Lines starting with `#` will be treated as comments and ignored.

#### Running the Monitor

```bash
uv run python monitor.py supplier/my-suppliers.txt
```

#### Example Output

When a matched supplier is detected:

```text
Loading suppliers from 'supplier/my-suppliers.txt'...
Monitoring 3 suppliers.
Fetching recent ransomware incidents...
Retrieved 150 recent incidents.
Checking for compromised suppliers...

!!! ALERT: THE FOLLOWING SUPPLIERS HAVE BEEN COMPROMISED !!!
============================================================
Supplier:   taiwan
Ransomware: LockBit
Discovered: 2026-05-01
Post Title: Taiwan data leak
Details:    ...
------------------------------------------------------------

[+] Alert log successfully saved to: alert/alert_2026-05-04_my-suppliers.txt
```

### ⚙️ Technical Details

#### Fuzzy Matching Mechanism

Uses `thefuzz`'s `partial_ratio` for substring fuzzy matching, with the threshold set to **85** (out of 100). This maintains sufficient detection sensitivity while reducing false positives.

#### API Data Source

- **Endpoint**: `https://www.ransomlook.io/api/recent`
- **Content**: Victim information recently published by ransomware groups
- **Fields**: `post_title`, `description`, `group_name`, `discovered`, etc.

### 📦 Dependencies

| Package | Purpose |
|------|------|
| `requests` | HTTP requests to call RansomLook API |
| `thefuzz` | Fuzzy string matching algorithm |
| `python-Levenshtein` | Accelerates Levenshtein distance calculation |

### 📄 License

MIT

---

## 中文版

供應鏈勒索軟體監控工具 — 自動比對供應商清單與最新勒索軟體受害者資料，即時發出告警。

### 📋 概述

本專案透過 [RansomLook API](https://www.ransomlook.io/) 取得最新的勒索軟體攻擊事件資料，並與自定義的供應商名單進行**模糊比對（Fuzzy Matching）**，若偵測到供應商可能遭受勒索軟體攻擊，將即時產生告警報告。

適用於企業資安團隊對供應鏈進行持續性威脅監控。

### ✨ 功能特色

- **自動化監控**：從 RansomLook API 擷取近期勒索軟體事件
- **模糊比對**：使用 [TheFuzz](https://github.com/seatgeek/thefuzz) 進行供應商名稱的模糊匹配，容忍拼字差異
- **多語言支援**：供應商名單支援中文、英文等多語言名稱
- **告警輸出**：匹配結果輸出至終端，並自動儲存告警記錄至 `alert/` 目錄
- **多供應商清單**：支援管理多份供應商清單，分別監控不同供應鏈

### 🏗️ 架構

```text
monitor-supply-chain/
├── monitor.py          # 核心監控邏輯
├── main.py             # 入口點（開發用）
├── supplier/           # 供應商名單目錄（不納入版控）
│   └── *.txt           # 每個檔案代表一組監控對象
├── alert/              # 告警輸出目錄（不納入版控）
│   └── alert_YYYY-MM-DD_<name>.txt
├── pyproject.toml      # 專案設定與依賴
└── .python-version     # Python 版本設定
```

### 🚀 快速開始

#### 環境需求

- Python >= 3.12
- [uv](https://docs.astral.sh/uv/) 套件管理工具（建議）

#### 安裝

```bash
# 使用 uv 安裝依賴
uv sync
```

#### 建立供應商清單

在 `supplier/` 目錄下建立文字檔案，每行一個供應商名稱：

```bash
mkdir -p supplier
```

```text
# supplier/my-suppliers.txt
# 支援中英文名稱，每行一個
taiwan
taiwanese
taipei
```

> 以 `#` 開頭的行會被視為註解並忽略。

#### 執行監控

```bash
uv run python monitor.py supplier/my-suppliers.txt
```

#### 輸出範例

當偵測到匹配的供應商時：

```text
Loading suppliers from 'supplier/my-suppliers.txt'...
Monitoring 3 suppliers.
Fetching recent ransomware incidents...
Retrieved 150 recent incidents.
Checking for compromised suppliers...

!!! ALERT: THE FOLLOWING SUPPLIERS HAVE BEEN COMPROMISED !!!
============================================================
Supplier:   taiwan
Ransomware: LockBit
Discovered: 2026-05-01
Post Title: Taiwan data leak
Details:    ...
------------------------------------------------------------

[+] Alert log successfully saved to: alert/alert_2026-05-04_my-suppliers.txt
```

### ⚙️ 技術細節

#### 模糊比對機制

使用 `thefuzz` 的 `partial_ratio` 進行子字串模糊匹配，閾值設為 **85 分**（滿分 100），在減少誤報的同時保持足夠的偵測敏感度。

#### API 資料來源

- **端點**：`https://www.ransomlook.io/api/recent`
- **內容**：近期勒索軟體組織公佈的受害者資訊
- **欄位**：`post_title`、`description`、`group_name`、`discovered` 等

### 📦 依賴套件

| 套件 | 用途 |
|------|------|
| `requests` | HTTP 請求，呼叫 RansomLook API |
| `thefuzz` | 模糊字串比對演算法 |
| `python-Levenshtein` | 加速 Levenshtein 距離運算 |

### 📄 License

MIT
