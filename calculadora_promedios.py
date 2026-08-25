def ingresar_calificaciones():
    materias = []
    calificaciones = []
    
    while True:
        nombre = input("\nIngrese el nombre de la materia: ").strip()
        while not nombre:
            print("El nombre de la materia no puede estar vacío.")
            nombre = input("Ingrese el nombre de la materia: ").strip()

        # Validación de calificación numérica entre 0 y 10
        while True:
            try:
                nota = float(input(f"Ingrese la calificación para '{nombre}' (0 a 10): "))
                if 0 <= nota <= 10:
                    break
                else:
                    print("Error: La calificación debe estar entre 0 y 10.")
            except ValueError:
                print("Error: Debe ingresar un número válido.")

        materias.append(nombre)
        calificaciones.append(nota)

        continuar = input("¿Desea ingresar otra materia? (s/n): ").strip().lower()
        if continuar != 's':
            break

    return materias, calificaciones


def calcular_promedio(calificaciones):
    if not calificaciones:
        return 0.0
    return sum(calificaciones) / len(calificaciones)


def determinar_estado(calificaciones, umbral=5.0):
    aprobadas_indices = []
    reprobadas_indices = []

    for idx, nota in enumerate(calificaciones):
        if nota >= umbral:
            aprobadas_indices.append(idx)
        else:
            reprobadas_indices.append(idx)

    return aprobadas_indices, reprobadas_indices


def encontrar_extremos(calificaciones):
    if not calificaciones:
        return None, None
    
    idx_max = calificaciones.index(max(calificaciones))
    idx_min = calificaciones.index(min(calificaciones))
    
    return idx_max, idx_min


def main():
    print("=== CALCULADORA DE PROMEDIOS ESCOLARES ===")
    
    # 1. Obtener datos
    materias, calificaciones = ingresar_calificaciones()

    # Manejo del caso especial: Sin materias ingresadas
    if not calificaciones:
        print("\nNo se ingresaron materias. El programa ha finalizado.")
        print("\n¡Gracias por utilizar la calculadora! Hasta luego.")
        return

    # 2. Procesar información
    promedio_general = calcular_promedio(calificaciones)
    idx_aprobadas, idx_reprobadas = determinar_estado(calificaciones, umbral=5.0)
    idx_max, idx_min = encontrar_extremos(calificaciones)

    # 3. Resumen final
    print("\n" + "=" * 45)
    print("           RESUMEN ACADÉMICO")
    print("=" * 45)

    print("\n1. LISTA DE MATERIAS Y CALIFICACIONES:")
    for m, c in zip(materias, calificaciones):
        print(f"   • {m}: {c:.2f}")

    print(f"\n2. PROMEDIO GENERAL: {promedio_general:.2f}")

    print("\n3. ESTADO DE MATERIAS (Umbral >= 5.0):")
    if idx_aprobadas:
        nombres_aprobadas = [materias[i] for i in idx_aprobadas]
        print(f"   • Aprobadas ({len(idx_aprobadas)}): {', '.join(nombres_aprobadas)}")
    else:
        print("   • Aprobadas: Ninguna")

    if idx_reprobadas:
        nombres_reprobadas = [materias[i] for i in idx_reprobadas]
        print(f"   • Reprobadas ({len(idx_reprobadas)}): {', '.join(nombres_reprobadas)}")
    else:
        print("   • Reprobadas: Ninguna")

    print("\n4. RENDIMIENTO EXTREMO:")
    print(f"   • Mejor materia: {materias[idx_max]} ({calificaciones[idx_max]:.2f})")
    print(f"   • Peor materia:  {materias[idx_min]} ({calificaciones[idx_min]:.2f})")

    print("\n" + "=" * 45)
    print("¡Gracias por utilizar la calculadora! Hasta luego.")


if __name__ == "__main__":
    main()
