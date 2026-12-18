class Contacto:
    """
    Clase que representa un registro (Tipo de Dato Abstracto) de contacto telefónico.
    Aplica encapsulamiento mediante atributos privados y validación en sus métodos.
    """

    def __init__(self, nombres: str, telefono: str, correo: str,
                 codigo_categoria: str, edad: int, es_favorito: bool):
        self.__nombres = ""
        self.__telefono = ""
        self.__correo = ""
        self.__codigo_categoria = ''  # Carácter de longitud 1: 'F', 'T' u 'O'
        self.__edad = 0
        self.__es_favorito = False

        # Asignación mediante setters para validar integridad
        self.set_nombres(nombres)
        self.set_telefono(telefono)
        self.set_correo(correo)
        self.set_codigo_categoria(codigo_categoria)
        self.set_edad(edad)
        self.set_es_favorito(es_favorito)

    # --- Getters ---
    def get_nombres(self) -> str:
        return self.__nombres

    def get_telefono(self) -> str:
        return self.__telefono

    def get_correo(self) -> str:
        return self.__correo

    def get_codigo_categoria(self) -> str:
        return self.__codigo_categoria

    def get_nombre_categoria(self) -> str:
        if self.__codigo_categoria == 'F':
            return "Familia"
        elif self.__codigo_categoria == 'T':
            return "Trabajo"
        return "Otro"

    def get_edad(self) -> int:
        return self.__edad

    def is_favorito(self) -> bool:
        return self.__es_favorito

    # --- Setters con validación ---
    def set_nombres(self, nombres: str) -> None:
        if not nombres or not nombres.strip():
            raise ValueError("El nombre del contacto no puede estar vacío.")
        self.__nombres = nombres.strip()

    def set_telefono(self, telefono: str) -> None:
        limpio = telefono.strip()
        if len(limpio) < 7 or not limpio.replace("+", "").isdigit():
            raise ValueError("El teléfono debe contener al menos 7 dígitos numéricos.")
        self.__telefono = limpio

    def set_correo(self, correo: str) -> None:
        limpio = correo.strip()
        if "@" not in limpio or "." not in limpio.split("@")[-1]:
            raise ValueError("El correo electrónico no tiene un formato válido (ej. usuario@dominio.com).")
        self.__correo = limpio

    def set_codigo_categoria(self, codigo: str) -> None:
        if len(codigo) != 1 or codigo.upper() not in ('F', 'T', 'O'):
            raise ValueError("La categoría debe ser un carácter válido: 'F' (Familia), 'T' (Trabajo) u 'O' (Otro).")
        self.__codigo_categoria = codigo.upper()

    def set_edad(self, edad: int) -> None:
        if not isinstance(edad, int) or edad < 1 or edad > 120:
            raise ValueError("La edad debe ser un número entero entre 1 y 120.")
        self.__edad = edad

    def set_es_favorito(self, es_favorito: bool) -> None:
        if not isinstance(es_favorito, bool):
            raise ValueError("La condición de favorito debe ser un valor lógico (True/False).")
        self.__es_favorito = es_favorito

    def __str__(self) -> str:
        fav_texto = "Sí" if self.__es_favorito else "No"
        return (f"{self.__nombres:<22} | {self.__telefono:<12} | {self.__correo:<24} | "
                f"{self.get_nombre_categoria():<8} | {self.__edad:<4} | {fav_texto}")
