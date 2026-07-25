"""
main.py
--------
Este es el archivo que inicia toda la aplicacion EcoVuelo. Empiezo
creando el grafo vacio, despues cargo las ciudades y rutas iniciales
desde los archivos ciudades.csv y rutas.csv, y finalmente abro la
ventana principal con la interfaz de Tkinter para que el usuario pueda
seguir trabajando desde ahi.
"""

import os
import tkinter as tk

from grafo import Grafo
from interfaz import InterfazEcoVuelo


def iniciar_aplicacion():
    grafo_ecovuelo = Grafo()

    # Uso la carpeta donde se encuentra este mismo archivo para ubicar los
    # csv, asi evito depender de rutas absolutas del computador de cada usuario
    carpeta_actual = os.path.dirname(os.path.abspath(__file__))
    ruta_ciudades = os.path.join(carpeta_actual, "ciudades.csv")
    ruta_rutas = os.path.join(carpeta_actual, "rutas.csv")

    grafo_ecovuelo.cargar_desde_csv(ruta_ciudades, ruta_rutas)

    ventana_principal = tk.Tk()
    InterfazEcoVuelo(ventana_principal, grafo_ecovuelo)
    ventana_principal.mainloop()


if __name__ == "__main__":
    iniciar_aplicacion()
