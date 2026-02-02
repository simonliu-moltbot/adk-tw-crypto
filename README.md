# Taiwan Crypto Agent (台灣加密貨幣小幫手) 🪙

A Google ADK Agent that provides real-time cryptocurrency prices from Taiwan's local exchanges: **BitoPro** and **MAX**.

這是一個基於 Google ADK 的 AI 代理，提供台灣本地交易所（BitoPro 與 MAX）的即時加密貨幣報價查詢服務。

## Features (功能)
- 📊 **Check Prices (查價)**: Query BTC, ETH, etc. in TWD.
- 💱 **Compare USDT (USDT 比價)**: Instantly compare USDT/TWD rates between BitoPro and MAX.
- 🇹🇼 **Local Focus (在地化)**: Specialized for TWD trading pairs.

## Prerequisites (前置需求)
- Docker
- Python 3.11+
- Google Cloud Project with Vertex AI API enabled (or AI Studio Key).
- `GOOGLE_API_KEY` environment variable.

## Usage (使用方法)

### 1. Setup Environment (設定環境)
Create a `.env` file in the root directory:
```bash
GOOGLE_API_KEY=your_api_key_here
```

### 2. Run with Docker (使用 Docker 執行)
```bash
make build
make run
```
Access the Web UI at `http://localhost:8000`.

### 3. Local Development (本地開發)
```bash
pip install -r requirements.txt
make dev
```
Or run the CLI:
```bash
python -m tw_crypto.main
```

## Example Queries (範例提問)
- "現在比特幣多少錢？" (How much is Bitcoin now?)
- "USDT 哪裡買比較便宜？" (Where is USDT cheaper?)
- "查一下 BitoPro 的 ETH 價格" (Check ETH price on BitoPro)

## Tech Stack
- **SDK**: Google ADK
- **Model**: Gemini 1.5 Flash
- **Data Sources**: BitoPro Public API, MAX Exchange Public API
