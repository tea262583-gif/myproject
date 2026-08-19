import streamlit as st

# =========================================================
# 頁面設定
# =========================================================
st.set_page_config(
    page_title="Streamlit 的功能介面",
    page_icon="🚀",
    layout="wide",
    initial_sidebar_state="expanded"
)

# =========================================================
# 自訂 CSS
# =========================================================
st.markdown("""
<style>
    /* 整體背景 */
    .stApp {
        background: linear-gradient(135deg, #f8fbff 0%, #eef5ff 100%);
    }

    /* 主標題 */
    .main-title {
        font-size: 52px;
        font-weight: 800;
        text-align: center;
        color: #ff4b4b;
        margin-top: 10px;
        margin-bottom: 5px;
    }

    .sub-title {
        font-size: 22px;
        text-align: center;
        color: #555;
        margin-bottom: 30px;
    }

    /* 卡片 */
    .feature-card {
        background: white;
        padding: 25px;
        border-radius: 20px;
        margin-bottom: 20px;
        box-shadow: 0 5px 20px rgba(0,0,0,0.08);
        border-left: 6px solid #ff4b4b;
        min-height: 180px;
    }

    .feature-number {
        font-size: 18px;
        font-weight: bold;
        color: #ff4b4b;
    }

    .feature-title {
        font-size: 23px;
        font-weight: 700;
        color: #222;
        margin: 8px 0;
    }

    .feature-description {
        font-size: 16px;
        line-height: 1.7;
        color: #555;
    }

    /* Hero 區塊 */
    .hero {
        background: linear-gradient(
            135deg,
            #ff4b4b,
            #ff7b54,
            #ffb347
        );
        padding: 40px;
        border-radius: 25px;
        color: white;
        text-align: center;
        margin-bottom: 35px;
        box-shadow: 0 10px 30px rgba(255,75,75,0.25);
    }

    .hero h1 {
        font-size: 42px;
        margin-bottom: 10px;
    }

    .hero p {
        font-size: 19px;
        margin-bottom: 0;
    }

    /* 小標題 */
    .section-title {
        font-size: 32px;
        font-weight: 800;
        color: #333;
        margin-top: 30px;
        margin-bottom: 20px;
    }

    /* 統計數字 */
    .stat-box {
        background: white;
        border-radius: 18px;
        padding: 20px;
        text-align: center;
        box-shadow: 0 5px 18px rgba(0,0,0,0.08);
    }

    .stat-number {
        font-size: 34px;
        font-weight: bold;
        color: #ff4b4b;
    }

    .stat-label {
        color: #666;
        font-size: 16px;
    }

    /* Footer */
    .footer {
        text-align: center;
        color: #777;
        padding: 40px 0 20px 0;
        font-size: 14px;
    }

    /* 隱藏 Streamlit 預設選單 */
    #MainMenu {
        visibility: hidden;
    }

    footer {
        visibility: hidden;
    }
</style>
""", unsafe_allow_html=True)


# =========================================================
# Sidebar
# =========================================================
with st.sidebar:
    st.image(
        "https://streamlit.io/images/brand/streamlit-mark-color.png",
        width=100
    )

    st.title("🚀 Streamlit")

    st.markdown("""
    ### 📚 導覽

    👋 歡迎來到 Streamlit 功能介紹首頁！

    你可以從這裡快速了解 Streamlit
    可以做到哪些事情。
    """)

    st.divider()

    st.info(
        "💡 Streamlit 是一個非常適合用 Python "
        "快速建立互動式 Web App 的工具。"
    )

    st.success("🐍 Python + Streamlit = 🚀 快速建立 App")


# =========================================================
# Hero 首頁
# =========================================================
st.markdown("""
<div class="hero">
    <h1>🚀 Streamlit 的功能介面</h1>
    <p>
        用 Python 快速打造漂亮、互動、資料導向的 Web App！
    </p>
</div>
""", unsafe_allow_html=True)


# =========================================================
# 有趣圖片
# =========================================================
col1, col2, col3 = st.columns([1, 2, 1])

with col2:
    st.image(
        "https://streamlit.io/images/brand/streamlit-logo-primary-colormark-darktext.png",
        use_container_width=True
    )


# =========================================================
# 簡介
# =========================================================
st.markdown(
    '<div class="section-title">🌟 為什麼選擇 Streamlit？</div>',
    unsafe_allow_html=True
)

st.markdown("""
Streamlit 是一套以 **Python** 為核心的開源框架，
可以讓開發者不用熟悉大量 HTML、CSS、JavaScript，
就能快速建立互動式資料應用程式。

特別適合：

- 📊 資料分析
- 🤖 AI / Machine Learning
- 📈 資料視覺化
- 🧪 模型展示
- 💼 商業儀表板
- 🎓 教學與學習工具
""")


# =========================================================
# 統計資訊
# =========================================================
st.markdown(
    '<div class="section-title">📊 Streamlit 快速認識</div>',
    unsafe_allow_html=True
)

c1, c2, c3, c4 = st.columns(4)

with c1:
    st.markdown("""
    <div class="stat-box">
        <div class="stat-number">🐍</div>
        <div class="stat-label">Python 開發</div>
    </div>
    """, unsafe_allow_html=True)

with c2:
    st.markdown("""
    <div class="stat-box">
        <div class="stat-number">⚡</div>
        <div class="stat-label">快速開發</div>
    </div>
    """, unsafe_allow_html=True)

with c3:
    st.markdown("""
    <div class="stat-box">
        <div class="stat-number">📊</div>
        <div class="stat-label">資料視覺化</div>
    </div>
    """, unsafe_allow_html=True)

with c4:
    st.markdown("""
    <div class="stat-box">
        <div class="stat-number">🤖</div>
        <div class="stat-label">AI 應用</div>
    </div>
    """, unsafe_allow_html=True)


# =========================================================
# 10 個強調重點
# =========================================================
st.markdown(
    '<div class="section-title">🔥 Streamlit 10 大強調重點</div>',
    unsafe_allow_html=True
)

features = [
    (
        "1️⃣",
        "🐍 純 Python 開發",
        "不需要大量撰寫 HTML、CSS 或 JavaScript，"
        "只要熟悉 Python 就可以開始建立互動式 Web App。"
    ),
    (
        "2️⃣",
        "⚡ 快速建立應用程式",
        "Streamlit 可以將 Python 程式快速轉換成網頁介面，"
        "非常適合快速製作 Prototype 與展示作品。"
    ),
    (
        "3️⃣",
        "🎛️ 豐富互動元件",
        "提供 Button、Slider、Selectbox、Checkbox、"
        "Text Input、File Uploader 等大量互動元件。"
    ),
    (
        "4️⃣",
        "📊 資料視覺化",
        "可以輕鬆呈現 DataFrame、圖表、統計資訊，"
        "也可以搭配 Plotly、Altair 等視覺化工具。"
    ),
    (
        "5️⃣",
        "🤖 AI / Machine Learning",
        "非常適合展示 AI 模型、機器學習結果、"
        "LLM 聊天機器人與生成式 AI 應用。"
    ),
    (
        "6️⃣",
        "📁 檔案上傳",
        "可以讓使用者直接上傳 CSV、Excel、圖片、"
        "PDF 等檔案，再由 Python 進行分析或處理。"
    ),
    (
        "7️⃣",
        "🎨 UI 美化",
        "可以使用 Markdown、Emoji、HTML、CSS 等方式，"
        "建立更有吸引力的使用者介面。"
    ),
    (
        "8️⃣",
        "🧩 元件化設計",
        "支援 Columns、Tabs、Expander、Sidebar、"
        "Container 等布局元件，方便整理複雜介面。"
    ),
    (
        "9️⃣",
        "☁️ 容易部署",
        "完成 Python 程式後，可以部署到雲端服務，"
        "讓其他人直接透過瀏覽器使用你的 App。"
    ),
    (
        "🔟",
        "🚀 適合快速展示",
        "從資料分析到 AI Demo，Streamlit 能大幅降低"
        "Web App 開發門檻，讓想法快速變成作品。"
    ),
]


# 兩欄排列
for i in range(0, len(features), 2):
    col1, col2 = st.columns(2)

    number, title, description = features[i]

    with col1:
        st.markdown(f"""
        <div class="feature-card">
            <div class="feature-number">{number}</div>
            <div class="feature-title">{title}</div>
            <div class="feature-description">
                {description}
            </div>
        </div>
        """, unsafe_allow_html=True)

    if i + 1 < len(features):
        number, title, description = features[i + 1]

        with col2:
            st.markdown(f"""
            <div class="feature-card">
                <div class="feature-number">{number}</div>
                <div class="feature-title">{title}</div>
                <div class="feature-description">
                    {description}
                </div>
            </div>
            """, unsafe_allow_html=True)


# =========================================================
# Streamlit 元件展示
# =========================================================
st.markdown(
    '<div class="section-title">🎛️ Streamlit 互動元件 Demo</div>',
    unsafe_allow_html=True
)

demo_col1, demo_col2 = st.columns(2)

with demo_col1:
    st.subheader("🎚️ Slider")

    age = st.slider(
        "請選擇你的年齡",
        min_value=1,
        max_value=100,
        value=25
    )

    st.write(f"你的年齡是：**{age} 歲** 🎂")

    st.subheader("☑️ Checkbox")

    if st.checkbox("我喜歡 Streamlit ❤️"):
        st.success("太棒了！🎉")


with demo_col2:
    st.subheader("🔽 Selectbox")

    language = st.selectbox(
        "你最喜歡的程式語言？",
        [
            "Python 🐍",
            "JavaScript 🌐",
            "Java ☕",
            "C++ 🚀",
            "其他"
        ]
    )

    st.write(f"你選擇的是：**{language}**")

    st.subheader("🔘 Button")

    if st.button("🚀 點我一下"):
        st.balloons()
        st.success("恭喜！你成功操作 Streamlit！🎉")


# =========================================================
# 資料視覺化 Demo
# =========================================================
st.markdown(
    '<div class="section-title">📈 資料視覺化</div>',
    unsafe_allow_html=True
)

import pandas as pd
import numpy as np

chart_data = pd.DataFrame(
    np.random.randn(20, 3),
    columns=["Python 🐍", "AI 🤖", "Data 📊"]
)

st.line_chart(chart_data)

st.caption(
    "📌 Streamlit 可以直接將 Pandas DataFrame "
    "轉換成互動式圖表。"
)


# =========================================================
# Tabs
# =========================================================
st.markdown(
    '<div class="section-title">🧩 更多功能</div>',
    unsafe_allow_html=True
)

tab1, tab2, tab3 = st.tabs(
    ["📚 教學", "🤖 AI", "📊 資料分析"]
)

with tab1:
    st.header("📚 教學應用")
    st.write("""
    Streamlit 可以用來建立：

    - Python 教學工具
    - 程式練習平台
    - 互動式教材
    - 數學計算工具
    """)

with tab2:
    st.header("🤖 AI 應用")
    st.write("""
    可以搭配：

    - OpenAI API
    - LangChain
    - Hugging Face
    - 各種 Machine Learning Model

    建立 AI Chatbot 或模型展示平台。
    """)

with tab3:
    st.header("📊 資料分析")
    st.write("""
    可以建立：

    - Dashboard
    - KPI 儀表板
    - CSV 分析工具
    - Excel 分析工具
    - 資料視覺化平台
    """)


# =========================================================
# 快速開始
# =========================================================
st.markdown(
    '<div class="section-title">🚀 快速開始</div>',
    unsafe_allow_html=True
)

st.code("""
# 安裝 Streamlit
pip install streamlit

# 建立 app.py

# 執行
streamlit run app.py
""", language="bash")


# =========================================================
# 結尾 CTA
# =========================================================
st.markdown("""
<div class="hero">
    <h1>🎉 Start Your Streamlit Journey!</h1>
    <p>
        把你的 Python 程式變成漂亮又好玩的 Web App！
    </p>
</div>
""", unsafe_allow_html=True)


# =========================================================
# Footer
# =========================================================
st.markdown("""
<div class="footer">
    🚀 Streamlit 功能介面介紹<br>
    Made with ❤️ + 🐍 Python + Streamlit
</div>
""", unsafe_allow_html=True)