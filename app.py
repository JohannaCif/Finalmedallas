import pandas as pd
import dash
from dash  import html,Input,Output,dcc
import plotly.express as px

#cargar el dataset
Medallas = pd.read_csv("limpiomedallas.csv")
#print(Medallas)

#iniciar la aplicacion
app = dash.Dash(__name__)
#variable servidor
server = app.server   
app.title="Tablero medallas" 

#crear tablero
app.layout = html.Div([
    html.H1("MEDALLAS OLIMPICAS", style={'textAlign':'center'}),
    html.Label("Seleccionar pais"),
    dcc.Dropdown(
        id="selectorpais",
        options=[{'label':pais,'value':pais} for pais in Medallas['Pais'].unique()],
        value='Argentina',
        clearable=False
        ),
    html.Br(),
    html.Div([
        dcc.Graph(id='idbarras',style={'width':'50%','display':'inline-block'}),
        dcc.Graph(id='idpie',style={'width':'50%','display':'inline-block'}),
    ]),
    
])
#actualizar los graficos
@app.callback([Output('idbarras','figure'),
               Output('idpie','figure')],
            [Input('selectorpais','value')])

#crear la funcion para actualizar los graficos
def actualizar(pais):
    #filtros por pais
    datos = Medallas[Medallas['Pais'] == pais].iloc[0]
    tipos = ['Oro','Plata','Bronce']
    valores = [datos['Oro'],datos['Plata'],datos['Bronce']]
    
    #crear el grafico
    figura1 = px.bar(x=tipos,y=valores,title=f"Medallas por tipo - {pais}",
                     color=tipos,color_discrete_map={
                         'Oro':'gold',
                         'Plata':'silver',
                         'Bronce': '#cd7f32'
                     },
                     labels={'x':'Tipo medalla','y':'Cantidad'}
                     )
    figura2 = px.pie(values=valores ,names=tipos,title=f"Proporcion medallas {pais}",
                     color=tipos,color_discrete_map={
                         'Oro':'gold',
                         'Plata':'silver',
                         'Bronce': '#cd7f32'
                         })
    return figura1,figura2


#ejecutar la aplicacion
if __name__ == '__main__':
    app.run(debug=True)