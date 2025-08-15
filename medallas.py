import pandas as pa

#cargar datos
Datafra = pa.read_csv("medallas.csv")
#cambiar valor nulos a cero
Datafra = Datafra.fillna(0)
#verifique el datos y luego cambiarlo
Datafra[['Oro','Plata','Bronce']] = Datafra[['Oro','Plata','Bronce']].astype(int)
#eliminar valores duplicados
Datafra = Datafra.drop_duplicates()
print(Datafra)
#guardar un nuevo archivo
Datafra.to_csv('limpiomedallas.csv',index=False)