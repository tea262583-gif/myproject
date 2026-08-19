import streamlit as st

# =========================================================
# Streamlit 功能介紹首頁
# =========================================================

# ---------- 網頁基本設定 ----------

# 透過這個設定你的tab按鈕顯示的內容
st.set_page_config(
    page_title="Streamlit 的功能介紹",
    page_icon="🚀",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ---------- 自訂 CSS ----------
st.markdown(
    """
    <style>
    /* 整體背景 */
    .stApp {
        background: linear-gradient(
            135deg,
            #f5f7ff 0%,
            #eef7ff 50%,
            #f8f5ff 100%
        );
    }

    /* 主標題 */
    .main-title {
        text-align: center;
        font-size: 56px;
        font-weight: 800;
        color: #262730;
        margin-top: 10px;
        margin-bottom: 10px;
    }

    .subtitle {
        text-align: center;
        font-size: 22px;
        color: #666666;
        margin-bottom: 30px;
    }

    /* Hero 區塊 */
    .hero {
        background: linear-gradient(
            135deg,
            #ff4b4b,
            #ff7b54,
            #ffb347
        );
        padding: 35px;
        border-radius: 25px;
        color: white;
        text-align: center;
        box-shadow: 0 10px 30px rgba(255, 75, 75, 0.25);
        margin-bottom: 35px;
    }

    .hero h2 {
        font-size: 34px;
        margin-bottom: 10px;
    }

    .hero p {
        font-size: 20px;
        margin: 5px;
    }

    /* 功能卡片 */
    .feature-card {
        background-color: white;
        padding: 25px;
        border-radius: 20px;
        min-height: 220px;
        margin-bottom: 20px;
        border-left: 6px solid #ff4b4b;
        box-shadow: 0 5px 20px rgba(0, 0, 0, 0.08);
        transition: all 0.3s ease;
    }

    .feature-card:hover {
        transform: translateY(-5px);
        box-shadow: 0 12px 30px rgba(0, 0, 0, 0.13);
    }

    .feature-number {
        font-size: 18px;
        font-weight: bold;
        color: #ff4b4b;
    }

    .feature-icon {
        font-size: 42px;
    }

    .feature-title {
        font-size: 23px;
        font-weight: bold;
        color: #262730;
        margin-top: 8px;
        margin-bottom: 8px;
    }

    .feature-text {
        font-size: 16px;
        color: #666666;
        line-height: 1.6;
    }

    /* 統計數字 */
    .stat-card {
        background: white;
        padding: 25px;
        text-align: center;
        border-radius: 18px;
        box-shadow: 0 5px 18px rgba(0,0,0,0.08);
    }

    .stat-number {
        font-size: 40px;
        font-weight: bold;
        color: #ff4b4b;
    }

    .stat-label {
        font-size: 17px;
        color: #666;
    }

    /* 應用場景 */
    .use-card {
        background: linear-gradient(
            135deg,
            #ffffff,
            #f5f8ff
        );
        padding: 22px;
        border-radius: 18px;
        text-align: center;
        box-shadow: 0 5px 15px rgba(0,0,0,0.07);
        min-height: 160px;
    }

    .use-icon {
        font-size: 45px;
    }

    .use-title {
        font-size: 20px;
        font-weight: bold;
        margin-top: 10px;
    }

    /* Footer */
    .footer {
        text-align: center;
        padding: 30px;
        color: #777777;
        font-size: 15px;
    }

    /* 程式碼區塊 */
    code {
        color: #ff4b4b !important;
    }
    </style>
    """,
    unsafe_allow_html=True
)


# =========================================================
# 側邊欄
# =========================================================

with st.sidebar:
    st.title("🚀 Streamlit")

    st.markdown("---")

    st.subheader("📚 導覽")

    # radio就是streamlit裡面的互動式元件 就是單選按鈕
    menu = st.radio(
        "選擇內容",
        # 下面這個就是單選按鈕的選項
        [
            "🏠 首頁",
            "⭐ 10 大功能",
            "💡 應用場景",
            "🛠️ 快速開始"
        ]
    )

    st.markdown("---")

    # 這個就是資料卡片的部分
    st.info(
        "💡 Streamlit 是一個讓 Python 開發者快速建立互動式 Web App 的工具。"
    )

    st.markdown(
        """
        ### 🎯 適合誰？

        - 🐍 Python 初學者
        - 📊 資料分析師
        - 🤖 AI / ML 開發者
        - 📈 資料科學家
        - 🎓 教師與學生
        """
    )


# =========================================================
# 首頁
# =========================================================

if menu == "🏠 首頁":

    # 主標題
    st.markdown(
        '<div class="main-title">🚀 Streamlit 的功能介紹</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="subtitle">用 Python 輕鬆打造漂亮、互動的 Web App ✨</div>',
        unsafe_allow_html=True
    )

    # Hero
    st.markdown(
        """
        <div class="hero">
            <h2>🐍 Python × 🌐 Web App</h2>
            <p>
                不需要學習複雜的 HTML、CSS、JavaScript，
                只要使用 Python 就能快速建立互動式網站！
            </p>
            <p>
                📊 資料分析　🤖 AI　📈 視覺化　🎯 Dashboard
            </p>
        </div>
        """,
        unsafe_allow_html=True
    )

    # 圖片
    st.image(
        "https://streamlit.io/images/brand/streamlit-logo-secondary-colormark-darktext.png",
        width=300,
        caption="✨ Streamlit — Turn data scripts into shareable web apps"
    )

    st.markdown("## 🌟 為什麼選擇 Streamlit？")

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.markdown(
            """
            <div class="stat-card">
                <div class="stat-number">🐍</div>
                <div class="stat-label">Python 開發</div>
            </div>
            """,
            unsafe_allow_html=True
        )

    with col2:
        st.markdown(
            """
            <div class="stat-card">
                <div class="stat-number">⚡</div>
                <div class="stat-label">快速開發</div>
            </div>
            """,
            unsafe_allow_html=True
        )

    with col3:
        st.markdown(
            """
            <div class="stat-card">
                <div class="stat-number">📊</div>
                <div class="stat-label">資料視覺化</div>
            </div>
            """,
            unsafe_allow_html=True
        )

    with col4:
        st.markdown(
            """
            <div class="stat-card">
                <div class="stat-number">🤖</div>
                <div class="stat-label">AI 應用</div>
            </div>
            """,
            unsafe_allow_html=True
        )

    st.markdown("---")

    st.markdown("## 🎨 Streamlit 可以做什麼？")

    st.success(
        "🎯 從簡單的資料展示，到複雜的 AI Dashboard，"
        "Streamlit 都能快速完成！"
    )

    st.markdown(
        """
        > 💬 **一句話總結：**
        >
        > Streamlit 讓「會 Python」的人，也能快速做出互動式網站！
        """
    )


# =========================================================
# 10 大功能
# =========================================================

elif menu == "⭐ 10 大功能":

    st.title("⭐ Streamlit 10 大功能")

    st.markdown(
        "以下是 Streamlit 最實用的 10 個功能，適合初學者快速掌握。"
    )

    features = [
        (
            "1",
            "🐍",
            "純 Python 開發",
            "不需要熟悉 HTML、CSS、JavaScript，只使用 Python 就可以建立 Web App。"
        ),
        (
            "2",
            "📝",
            "文字與 Markdown",
            "可以使用 st.write()、st.title()、st.header() 與 Markdown 快速建立漂亮的內容。"
        ),
        (
            "3",
            "🎛️",
            "互動式元件",
            "提供按鈕、滑桿、下拉選單、核取方塊、文字輸入等互動元件。"
        ),
        (
            "4",
            "📊",
            "資料視覺化",
            "可以快速顯示 DataFrame、折線圖、長條圖、散佈圖等資料視覺化內容。"
        ),
        (
            "5",
            "📁",
            "檔案上傳",
            "使用者可以直接上傳 CSV、Excel、圖片等檔案進行分析。"
        ),
        (
            "6",
            "📷",
            "圖片與多媒體",
            "可以加入圖片、影片、音訊與其他多媒體內容，讓網站更加生動。"
        ),
        (
            "7",
            "🤖",
            "AI / Machine Learning",
            "非常適合建立聊天機器人、AI 模型展示、預測系統與 LLM 應用。"
        ),
        (
            "8",
            "📐",
            "版面配置",
            "可以使用 columns、tabs、sidebar、expander 等功能安排頁面。"
        ),
        (
            "9",
            "⚡",
            "快取與效能",
            "可以使用快取機制避免重複執行耗時工作，提高應用程式速度。"
        ),
        (
            "10",
            "🌐",
            "快速部署",
            "完成 Python 程式後即可啟動 Web App，方便展示與分享作品。"
        ),
    ]

    # 每列 2 張卡片
    for i in range(0, len(features), 2):

        col1, col2 = st.columns(2)

        for col, feature in zip([col1, col2], features[i:i + 2]):

            number, icon, title, description = feature

            with col:
                st.markdown(
                    f"""
                    <div class="feature-card">
                        <div class="feature-number">
                            TOP {number}
                        </div>
                        <div class="feature-icon">
                            {icon}
                        </div>
                        <div class="feature-title">
                            {title}
                        </div>
                        <div class="feature-text">
                            {description}
                        </div>
                    </div>
                    """,
                    unsafe_allow_html=True
                )


# =========================================================
# 應用場景
# =========================================================

elif menu == "💡 應用場景":

    st.title("💡 Streamlit 應用場景")

    st.markdown(
        "Streamlit 特別適合資料分析、AI 與互動式 Dashboard。"
    )

    use_cases = [
        ("📊", "資料分析 Dashboard", "即時查看資料、統計結果與 KPI。"),
        ("🤖", "AI Chatbot", "建立 AI 聊天機器人與 LLM 應用。"),
        ("📈", "股票分析", "顯示股價、技術指標與各種圖表。"),
        ("🧠", "機器學習", "展示模型預測結果與模型操作介面。"),
        ("📚", "教學工具", "製作互動式教學、練習與展示頁面。"),
        ("🎮", "互動小遊戲", "利用按鈕與 Session State 製作簡單遊戲。"),
        ("🖼️", "圖片分析", "上傳圖片後進行分類、辨識或影像處理。"),
        ("📁", "檔案分析", "讓使用者上傳 CSV / Excel 後自動分析。"),
    ]

    for i in range(0, len(use_cases), 4):

        cols = st.columns(4)

        for col, item in zip(cols, use_cases[i:i + 4]):

            icon, title, description = item

            with col:
                st.markdown(
                    f"""
                    <div class="use-card">
                        <div class="use-icon">{icon}</div>
                        <div class="use-title">{title}</div>
                        <p>{description}</p>
                    </div>
                    """,
                    unsafe_allow_html=True
                )

    st.markdown("---")

    st.subheader("🎯 一個實際例子")

    number = st.slider(
        "請選擇一個數字",
        min_value=0,
        max_value=100,
        value=50
    )

    st.metric(
        label="📊 目前選擇的數值",
        value=number,
        delta=number - 50
    )

    st.progress(number / 100)

    if number >= 80:
        st.success("🔥 非常高！你已經接近滿分！")
    elif number >= 50:
        st.info("😎 不錯！繼續加油！")
    else:
        st.warning("💪 再努力一下！")


# =========================================================
# 快速開始
# =========================================================

elif menu == "🛠️ 快速開始":

    st.title("🛠️ Streamlit 快速開始")

    st.markdown("### ① 安裝 Streamlit")

    st.code(
        "pip install streamlit",
        language="bash"
    )

    st.markdown("### ② 建立 Python 檔案")

    st.code(
        "app.py",
        language="text"
    )

    st.markdown("### ③ 寫入第一個 Streamlit App")

    example_code = '''
import streamlit as st

st.title("Hello Streamlit! 🚀")

st.write("這是我的第一個 Streamlit App！")

name = st.text_input("請輸入你的名字")

if name:
    st.success(f"你好，{name}！🎉")
'''

    st.code(
        example_code,
        language="python"
    )

    st.markdown("### ④ 啟動網站")

    st.code(
        "streamlit run app.py",
        language="bash"
    )

    st.markdown("---")

    st.success(
        "🎉 完成！執行指令後，Streamlit 就會啟動你的 Web App。"
    )

    st.markdown("## 🚀 下一步可以學什麼？")

    learning = [
        "🎛️ Button、Slider、Selectbox",
        "📊 Pandas + Streamlit",
        "📈 Plotly 圖表",
        "🤖 Streamlit + AI",
        "💾 Session State",
        "📁 檔案上傳",
        "🌐 Streamlit App 部署",
    ]

    for item in learning:
        st.markdown(f"- {item}")


# =========================================================
# Footer
# =========================================================

st.markdown("---")

st.markdown(
#footer 就是最底下的資訊，按哪一頁都依定會有它出現
    """
    <div class="footer"> 

        🚀 <b>Streamlit 功能介紹</b><br>
        🐍 Python 讓資料應用開發變得更簡單！<br><br>
        Made with ❤️ and Streamlit
    </div>
    """,
    unsafe_allow_html=True
)