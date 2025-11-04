import pandas as pd
from dash import Dash, dcc, html, Input, Output
import plotly.express as px

df = pd.read_csv('data/spacex_launch_data.csv')

app = Dash(__name__)

app.layout = html.Div([
    html.H2('SpaceX Launch Analytics Dashboard'),
    dcc.Dropdown(
        id='site',
        options=[{'label': s, 'value': s} for s in sorted(df['LaunchSite'].unique())],
        value=sorted(df['LaunchSite'].unique())[0]
    ),
    dcc.Graph(id='success-by-year'),
    dcc.Graph(id='payload-distribution')
])

@app.callback(
    Output('success-by-year', 'figure'),
    Input('site', 'value')
)
def update_yearly(site):
    d = df[df['LaunchSite'] == site].copy()
    d['Year'] = pd.to_datetime(d['Date']).dt.year
    grp = d.groupby('Year')['Outcome'].mean().reset_index()
    fig = px.line(grp, x='Year', y='Outcome', markers=True, title=f'Yearly Success Rate - {site}')
    return fig

@app.callback(
    Output('payload-distribution', 'figure'),
    Input('site', 'value')
)
def update_payload(site):
    d = df[df['LaunchSite'] == site]
    fig = px.histogram(d, x='PayloadMass', nbins=20, title=f'Payload Distribution - {site}')
    return fig

if __name__ == '__main__':
    app.run_server(debug=True)
