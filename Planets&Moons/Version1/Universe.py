from dash import Dash, html, dcc, callback, Output, Input, dash_table
import plotly.express as px
import pandas as pd

df = pd.read_csv('../data/Universe.csv')

Universe = Dash()

Universe.layout= [
    html.Div(children='Universe in Plotly', style={'textAlign': 'center'}),
    # dash_table is a module to display data inside a Dash data table
    dash_table.DataTable(data=df.to_dict('records'),
                         page_size=10,
                         style_cell = {'textAlign':'left'},
                         style_cell_conditional= [
                             {
                             'if': {'column_id':'Planets'},
                                 'textAlign':'center'
                             },
                             {
                              'if' : {'column_id':'Moons'},
                                 'textAlign':'center'
                             }

                         ]
                         ),
    dcc.Graph(figure=px.scatter(df, x='Planets', y='Moons'), id='graph-content'),
    dcc.RadioItems( options=['Planets','Moons'], value='Planets', id = 'radio-control1', inline=True),
    dcc.RadioItems(options=['Planets','Moons'], value='Moons', id = 'radio-control2', inline=True)
]


# Add callback to use the interactive ability of Dash
@callback(
    Output(component_id='graph-content', component_property='figure'),
    Input(component_id='radio-control1', component_property='value'),
    Input(component_id='radio-control2', component_property='value')
)

def update_graph(x_chosen, y_chosen):
    fig = px.scatter(df, x=x_chosen, y=y_chosen)
    return fig

if __name__ == '__main__':
    Universe.run(debug=True)
