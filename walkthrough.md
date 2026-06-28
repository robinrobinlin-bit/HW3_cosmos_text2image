# HW3 專案驗證與測試指南 (Walkthrough)

本文件引導使用者如何逐步驗證本專案在 Python 3.12 環境下的運行狀態與功能完整性。

---

## 🛠️ 1. 環境安裝與準備

確保已在本地端正確安裝 Python，並執行以下指令建立與安裝環境：

```bash
# 1. 建立虛擬環境
python -m venv .venv

# 2. 啟動虛擬環境 (Windows PowerShell)
.venv\Scripts\activate

# 3. 安裝 requirements.txt 所列依賴套件
pip install -r requirements.txt
```

---

## 🚀 2. 啟動 Streamlit Web UI

在專案目錄下執行以下啟動指令：
```bash
streamlit run app.py
```
*   **預期行為**：終端機會輸出本地訪問網址 `Local URL: http://localhost:8501`，且預設瀏覽器會自動開啟此網頁。

---

## 🔍 3. 核心功能驗證步驟

### 3.1 驗證「模擬模式 (Simulation Mode)」
1.  **首頁加載**：網頁載入後，右側監控面板的日誌終端機會輸出 `[SYSTEM] Client initialization complete.`。
2.  **配方測試**：在右側面板的「熱門提示詞配方」中，點選「**快速排序算法**」按鈕。
3.  **預期輸出**：
    *   系統會彈出「已選擇配方！」提示。
    *   切換至對話分頁，對話框會流暢輸出快速排序法的 Python 代碼及 Markdown 解析步驟，同時右側日誌面板會紀錄 `[SUCCESS] Local response compiled successfully.`。

### 3.2 驗證「提示詞編譯器 (Prompt Lab)」
1.  點選中央分頁標籤的「**提示詞工程實驗室 (Prompt Lab)**」。
2.  在單選框中選擇「**角色設定 (Role-Play)**」。
3.  填寫扮演角色為「資深工程師」，並點擊「**編譯角色設定提示詞**」。
4.  **預期輸出**：
    *   系統顯示「角色設定提示詞編譯成功！已載入對話分頁...」的綠色成功通知。
    *   切換回「多模態對話」分頁，可看到編譯好的結構化 Prompt 已在對話框中自動發送並取得對應的角色回應。

### 3.3 驗證「多模態圖像辨識 (Multimodal)」
1.  在對話分頁中，點擊「**選擇圖像上傳進行多模態分析**」按鈕，並上傳任意 JPG 或 PNG 格式圖片。
2.  上傳成功後，介面會即時顯示該圖片的預覽縮圖。
3.  在對話框輸入「請幫我分析這張圖片的亮點與配色」，並按下送出。
4.  **預期輸出**：
    *   對話框成功顯示使用者發送的氣泡與圖片縮圖。
    *   在模擬模式或 Live 模式下，Gemini 成功依據圖像內容生成分析富文本。

---

## 📸 4. 介面截圖索引

對應 `README.md` 中所引用的預覽圖，您可以在 `assets/screenshots/` 中找到以下實際執行畫面：
1.  [dashboard.png](file:///c:/Users/user/Desktop/HW3_cosmos_text2image/assets/screenshots/dashboard.png) - 顯示 Streamlit 的多模態對話氣泡與參數控制列。
2.  [prompt_lab.png](file:///c:/Users/user/Desktop/HW3_cosmos_text2image/assets/screenshots/prompt_lab.png) - 顯示 Prompt Lab 內建的三大範本編譯表單。
3.  [architecture.png](file:///c:/Users/user/Desktop/HW3_cosmos_text2image/assets/screenshots/architecture.png) - 顯示日誌主機板與數據流管道。
