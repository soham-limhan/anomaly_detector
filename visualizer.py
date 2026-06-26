import plotly.graph_objects as go

def plot_trend_with_anomalies(df, x_col, y_col):
    normal = df[df["is_anomaly"] == False]
    anomalies = df[df["is_anomaly"] == True]

    fig = go.Figure()

    # Normal trend line
    fig.add_trace(go.Scatter(
        x=normal[x_col], y=normal[y_col],
        mode="lines+markers",
        name="Normal",
        line=dict(color="#4A90D9")
    ))

    # Anomaly points in red
    fig.add_trace(go.Scatter(
        x=anomalies[x_col], y=anomalies[y_col],
        mode="markers",
        name="Anomaly",
        marker=dict(color="red", size=10, symbol="x")
    ))

    fig.update_layout(
        title=f"{y_col} — Trend & Anomalies",
        xaxis_title=x_col,
        yaxis_title=y_col,
        template="plotly_white"
    )
    return fig