import pandas as pd
import plotly.express as px
from dash import Dash, html, dcc, Input, Output

spacex_df = pd.read_csv("spacex_launch_dash.csv")
min_payload = spacex_df['Payload Mass (kg)'].min()
max_payload = spacex_df['Payload Mass (kg)'].max()

app = Dash(__name__)

app.layout = html.Div([
    html.H1('SpaceX Launch Records Dashboard', style={'textAlign': 'center'}),
    # Task 1: Dropdown
    dcc.Dropdown(
        id='site-dropdown',
        options=[{'label': 'All Sites', 'value': 'ALL'}] +
                [{'label': s, 'value': s} for s in spacex_df['Launch Site'].unique()],
        value='ALL',
        placeholder='Select a Launch Site',
        searchable=True),
    dcc.Graph(id='success-pie-chart'),
    html.P("Payload range (Kg):"),
    # Task 3: Range slider
    dcc.RangeSlider(id='payload-slider', min=0, max=10000, step=1000,
                    marks={i: str(i) for i in range(0, 10001, 2500)},
                    value=[min_payload, max_payload]),
    dcc.Graph(id='success-payload-scatter-chart'),
])

# Task 2: Pie chart
@app.callback(Output('success-pie-chart', 'figure'),
              Input('site-dropdown', 'value'))
def get_pie_chart(site):
    if site == 'ALL':
        return px.pie(spacex_df, values='class', names='Launch Site',
                      title='Successful Launches by Site')
    df = spacex_df[spacex_df['Launch Site'] == site]
    counts = df['class'].value_counts().reset_index()
    counts.columns = ['class', 'count']
    return px.pie(counts, values='count', names='class',
                  title=f'Success (1) vs Failure (0) for {site}')

# Task 4: Scatter plot
@app.callback(Output('success-payload-scatter-chart', 'figure'),
              [Input('site-dropdown', 'value'), Input('payload-slider', 'value')])
def get_scatter_chart(site, payload):
    df = spacex_df[spacex_df['Payload Mass (kg)'].between(payload[0], payload[1])]
    if site != 'ALL':
        df = df[df['Launch Site'] == site]
    return px.scatter(df, x='Payload Mass (kg)', y='class',
                      color='Booster Version Category',
                      title='Payload vs Launch Success')

if __name__ == '__main__':
    app.run(port=8051)