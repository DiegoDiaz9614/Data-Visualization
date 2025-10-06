# Plotly Imports

import pandas as pd
import plotly.graph_objs as go 
from plotly.offline import init_notebook_mode, iplot

init_notebook_mode(connected=True) 

# ** Import pandas and read the csv file: 2014_World_Power_Consumption**
power = pd.read_csv('2014_World_Power_Consumption.csv')

# ** Check the head of the DataFrame. **
print(power.head())

# ** Referencing the lecture notes, create a Choropleth Plot of the Power Consumption for Countries using the data and layout dictionary. **
data = dict(
    type='choropleth',
    locations = power['Country'],
    z = power['Power Consumption KWH'],
    text = power['Country'],
    colorscale = 'Viridis',
    colorbar = {'title':'Power Consumption KWH'}
)

layout = dict(
    title = '2014 Power Consumption per Country',
    geo = dict(showframe=False, projection={'type':'mercator'})
)

choromap = go.Figure(data=[data], layout=layout)
iplot(choromap, validate=False)

# ## USA Choropleth

# ** Import the 2012_Election_Data csv file using pandas. **
election = pd.read_csv('2012_Election_Data.csv')

# ** Check the head of the DataFrame. **
print(election.head())

# ** Now create a plot that displays the Voting-Age Population (VAP) per state. If you later want to play around with other columns, make sure you consider their data type. VAP has already been transformed to a float for you. **
data = dict(
    type='choropleth',
    locations = election['State Abv'],  # state abbreviations
    z = election['Voting-Age Population (VAP)'],
    text = election['State'],
    colorscale = 'Reds',
    colorbar = {'title':'VAP'}
)

layout = dict(
    title = '2012 Voting-Age Population by State',
    geo = dict(scope='usa')
)

choromap = go.Figure(data=[data], layout=layout)
iplot(choromap, validate=False)

# # Great Job!
