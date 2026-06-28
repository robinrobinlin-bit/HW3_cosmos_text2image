# 🌌 Google Gemini AI - Streamlit Interactive Multimodal Playground (Gemini App)

本專案是一個基於 **Python + Streamlit** 與 **Google Gemini API** 建立的高階多模態交互與提示詞工程（Prompt Engineering）實驗室。使用者能在此平台上實時發送多模態影像、調整隨機溫度（Temperature）等超參數、編譯結構化的提示詞範本（如思維鏈 CoT、少樣本 Few-Shot、角色設定），並監控 HTTPS 的請求流向與響應延遲。

---

## 📖 Project Overview (專案概述)
本專案專為機器學習學術研究與提示詞工程教學所設計。前端使用 Streamlit 框架，提供零配置的 Web UI，能夠以雙模式（真實 API 金鑰對話、離線仿真模擬）展示 Google Gemini 系列大語言模型的能力，並動態視覺化大模型的網路連線與 Token 耗用數據。

---

## ✨ Features (功能特點)

1.  **💬 多模態對話 (Multimodal Chat)**：
    *   整合 Streamlit 官方對話元件（`st.chat_message`, `st.chat_input`）。
    *   支援上傳本地圖片（PNG/JPG/JPEG）進行實時多模態分析與影像辨識。
2.  **🧪 提示詞工程實驗室 (Prompt Lab)**：
    *   **思維鏈 (Chain of Thought)**：設定推理指南，引導模型按步驟思考。
    *   **少樣本學習 (Few-Shot)**：提供多組 Input/Output 對照組，讓模型快速掌握輸出格式。
    *   **角色扮演 (Roleplay)**：設定領域專家特徵與說話語氣，提高生成精準度。
3.  **🎛️ 靈活模型參數調參**：
    *   支援動態選擇模型版本（`gemini-1.5-flash`, `gemini-1.5-pro` 等）。
    *   拉桿微調 Temperature、輸入 Max Output Tokens 並能配置全局 System Instruction。
4.  **🔌 雙模式連線與實時監控 (Monitor)**：
    *   **雲端 API 模式**：直連 Google Generative Language 官方 API。
    *   **離線模擬模式**：內建智能對話仿真，離線下亦能秒級回傳高亮程式碼與詳細 Markdown 響應。
    *   內建終端機日誌（Live Logs），動態輸出連線延遲、請求 Body、系統狀態與 Token 消耗量。

---

## 🛠️ Installation (安裝說明)

### 1. 建立並啟動虛擬環境 (Python >= 3.10)
```bash
# 建立虛擬環境
python -m venv .venv

# 啟動虛擬環境 (Windows)
.venv\Scripts\activate

# 啟動虛擬環境 (Linux/macOS)
source .venv/bin/activate
```

### 2. 安裝必要套件
```bash
pip install -r requirements.txt
```

---

## 🚀 Usage (使用步驟)

直接在終端機執行 Streamlit 主程式：
```bash
streamlit run app.py
```
執行後，瀏覽器會自動開啟 `http://localhost:8501`。

1.  **模擬測試**：直接在輸入框輸入問題，或點選右側的「熱門提示詞配方」（如*快速排序算法*），觀看離線仿真回應。
2.  **API 串接**：在左側控制中心開啟「切換雲端 API 模式」，並輸入您的 Google Gemini API Key 進行真實數據對話。
3.  **提示詞工程**：切換至「提示詞工程實驗室」分頁，選擇範本並點擊「編譯提示詞並載入對話」，系統會自動格式化 Prompt 並載入對話分頁送出。

---

## 📂 Project Structure (專案結構)

```
HW3_cosmos_text2image/
├── app.py                  # Streamlit 主程式 (內建多模態對話、提示詞編譯器與網絡日誌監控)
├── requirements.txt        # 專案依賴套件 (streamlit, google-generativeai, pillow)
├── README.md               # 專案英文/繁體中文說明文件（本文件）
├── whitepaper.md           # 提示詞工程與 Gemini 模型架構技術白皮書
├── walkthrough.md          # 驗證測試步驟說明文檔
├── implementation_plan.md  # 本專案的實作規劃書
├── log.md                  # 開發日誌與里程碑記錄
└── assets/                 # 靜態資源
    └── screenshots/        # 系統截圖 (包含 dashboard.png, prompt_lab.png, architecture.png)
```

---

## 📸 Screenshots (系統截圖)

| 介面功能 | 預覽圖 |
| :--- | :--- |
| **Gemini 多模態對話面板 (Live Chat)** | ![Gemini Chat](assets/screenshots/dashboard.png) |
| **提示詞工程實驗室 (Prompt Lab)** | ![Prompt Lab Builder](assets/screenshots/prompt_lab.png) |
| **系統監控與 API 數據管道 (Inference Monitor)** | ![Inference Monitor](assets/screenshots/architecture.png) |

---

## 🔮 Future Work (未來展望)

*   **⚡ Streamlit 串流輸出 (Streaming Response)**：串接 API 的 `generate_content_stream` 方法，在線上模式下提供打字機般的實時串流回應。
*   **📂 多檔案多模態分析**：新增對 PDF、CSV、音訊與視訊的多檔案上傳支援，利用 Gemini 1.5 巨大的 1M+ Context Window 進行超長文本檢索。
*   **🤖 歷史紀錄持久化**：串接 SQLite 或 Streamlit Session State，支援將歷史聊天紀錄匯出為 Markdown、JSON 格式或儲存至本地數據庫。
*   **🧬 提示詞最佳化評估 (Evaluator)**：建立 Prompt A/B 測試模組，實時評估不同溫度與系統提示下生成結果的品質與穩定度。
