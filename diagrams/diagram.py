from scripts.db_connection import db_get_connection
import matplotlib
import pandas as pd
import plotly.graph_objects as go

def draw(isin):
    conn = db_get_connection()

    symbol = conn.execute("""SELECT symbol  
                             FROM stocks
                             WHERE isin = ? """, [isin]).fetchone()
    


    query = f"""
    SELECT isin, date, close
    FROM ohlc
    WHERE isin = ?
    ORDER BY date DESC
    """

    df = conn.execute(query, [isin]).fetchdf()

    df["date"] = pd.to_datetime(df["date"])
    df["close"] = pd.to_numeric(df["close"])

    df = df.dropna(subset=["date", "close"])
    

    fig = go.Figure()

    fig.add_trace(
        go.Scatter(
            x=df["date"],
            y=df["close"],
            mode="lines",
            name=isin,
            line=dict(
                color="#2563EB",
                width=1
            )
        )
    )

    fig.update_layout(
        title=f"{symbol} - 25 Years of Historical Prices",
        xaxis_title="Date",
        yaxis_title="Stock Price",
        template="plotly_white",
        #hovermode="x unified",
        height=950
    )

    # Add interactive date selection
    fig.update_xaxes(
        rangeslider_visible=True,
        rangeselector=dict(
            buttons=[
            dict(count=6, label="6M", step="month", stepmode="backward"),
            dict(count=1, label="1Y", step="year", stepmode="backward"),
            dict(count=5, label="5Y", step="year", stepmode="backward"),
            dict(count=10, label="10Y", step="year", stepmode="backward"),
            dict(step="all", label="MAX")
            ]
        )
    )
    fig.write_html("diagrams/stock_history.html")

    conn.close()

if __name__ == "__main__":
    draw("IRO1VLMT0001")