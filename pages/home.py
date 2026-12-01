import streamlit as st

# ===== 第 1 週：把下面三行改成你自己的內容 =====
SITE_TITLE = "我的 Python for AI 作品集"
NICKNAME = "（請填學校-年份-班級-座號，例：T202710304，D202710101）"
TOPIC = "（你這學期要研究的資料主題，第 2 週決定）"
# ============================================

st.title(SITE_TITLE)
st.write(f"作者：{NICKNAME}")

st.header("我的資料主題")
st.write(TOPIC)

st.header("這個網站有什麼")
st.write("這學期每學完一個主題，左邊就會多一頁能操作的功能。")

st.info("資料來源：（第 2 週補上你的資料是從哪裡來的）")
