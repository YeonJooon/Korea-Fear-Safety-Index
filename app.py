
from pathlib import Path

import streamlit as st
import pandas as pd
import numpy as np
import plotly.graph_objects as go


# 1. 페이지 설정

st.set_page_config(
    page_title="Korea FSI",
    page_icon="📊",
    layout="wide"
)


# 2. 데이터 불러오기

project_path = Path(__file__).resolve().parent

df = pd.read_csv(
    project_path / "data/processed/index/fsi_annual.csv"
)

df = df.sort_values("year")


# 3. 반원형 게이지 함수


def gauge(value, title, height=210):

    fig = go.Figure()

    is_main = height >= 300

    labels = [
        "EXTREME<br>FEAR",
        "FEAR",
        "NEUTRAL",
        "SAFETY",
        "EXTREME<br>SAFETY"
    ]

    colors = [
        "#F4B4B4",
        "#F3C6AB",
        "#EBDD9F",
        "#B5D8BC",
        "#82C2A3"
    ]

    borders = [
        "#A52D38",
        "#B97246",
        "#B5A04B",
        "#438D59",
        "#267B53"
    ]

    active = (
        min(4, int(value // 20))
        if pd.notna(value) else -1
    )

    # 반원 구간 및 내부 텍스트
    for i in range(5):

        theta = np.linspace(
            np.pi * (1 - (i * 20 + 0.45) / 100),
            np.pi * (1 - ((i + 1) * 20 - 0.45) / 100),
            80
        )

        x = np.concatenate([
            np.cos(theta),
            0.62 * np.cos(theta[::-1])
        ])

        y = np.concatenate([
            np.sin(theta),
            0.62 * np.sin(theta[::-1])
        ])

        fig.add_trace(go.Scatter(
            x=x,
            y=y,
            fill="toself",
            fillcolor=colors[i] if i == active else "#F1F1F1",
            line=dict(
                color=borders[i] if i == active else "#F1F1F1",
                width=1.5 if i == active else 0
            ),
            hoverinfo="skip",
            showlegend=False
        ))

        angle = np.pi * (1 - (i * 20 + 10) / 100)

        fig.add_annotation(
            x=0.82 * np.cos(angle),
            y=0.82 * np.sin(angle),
            text=f"<b>{labels[i]}</b>",
            textangle=90 - np.degrees(angle),
            showarrow=False,
            xanchor="center",
            yanchor="middle",
            font=dict(
                size=14 if is_main else 9,
                color="#222222" if i == active else "#777777"
            )
        )

    # 내부 눈금
    for tick in range(0, 101, 5):

        theta = np.pi * (1 - tick / 100)

        x = 0.56 * np.cos(theta)
        y = 0.56 * np.sin(theta)

        if tick % 25 == 0:

            fig.add_annotation(
                x=x,
                y=y,
                text=str(tick),
                showarrow=False,
                font=dict(
                    size=13 if is_main else 10,
                    color="#888888"
                )
            )

        else:

            fig.add_trace(go.Scatter(
                x=[x],
                y=[y],
                mode="markers",
                marker=dict(size=3, color="#999999"),
                hoverinfo="skip",
                showlegend=False
            ))

    # 바늘
    if pd.notna(value):

        angle = np.pi * (1 - value / 100)

        fig.add_trace(go.Scatter(
            x=[0, 0.74 * np.cos(angle)],
            y=[0, 0.74 * np.sin(angle)],
            mode="lines",
            line=dict(
                color="#292929",
                width=6 if is_main else 4
            ),
            hoverinfo="skip",
            showlegend=False
        ))

        score = f"{value:.2f}"

    else:

        score = "N/A"

    # 중앙 원형 점수 영역
    fig.add_shape(
        type="circle",
        x0=-0.24,
        x1=0.24,
        y0=-0.24,
        y1=0.24,
        fillcolor="#FFFFFF",
        line=dict(width=0),
        layer="above"
    )

    # 점수
    fig.add_annotation(
        x=0,
        y=0,
        text=f"<b>{score}</b>",
        showarrow=False,
        xanchor="center",
        yanchor="middle",
        font=dict(
            size=27 if is_main else 17,
            color="#252525"
        )
    )

    # 제목
    fig.add_annotation(
        x=0,
        y=1.18,
        text=f"<b>{title}</b>",
        showarrow=False,
        xanchor="center",
        font=dict(size=18 if is_main else 15)
    )

    # 전체 레이아웃
    fig.update_layout(
        height=height,
        margin=dict(l=5, r=5, t=5, b=5),
        xaxis=dict(
            visible=False,
            range=[-1.1, 1.1],
            constrain="domain",
            constraintoward="center"
        ),
        yaxis=dict(
            visible=False,
            range=[-0.28, 1.3],
            scaleanchor="x",
            scaleratio=1,
            constrain="domain",
            constraintoward="middle"
        ),
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)"
    )

    return fig


# 4. 대시보드 제목

st.title("KOREA FEAR & SAFETY INDEX")

st.caption("대한민국 치안 인식 지수 | FSI v0.1")


# 5. 연도 선택

years = df["year"].tolist()

year = st.selectbox(
    "분석 연도",
    years,
    index=len(years) - 1
)

row = df[df["year"] == year].iloc[0]


# 6. 종합 FSI 게이지

left, center, right = st.columns([1, 2, 1])

with center:

    st.plotly_chart(
        gauge(row["fsi"], "종합 FSI", 300),
        config={"displayModeBar": False}
    )


    previous = df[df["year"] == year - 1]

    if not previous.empty and pd.notna(row["fsi"]):

        previous_fsi = previous.iloc[0]["fsi"]

        if pd.notna(previous_fsi):

            change = row["fsi"] - previous_fsi

            st.markdown(
                f"<p style='text-align:center;'>"
                f"전년 대비 {change:+.2f}점</p>",
                unsafe_allow_html=True
            )



# 7. 세 하위 지수

st.divider()

col1, col2, col3 = st.columns(3)

with col1:
    st.plotly_chart(
        gauge(row["reality_index"], "Reality Index"),
        config={"displayModeBar": False}
    )

with col2:
    st.plotly_chart(
        gauge(row["media_index"], "Media Index"),
        config={"displayModeBar": False}
    )

with col3:
    st.plotly_chart(
        gauge(row["public_sentiment_index"], "Public Sentiment"),
        config={"displayModeBar": False}
    )

st.caption(
    "기준 기간: 2019~2024년 | "
    "전국 단위 상대적 안전지수"
)


# 8. 연도별 지수 추이

st.divider()

st.subheader("Historical FSI")

st.caption("연도별 종합 FSI 및 세 하위 지수 추이")

fig = go.Figure()

series = [
    ("reality_index", "Reality", "#2980B9", 2),
    ("media_index", "Media", "#E67E22", 2),
    ("public_sentiment_index", "Public Sentiment", "#27AE60", 2),
    ("fsi", "종합 FSI", "#222222", 4)
]

for column, label, color, width in series:

    fig.add_trace(go.Scatter(
        x=df["year"],
        y=df[column],
        name=label,
        mode="lines+markers",
        line=dict(color=color, width=width),
        marker=dict(size=7),
        connectgaps=False,
        hovertemplate="%{y:.2f}"
    ))

# 기준 점수
fig.add_hline(
    y=50,
    line_dash="dash",
    line_color="#AAAAAA"
)

# 선택 연도 강조
fig.add_vline(
    x=year,
    line_dash="dot",
    line_color="#888888"
)

fig.update_layout(
    height=420,
    template="plotly_white",
    hovermode="x unified",
    xaxis=dict(
        title="연도",
        dtick=1
    ),
    yaxis=dict(
        title="Index Score",
        range=[0, 100],
        dtick=20
    ),
    legend=dict(
        orientation="h",
        x=0.5,
        xanchor="center",
        y=1.12
    ),
    margin=dict(l=30, r=30, t=45, b=30)
)

st.plotly_chart(
    fig,
    config={"displayModeBar": False},
    key="historical_fsi"
)


# 9. 치안 인식 괴리 분석

st.divider()

st.subheader("Perception Gap")

st.caption("실제 치안과 인식 기반 안전지수 간 괴리")

# 선택 연도 괴리 점수

col1, col2, col3 = st.columns(3)

with col1:
    st.metric(
        "Media Gap",
        f'{row["media_gap"]:+.2f}'
        if pd.notna(row["media_gap"]) else "N/A"
    )

with col2:
    st.metric(
        "Public Gap",
        f'{row["public_gap"]:+.2f}'
        if pd.notna(row["public_gap"]) else "N/A"
    )

with col3:
    st.metric(
        "Perception Gap",
        f'{row["perception_gap"]:+.2f}'
        if pd.notna(row["perception_gap"]) else "N/A"
    )

# 연도별 괴리 그래프

gap_df = df.dropna(subset=["perception_gap"])

colors = [
    "#C65B50" if value < 0 else "#3988B5"
    for value in gap_df["perception_gap"]
]

fig = go.Figure()

fig.add_trace(go.Bar(
    x=gap_df["year"],
    y=gap_df["perception_gap"],
    marker_color=colors,
    text=[
        f"{value:+.2f}"
        for value in gap_df["perception_gap"]
    ],
    textposition="outside",
    hovertemplate="%{y:+.2f}점<extra></extra>",
    width=0.55
))

fig.add_hline(
    y=0,
    line_color="#555555",
    line_width=1
)

fig.update_layout(
    height=380,
    template="plotly_white",
    xaxis=dict(
        title="연도",
        dtick=1
    ),
    yaxis=dict(
        title="Perception Gap",
        range=[-55, 55]
    ),
    margin=dict(l=30, r=30, t=30, b=30)
)

st.plotly_chart(
    fig,
    config={"displayModeBar": False},
    key="perception_gap"
)

st.caption(
    "음수: 실제 치안 대비 인식 기반 안전지수가 낮음 | "
    "양수: 실제 치안 대비 인식 기반 안전지수가 높음"
)

st.caption(
    "보도량과 검색량을 활용한 대리지표 간 차이이며, "
    "실제 국민의 공포 수준을 직접 측정한 값은 아닙니다."
)


# 10. 가중치 시뮬레이션

st.divider()

st.subheader("Weight Simulator")

st.caption("하위 지수의 가중치 변화에 따른 종합 FSI 비교")

col1, col2, col3 = st.columns(3)

with col1:
    w_reality = st.slider("Reality", 0, 100, 33)

with col2:
    w_media = st.slider("Media", 0, 100, 33)

with col3:
    w_public = st.slider("Public Sentiment", 0, 100, 33)

total = w_reality + w_media + w_public

if total == 0:

    st.warning("최소 하나의 가중치를 0보다 크게 설정하세요.")

else:

    # 가중치 합계가 1이 되도록 정규화
    weights = np.array([
        w_reality,
        w_media,
        w_public
    ]) / total

    st.caption(
        f"적용 가중치 | Reality: {weights[0]:.2%} | "
        f"Media: {weights[1]:.2%} | "
        f"Public: {weights[2]:.2%}"
    )

    # 시뮬레이션 점수 계산
    sim_df = df.copy()

    sim_df["simulated_fsi"] = (
        sim_df[[
            "reality_index",
            "media_index",
            "public_sentiment_index"
        ]]
        .mul(weights, axis=1)
        .sum(axis=1, skipna=False)
        .round(2)
    )

    sim_row = sim_df[sim_df["year"] == year].iloc[0]

    original = sim_row["fsi"]
    simulated = sim_row["simulated_fsi"]

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric(
            "Original FSI",
            f"{original:.2f}"
            if pd.notna(original) else "N/A"
        )

    with col2:
        st.metric(
            "Simulated FSI",
            f"{simulated:.2f}"
            if pd.notna(simulated) else "N/A"
        )

    with col3:
        st.metric(
            "Difference",
            f"{simulated - original:+.2f}"
            if pd.notna(original) else "N/A"
        )

    # 시뮬레이션 그래프
    fig = go.Figure()

    fig.add_trace(go.Scatter(
        x=sim_df["year"],
        y=sim_df["fsi"],
        name="Original FSI",
        mode="lines+markers",
        line=dict(
            color="#999999",
            width=2,
            dash="dash"
        )
    ))

    fig.add_trace(go.Scatter(
        x=sim_df["year"],
        y=sim_df["simulated_fsi"],
        name="Simulated FSI",
        mode="lines+markers",
        line=dict(
            color="#2980B9",
            width=3
        )
    ))

    fig.add_hline(
        y=50,
        line_dash="dot",
        line_color="#AAAAAA"
    )

    fig.update_layout(
        height=380,
        template="plotly_white",
        hovermode="x unified",
        xaxis=dict(title="연도", dtick=1),
        yaxis=dict(title="FSI Score", range=[0, 100]),
        legend=dict(
            orientation="h",
            x=0.5,
            xanchor="center",
            y=1.12
        ),
        margin=dict(l=30, r=30, t=45, b=30)
    )

    st.plotly_chart(
        fig,
        config={"displayModeBar": False},
        key="weight_simulation"
    )

st.caption(
    "시뮬레이션 결과는 공식 FSI를 변경하지 않습니다. "
    "가중치는 상대 비중으로 자동 정규화됩니다."
)


# 11. 지수 산출 방법론 및 데이터 출처

st.divider()

st.subheader("About the Index")

with st.expander("지수 산출 방법론"):

    st.markdown("""
    - 분석 기간: 2018~2025년
    - 기준 기간: 2019~2024년
    - 표준화: Z-score, 모집단 표준편차
    - 점수 범위: 0~100점
    - 세 하위 지수: 각각 1/3 가중치
    """)

    st.latex(
        r"Z = (x - \mu) / \sigma"
    )

    st.latex(
        r"Score = clip(50 - 25Z, 0, 100)"
    )

    st.latex(
        r"FSI = (Reality + Media + Public) / 3"
    )

with st.expander("점수 구간 및 해석"):

    st.table(pd.DataFrame({
        "점수 구간": [
            "0~20 미만",
            "20~40 미만",
            "40~60 미만",
            "60~80 미만",
            "80~100"
        ],
        "Classification": [
            "Extreme Fear",
            "Fear",
            "Neutral",
            "Safety",
            "Extreme Safety"
        ],
        "해석": [
            "매우 강한 불안 신호",
            "불안 신호",
            "중립 구간",
            "안전 신호",
            "매우 강한 안전 신호"
        ]
    }))

    st.caption(
        "점수 구간은 시각화를 위한 잠정적 분류이며, "
        "검증된 범죄 위험 등급이 아닙니다."
    )

with st.expander("데이터 출처"):

    st.markdown("""
    - [경찰청 범죄 통계](https://www.data.go.kr/)
    - [행정안전부 주민등록 인구통계](https://jumin.mois.go.kr/)
    - [빅카인즈](https://www.bigkinds.or.kr/)
    - [네이버 데이터랩](https://datalab.naver.com/)
    """)

with st.expander("연구의 한계"):

    st.markdown("""
    - 검색량은 실제 공포 심리의 직접 측정값이 아닙니다.
    - 뉴스에는 중복 보도와 해외 기사가 포함될 수 있습니다.
    - 유효한 연간 종합지수 관측치는 7개입니다.
    - 지수 가중치는 잠정적인 설계 가정입니다.
    - 2018년 Reality Index와 종합 FSI는 결측값입니다.
    - 실제 범죄 발생 확률을 의미하지 않습니다.
    """)

st.divider()

st.caption(
    "Korea Fear & Safety Index v0.1 | "
    "Developed by YeonJooon"
)

st.markdown(
    "[GitHub Repository]"
    "(https://github.com/YeonJooon/Korea-Fear-Safety-Index)"
)
