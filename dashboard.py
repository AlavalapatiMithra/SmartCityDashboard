import pandas as pd
import plotly.express as px
from dash import Dash, dcc, html, Input, Output

# ----------------------------
# 1️⃣ Load and Prepare Data
# ----------------------------
df = pd.read_csv(r"C:\Users\mithr\Videos\Projects\Python\Smart_City_Traffic_AirQuality_Fixed.csv")

# Ensure correct datatypes
df['Timestamp'] = pd.to_datetime(df['Timestamp'])
df = df.sort_values('Timestamp')

# ----------------------------
# 2️⃣ Initialize the Dash App
# ----------------------------
app = Dash(__name__)

app.layout = html.Div([
    html.H1("🚦 Smart City Traffic & Air Quality Dashboard",
            style={'textAlign': 'center', 'color': '#2C3E50'}),

    # KPI Summary Section
    html.Div(id='kpi-cards', style={
        'display': 'flex',
        'justifyContent': 'space-around',
        'margin': '20px',
        'textAlign': 'center'
    }),

    # Location dropdown filter
    html.Div([
        html.Label("Select Location:", style={'fontWeight': 'bold'}),
        dcc.Dropdown(
            id='location-dropdown',
            options=[{'label': loc, 'value': loc} for loc in df['Location'].unique()],
            value=df['Location'].unique()[0],
            style={'width': '60%', 'margin': 'auto'}
        )
    ], style={'padding': '20px', 'textAlign': 'center'}),

    # Charts section
    html.Div([
        dcc.Graph(id='traffic-chart'),
        dcc.Graph(id='air-quality-chart'),
        dcc.Graph(id='correlation-chart')
    ])
])

# ----------------------------
# 3️⃣ Define Callbacks for Interactivity
# ----------------------------
@app.callback(
    [Output('kpi-cards', 'children'),
     Output('traffic-chart', 'figure'),
     Output('air-quality-chart', 'figure'),
     Output('correlation-chart', 'figure')],
    [Input('location-dropdown', 'value')]
)
def update_dashboard(selected_location):
    filtered = df[df['Location'] == selected_location]

    # KPI Calculations
    avg_aqi = round(filtered['AQI'].mean(), 2)
    avg_speed = round(filtered['Avg_Speed'].mean(), 2)
    total_vehicles = int(filtered['Vehicle_Count'].sum())

    kpi_cards = [
        html.Div([
            html.H3("🌫️ Average AQI"),
            html.H2(f"{avg_aqi}", style={'color': '#E74C3C'})
        ], style={'border': '1px solid #ccc', 'borderRadius': '10px', 'padding': '20px', 'width': '25%', 'boxShadow': '2px 2px 10px #ccc'}),

        html.Div([
            html.H3("🚗 Total Vehicles"),
            html.H2(f"{total_vehicles:,}", style={'color': '#3498DB'})
        ], style={'border': '1px solid #ccc', 'borderRadius': '10px', 'padding': '20px', 'width': '25%', 'boxShadow': '2px 2px 10px #ccc'}),

        html.Div([
            html.H3("⚡ Average Speed (km/h)"),
            html.H2(f"{avg_speed}", style={'color': '#27AE60'})
        ], style={'border': '1px solid #ccc', 'borderRadius': '10px', 'padding': '20px', 'width': '25%', 'boxShadow': '2px 2px 10px #ccc'}),
    ]

    # Traffic over time
    traffic_fig = px.line(filtered, x='Timestamp', y='Vehicle_Count',
                          title=f'🚗 Vehicle Count Over Time - {selected_location}',
                          markers=True, color_discrete_sequence=['#3498DB'])
    traffic_fig.update_layout(xaxis_title="Time", yaxis_title="Vehicle Count")

    # Air Quality (AQI) over time
    air_fig = px.line(filtered, x='Timestamp', y='AQI',
                      title=f'🌫️ Air Quality Index Over Time - {selected_location}',
                      markers=True, color_discrete_sequence=['#E74C3C'])
    air_fig.update_layout(xaxis_title="Time", yaxis_title="Air Quality Index")

    # Correlation between Traffic and AQI
    corr_fig = px.scatter(filtered, x='Vehicle_Count', y='AQI',
                          color='Weather',
                          size='PM2.5',
                          hover_data=['PM10', 'CO_Level', 'Avg_Speed'],
                          title=f'🔍 Traffic vs Air Quality - {selected_location}')
    corr_fig.update_layout(xaxis_title="Vehicle Count", yaxis_title="Air Quality Index")

    return kpi_cards, traffic_fig, air_fig, corr_fig

# ----------------------------
# 4️⃣ Run the App 
# ----------------------------
if __name__ == '__main__':
    app.run(debug=True)
