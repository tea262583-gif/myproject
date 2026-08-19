import streamlit as st
import mysql.connector
import pandas as pd
import numpy as np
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
            #eef7ff 0%,
            #f5f7ff 50%,
            #fff8f5 100%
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
            #0f2027,
            #203a43,
            #2c5364
        );

        color: white;

        padding: 40px;

        border-radius: 25px;

        text-align: center;

        margin-bottom: 30px;

        box-shadow:
            0 10px 30px rgba(32,58,67,0.25);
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

    .info-card {
        background: white;
        padding: 20px;
        border-radius: 15px;
        border: 1px solid #e5e7eb;
        box-shadow: 0 4px 15px rgba(0,0,0,0.06);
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
            🏀 NBA 得分籃板關係圖
        </h1>

        <p>
            MySQL × Pandas × Plotly
        </p>

    </div>
    """,
    unsafe_allow_html=True
)


# ============================================================
# 說明
# ============================================================
st.subheader("🏀 NBA 資料分析")

st.markdown(
    """
    本頁從 MySQL 的 NBA 資料庫讀取資料，
    並將 `career_summaries` 與 `players`
    兩張資料表透過 `personId` 進行 JOIN。

    最後使用 Pandas 整理資料，
    再使用 Plotly 製作互動式散佈圖。

    **圖表設定：**

    - 📈 X 軸：平均每場得分 `ppg`
    - 🏀 Y 軸：平均每場籃板 `rpg`
    - 🎨 顏色：球員位置 `pos`
    - 📏 大小：身高 6 級
    """
)


# ============================================================
# MySQL 連線
# ============================================================
try:

    conn = mysql.connector.connect(

    host=st.secrets["mysql"]["host"],

    user=st.secrets["mysql"]["user"],

    password=st.secrets["mysql"]["password"],

    database=st.secrets["mysql"]["database"],

    port=st.secrets["mysql"]["port"],
)
    st.success("✅ MySQL 資料庫連線成功")


except mysql.connector.Error as e:

    st.error(
        f"❌ MySQL 連線失敗：{e}"
    )

    st.stop()


# ============================================================
# SQL
#
# career_summaries
#     personId
#     ppg
#     rpg
#
# players
#     personId
#     pos
#     heightMeters
# ============================================================
sql = """
SELECT
    c.personId,
    c.ppg,
    c.rpg,
    p.pos,
    p.heightMeters
FROM career_summaries AS c
INNER JOIN players AS p
    ON c.personId = p.personId
"""


# ============================================================
# Pandas 讀取 SQL
# ============================================================
try:

    df = pd.read_sql(
        sql,
        conn
    )

finally:

    conn.close()


# ============================================================
# 資料清理
# ============================================================
df["ppg"] = pd.to_numeric(
    df["ppg"],
    errors="coerce"
)

df["rpg"] = pd.to_numeric(
    df["rpg"],
    errors="coerce"
)

df["heightMeters"] = pd.to_numeric(
    df["heightMeters"],
    errors="coerce"
)


# ============================================================
# 移除必要欄位為空的資料
# ============================================================
df = df.dropna(
    subset=[
        "ppg",
        "rpg",
        "pos",
        "heightMeters"
    ]
)


# ============================================================
# 資料基本資訊
# ============================================================
st.subheader("📊 NBA 資料基本資訊")

col1, col2, col3, col4 = st.columns(4)


with col1:

    st.metric(
        "🏀 球員資料",
        len(df)
    )


with col2:

    st.metric(
        "📈 平均得分",
        f"{df['ppg'].mean():.2f}"
    )


with col3:

    st.metric(
        "🏀 平均籃板",
        f"{df['rpg'].mean():.2f}"
    )


with col4:

    st.metric(
        "📏 平均身高",
        f"{df['heightMeters'].mean():.2f} m"
    )


# ============================================================
# 身高最矮 / 最高
# ============================================================
min_height = df["heightMeters"].min()

max_height = df["heightMeters"].max()


st.subheader("📏 球員身高範圍")

col1, col2 = st.columns(2)


with col1:

    st.metric(
        "⬇️ 最矮",
        f"{min_height:.2f} m"
    )


with col2:

    st.metric(
        "⬆️ 最高",
        f"{max_height:.2f} m"
    )


# ============================================================
# 身高分成 6 個等級
#
# 最矮 → Level 1
#         Level 2
#         Level 3
#         Level 4
#         Level 5
# 最高 → Level 6
# ============================================================
if min_height == max_height:

    df["heightLevel"] = 1

else:

    bins = np.linspace(
        min_height,
        max_height,
        7
    )

    df["heightLevel"] = pd.cut(
        df["heightMeters"],
        bins=bins,
        labels=False,
        include_lowest=True
    ) + 1


# ============================================================
# 轉成整數
# ============================================================
df["heightLevel"] = df["heightLevel"].astype(int)


# ============================================================
# 身高等級範圍
# ============================================================
st.subheader("📐 身高 6 級")

height_range = (
    df.groupby("heightLevel")["heightMeters"]
    .agg(
        最矮身高="min",
        最高身高="max"
    )
    .reset_index()
)


height_range["最矮身高"] = (
    height_range["最矮身高"]
    .round(2)
)


height_range["最高身高"] = (
    height_range["最高身高"]
    .round(2)
)


st.dataframe(
    height_range,
    width="stretch",
    hide_index=True
)


# ============================================================
# Plotly Scatter
# ============================================================
st.subheader("📊 得分籃板關係圖")


fig = px.scatter(

    df,

    # X
    x="ppg",

    # Y
    y="rpg",

    # 顏色
    color="pos",

    # 大小
    size="heightLevel",

    # 標題
    title="得分籃板關係圖",

    # 中文 Label
    labels={
        "ppg": "平均每場得分",
        "rpg": "平均每場籃板",
        "pos": "位置",
        "heightLevel": "身高等級",
        "heightMeters": "身高（公尺）",
        "personId": "球員 ID"
    },

    # Hover 顯示
    hover_data={
        "personId": True,
        "ppg": ":.2f",
        "rpg": ":.2f",
        "pos": True,
        "heightMeters": ":.2f",
        "heightLevel": True
    },

    # 最大點
    size_max=35
)


# ============================================================
# Plotly 顏色與樣式
# ============================================================
fig.update_traces(

    marker=dict(

        opacity=0.8,

        line=dict(
            width=1,
            color="white"
        )
    )
)


# ============================================================
# Plotly Layout
# ============================================================
fig.update_layout(

    template="plotly_white",

    paper_bgcolor="white",

    plot_bgcolor="white",

    height=700,

    font=dict(
        family="Arial, Microsoft JhengHei, sans-serif",
        size=14,
        color="#263238"
    ),

    title=dict(

        text="得分籃板關係圖",

        x=0.5,

        font=dict(
            size=30,
            color="#263238"
        )
    ),

    xaxis=dict(

        title="平均每場得分",

        title_font=dict(
            size=18,
            color="#263238"
        ),

        tickfont=dict(
            color="#455a64"
        ),

        gridcolor="#e5e7eb"
    ),

    yaxis=dict(

        title="平均每場籃板",

        title_font=dict(
            size=18,
            color="#263238"
        ),

        tickfont=dict(
            color="#455a64"
        ),

        gridcolor="#e5e7eb"
    ),

    legend=dict(

        title="位置",

        font=dict(
            color="#263238"
        ),

        bgcolor="rgba(255,255,255,0.9)",

        bordercolor="#dddddd",

        borderwidth=1
    )
)


# ============================================================
# Streamlit 顯示 Plotly
# ============================================================
st.plotly_chart(
    fig,
    width="stretch"
)


# ============================================================
# 顯示 DataFrame
# ============================================================
with st.expander("🔎 查看 JOIN 後的完整資料"):

    st.dataframe(
        df,
        width="stretch",
        height=500
    )


# ============================================================
# 資料統計
# ============================================================
st.subheader("📈 NBA 統計資料")

st.dataframe(
    df[
        [
            "ppg",
            "rpg",
            "heightMeters"
        ]
    ].describe(),
    width="stretch"
)


# ============================================================
# 完成
# ============================================================
st.success(
    "🎉 NBA 得分籃板關係圖完成！"
)