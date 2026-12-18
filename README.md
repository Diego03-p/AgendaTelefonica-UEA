# Sistema A: Agenda Telefónica (UEA-L-UFB-032)

Aplicación de consola desarrollada en **Python 3** bajo el paradigma de **Programación Orientada a Objetos (POO)** para la Guía de Prácticas #01 de la asignatura **Estructura de Datos** (Unidad I: Tipos de datos) de la Universidad Estatal Amazónica (UEA).

## Estructura del proyecto
* `contacto.py`: Define la clase `Contacto` (Tipo de Dato Abstracto) con atributos privados encapsulados y validaciones internas.
* `agenda.py`: Define la clase `AgendaTelefonica`, implementando un **vector unidimensional estático** para almacenar contactos y una **matriz bidimensional (3x2)** para el reporte estadístico por categoría y condición de favorito.
* `main.py`: Contiene el menú interactivo en consola, conversiones explícitas de tipos (`int`, `float`) y manejo de excepciones (`try-except`).

## Requisitos y ejecución
1. Contar con **Python 3.10 o superior** instalado.
2. Clonar o descargar este repositorio y abrir una terminal en la carpeta raíz del proyecto.
3. Ejecutar el archivo principal:
   ```bash
   python main.py
