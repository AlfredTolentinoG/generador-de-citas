
import random

# Diccionario de citas
citas = {
    "motivacion": [
        "Cada día es una nueva oportunidad.",
        "Cree en tus posibilidades.",
        "Nunca renuncies a tus sueños."
    ],

    "disciplina": [
        "La disciplina supera a la motivación.",
        "La constancia construye resultados.",
        "El esfuerzo diario produce resultados."
    ],

    "exito": [
        "El éxito comienza con una decisión.",
        "Los grandes logros requieren esfuerzo.",
        "Aprende de cada fracaso."
    ],

    "aprendizaje": [
        "Nunca dejes de aprender.",
        "El conocimiento abre nuevas puertas.",
        "Cada error es una oportunidad para aprender."
    ]
}


# Mostrar el título
def mostrar_titulo():
    print("=" * 45)
    print("          GENERADOR DE CITAS")
    print("=" * 45)


# Mostrar las categorías
def mostrar_menu():
    print("\nSelecciona una categoría:")
    print("1. Motivación")
    print("2. Disciplina")
    print("3. Éxito")
    print("4. Aprendizaje")
    print("0. Salir")


# Obtener una cita
def obtener_cita(categoria):
    return random.choice(citas[categoria])


# Programa principal
def generador():

    categorias = {
        "1": "motivacion",
        "2": "disciplina",
        "3": "exito",
        "4": "aprendizaje"
    }

    mostrar_titulo()

    while True:

        mostrar_menu()

        opcion = input("\nElige una opción: ")

        if opcion == "0":
            print("\nGracias por utilizar el generador.")
            break

        elif opcion in categorias:

            categoria = categorias[opcion]

            cita = obtener_cita(categoria)

            print("\nTu cita es:")
            print(cita)

        else:
            print("\nOpción no válida. Inténtalo nuevamente.")


# Ejecutar el programa
if __name__ == "__main__":
    generador()
