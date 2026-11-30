"""網站的入口：設定側邊欄有哪些頁面。

要加新的一頁：
1. 在 pages/ 資料夾裡新增一個 .py 檔
2. 在下面的 pages 清單裡加一行 st.Page(...)
"""
import streamlit as st

st.set_page_config(page_title="我的 Python for AI 作品集", page_icon="🐍", layout="wide")

pages = [
    st.Page("pages/home.py", title="首頁", icon="🏠", default=True),
    st.Page("pages/p1_numpy.py", title="1. 數字實驗室", icon="🔢"),
    st.Page("pages/p2_pandas.py", title="2. 資料瀏覽器", icon="📋"),
    st.Page("pages/p3_charts.py", title="3. 圖表室", icon="📊"),
    st.Page("pages/p4_crawler.py", title="4. 資料更新", icon="🌐"),
    st.Page("pages/p5_ai.py", title="5. AI 助手", icon="🤖"),
]

st.navigation(pages).run()
