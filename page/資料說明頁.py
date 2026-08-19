import streamlit as st
import pandas as pd
import plotly.express as px


# ============================================================
# CSS
# ============================================================
st.markdown(
    """
    <style>

    .stApp {
        background: linear-gradient(
            135deg,
            #fff8f5,
            #fff0f5,
            #eef7ff
        );
    }

    .title-box {
        background: linear-gradient(
            135deg,
            #667eea,
            #764ba2
        );

        color: white;

        padding: 40px;

        border-radius: 25px;

        text-align: center;

        margin-bottom: 30px;

        box-shadow:
            0 10px 30px rgba(102,126,234,0.25);
    }

    .title-box h1 {
        color: white !important;
        font-size: 45px;
        font-weight: 900;
    }

    .title-box p {
        color: white !important;
        font-size: 18px;
    }

    h2, h3 {
        color: #263238 !important;
    }

    p, li {
        color: #263238 !important;
    }

    </style>
    """,
    unsafe_allow_html=True
)


# ============================================================
# Hero
# ============================================================
st.markdown(
    """
    <div class="title-box">

        <h1>
            📋 Iris 資料說明頁
        </h1>

        <p>
            Plotly Iris Dataset × Pandas DataFrame
        </p>

    </div>
    """,
    unsafe_allow_html=True
)


# ============================================================
# Iris Data
# ============================================================
df = px.data.iris()


# ============================================================
# 說明
# ============================================================
st.subheader("🌸 Iris Dataset")

st.markdown(
    """
    Iris 是資料分析與機器學習非常經典的資料集。

    資料包含三種鳶尾花：

    - 🌸 setosa
    - 🌺 versicolor
    - 🌼 virginica

    每一筆資料包含花萼與花瓣的長度與寬度。
    """
)


# ============================================================
# 基本統計
# ============================================================
st.subheader("📊 資料基本資訊")

col1, col2, col3, col4 = st.columns(4)


with col1:
    st.metric(
        "📌 資料筆數",
        len(df)
    )


with col2:
    st.metric(
        "📋 欄位數",
        len(df.columns)
    )


with col3:
    st.metric(
        "🌸 花種數量",
        df["species"].nunique()
    )


with col4:
    st.metric(
        "🔢 數值欄位",
        4
    )


# ============================================================
# DataFrame
# ============================================================
st.subheader("🐼 Iris DataFrame")

st.dataframe(
    df,
    width="stretch",
    height=500
)


# ============================================================
# 欄位說明
# ============================================================
st.subheader("📚 欄位說明")

column_info = pd.DataFrame(
    {
        "欄位名稱": [
            "sepal_length",
            "sepal_width",
            "petal_length",
            "petal_width",
            "species"
        ],

        "中文名稱": [
            "花萼長度",
            "花萼寬度",
            "花瓣長度",
            "花瓣寬度",
            "花種"
        ],

        "說明": [
            "花萼的長度",
            "花萼的寬度",
            "花瓣的長度",
            "花瓣的寬度",
            "鳶尾花種類"
        ]
    }
)


st.dataframe(
    column_info,
    width="stretch",
    hide_index=True
)


# ============================================================
# 花種統計
# ============================================================
st.subheader("🌸 各花種資料數量")

species_count = (
    df["species"]
    .value_counts()
    .reset_index()
)

species_count.columns = [
    "species",
    "count"
]


# ============================================================
# Plotly Bar
# ============================================================
fig = px.bar(
    species_count,

    x="species",

    y="count",

    color="species",

    title="Iris Dataset 各花種資料數量",

    labels={
        "species": "花種",
        "count": "資料數量"
    },

    color_discrete_map={
        "setosa": "#4CAF50",
        "versicolor": "#2196F3",
        "virginica": "#FF4081"
    }
)


fig.update_layout(
    template="plotly_white",

    height=500,

    font=dict(
        family="Arial, Microsoft JhengHei, sans-serif",
        color="#263238"
    ),

    title_font=dict(
        size=25,
        color="#263238"
    )
)


st.plotly_chart(
    fig,
    width="stretch"
)


# ============================================================
# 統計資料
# ============================================================
st.subheader("📈 數值統計")

st.dataframe(
    df.describe(),
    width="stretch"
)


# ============================================================
# 完成
# ============================================================
st.success(
    "🎉 Iris 資料展示完成！"
    "請到「📊 點圖頁」查看互動式 Scatter Plot。"
)