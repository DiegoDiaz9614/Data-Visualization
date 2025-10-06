import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go

#Fake Data
df = pd.DataFrame(np.random.randn(100,4), columns='A B C D'.split())
df.head()

df2 = pd.DataFrame({'Category':['A','B','C'], 'Values':[32,43,50]})
df2.head()

#scatter
# Using absolute values to avoid negative sizes
fig = px.scatter(df, x='A', y='B', size=df['C'].abs() + 0.1, title="Scatter Plot")
fig.show()

#bar
fig = px.bar(df2, x='Category', y='Values', title="Bar Plot")
fig.show()

#bar of counts
fig = px.bar(df.count().reset_index(), x='index', y=0, title="Counts of Columns")
fig.show()

#box
fig = px.box(df, title="Box Plot")
fig.show()

#3d surface
df3 = pd.DataFrame({'x':[1,2,3,4,5],'y':[10,20,30,20,10],'z':[5,4,3,2,1]})
fig = go.Figure(data=[go.Surface(z=[df3['z']])])
fig.update_layout(title='3D Surface Plot')
fig.show()

#spread
df_spread = df[['A','B']].copy()
df_spread['Spread'] = df_spread['A'] - df_spread['B']
fig = px.line(df_spread, y='Spread', title="Spread Plot")
fig.show()

#histogram
fig = px.histogram(df, x='A', nbins=25, title="Histogram of A")
fig.show()

#bubble
fig = px.scatter(df, x='A', y='B', size=df['C'].abs() + 0.1, color='D', title="Bubble Plot")
fig.show()

#scatter matrix
fig = px.scatter_matrix(df, dimensions=['A','B','C','D'], title="Scatter Matrix")
fig.show()
