"""
nodo.py
--------
Aqui defino la clase Nodo, que representa una sola ciudad (aeropuerto)
dentro del sistema EcoVuelo. Cada nodo guarda su nombre y un diccionario
con sus conexiones directas, donde la clave es el nombre de la ciudad
vecina y el valor es la distancia en kilometros de esa ruta.

Elijo un diccionario para las conexiones porque me permite buscar,
agregar y eliminar una ruta en tiempo constante, sin tener que recorrer
toda la lista de vecinos cada vez.
"""


class Nodo:

    def __init__(self, nombre):
        # Nombre de la ciudad que representa este nodo
        self.nombre = nombre
        # Diccionario de conexiones: ciudad_vecina -> distancia_km
        self.conexiones = {}

    def agregar_conexion(self, ciudad_destino, distancia_km):
        # Agrego o actualizo el peso de la ruta hacia una ciudad vecina
        self.conexiones[ciudad_destino] = distancia_km

    def eliminar_conexion(self, ciudad_destino):
        # Elimino la ruta hacia una ciudad vecina si existe
        if ciudad_destino in self.conexiones:
            del self.conexiones[ciudad_destino]

    def tiene_conexion(self, ciudad_destino):
        # Verifico si existe una ruta directa hacia la ciudad indicada
        return ciudad_destino in self.conexiones

    def obtener_peso(self, ciudad_destino):
        # Devuelvo la distancia en km hacia la ciudad indicada, o None si no existe
        return self.conexiones.get(ciudad_destino)

    def grado(self):
        # Cuento cuantas rutas totales salen de este nodo
        return len(self.conexiones)

    def __repr__(self):
        return "Nodo({})".format(self.nombre)
