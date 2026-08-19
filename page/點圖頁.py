import streamlit as st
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
            #fff8f5 0%,
            #fff0f5 45%,
            #eef7ff 100%
        );
    }

    p, li, span, label {
        color: #263238;
    }

    h2, h3, h4 {
        color: #263238 !important;
    }

    .title-box {
        background: linear-gradient(
            135deg,
            #ff416c,
            #ff4b2b
        );

        color: white;

        padding: 40px;

        border-radius: 25px;

        text-align: center;

        margin-bottom: 30px;

        box-shadow:
            0 10px 30px rgba(255,65,108,0.25);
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

    [data-testid="stWidgetLabel"] p {
        color: #263238 !important;
        font-weight: 700 !important;
    }

    [data-baseweb="select"] > div {
        background-color: white !important;
        color: #263238 !important;
    }

    [data-baseweb="select"] span {
        color: #263238 !important;
    }

    [data-testid="stMetric"] {
        background-color: white;
        padding: 15px;
        border-radius: 15px;
        border: 1px solid #eeeeee;
    }

    [data-testid="stMetricLabel"] {
        color: #455a64 !important;
    }

    [data-testid="stMetricValue"] {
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
            📊 Iris 互動式點圖
        </h1>

        <p>
            使用 Plotly Express 建立 Iris Dataset Scatter Plot
        </p>

    </div>
    """,
    unsafe_allow_html=True
)


# ============================================================
# Iris Dataset
# ============================================================
df = px.data.iris()


# ============================================================
# 說明
# ============================================================
st.subheader("🌸 Iris Dataset 點圖")

st.markdown(
    """
    這個頁面使用 Plotly Express 製作互動式 Scatter Plot。

    🖱️ 可以移動滑鼠查看資料

    🔍 可以放大、縮小圖表

    ↔️ 可以拖曳圖表

    🎨 不同花種使用不同顏色
    """
)


# ============================================================
# 數值欄位
# ============================================================
numeric_columns = [
    "sepal_length",
    "sepal_width",
    "petal_length",
    "petal_width"
]


# ============================================================
# 圖表設定
# ============================================================
st.subheader("🎛️ 圖表設定")

col1, col2, col3 = st.columns(3)


with col1:

    x_axis = st.selectbox(
        "📏 X 軸",
        numeric_columns,
        index=0
    )


with col2:

    y_axis = st.selectbox(
        "📐 Y 軸",
        numeric_columns,
        index=2
    )


with col3:

    color_column = st.selectbox(
        "🎨 顏色分類",
        ["species"]
    )


# ============================================================
# 點大小
# ============================================================
point_size = st.slider(
    "🔵 點的大小",
    min_value=5,
    max_value=30,
    value=10
)


# ============================================================
# Scatter
# ============================================================
fig = px.scatter(

    df,

    x=x_axis,

    y=y_axis,

    color=color_column,

    hover_data=[
        "sepal_length",
        "sepal_width",
        "petal_length",
        "petal_width",
        "species"
    ],

    title=f"Iris Dataset：{x_axis} vs {y_axis}",

    labels={
        "sepal_length": "花萼長度",
        "sepal_width": "花萼寬度",
        "petal_length": "花瓣長度",
        "petal_width": "花瓣寬度",
        "species": "花種"
    },

    color_discrete_map={
        "setosa": "#4CAF50",
        "versicolor": "#2196F3",
        "virginica": "#FF4081"
    }
)


# ============================================================
# Marker
# ============================================================
fig.update_traces(
    marker=dict(
        size=point_size,

        line=dict(
            width=1.5,
            color="white"
        ),

        opacity=0.85
    )
)


# ============================================================
# Layout
# ============================================================
fig.update_layout(

    template="plotly_white",

    paper_bgcolor="white",

    plot_bgcolor="white",

    height=650,

    font=dict(
        family="Arial, Microsoft JhengHei, sans-serif",
        color="#263238",
        size=14
    ),

    title=dict(
        font=dict(
            size=25,
            color="#263238"
        )
    ),

    legend=dict(
        title="🌸 花種",

        font=dict(
            color="#263238"
        ),

        bgcolor="rgba(255,255,255,0.9)"
    ),

    xaxis=dict(
        title_font=dict(
            color="#263238"
        ),

        tickfont=dict(
            color="#455a64"
        ),

        gridcolor="#e5e7eb"
    ),

    yaxis=dict(
        title_font=dict(
            color="#263238"
        ),

        tickfont=dict(
            color="#455a64"
        ),

        gridcolor="#e5e7eb"
    )
)


# ============================================================
# 顯示
# ============================================================
st.plotly_chart(
    fig,
    width="stretch"
)


# ============================================================
# 摘要
# ============================================================
st.subheader("📌 圖表資料摘要")

col1, col2, col3 = st.columns(3)


with col1:

    st.metric(
        "📊 資料筆數",
        len(df)
    )


with col2:

    st.metric(
        "🌸 花種數量",
        df["species"].nunique()
    )


with col3:

    st.metric(
        "📏 X 軸",
        x_axis
    )


# ============================================================
# 統計
# ============================================================
st.subheader("📈 Iris 數值統計")

st.dataframe(
    df[numeric_columns].describe(),
    width="stretch"
)


# ============================================================
# 完成
# ============================================================
st.success(
    "🎉 Plotly Iris 互動式點圖完成！"
)