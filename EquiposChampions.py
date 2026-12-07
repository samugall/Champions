import numpy as np
import matplotlib.pyplot as plt

archivo = 'equiposChampions.csv'

equipos = np.loadtxt(
    archivo,
    delimiter=',',
    skiprows=1,
    usecols=(0,),
    dtype=str,
    encoding='utf-8'
)

datos_numericos = np.loadtxt(
    archivo,
    delimiter=',',
    skiprows=1,
    usecols=(2, 3, 4, 5, 6),
    dtype=int,
    encoding='utf-8'
)

ganados = datos_numericos[:, 0]
empatados = datos_numericos[:, 1]
perdidos = datos_numericos[:, 2]

puntos = (ganados * 3) + (empatados * 1) + (perdidos * 0)

goles_favor = datos_numericos[:, 3]
goles_contra = datos_numericos[:, 4]

diferencia_goles = goles_favor - goles_contra

resultados = np.column_stack((equipos, puntos, diferencia_goles))

np.savetxt(
    'tabla_posiciones.csv',
    resultados,
    delimiter=',',
    fmt='%s',
    header='equipo,puntos,diferencia_goles',
    comments='',
    encoding='utf-8'
)

plt.figure(figsize=(12, 6))
plt.bar(equipos, puntos, color='steelblue')
plt.title('Puntos obtenidos por equipo en la Champions League')
plt.xlabel('Equipos')
plt.ylabel('Puntos')
plt.xticks(rotation=45, ha='right')
plt.tight_layout()

plt.savefig('puntos_champions.png', dpi=300)
plt.show()