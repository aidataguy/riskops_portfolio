import pandas as pd
import plotly.express as px

def hist_series(df: pd.DataFrame, col: str, color: str | None = None, nbins: int = 50):
    return px.histogram(df, x=col, color=color, nbins=nbins, marginal="box")