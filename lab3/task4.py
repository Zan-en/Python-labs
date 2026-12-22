from pathlib import Path
import numpy as np
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

df = pd.read_csv("lab3/data/music_streaming_hits_charts_2026.csv")

print(df.shape)
print(df.dtypes)
print(df.isna().sum())
print(df.describe(include="all"))
print("duplicates:", df.duplicated().sum())

num_cols = df.select_dtypes(include="number").columns
cat_cols = df.select_dtypes(exclude=["number", "bool"]).columns

for col in num_cols:
    df[col] = df[col].fillna(df[col].median())

for col in cat_cols:
    df[col] = df[col].fillna(df[col].mode()[0])

df = df.drop_duplicates().reset_index(drop=True)

df["reach_score"] = df["chart_appearances_count"] * df["available_countries_count"]
df["duration_min"] = df["duration_sec"] / 60

corr_cols = [
    "chart_appearances_count",
    "best_chart_position",
    "deezer_rank",
    "duration_min",
    "available_countries_count",
    "bpm",
    "gain_db",
    "reach_score",
]
corr = df[corr_cols].corr().round(3)

grouped = (
    df.groupby("primary_genre")["reach_score"]
    .agg(count="count", mean="mean", median="median")
    .sort_values("count", ascending=False)
)
top_genres = grouped.head(10).index

pivot = pd.pivot_table(
    df[df["primary_genre"].isin(top_genres)],
    values="reach_score",
    index="primary_genre",
    columns="popularity_tier",
    aggfunc="mean",
    fill_value=0,
)

top5 = (
    df[df["available_countries_count"] >= 150]
    .sort_values("reach_score", ascending=False)
    .head(5)[["track_title", "artist_name", "primary_genre", "available_countries_count", "reach_score"]]
)

tpl = "plotly_white"
sub = df[df["primary_genre"].isin(top_genres)]

bar_data = grouped.loc[top_genres].sort_values("mean", ascending=False).reset_index()
fig = px.bar(
    bar_data,
    x="primary_genre",
    y="mean",
    text=bar_data["mean"].round(1),
    title="Средний reach_score по топ-10 жанрам",
    labels={"primary_genre": "Жанр", "mean": "Средний reach_score"},
    template=tpl,
)
fig.update_traces(textposition="outside")
fig.write_html("lab3/chart_bar.html")

fig = px.box(
    sub,
    x="primary_genre",
    y="reach_score",
    title="Распределение reach_score по жанрам",
    labels={"primary_genre": "Жанр", "reach_score": "reach_score"},
    template=tpl,
)
fig.write_html("lab3/chart_box.html")

fig = px.scatter(
    sub,
    x="available_countries_count",
    y="reach_score",
    color="primary_genre",
    title="reach_score и число стран",
    labels={"available_countries_count": "Страны", "reach_score": "reach_score", "primary_genre": "Жанр"},
    template=tpl,
)
k, b = np.polyfit(sub["available_countries_count"], sub["reach_score"], 1)
xs = np.linspace(sub["available_countries_count"].min(), sub["available_countries_count"].max(), 100)
fig.add_trace(go.Scatter(x=xs, y=k * xs + b, mode="lines", name="Тренд", line=dict(dash="dash")))
fig.write_html("lab3/chart_scatter_trend.html")

fig = px.imshow(
    pivot,
    text_auto=".1f",
    aspect="auto",
    title="Сводная: жанр x popularity_tier",
    labels={"x": "Уровень популярности", "y": "Жанр", "color": "reach_score"},
    template=tpl,
)
fig.write_html("lab3/chart_heatmap.html")

out = "\n\n".join([
    f"shape: {df.shape}",
    corr.to_string(),
    grouped.round(2).to_string(),
    pivot.round(2).to_string(),
    top5.to_string(index=False),
])
print(out)
Path("lab3/analytics_music.txt").write_text(out, encoding="utf-8")