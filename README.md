# Python for AI 作品集樣板

這學期你只做一個作品：一個自己的網站。每學完一個主題，就在網站裡完成一頁。

## 第 1 週要做的事

1. 在這個 repo 的頁面按 **Use this template** → **Create a new repository**，建立你自己的 repo（選 Public）。
2. 到 <https://share.streamlit.io> 用 GitHub 帳號登入，建立新的 app，選你剛建立的 repo，主程式填 `app.py`，按 Deploy。
3. 等網站出現後，把網址記下來交給老師。
4. 打開 `pages/home.py`，把最上面的 `SITE_TITLE` 和 `NICKNAME` 改成你自己的，存檔並 push。過一會兒重新整理網站，確認內容變了。

## 檔案說明

| 檔案 | 用途 |
|---|---|
| `app.py` | 網站入口，決定左邊側欄有哪些頁面 |
| `pages/home.py` | 首頁 |
| `pages/p1_numpy.py` ～ `pages/p5_ai.py` | 五個主題頁，現在都是「施工中」 |
| `data/` | 放你的資料檔（CSV） |
| `requirements.txt` | 網站需要安裝的套件 |

## 在自己的電腦上執行

```
pip install -r requirements.txt
streamlit run app.py
```

## 規則

- 這個 repo 和網站是**公開的**，任何人都看得到。不要放真實姓名、班級座號、成績或任何個人資料。
- 只使用公開資料，並在首頁寫明資料來源。
- API 金鑰不可以寫在程式裡，也不可以 push 到 GitHub（第 15 週會教怎麼放）。
- 用完教室的電腦要登出 GitHub。
