# EcoVuelo - Sistema de Rutas Aereas

Sistema en Python que modela, mediante un grafo no dirigido y ponderado,
la red de rutas aereas de EcoVuelo en la region Sierra Centro de
Ecuador (provincia de Chimborazo).

## Requisitos

- Python 3.10 o superior
- Tkinter (incluido en la instalacion estandar de Python)
- Las librerias listadas en `requirements.txt`

## Instalacion

```
pip install -r requirements.txt
```

## Ejecucion

```
python main.py
```

Al iniciar, el sistema carga automaticamente las 7 ciudades y las 7
rutas base desde `ciudades.csv` y `rutas.csv`. Desde la interfaz grafica
se pueden usar los botones para añadir o eliminar ciudades y rutas,
hacer consultas y ejecutar los recorridos BFS y DFS.

## Estructura del proyecto

- `main.py` - Punto de entrada de la aplicacion.
- `nodo.py` - Clase Nodo, representa cada ciudad.
- `grafo.py` - Clase Grafo, con las 10 operaciones y los algoritmos BFS/DFS.
- `interfaz.py` - Interfaz grafica en Tkinter.
- `ciudades.csv` - Listado inicial de ciudades.
- `rutas.csv` - Listado inicial de rutas con su distancia en km.
- `requirements.txt` - Dependencias del proyecto.

## Ciudades y rutas incluidas

Chambo, Riobamba, Penipe, Colta, Pallatanga, Guamote y Cumandá, con las
distancias tomadas de Google Maps y redondeadas al kilometro mas
cercano para simplificar la representacion del grafo.
