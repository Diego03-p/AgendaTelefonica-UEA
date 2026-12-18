from contacto import Contacto
from agenda import AgendaTelefonica


def leer_entero(mensaje: str) -> int:
    while True:
        entrada = input(mensaje)
        try:
            # Conversión explícita de str a int
            return int(entrada)
        except ValueError:
            print("[Error de validación] Debe ingresar un número entero válido.")


def leer_caracter_categoria() -> str:
    while True:
        entrada = input("Categoría [F = Familia, T = Trabajo, O = Otro]: ").strip().upper()
        if len(entrada) == 1 and entrada in ('F', 'T', 'O'):
            return entrada
        print("[Error de validación] Ingrese únicamente un carácter: F, T u O.")


def leer_booleano_favorito() -> bool:
    while True:
        entrada = input("¿Marcar como favorito? [S = Sí, N = No]: ").strip().upper()
        if entrada == 'S':
            return True
        elif entrada == 'N':
            return False
        print("[Error de validación] Responda únicamente con 'S' o 'N'.")


def precargar_datos_ejemplo(agenda: AgendaTelefonica) -> None:
    """Carga 4 contactos iniciales para facilitar pruebas y demostraciones."""
    muestras = (
        Contacto("Carlos Mendoza", "0991234567", "cmendoza@mail.com", 'F', 45, True),
        Contacto("Ana Lucía Torres", "0987654321", "atorres@empresa.ec", 'T', 32, True),
        Contacto("Luis Fernando Gómez", "0965432198", "lgomez@correo.com", 'O', 28, False),
        Contacto("María Elena Paredes", "0951122334", "mparedes@mail.com", 'F', 61, False),
    )
    for item in muestras:
        agenda.registrar_contacto(item)


def ejecutar_menu() -> None:
    agenda = AgendaTelefonica(capacidad_maxima=15)
    precargar_datos_ejemplo(agenda)

    while True:
        print("\n" + "*" * 46)
        print("   SISTEMA A: AGENDA TELEFÓNICA (UEA)")
        print("*" * 46)
        print("1. Registrar nuevo contacto")
        print("2. Visualizar todos los contactos")
        print("3. Consultar contacto por criterio")
        print("4. Mostrar reporte de resumen (Matriz)")
        print("5. Salir")
        print("*" * 46)

        opcion = leer_entero("Seleccione una opción (1-5): ")

        if opcion == 1:
            print("\n--- Registro de Nuevo Contacto ---")
            try:
                nombres = input("Nombres completos: ")
                telefono = input("Número telefónico: ")
                correo = input("Correo electrónico: ")
                categoria = leer_caracter_categoria()
                edad = leer_entero("Edad (1 - 120): ")
                favorito = leer_booleano_favorito()

                nuevo = Contacto(nombres, telefono, correo, categoria, edad, favorito)
                agenda.registrar_contacto(nuevo)
                print("\n[Éxito] Contacto registrado correctamente en el vector.")
            except (ValueError, OverflowError) as error:
                print(f"\n[Operación cancelada] {error}")

        elif opcion == 2:
            agenda.visualizar_contactos()

        elif opcion == 3:
            print("\n--- Consulta por Criterio ---")
            print("1. Buscar por nombre")
            print("2. Filtrar por categoría")
            sub_opcion = leer_entero("Elija el criterio (1-2): ")

            if sub_opcion == 1:
                nombre_buscar = input("Ingrese el nombre o parte del nombre: ")
                agenda.consultar_por_nombre(nombre_buscar)
            elif sub_opcion == 2:
                cat_buscar = leer_caracter_categoria()
                agenda.consultar_por_categoria(cat_buscar)
            else:
                print("[Aviso] Subopción no válida.")

        elif opcion == 4:
            agenda.mostrar_reporte_resumen()

        elif opcion == 5:
            print("\nCerrando la Agenda Telefónica. ¡Hasta pronto!")
            break

        else:
            print("\n[Error] Opción fuera de rango. Seleccione entre 1 y 5.")


if __name__ == "__main__":
    ejecutar_menu()
