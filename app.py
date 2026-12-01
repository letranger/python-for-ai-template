import streamlit as st

st.set_page_config(page_title="我的 Python for AI 作品集", page_icon="🐍", layout="wide")

# 左邊側欄有哪些頁面，由這個清單決定。
# 每學完一個主題：先在 pages/ 裡建一個新檔案，再到這裡加一行。
pages = [
    st.Page("pages/home.py", title="首頁", icon="🏠", default=True),
    # 第 4 週：把下面這行開頭的 # 拿掉，title 和 icon 換成你自己取的
    # st.Page("pages/p1_numpy.py", title="？", icon="❓"),
]

st.navigation(pages).run()
