"""
Curso: Fundamentos de Programación - Código 213022
Fase 5 - Evaluación Final POA
Problema 4: Videoteca Digital
Autor: Michael Hernando Rivera Lopez
Grupo: 613
Programa: Ingeniería de Sistemas
"""

catalogo = [
    ["Inception",          2010, 9, "Ciencia Ficción"],
    ["Interstellar",       2014, 9, "Ciencia Ficción"],
    ["Mad Max: Fury Road", 2015, 8, "Acción"],
    ["La La Land",         2016, 8, "Musical"],
    ["Parasite",           2019, 9, "Drama"],
    ["Joker",              2019, 7, "Drama"],
    ["Tenet",              2020, 6, "Ciencia Ficción"]
]

UMBRAL_CALIFICACION = 7   # Calificación mínima aceptable
ANIO_LIMITE = 2015        # Año de lanzamiento mínimo aceptable


def contar_titulos_populares(matriz, umbral, anio_limite):
    """
    Recorre la matriz del catálogo y cuenta cuántos títulos
    cumplen SIMULTÁNEAMENTE:
      - Calificación >= umbral
      - Año de lanzamiento >= anio_limite

    Parámetros:
        matriz (list): Matriz con filas [Título, Año, Calificación, Género]
        umbral (int/float): Calificación mínima requerida
        anio_limite (int): Año mínimo de lanzamiento requerido

    Retorna:
        tuple: (cantidad de títulos que cumplen, lista de títulos destacados)
    """
    contador = 0
    titulos_destacados = []   # Lista auxiliar para mostrar el detalle

    for fila in matriz:
        titulo = fila[0]
        anio = fila[1]
        calificacion = fila[2]
        genero = fila[3]

        # Validación de condición simultánea (AND lógico)
        if calificacion >= umbral and anio >= anio_limite:
            contador += 1
            titulos_destacados.append((titulo, anio, calificacion, genero))

    return contador, titulos_destacados


def main():
    print("=" * 60)
    print("   VIDEOTECA DIGITAL - ANÁLISIS DE POPULARIDAD Y ACTUALIDAD")
    print("=" * 60)
    print("Criterios aplicados:")
    print(f"  - Calificación mínima       : {UMBRAL_CALIFICACION}")
    print(f"  - Año de lanzamiento mínimo : {ANIO_LIMITE}")
    print("-" * 60)

    # Llamado a la función
    total, destacados = contar_titulos_populares(
        catalogo, UMBRAL_CALIFICACION, ANIO_LIMITE
    )

    # Salida: detalle de títulos que cumplen (opcional pero útil)
    if total > 0:
        print("\nTítulos que cumplen AMBOS criterios:")
        print(f"{'Título':<25} {'Año':<6} {'Calif.':<7} {'Género'}")
        print("-" * 60)
        for titulo, anio, calif, genero in destacados:
            print(f"{titulo:<25} {anio:<6} {calif:<7} {genero}")
    else:
        print("\nNingún título cumple con ambos criterios.")

    # Salida principal requerida
    print("-" * 60)
    print(f"\n>> NÚMERO TOTAL DE TÍTULOS QUE CUMPLEN AMBOS CRITERIOS: {total}")
    print("=" * 60)


# Punto de entrada del programa
if __name__ == "__main__":
    main()