import csv
import os

ARCHIVO_TAREAS = "todos.csv"


def load_todos():
    if not os.path.exists(ARCHIVO_TAREAS):
        return []

    tareas = []
    with open(ARCHIVO_TAREAS, mode="r", newline="", encoding="utf-8") as archivo:
        lector = csv.reader(archivo)
        for fila in lector:
            if fila and fila[0].strip():
                tareas.append(fila[0].strip())

    return tareas


def save_todos(tareas):
    with open(ARCHIVO_TAREAS, mode="w", newline="", encoding="utf-8") as archivo:
        escritor = csv.writer(archivo)
        for tarea in tareas:
            escritor.writerow([tarea])


def print_list(tareas):
    if not tareas:
        print("No hay tareas pendientes.")
        return

    for posicion, tarea in enumerate(tareas, start=1):
        print(f"{posicion}. {tarea}")


def mostrar_tareas(tareas):
    print("\n--- TAREAS PENDIENTES ---")
    print_list(tareas)


def add_one_task(tareas, titulo):
    titulo_limpio = titulo.strip()
    if not titulo_limpio:
        return False

    tareas.append(titulo_limpio)
    return True


def delete_task(tareas, posicion):
    if posicion < 1 or posicion > len(tareas):
        return None

    return tareas.pop(posicion - 1)


def agregar_tarea(tareas):
    print("\n--- AGREGAR TAREAS ---")
    print("Escribe una tarea por linea. Deja vacio y presiona Enter para terminar.")
    tareas_agregadas = 0

    while True:
        titulo = input("Nueva tarea: ").strip()
        if not titulo:
            break

        if add_one_task(tareas, titulo):
            tareas_agregadas += 1
            print("Tarea agregada correctamente.")

    if tareas_agregadas == 0:
        print("No se agregaron tareas.")
        return

    save_todos(tareas)
    print(f"Se agregaron {tareas_agregadas} tarea(s).")


def eliminar_tarea(tareas):
    print("\n--- ELIMINAR TAREA ---")
    if not tareas:
        print("No hay tareas para eliminar.")
        return

    mostrar_tareas(tareas)
    valor = input("Ingresa la posicion de la tarea a eliminar: ").strip()

    try:
        posicion = int(valor)
    except ValueError:
        print("Debes ingresar un numero valido.")
        return

    tarea_eliminada = delete_task(tareas, posicion)
    if tarea_eliminada is None:
        print("Numero fuera de rango.")
        return

    save_todos(tareas)
    print(f"Tarea eliminada: {tarea_eliminada}")


def main():
    tareas = load_todos()

    while True:
        print("\n--- GESTOR DE TAREAS ---")
        print("1. Ver tareas | 2. Agregar | 3. Eliminar | 4. Salir")

        opcion = input("Elige una opcion: ").strip()

        if opcion == "1":
            mostrar_tareas(tareas)
        elif opcion == "2":
            agregar_tarea(tareas)
        elif opcion == "3":
            eliminar_tarea(tareas)
        elif opcion == "4":
            print("Hasta luego.")
            break
        else:
            print("Opcion invalida. Intenta de nuevo.")


if __name__ == "__main__":
    main()
