from contacto import Contacto


class AgendaTelefonica:
    """
    Clase gestora del Sistema A: Agenda telefónica.
    Utiliza un vector estático de capacidad fija y una matriz bidimensional 3x2
    para el reporte estadístico, sin emplear colecciones dinámicas prohibidas.
    """

    def __init__(self, capacidad_maxima: int = 20):
        self.__capacidad = capacidad_maxima
        # Vector unidimensional estático preasignado
        self.__vector_contactos = [None] * self.__capacidad
        self.__cantidad_actual = 0

        # Matriz bidimensional 3x2 (Filas: Familia, Trabajo, Otro | Columnas: Favorito, No favorito)
        self.__matriz_resumen = [
            [0, 0],  # Fila 0: Familia
            [0, 0],  # Fila 1: Trabajo
            [0, 0]   # Fila 2: Otro
        ]

    def get_cantidad_actual(self) -> int:
        return self.__cantidad_actual

    def get_capacidad(self) -> int:
        return self.__capacidad

    def esta_llena(self) -> bool:
        return self.__cantidad_actual >= self.__capacidad

    def registrar_contacto(self, nuevo_contacto: Contacto) -> None:
        if self.esta_llena():
            raise OverflowError(f"La agenda alcanzó su capacidad máxima ({self.__capacidad} contactos).")

        # Inserción indexada en el vector estático
        self.__vector_contactos[self.__cantidad_actual] = nuevo_contacto
        self.__cantidad_actual += 1

    def visualizar_contactos(self) -> None:
        if self.__cantidad_actual == 0:
            print("\n[Aviso] No existen contactos registrados en la agenda.")
            return

        print("\n" + "=" * 92)
        print(f"{'No.':<4} | {'Nombres':<22} | {'Teléfono':<12} | {'Correo':<24} | {'Cat.':<8} | {'Edad':<4} | Fav.")
        print("-" * 92)
        for i in range(self.__cantidad_actual):
            print(f"{i + 1:<4} | {self.__vector_contactos[i]}")
        print("=" * 92)

    def consultar_por_nombre(self, texto_busqueda: str) -> None:
        if self.__cantidad_actual == 0:
            print("\n[Aviso] La agenda está vacía.")
            return

        criterio = texto_busqueda.strip().lower()
        encontrados = 0
        print(f"\nResultados de búsqueda para '{texto_busqueda}':")
        print("-" * 92)
        for i in range(self.__cantidad_actual):
            contacto = self.__vector_contactos[i]
            if criterio in contacto.get_nombres().lower():
                print(f"{i + 1:<4} | {contacto}")
                encontrados += 1

        if encontrados == 0:
            print("No se encontraron contactos que coincidan con ese nombre.")
        print("-" * 92)

    def consultar_por_categoria(self, codigo_cat: str) -> None:
        if self.__cantidad_actual == 0:
            print("\n[Aviso] La agenda está vacía.")
            return

        codigo = codigo_cat.upper()
        encontrados = 0
        print(f"\nContactos filtrados por categoría '{codigo}':")
        print("-" * 92)
        for i in range(self.__cantidad_actual):
            contacto = self.__vector_contactos[i]
            if contacto.get_codigo_categoria() == codigo:
                print(f"{i + 1:<4} | {contacto}")
                encontrados += 1

        if encontrados == 0:
            print("No hay contactos registrados en esta categoría.")
        print("-" * 92)

    def __actualizar_matriz_resumen(self) -> None:
        # Reiniciar celdas de la matriz 3x2
        for f in range(3):
            for c in range(2):
                self.__matriz_resumen[f][c] = 0

        # Recorrer el vector y clasificar en la matriz [fila][columna]
        for i in range(self.__cantidad_actual):
            contacto = self.__vector_contactos[i]
            cat = contacto.get_codigo_categoria()

            if cat == 'F':
                fila = 0
            elif cat == 'T':
                fila = 1
            else:
                fila = 2

            columna = 0 if contacto.is_favorito() else 1
            self.__matriz_resumen[fila][columna] += 1

    def mostrar_reporte_resumen(self) -> None:
        self.__actualizar_matriz_resumen()
        etiquetas_filas = ("Familia", "Trabajo", "Otro")

        print("\n" + "=" * 58)
        print("      REPORTE DE RESUMEN (MATRIZ 3x2 DE CONTACTOS)")
        print("=" * 58)
        print(f"{'Categoría':<15} | {'Favoritos':<12} | {'No Favoritos':<14} | {'Total':<8}")
        print("-" * 58)

        total_fav = 0
        total_no_fav = 0

        for f in range(3):
            fav = self.__matriz_resumen[f][0]
            no_fav = self.__matriz_resumen[f][1]
            subtotal = fav + no_fav
            total_fav += fav
            total_no_fav += no_fav
            print(f"{etiquetas_filas[f]:<15} | {fav:<12} | {no_fav:<14} | {subtotal:<8}")

        print("-" * 58)
        print(f"{'TOTAL GENERAL':<15} | {total_fav:<12} | {total_no_fav:<14} | {self.__cantidad_actual:<8}")
        print("=" * 58)

        # Cálculo de tipo real (float) mediante conversión explícita
        if self.__cantidad_actual > 0:
            suma_edades = 0
            for i in range(self.__cantidad_actual):
                suma_edades += self.__vector_contactos[i].get_edad()
            promedio_edad = float(suma_edades) / float(self.__cantidad_actual)
            print(f"Promedio de edad de los contactos registrados: {promedio_edad:.2f} años")
        else:
            print("Promedio de edad: 0.00 años (sin registros)")
