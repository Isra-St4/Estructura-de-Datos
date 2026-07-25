"""
grafo.py
---------
En este archivo implemento la clase Grafo, que es el motor logico del
sistema EcoVuelo. Uso un grafo NO DIRIGIDO y PONDERADO para modelar la
red de rutas aereas, ya que en la vida real un vuelo directo entre dos
ciudades normalmente puede recorrerse en ambos sentidos con la misma
ruta fisica (el mismo consumo de combustible y la misma distancia).
Por eso, cada vez que agrego una ruta, la registro en los dos nodos
involucrados (ciudad_a hacia ciudad_b y ciudad_b hacia ciudad_a).

La estructura interna es un diccionario donde la clave es el nombre de
la ciudad y el valor es un objeto Nodo. Empiezo importando la clase
Nodo, ya que cada ciudad del sistema se apoya en ella.
"""

from nodo import Nodo
from collections import deque


class Grafo:

    def __init__(self):
        # Diccionario principal: nombre_ciudad -> objeto Nodo
        self.ciudades = {}

   
    # 1. Añadir Ciudad (Agregar Vertice)
    # ------------------------------------------------------------------
    def agregar_ciudad(self, nombre_ciudad):
        nombre_ciudad = nombre_ciudad.strip()
        if nombre_ciudad in self.ciudades:
            return False, "La ciudad '{}' ya esta registrada en el sistema.".format(nombre_ciudad)
        self.ciudades[nombre_ciudad] = Nodo(nombre_ciudad)
        return True, "La ciudad '{}' fue agregada correctamente.".format(nombre_ciudad)

   
    # 2. Eliminar Ciudad (Eliminar Vertice)
    # ------------------------------------------------------------------
    def eliminar_ciudad(self, nombre_ciudad):
        # Antes de eliminar, verifico que la ciudad exista en el sistema
        if nombre_ciudad not in self.ciudades:
            return False, "La ciudad '{}' no existe en el sistema.".format(nombre_ciudad)

        # Elimino primero todas las rutas que otras ciudades tengan hacia esta,
        # para evitar que queden aristas huerfanas apuntando a un nodo borrado
        for otra_ciudad in self.ciudades:
            self.ciudades[otra_ciudad].eliminar_conexion(nombre_ciudad)

        # Finalmente elimino el nodo de la ciudad
        del self.ciudades[nombre_ciudad]
        return True, "La ciudad '{}' y todas sus rutas asociadas fueron eliminadas.".format(nombre_ciudad)


    # 3. Añadir Ruta 
    # ------------------------------------------------------------------
    def agregar_ruta(self, ciudad_a, ciudad_b, distancia_km):
        if ciudad_a not in self.ciudades or ciudad_b not in self.ciudades:
            return False, "Ambas ciudades deben existir antes de crear una ruta."
        if ciudad_a == ciudad_b:
            return False, "No se puede crear una ruta de una ciudad hacia si misma."
        try:
            distancia_km = int(distancia_km)
        except (ValueError, TypeError):
            return False, "La distancia debe ser un numero entero de kilometros."
        if distancia_km <= 0:
            return False, "La distancia debe ser un valor positivo."

        # Como el grafo es no dirigido, registro la conexion en ambos sentidos
        self.ciudades[ciudad_a].agregar_conexion(ciudad_b, distancia_km)
        self.ciudades[ciudad_b].agregar_conexion(ciudad_a, distancia_km)
        return True, "Ruta creada entre '{}' y '{}' con {} km.".format(ciudad_a, ciudad_b, distancia_km)

    
    # 4. Eliminar Ruta 
    # ------------------------------------------------------------------
    def eliminar_ruta(self, ciudad_a, ciudad_b):
        if ciudad_a not in self.ciudades or ciudad_b not in self.ciudades:
            return False, "Ambas ciudades deben existir para eliminar una ruta."
        if not self.ciudades[ciudad_a].tiene_conexion(ciudad_b):
            return False, "No existe una ruta directa entre '{}' y '{}'.".format(ciudad_a, ciudad_b)

        self.ciudades[ciudad_a].eliminar_conexion(ciudad_b)
        self.ciudades[ciudad_b].eliminar_conexion(ciudad_a)
        return True, "Ruta entre '{}' y '{}' eliminada correctamente.".format(ciudad_a, ciudad_b)

    
    # 5. Buscar Ruta 
    # ------------------------------------------------------------------
    def buscar_ruta(self, ciudad_a, ciudad_b):
        if ciudad_a not in self.ciudades or ciudad_b not in self.ciudades:
            return False, "Ambas ciudades deben existir en el sistema."
        existe = self.ciudades[ciudad_a].tiene_conexion(ciudad_b)
        if existe:
            return True, "Si existe un vuelo directo entre '{}' y '{}'.".format(ciudad_a, ciudad_b)
        return True, "No existe un vuelo directo entre '{}' y '{}'.".format(ciudad_a, ciudad_b)

    
    # 6. Buscar Ciudad 
    # ------------------------------------------------------------------
    def buscar_ciudad(self, nombre_ciudad):
        existe = nombre_ciudad in self.ciudades
        if existe:
            return True, "La ciudad '{}' si esta registrada en el sistema.".format(nombre_ciudad)
        return True, "La ciudad '{}' no esta registrada en el sistema.".format(nombre_ciudad)

    
    # 7. Destinos Directos 
    # ------------------------------------------------------------------
    def destinos_directos(self, nombre_ciudad):
        if nombre_ciudad not in self.ciudades:
            return False, [], "La ciudad '{}' no existe en el sistema.".format(nombre_ciudad)
        vecinos = list(self.ciudades[nombre_ciudad].conexiones.keys())
        if not vecinos:
            return True, [], "La ciudad '{}' no tiene destinos directos registrados.".format(nombre_ciudad)
        return True, vecinos, "Destinos directos desde '{}': {}".format(nombre_ciudad, ", ".join(vecinos))

    
    # 8. Consultar Distancia 
    # ------------------------------------------------------------------
    def consultar_distancia(self, ciudad_a, ciudad_b):
        if ciudad_a not in self.ciudades or ciudad_b not in self.ciudades:
            return False, None, "Ambas ciudades deben existir en el sistema."
        peso = self.ciudades[ciudad_a].obtener_peso(ciudad_b)
        if peso is None:
            return False, None, "No existe una ruta directa entre '{}' y '{}'.".format(ciudad_a, ciudad_b)
        return True, peso, "La distancia entre '{}' y '{}' es de {} km.".format(ciudad_a, ciudad_b, peso)

   
    # 9. Calcular Conectividad 
    # ------------------------------------------------------------------
    def calcular_conectividad(self, nombre_ciudad):
        # Como decidi trabajar con un grafo no dirigido, el grado de un
        # nodo es simplemente la cantidad de rutas totales que salen de el,
        # sin diferenciar entre salidas e ingresos.
        if nombre_ciudad not in self.ciudades:
            return False, None, "La ciudad '{}' no existe en el sistema.".format(nombre_ciudad)
        grado = self.ciudades[nombre_ciudad].grado()
        return True, grado, "La ciudad '{}' tiene {} ruta(s) conectada(s).".format(nombre_ciudad, grado)

  
    # 10. Exploracion de la Red: BFS y DFS implementados a mano
    # ------------------------------------------------------------------
    def bfs(self, ciudad_inicio):
        # Recorrido en anchura: visito la red nivel por nivel usando una cola.
        if ciudad_inicio not in self.ciudades:
            return False, [], "La ciudad '{}' no existe en el sistema.".format(ciudad_inicio)

        visitados = set()
        orden_visita = []
        cola = deque()

        cola.append(ciudad_inicio)
        visitados.add(ciudad_inicio)

        while cola:
            ciudad_actual = cola.popleft()
            orden_visita.append(ciudad_actual)

            # Recorro los vecinos en orden alfabetico para que el resultado
            # sea siempre el mismo sin importar como se insertaron las rutas
            vecinos = sorted(self.ciudades[ciudad_actual].conexiones.keys())
            for vecino in vecinos:
                if vecino not in visitados:
                    visitados.add(vecino)
                    cola.append(vecino)

        mensaje = "Recorrido BFS desde '{}': {}".format(ciudad_inicio, " -> ".join(orden_visita))
        return True, orden_visita, mensaje

    def dfs(self, ciudad_inicio):
        # Recorrido en profundidad: avanzo lo mas lejos posible usando una pila
        # (la propia pila de llamadas, mediante recursion) antes de retroceder.
        if ciudad_inicio not in self.ciudades:
            return False, [], "La ciudad '{}' no existe en el sistema.".format(ciudad_inicio)

        visitados = set()
        orden_visita = []

        def _explorar(ciudad_actual):
            visitados.add(ciudad_actual)
            orden_visita.append(ciudad_actual)
            vecinos = sorted(self.ciudades[ciudad_actual].conexiones.keys())
            for vecino in vecinos:
                if vecino not in visitados:
                    _explorar(vecino)

        _explorar(ciudad_inicio)

        # Aprovecho el propio recorrido para verificar si la red es conexa:
        # si el DFS visito todas las ciudades, la red esta totalmente conectada.
        conexa = len(orden_visita) == len(self.ciudades)
        mensaje = "Recorrido DFS desde '{}': {}".format(ciudad_inicio, " -> ".join(orden_visita))
        if conexa:
            mensaje += ". La red esta completamente conectada."
        else:
            mensaje += ". Existen ciudades que no son alcanzables desde este punto."
        return True, orden_visita, mensaje

    
    # Metodos auxiliares para cargar datos y para la visualizacion
    # ------------------------------------------------------------------
    def obtener_todas_las_ciudades(self):
        return list(self.ciudades.keys())

    def obtener_todas_las_rutas(self):
        # Devuelvo cada ruta una sola vez (ya que el grafo no es dirigido)
        rutas_registradas = []
        rutas_vistas = set()
        for nombre_ciudad, nodo in self.ciudades.items():
            for vecino, distancia in nodo.conexiones.items():
                clave = tuple(sorted([nombre_ciudad, vecino]))
                if clave not in rutas_vistas:
                    rutas_vistas.add(clave)
                    rutas_registradas.append((clave[0], clave[1], distancia))
        return rutas_registradas

    def cargar_desde_csv(self, ruta_ciudades, ruta_rutas):
        # Cargo primero las ciudades y despues las rutas entre ellas,
        # leyendo los archivos linea por linea sin usar pandas.
        archivo_ciudades = open(ruta_ciudades, "r", encoding="utf-8")
        lineas_ciudades = archivo_ciudades.readlines()
        archivo_ciudades.close()

        for linea in lineas_ciudades[1:]:
            nombre_ciudad = linea.strip()
            if nombre_ciudad:
                self.agregar_ciudad(nombre_ciudad)

        archivo_rutas = open(ruta_rutas, "r", encoding="utf-8")
        lineas_rutas = archivo_rutas.readlines()
        archivo_rutas.close()

        for linea in lineas_rutas[1:]:
            linea = linea.strip()
            if not linea:
                continue
            partes = linea.split(",")
            origen = partes[0].strip()
            destino = partes[1].strip()
            distancia = partes[2].strip()
            self.agregar_ruta(origen, destino, distancia)
