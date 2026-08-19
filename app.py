import streamlit as st


# ============================================================
# Streamlit 基本設定
# ============================================================

st.set_page_config(
    page_title="Streamlit 的功能介面",
    page_icon="🚀",
    layout="wide"
)


# ============================================================
# 首頁
# ============================================================

def home():

    # ========================================================
    # CSS
    # ========================================================

    st.html("""
    <style>

    .stApp {
        background: linear-gradient(
            135deg,
            #fff8f5 0%,
            #fff0f5 45%,
            #eef7ff 100%
        );
    }

    .hero {
        background: linear-gradient(
            135deg,
            #ff416c,
            #ff4b2b
        );

        padding: 50px 40px;
        border-radius: 25px;
        text-align: center;
        color: white;
        margin-bottom: 30px;

        box-shadow:
            0 10px 30px rgba(255, 65, 108, 0.25);
    }

    .hero h1 {
        color: white !important;
        font-size: 48px;
        font-weight: 900;
        margin-bottom: 10px;
    }

    .hero p {
        color: white !important;
        font-size: 20px;
    }

    .section-title {
        color: #263238 !important;
        font-size: 32px;
        font-weight: 900;
        margin-top: 35px;
        margin-bottom: 20px;
    }

    .card {
        background: rgba(255, 255, 255, 0.95);
        padding: 25px;
        border-radius: 20px;
        min-height: 220px;

        box-shadow:
            0 5px 20px rgba(0, 0, 0, 0.08);

        border: 1px solid #eeeeee;
        margin-bottom: 20px;
    }

    .card-icon {
        font-size: 45px;
    }

    .card-title {
        color: #263238 !important;
        font-size: 22px;
        font-weight: 900;
        margin-top: 10px;
    }

    .card-text {
        color: #546e7a !important;
        font-size: 16px;
        line-height: 1.8;
        margin-top: 10px;
    }

    .point-card {
        background: white;
        padding: 20px;
        border-radius: 18px;
        min-height: 150px;

        border-left: 6px solid #ff4b6e;

        box-shadow:
            0 4px 15px rgba(0, 0, 0, 0.06);

        margin-bottom: 15px;
    }

    .point-number {
        color: #ff416c;
        font-size: 30px;
        font-weight: 900;
    }

    .point-title {
        color: #263238;
        font-size: 19px;
        font-weight: 800;
    }

    .point-text {
        color: #607d8b;
        line-height: 1.6;
    }

    .footer {
        text-align: center;
        color: #607d8b;
        padding: 40px;
        font-size: 16px;
    }

    </style>
    """)


    # ========================================================
    # Hero
    # ========================================================

    st.html("""
    <div class="hero">

        <h1>
            🚀 Streamlit 的功能介面
        </h1>

        <p>
            Streamlit × Pandas × Plotly
            <br>
            打造互動式資料分析 Web App
        </p>

    </div>
    """)


    # ========================================================
    # Streamlit 圖片
    # ========================================================

    col1, col2, col3 = st.columns([1, 2, 1])

    with col2:

        st.image(
            "https://streamlit.io/images/brand/streamlit-logo-primary-colormark-darktext.png",
            width="stretch"
        )


    # ========================================================
    # 簡介
    # ========================================================

    st.html("""
    <div class="section-title">
        🌟 Streamlit + Pandas + Plotly
    </div>
    """)

    st.html("""
    <div class="card">

        <div class="card-text">

            🚀 <b>Streamlit</b>
            負責建立互動式網站介面。

            <br><br>

            🐼 <b>Pandas</b>
            負責讀取、整理與分析資料。

            <br><br>

            📊 <b>Plotly</b>
            負責製作互動式圖表。

            <br><br>

            三個工具結合後，可以快速將 Python
            資料分析程式轉換成漂亮的 Web App。

        </div>

    </div>
    """)


    # ========================================================
    # 三大工具
    # ========================================================

    st.html("""
    <div class="section-title">
        🧩 三個工具如何合作？
    </div>
    """)

    col1, col2, col3 = st.columns(3)


    with col1:

        st.html("""
        <div class="card">

            <div class="card-icon">
                🚀
            </div>

            <div class="card-title">
                Streamlit
            </div>

            <div class="card-text">
                建立 Web App 介面，
                包含按鈕、選單、Slider、
                DataFrame、圖表與多頁面 Navigation。
            </div>

        </div>
        """)


    with col2:

        st.html("""
        <div class="card">

            <div class="card-icon">
                🐼
            </div>

            <div class="card-title">
                Pandas
            </div>

            <div class="card-text">
                使用 DataFrame
                處理資料、篩選資料、
                JOIN、統計與資料清理。
            </div>

        </div>
        """)


    with col3:

        st.html("""
        <div class="card">

            <div class="card-icon">
                📊
            </div>

            <div class="card-title">
                Plotly
            </div>

            <div class="card-text">
                製作互動式 Scatter、
                Bar、Line 等資料視覺化圖表。
            </div>

        </div>
        """)


    # ========================================================
    # Streamlit 10 個重要功能
    # ========================================================

    st.html("""
    <div class="section-title">
        ⭐ Streamlit 10 個重要功能
    </div>
    """)

    points = [

        (
            "1",
            "🚀 快速建立 Web App",
            "不用學習 HTML、CSS、JavaScript，就可以使用 Python 建立互動式網站。"
        ),

        (
            "2",
            "🐍 完整支援 Python",
            "可以直接使用 Pandas、NumPy、Plotly 等 Python 資料分析工具。"
        ),

        (
            "3",
            "📊 資料視覺化",
            "可以輕鬆整合 Plotly、Matplotlib 等繪圖工具。"
        ),

        (
            "4",
            "🐼 DataFrame 顯示",
            "可以直接將 Pandas DataFrame 顯示在網頁上。"
        ),

        (
            "5",
            "🎛️ 互動控制",
            "Slider、Selectbox、Button、Checkbox 等元件都可以直接使用。"
        ),

        (
            "6",
            "🧭 多頁面 Navigation",
            "使用新版 Navigation API 建立多頁面資料分析網站。"
        ),

        (
            "7",
            "🗄️ 資料庫整合",
            "可以連接 MySQL 等資料庫，將資料直接載入 DataFrame。"
        ),

        (
            "8",
            "📈 即時資料分析",
            "使用者改變選項後，可以立即重新計算並更新圖表。"
        ),

        (
            "9",
            "🎨 自訂介面",
            "可以使用 CSS、Emoji、顏色與圖片打造漂亮的資料網站。"
        ),

        (
            "10",
            "🌐 快速部署",
            "完成 Python 程式後，可以進一步部署成線上 Web App。"
        )
    ]


    # ========================================================
    # 每列 2 個功能
    # ========================================================

    for i in range(0, len(points), 2):

        col1, col2 = st.columns(2)

        number, title, text = points[i]

        with col1:

            st.html(f"""
            <div class="point-card">

                <div class="point-number">
                    {number}
                </div>

                <div class="point-title">
                    {title}
                </div>

                <div class="point-text">
                    {text}
                </div>

            </div>
            """)


        if i + 1 < len(points):

            number, title, text = points[i + 1]

            with col2:

                st.html(f"""
                <div class="point-card">

                    <div class="point-number">
                        {number}
                    </div>

                    <div class="point-title">
                        {title}
                    </div>

                    <div class="point-text">
                        {text}
                    </div>

                </div>
                """)


    # ========================================================
    # 專案 Navigation 說明
    # ========================================================

    st.html("""
    <div class="section-title">
        🧭 本專案四個頁面
    </div>
    """)

    col1, col2, col3, col4 = st.columns(4)


    with col1:

        st.html("""
        <div class="card">

            <div class="card-icon">
                🏠
            </div>

            <div class="card-title">
                首頁
            </div>

            <div class="card-text">
                Streamlit、Pandas、
                Plotly 的整合介紹。
            </div>

        </div>
        """)


    with col2:

        st.html("""
        <div class="card">

            <div class="card-icon">
                📋
            </div>

            <div class="card-title">
                資料說明頁
            </div>

            <div class="card-text">
                page/資料說明頁.py

                <br><br>

                展示 Plotly Iris DataFrame。
            </div>

        </div>
        """)


    with col3:

        st.html("""
        <div class="card">

            <div class="card-icon">
                📊
            </div>

            <div class="card-title">
                點圖頁
            </div>

            <div class="card-text">
                page/點圖頁.py

                <br><br>

                使用 Plotly 製作 Iris Scatter。
            </div>

        </div>
        """)


    with col4:

        st.html("""
        <div class="card">

            <div class="card-icon">
                🏀
            </div>

            <div class="card-title">
                NBA
            </div>

            <div class="card-text">
                page/nba.py

                <br><br>

                MySQL + Pandas + Plotly

                <br>

                NBA 資料分析。
            </div>

        </div>
        """)


    # ========================================================
    # Footer
    # ========================================================

    st.html("""
    <div class="footer">

        ❤️ Python + Streamlit + Pandas + Plotly + MySQL

        <br><br>

        🚀 Build Data Apps with Python!

    </div>
    """)


# ============================================================
# Navigation
# ============================================================

home_page = st.Page(
    home,
    title="首頁",
    icon="🏠",
    default=True
)

data_page = st.Page(
    "page/資料說明頁.py",
    title="資料說明頁",
    icon="📋"
)

plot_page = st.Page(
    "page/點圖頁.py",
    title="點圖頁",
    icon="📊"
)

nba_page = st.Page(
    "page/nba.py",
    title="NBA",
    icon="🏀"
)


# ============================================================
# 建立 Navigation
# ============================================================

pg = st.navigation(
    {
        "📚 資料分析專案": [
            home_page,
            data_page,
            plot_page,
            nba_page
        ]
    }
)


# ============================================================
# 執行
# ============================================================

pg.run()