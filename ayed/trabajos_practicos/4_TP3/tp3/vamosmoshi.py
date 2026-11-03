#!/usr/bin/python3

import sys
import csv
from grafo import Grafo
import biblioteca

def cargar_datos_iniciales(ruta_archivo):
    # procesa el archivo .pj inicial y estructura la memoria para el resto del programa
    grafo_principal = Grafo(es_dirigido=False)
    diccionario_coordenadas = {}

    try:
        with open(ruta_archivo, 'r') as archivo_datos:
            #primero proceso los vertices (que serian las ciudades)
            linea_cantidad_ciudades = archivo_datos.readline()
            if not linea_cantidad_ciudades:
                return grafo_principal, diccionario_coordenadas
                
            cantidad_ciudades = int(linea_cantidad_ciudades.strip()) #aca el strip elimina los espacios en blanco
            
            
            for indice_ciudad in range(cantidad_ciudades):
                linea_actual = archivo_datos.readline().strip()
                partes_linea = linea_actual.split(',')
                
                nombre_ciudad = partes_linea[0]
                latitud = float(partes_linea[1])
                longitud = float(partes_linea[2])
                
                grafo_principal.agregar_vertice(nombre_ciudad)
                diccionario_coordenadas[nombre_ciudad] = (latitud, longitud)
                
            # proceso las aristas (que representan las conexiones y los tiempos)
            linea_cantidad_conexiones = archivo_datos.readline()
            if not linea_cantidad_conexiones:
                return grafo_principal, diccionario_coordenadas
            
            cantidad_conexiones = int(linea_cantidad_conexiones.strip())
            
            for indice_conexion in range(cantidad_conexiones):
                linea_actual = archivo_datos.readline().strip()
                partes_linea = linea_actual.split(',')
                
                ciudad_origen = partes_linea[0]
                ciudad_destino = partes_linea[1]
                tiempo_viaje = int(partes_linea[2])
                
                grafo_principal.agregar_arista(ciudad_origen, ciudad_destino, tiempo_viaje)
                
    except Exception as error_lectura:
        print(f"Hubo un ERROR al leer el archivo de base de datos: {error_lectura}")
        sys.exit(1)

    return grafo_principal, diccionario_coordenadas

def construir_grafo_dependencias(grafo_original, ruta_csv):
    #lee el archivo CSV de recomendaciones y devuelve un grafo dirigido de dependencias
    grafo_dependencias = Grafo(es_dirigido=True)
    
    # todos los vertices tienen que estar en el orden topologico final
    for vertice in grafo_original.obtener_vertices():
        grafo_dependencias.agregar_vertice(vertice)
        
    with open(ruta_csv, 'r') as archivo_csv:
        lector_csv = csv.reader(archivo_csv)
        
        for fila in lector_csv:
            #filtro las strings vacias por si el archivo de rosita tiene comas que sobran al final
            ciudades_validas = [ciudad.strip() for ciudad in fila if ciudad.strip() != ""]
            
            for indice_columna in range(len(ciudades_validas) - 1):
                ciudad_origen = ciudades_validas[indice_columna]
                ciudad_destino = ciudades_validas[indice_columna+1]
                
                # doblechequeo para asegurar que no tire ValueError desde el Grafo
                if ciudad_origen in grafo_dependencias.obtener_vertices() and ciudad_destino in grafo_dependencias.obtener_vertices():
                    if not grafo_dependencias.estan_unidos(ciudad_origen, ciudad_destino):
                        grafo_dependencias.agregar_arista(ciudad_origen, ciudad_destino)
                    
    return grafo_dependencias

def exportar_kml(ruta_archivo, camino_ciudades, diccionario_coordenadas):
    try: 
        with open(ruta_archivo, 'w') as archivo_kml:
            archivo_kml.write('<?xml version="1.0" encoding="UTF-8"?>\n')
            archivo_kml.write('<kml xmlns="http://earth.google.com/kml/2.1">\n')
            archivo_kml.write('\t<Document>\n')
            archivo_kml.write('\t\t<name>Recorrido Moshi</name>\n\n')
            
            ciudades_dibujadas = set()
            for ciudad in camino_ciudades:
                if ciudad not in ciudades_dibujadas:
                    
                    ciudades_dibujadas.add(ciudad)
                    latitud, longitud = diccionario_coordenadas[ciudad]
                    archivo_kml.write('\t\t<Placemark>\n')
                    archivo_kml.write(f'\t\t\t<name>{ciudad}</name>\n')
                    archivo_kml.write('\t\t\t<Point>\n')
                    archivo_kml.write(f'\t\t\t\t<coordinates>{longitud}, {latitud}</coordinates>\n') 
                    archivo_kml.write('\t\t\t</Point>\n')
                    archivo_kml.write('\t\t</Placemark>\n')
    
            for indice_camino in range(len(camino_ciudades) - 1):
                ciudad_origen = camino_ciudades[indice_camino]
                ciudad_destino = camino_ciudades[indice_camino+1]
                
                lat_origen, lon_origen = diccionario_coordenadas[ciudad_origen]
                lat_destino, lon_destino = diccionario_coordenadas[ciudad_destino]
                
                archivo_kml.write('\n\t\t<Placemark>\n')
                archivo_kml.write('\t\t\t<LineString>\n')
                archivo_kml.write(f'\t\t\t\t<coordinates>{lon_origen}, {lat_origen} {lon_destino}, {lat_destino}</coordinates>\n')
                archivo_kml.write('\t\t\t</LineString>\n')
                archivo_kml.write('\t\t</Placemark>\n')

            archivo_kml.write('\t</Document>\n')
            archivo_kml.write('</kml>\n') 
    except Exception as error_escritura:
        pass


def exportar_pajek(ruta_archivo, arbol_minimizado, diccionario_coordenadas):      
    try:
        with open(ruta_archivo, 'w') as archivo_pj:
            ciudades_totales = arbol_minimizado.obtener_vertices()
            archivo_pj.write(f"{len(ciudades_totales)}\n") 
            
            for ciudad in ciudades_totales:
                latitud, longitud = diccionario_coordenadas[ciudad]
                archivo_pj.write(f"{ciudad},{latitud},{longitud}\n")
            
            lista_aristas = []
            pares_visitados = set()
            
            for vertice_origen in ciudades_totales:
                for vertice_destino in arbol_minimizado.adyacentes(vertice_origen):
                    
                    if (vertice_destino, vertice_origen) not in pares_visitados:
                        peso = arbol_minimizado.peso_arista(vertice_origen, vertice_destino)
                        
                        lista_aristas.append((vertice_origen, vertice_destino, peso)) 
                        pares_visitados.add((vertice_origen, vertice_destino))
            
            archivo_pj.write(f"{len(lista_aristas)}\n")
            
            for origen, destino, peso in lista_aristas:
                archivo_pj.write(f"{origen},{destino},{peso}\n")
                
    except Exception as error_escritura:
        pass
    
# comandos:
def ejecutar_comando_ir(grafo_rutas, diccionario_coordenadas, parametros_crudos):
    argumentos = [parametro.strip() for parametro in parametros_crudos.split(',')] 
    if len(argumentos) != 3:
        return
        
        
    ciudad_origen = argumentos[0]
    ciudad_destino = argumentos[1]
    archivo_kml_salida = argumentos[2]

    try:
        camino_minimo, tiempo_total = biblioteca.camino_minimo_dijkstra(grafo_rutas, ciudad_origen, ciudad_destino)
        if camino_minimo is None:
            print("No se encontro recorrido")
        else:
            print(" -> ".join(camino_minimo))
            print(f"Tiempo total: {tiempo_total}")
            exportar_kml(archivo_kml_salida, camino_minimo, diccionario_coordenadas)
    except ValueError:
        # "agarro" el "panic" simulado si es que mandan una ciudad que no existe
        print("No se encontro recorrido")

def ejecutar_comando_itinerario(grafo_rutas, parametros_crudos):
    archivo_csv_recomendaciones = parametros_crudos.strip()
    
    try:
        #armo el grafo dirigido aca
        grafo_dependencias = construir_grafo_dependencias(grafo_rutas, archivo_csv_recomendaciones)
        
        # le paso el grafo limpio al orden topologico
        itinerario_logico = biblioteca.orden_topologico(grafo_dependencias)
        
        if itinerario_logico is None:
            print("No se encontro recorrido")
        else:
            print(" -> ".join(itinerario_logico))
    except Exception:
        print("No se encontro recorrido")


def ejecutar_comando_viaje(grafo_rutas, diccionario_coordenadas, parametros_crudos):
    argumentos = [parametro.strip() for parametro in parametros_crudos.split(',')]
    if len(argumentos) != 2:
        return
        
    ciudad_origen = argumentos[0]
    archivo_kml_salida = argumentos[1]
    
    try:
        ciclo_viaje, tiempo_total = biblioteca.ciclo_euleriano(grafo_rutas, ciudad_origen)
        if ciclo_viaje is None:
            print("No se encontro recorrido")
        else:
            print(" -> ".join(ciclo_viaje))
            print(f"Tiempo total: {tiempo_total}")
            exportar_kml(archivo_kml_salida, ciclo_viaje, diccionario_coordenadas)
    except ValueError:
        print("No se encontro recorrido")

def ejecutar_comando_reducir_caminos(grafo_rutas, diccionario_coordenadas, parametros_crudos):
    archivo_pj_salida = parametros_crudos.strip()
    
    try:
        arbol_minimizado, peso_total = biblioteca.arbol_tendido_minimo_prim(grafo_rutas)
        if arbol_minimizado is None:
            print("No se encontro recorrido")
        else:
            print(f"Peso total: {peso_total}") #imprime el peso total como especificaron
            exportar_pajek(archivo_pj_salida, arbol_minimizado, diccionario_coordenadas)
            
            
    except ValueError:
        print("No se encontro recorrido")

# el que controla todo:
def procesar_entrada_estandar(grafo_rutas, diccionario_coordenadas):
    # el for es el bucle principal que lee stdin y llama a las funciones
    for linea_consola in sys.stdin:
        linea_limpia = linea_consola.strip()
        if not linea_limpia:
            continue
            
        partes_comando = linea_limpia.split(' ', 1)
        comando_principal = partes_comando[0]
        
        parametros_crudos = ""
        if len(partes_comando) > 1:
            parametros_crudos = partes_comando[1]
        if comando_principal == "ir":
            ejecutar_comando_ir(grafo_rutas, diccionario_coordenadas, parametros_crudos)
        elif comando_principal == "itinerario":
            ejecutar_comando_itinerario(grafo_rutas, parametros_crudos)
            
        elif comando_principal == "viaje": 
            ejecutar_comando_viaje(grafo_rutas, diccionario_coordenadas, parametros_crudos)
            
        elif comando_principal == "reducir_caminos":
            ejecutar_comando_reducir_caminos(grafo_rutas, diccionario_coordenadas, parametros_crudos)
            
            
        else:
            pass #---> el pass es por si pasan un comando que no reconocemos, lo ignoramos 




def main():
    if len(sys.argv) != 2:
        print("Uso: ./vamosmoshi <archivo.pj>")
        sys.exit(1)
        
    # primero delego el parseo y cargo las estructuras a memoria RAM
    grafo_principal, diccionario_coordenadas = cargar_datos_iniciales(sys.argv[1])
    
    #seguro entro al loop del menu esperando el input del usuario
    procesar_entrada_estandar(grafo_principal, diccionario_coordenadas)

if __name__ == "__main__":
    main()