
import random

# Lista de citas
citas = [
    "El éxito es la suma de pequeños esfuerzos.",
    "Nunca dejes de aprender.",
    "La disciplina supera a la motivación.",
    "Cada día es una nueva oportunidad.",
    "Los grandes logros comienzan con pequeños pasos."
]


# Función para mostrar el título
def mostrar_titulo():
    print("=" * 45)
    print("          GENERADOR DE CITAS")
    print("=" * 45)


# Función para obtener una cita
def obtener_cita():
    return random.choice(citas)


# Función principal
def generador():

    mostrar_titulo()

    while True:

        cita = obtener_cita()

        print("\nTu cita es:")
        print(cita)

        continuar = input("\n¿Quieres otra cita? (s/n): ")

        if continuar.lower() != "s":
            print("\nGracias por utilizar el generador.")
            break


# Ejecutar el programa
generador()
