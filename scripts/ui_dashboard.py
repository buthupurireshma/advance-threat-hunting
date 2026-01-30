from dash import Dash, dcc, html
import pandas as pd
import plotly.express as px

app = Dash(__name__)

# Load processed data
df = pd.read_csv("data/processed/CICIDS2017_processed.csv")

# Example visualization
fig = px.histogram(df, x='Label', title="Traffic Distribution")

app.layout = html.Div([
    html.H1("Network Security Dashboard"),
    dcc.Graph(figure=fig)
])

if __name__ == '__main__':
    app.run_server(debug=True)
