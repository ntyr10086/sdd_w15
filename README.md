# AI 讀書卡片產生器（老師參考版）

貼上一段課堂筆記、選擇難度，系統請 Groq 產生 3 張「問題／答案」複習卡片。

## 執行

1. `pip install -r requirements.txt`
2. 複製 `.env.example` 成 `.env`，填入自己的 Groq key
3. `python app.py`（沒有 key：`python app.py --fake`）

## 測試

`python -m pytest -q`（不需要 key）

## 分層

| 檔案 | 職責 |
|---|---|
| config.py | 設定 |
| ai_client.py | AI 呼叫（真的 Groq 與假的 AI） |
| service.py | 應用邏輯 |
| app.py | 介面 |

## 分工表

## 分工表

| 成員編號 | 姓名 | 學號 | GitHub 帳號 | 負責內容 |
|---|---|---|---|---|
| 0A（組長） | 請填 | 請填 | ntyr10086 | 建立 repo、保護規則、CI；修改 app.py；新增難度「困難」；測試 test_0A.py |
| 0B | 請填 | 請填 | 請填 | 修改 service.py；新增難度「挑戰」並解決衝突；測試 test_0B.py |
| 0C | 請填 | 請填 | 請填 | 修改 tools/build_site.py；新增難度「入門」並解決衝突；測試 test_0C.py |