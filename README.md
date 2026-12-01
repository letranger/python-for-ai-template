# Python for AI 作品集樣板

這學期你只做一個作品：一個自己的網站。每學完一個主題，就自己在網站裡加一頁。

這份樣板只有首頁，而且首頁是空的。其他都由你完成。

## 前三週要做的事

### 第 1 週：拿到自己的 repo，在電腦上跑起來

1. 在這個 repo 的頁面按 **Use this template** → **Create a new repository**，建立你自己的 repo（選 Public）。
2. 用 PyCharm 把你的 repo clone 到電腦。
3. 安裝套件並執行（見下方「在自己的電腦上執行」），確認看得到只有首頁的網站。
4. 把你的 repo 網址交給老師。

### 第 2 週：改、push、發佈

1. 打開 `pages/home.py`，填上你的編號，幫網站取個名字。編號格式是「學校-年份-班級-座號」，例：`T202710304`、`D202710101`，一定要照格式填，老師靠它打分數。
2. commit 並 push。
3. 到 <https://share.streamlit.io> 用 GitHub 帳號登入，建立新的 app，選你的 repo，主程式填 `app.py`，按 Deploy。
4. 等網站出現後，把網址交給老師。
5. 之後每次修改都是同一個流程：改 → commit → push → 重新整理網站確認。

### 第 3 週：完成首頁

1. 選一份公開資料當這學期的主題，把 CSV 放進 `data/`。
2. 完成 `pages/home.py` 裡的三項必做。
3. 從下面的清單挑至少兩項選做。

## 首頁選做清單（至少挑兩項）

| 項目 | 會用到 |
|---|---|
| 把版面分成左右兩欄，或分成幾個頁籤 | `st.columns`、`st.tabs` |
| 放一張代表主題的圖片 | `st.image` |
| 放一個互動元件（滑桿、下拉選單、按鈕擇一），而且要能改變畫面上的東西 | `st.slider`、`st.selectbox`、`st.button` |
| 放三個關於這份資料的數字（例如筆數、欄位數、年份範圍） | `st.metric` |
| 把「我為什麼選這個主題」收在可以展開的區塊裡 | `st.expander` |
| 改網站的主題顏色 | 新增 `.streamlit/config.toml`，設定 `primaryColor` |

## 每次新增一頁的四個步驟（第 4 週起）

1. 在 `pages/` 裡建這週的檔案，檔名依下表。
2. 打開 `app.py`，在 `pages` 清單裡加一行 `st.Page(...)`，頁面名稱（title）和圖示（icon）自己取。
3. 寫這一頁的內容。
4. commit、push，打開網站確認左邊多了一頁。

| 主題 | 檔名 |
|---|---|
| NumPy | `pages/p1_numpy.py` |
| Pandas | `pages/p2_pandas.py` |
| Matplotlib | `pages/p3_charts.py` |
| 網路爬蟲 | `pages/p4_crawler.py` |
| 生成式 AI | `pages/p5_ai.py` |

檔名或路徑打錯，整個網站會打不開並顯示錯誤訊息。先讀錯誤訊息的最後一行，它會告訴你找不到哪個檔案。

## 檔案說明

| 檔案 | 用途 |
|---|---|
| `app.py` | 網站入口，決定左邊側欄有哪些頁面 |
| `pages/home.py` | 首頁 |
| `data/` | 放你的資料檔（CSV） |
| `requirements.txt` | 網站需要安裝的套件，用到新套件時要加進來 |

## 在自己的電腦上執行

```
pip install -r requirements.txt
streamlit run app.py
```

## 規則

- 這個 repo 和網站是**公開的**，任何人都看得到。作者欄只填規定格式的編號，不要放真實姓名、成績或其他個人資料。
- 只使用公開資料，並在首頁寫明資料來源。
- API 金鑰不可以寫在程式裡，也不可以 push 到 GitHub（做生成式 AI 那一頁時會教怎麼放）。
- 用完教室的電腦要登出 GitHub。
