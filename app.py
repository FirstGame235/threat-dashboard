import re
import pandas as pd
from dash import Dash, html, dcc
import plotly.express as px
from collections import Counter

# --- 1. THE PARSER: Extract malicious IPs from the log file ---
log_file_path = 'auth.log'
failed_ips = []

# This regex pattern looks for "Failed password" and captures the IPv4 address
pattern = re.compile(r"Failed password.*from ([0-9]+\.[0-9]+\.[0-9]+\.[0-9]+)")

with open(log_file_path, 'r') as file:
    for line in file:
        match = pattern.search(line)
        if match:
            failed_ips.append(match.group(1)) # Grab just the IP address

# Count how many times each IP failed
ip_counts = Counter(failed_ips)

# Convert the data into a Pandas DataFrame (a structured table)
df = pd.DataFrame(ip_counts.items(), columns=['IP Address', 'Failed Attempts'])
df = df.sort_values(by='Failed Attempts', ascending=False)


# --- 2. THE DASHBOARD: Build the UI and visual graphs ---
app = Dash(__name__)

# Create a bar chart using Plotly
fig = px.bar(df, x='IP Address', y='Failed Attempts', 
             title='Suspicious Login Attempts by IP', 
             template='plotly_dark',
             color='Failed Attempts',
             color_continuous_scale='Reds')

# Define the HTML layout of the web page
app.layout = html.Div(style={'backgroundColor': '#111111', 'minHeight': '100vh', 'color': '#ffffff', 'padding': '40px', 'fontFamily': 'Arial, sans-serif'}, children=[
    html.H1("Interactive Threat Intelligence Dashboard", style={'textAlign': 'center'}),
    html.Div("Parsing SSH auth.log to visualize brute-force attack vectors.", style={'textAlign': 'center', 'marginBottom': '40px', 'color': '#aaaaaa'}),
    dcc.Graph(id='threat-graph', figure=fig)
])

# Run the server
if __name__ == '__main__':
    app.run(debug=True)