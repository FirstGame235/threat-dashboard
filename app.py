import re
import pandas as pd
from dash import Dash, html, dcc
import plotly.express as px
from collections import Counter

log_file_path = 'auth.log'
failed_ips = []

pattern = re.compile(r"Failed password.*from ([0-9]+\.[0-9]+\.[0-9]+\.[0-9]+)")

with open(log_file_path, 'r') as file:
    for line in file:
        match = pattern.search(line)
        if match:
            failed_ips.append(match.group(1))

ip_counts = Counter(failed_ips)

df = pd.DataFrame(ip_counts.items(), columns=['IP Address', 'Failed Attempts'])
df = df.sort_values(by='Failed Attempts', ascending=False)



app = Dash(__name__)

fig = px.bar(df, x='IP Address', y='Failed Attempts', 
             title='Suspicious Login Attempts by IP', 
             template='plotly_dark',
             color='Failed Attempts',
             color_continuous_scale='Reds')

app.layout = html.Div(style={'backgroundColor': '#111111', 'minHeight': '100vh', 'color': '#ffffff', 'padding': '40px', 'fontFamily': 'Arial, sans-serif'}, children=[
    html.H1("Interactive Threat Intelligence Dashboard", style={'textAlign': 'center'}),
    html.Div("Parsing SSH auth.log to visualize brute-force attack vectors.", style={'textAlign': 'center', 'marginBottom': '40px', 'color': '#aaaaaa'}),
    dcc.Graph(id='threat-graph', figure=fig)
])

if __name__ == '__main__':
    app.run(debug=True)
