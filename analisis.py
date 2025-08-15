import pandas as pa
import plotly.express as px

#cargar datos
Data = pa.read_csv("limpiomedallas.csv")
#print(Data)
#medallas totales por pais
Mtotal = Data.groupby('Pais')['Total'].sum().reset_index()
#agrupar de acuerdo al tipo de medallas
Tipome = Data.melt(
    id_vars=['Pais'],
    value_vars=['Oro','Plata','Bronce'],
    var_name='Medalla',
    value_name='Cantidad'
    
)
#agrupar de acuerdo al tipo de medalla
tipo = Tipome.groupby('Medalla')['Cantidad'].sum().reset_index() 
print(tipo)
#grafico de barras
figura = px.bar(Mtotal,
                x='Pais',
                y='Total',
                title="Medallas totales por pais")
figura.show(renderer = "browser")

#grafico pastel
figura2 = px.pie(tipo,
                 names='Medalla',
                 values='Cantidad',
                 title='Total medallas por tipo')
figura2.show(renderer = "browser")
#print(Mtotal)