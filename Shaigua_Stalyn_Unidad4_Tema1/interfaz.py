"""
interfaz.py
------------
Aqui construyo la interfaz grafica del sistema EcoVuelo usando Tkinter,
ya que es una libreria que viene incluida con Python y es suficiente
para este nivel de la materia. Voy a crear un menu de botones para que
el usuario pueda interactuar con cada una de las 10 operaciones del
grafo de forma visual, sin tener que escribir codigo.

Cada boton abre una pequeña ventana de dialogo para pedir los datos
necesarios (por ejemplo el nombre de una ciudad) y despues muestra el
resultado en un area de texto tipo consola, para que el usuario vea el
historial de todo lo que ha hecho.
"""

import tkinter as tk
from tkinter import simpledialog, messagebox
import networkx as nx
import matplotlib.pyplot as plt


class InterfazEcoVuelo:

    def __init__(self, ventana, grafo):
        self.ventana = ventana
        self.grafo = grafo

        self.ventana.title("EcoVuelo - Sistema de Rutas Aereas")
        self.ventana.geometry("760x560")

        # Titulo principal de la aplicacion
        titulo = tk.Label(
            self.ventana,
            text="EcoVuelo - Region Sierra Centro (Chimborazo)",
            font=("Arial", 16, "bold"),
        )
        titulo.pack(pady=10)

        # Armo un panel con los botones de las operaciones, organizados en grilla
        panel_botones = tk.Frame(self.ventana)
        panel_botones.pack(pady=5)

        operaciones = [
            ("1. Añadir Ciudad", self.accion_agregar_ciudad),
            ("2. Eliminar Ciudad", self.accion_eliminar_ciudad),
            ("3. Añadir Ruta", self.accion_agregar_ruta),
            ("4. Eliminar Ruta", self.accion_eliminar_ruta),
            ("5. Buscar Ruta", self.accion_buscar_ruta),
            ("6. Buscar Ciudad", self.accion_buscar_ciudad),
            ("7. Destinos Directos", self.accion_destinos_directos),
            ("8. Consultar Distancia", self.accion_consultar_distancia),
            ("9. Grado de la Ciudad", self.accion_calcular_conectividad),
            ("10a. Recorrido BFS", self.accion_bfs),
            ("10b. Recorrido DFS", self.accion_dfs),
            ("Visualizar Grafo", self.accion_visualizar_grafo),
        ]

        fila = 0
        columna = 0
        for texto_boton, funcion in operaciones:
            boton = tk.Button(panel_botones, text=texto_boton, width=22, command=funcion)
            boton.grid(row=fila, column=columna, padx=5, pady=5)
            columna += 1
            if columna == 3:
                columna = 0
                fila += 1

        # Area tipo consola donde voy imprimiendo el resultado de cada accion
        etiqueta_consola = tk.Label(self.ventana, text="Consola de resultados:", font=("Arial", 11, "bold"))
        etiqueta_consola.pack(pady=(15, 0))

        self.consola = tk.Text(self.ventana, height=16, width=90, state="disabled")
        self.consola.pack(pady=5)

        self.escribir_en_consola("Bienvenido al sistema EcoVuelo. Seleccione una operacion para comenzar.")

    def escribir_en_consola(self, mensaje):
        # Habilito la consola solo para escribir y luego la vuelvo a bloquear,
        # asi el usuario no puede editar el historial manualmente
        self.consola.configure(state="normal")
        self.consola.insert(tk.END, "> " + mensaje + "\n")
        self.consola.configure(state="disabled")
        self.consola.see(tk.END)


    # Cada metodo de aqui abajo conecta un boton con su operacion del grafo
    # ------------------------------------------------------------------
    def accion_agregar_ciudad(self):
        nombre = simpledialog.askstring("Añadir Ciudad", "Nombre de la nueva ciudad:")
        if not nombre:
            return
        exito, mensaje = self.grafo.agregar_ciudad(nombre)
        self.escribir_en_consola(mensaje)

    def accion_eliminar_ciudad(self):
        nombre = simpledialog.askstring("Eliminar Ciudad", "Nombre de la ciudad a eliminar:")
        if not nombre:
            return
        exito, mensaje = self.grafo.eliminar_ciudad(nombre)
        self.escribir_en_consola(mensaje)

    def accion_agregar_ruta(self):
        ciudad_a = simpledialog.askstring("Añadir Ruta", "Ciudad de origen:")
        if not ciudad_a:
            return
        ciudad_b = simpledialog.askstring("Añadir Ruta", "Ciudad de destino:")
        if not ciudad_b:
            return
        distancia = simpledialog.askstring("Añadir Ruta", "Distancia en km (numero entero):")
        if not distancia:
            return
        exito, mensaje = self.grafo.agregar_ruta(ciudad_a, ciudad_b, distancia)
        self.escribir_en_consola(mensaje)

    def accion_eliminar_ruta(self):
        ciudad_a = simpledialog.askstring("Eliminar Ruta", "Ciudad de origen:")
        if not ciudad_a:
            return
        ciudad_b = simpledialog.askstring("Eliminar Ruta", "Ciudad de destino:")
        if not ciudad_b:
            return
        exito, mensaje = self.grafo.eliminar_ruta(ciudad_a, ciudad_b)
        self.escribir_en_consola(mensaje)

    def accion_buscar_ruta(self):
        ciudad_a = simpledialog.askstring("Buscar Ruta", "Ciudad de origen:")
        if not ciudad_a:
            return
        ciudad_b = simpledialog.askstring("Buscar Ruta", "Ciudad de destino:")
        if not ciudad_b:
            return
        exito, mensaje = self.grafo.buscar_ruta(ciudad_a, ciudad_b)
        self.escribir_en_consola(mensaje)

    def accion_buscar_ciudad(self):
        nombre = simpledialog.askstring("Buscar Ciudad", "Nombre de la ciudad:")
        if not nombre:
            return
        exito, mensaje = self.grafo.buscar_ciudad(nombre)
        self.escribir_en_consola(mensaje)

    def accion_destinos_directos(self):
        nombre = simpledialog.askstring("Destinos Directos", "Ciudad de origen:")
        if not nombre:
            return
        exito, vecinos, mensaje = self.grafo.destinos_directos(nombre)
        self.escribir_en_consola(mensaje)

    def accion_consultar_distancia(self):
        ciudad_a = simpledialog.askstring("Consultar Distancia", "Ciudad de origen:")
        if not ciudad_a:
            return
        ciudad_b = simpledialog.askstring("Consultar Distancia", "Ciudad de destino:")
        if not ciudad_b:
            return
        exito, peso, mensaje = self.grafo.consultar_distancia(ciudad_a, ciudad_b)
        self.escribir_en_consola(mensaje)

    def accion_calcular_conectividad(self):
        nombre = simpledialog.askstring("Grado de la Ciudad", "Nombre de la ciudad:")
        if not nombre:
            return
        exito, grado, mensaje = self.grafo.calcular_conectividad(nombre)
        self.escribir_en_consola(mensaje)

    def accion_bfs(self):
        nombre = simpledialog.askstring("Recorrido BFS", "Ciudad de inicio:")
        if not nombre:
            return
        exito, orden, mensaje = self.grafo.bfs(nombre)
        self.escribir_en_consola(mensaje)

    def accion_dfs(self):
        nombre = simpledialog.askstring("Recorrido DFS", "Ciudad de inicio:")
        if not nombre:
            return
        exito, orden, mensaje = self.grafo.dfs(nombre)
        self.escribir_en_consola(mensaje)

    def accion_visualizar_grafo(self):
        # Uso NetworkX unicamente para dibujar el grafo, tal como lo permite
        # la consigna. La logica de BFS, DFS y todas las operaciones las
        # implemento a mano en grafo.py, sin depender de esta libreria.
        grafo_dibujo = nx.Graph()
        grafo_dibujo.add_nodes_from(self.grafo.obtener_todas_las_ciudades())

        etiquetas_peso = {}
        for origen, destino, distancia in self.grafo.obtener_todas_las_rutas():
            grafo_dibujo.add_edge(origen, destino, weight=distancia)
            etiquetas_peso[(origen, destino)] = "{} km".format(distancia)

        if grafo_dibujo.number_of_nodes() == 0:
            messagebox.showinfo("Visualizar Grafo", "No hay ciudades registradas todavia.")
            return

        posiciones = nx.spring_layout(grafo_dibujo, seed=42)

        plt.figure(figsize=(8, 6))
        nx.draw(
            grafo_dibujo,
            posiciones,
            with_labels=True,
            node_color="#8ecae6",
            node_size=1800,
            font_size=9,
            font_weight="bold",
            edge_color="#457b9d",
        )
        nx.draw_networkx_edge_labels(grafo_dibujo, posiciones, edge_labels=etiquetas_peso, font_size=8)
        plt.title("Red de Rutas Aereas EcoVuelo")
        plt.axis("off")
        plt.tight_layout()
        plt.show()
