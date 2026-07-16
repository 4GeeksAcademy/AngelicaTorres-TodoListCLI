# Proyecto: Aplicación de Lista de Tareas CLI (Python)

Esta aplicación es una herramienta de línea de comandos (CLI) diseñada para gestionar tareas pendientes de manera eficiente, persistiendo los datos en un archivo CSV.

## Descripción del Problema

El equipo operativo de una empresa de logística necesita una forma centralizada y rápida de gestionar tareas para evitar pérdidas de información entre turnos.

## Requisitos Funcionales (Brief)

* **Agregar:** Permitir crear una nueva tarea mediante un título.
* **Listar:** Mostrar todas las tareas pendientes con un número de posición único.
* **Eliminar:** Borrar una tarea basándose en su posición numérica.
* **Persistencia:** Guardar automáticamente las tareas en un archivo llamado `todos.csv`.
* **Carga:** Cargar automáticamente las tareas al iniciar la aplicación desde `todos.csv`.

## Propuesta Técnica Ampliada (Lógica Complementaria)

Para que la aplicación sea robusta y profesional, se recomienda implementar las siguientes características adicionales:

1. **Manejo de Errores:**
* Verificar si el archivo `todos.csv` existe antes de intentar leerlo.
* Manejar excepciones al ingresar datos (ej. si el usuario ingresa texto en lugar de un número al intentar eliminar una tarea).


2. **Interfaz de Usuario:**
* Crear un menú interactivo que se repita hasta que el usuario decida salir.
* Limpiar la pantalla o usar separadores para mejorar la legibilidad.


3. **Formato de Archivo:**
* Usar la librería `csv` de Python para asegurar que el archivo sea estructurado.


4. **Estructura de Datos:**
* Utilizar una lista de diccionarios o una lista simple de strings para manejar las tareas en memoria durante la ejecución.



---

## Estructura Sugerida del Código

```python
import csv
import os

ARCHIVO_TAREAS = 'todos.csv'

def cargar_tareas():
    # Lógica para leer el archivo CSV y retornar una lista
    pass

def guardar_tareas(tareas):
    # Lógica para escribir la lista en el archivo CSV
    pass

def mostrar_tareas(tareas):
    # Imprimir la lista con su índice + 1
    pass

def agregar_tarea(tareas):
    # Pedir título y añadir a la lista
    pass

def eliminar_tarea(tareas):
    # Pedir índice, validar y eliminar
    pass

def main():
    tareas = cargar_tareas()
    # Bucle principal (menú)
    while True:
        print("\n--- GESTOR DE TAREAS ---")
        print("1. Ver tareas | 2. Agregar | 3. Eliminar | 4. Salir")
        opcion = input("Elige una opción: ")
        # Lógica de flujo...
        
if __name__ == "__main__":
    main()

```