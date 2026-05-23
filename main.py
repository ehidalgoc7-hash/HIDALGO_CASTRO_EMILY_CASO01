from modelo.registro_notas import RegistroNotas

def main():
    sistema = RegistroNotas()

    # 1. Registrar 2 estudiantes
    sistema.agregar_estudiante("EST-001", "Juan Pérez")
    sistema.agregar_estudiante("EST-002", "María López")

    # 2. Registrar 2 asignaturas
    sistema.agregar_asignatura("POO-101", "Programación Orientada a Objetos")
    sistema.agregar_asignatura("BD-102", "Bases de Datos")

    # 3. Agregar 3 notas
    sistema.registrar_nota("EST-001", "POO-101", 9.5)
    sistema.registrar_nota("EST-001", "BD-102", 8.0)
    sistema.registrar_nota("EST-002", "POO-101", 10.0)

    # 4. Mostrar el promedio de un estudiante
    matricula_buscar = "EST-001"
    promedio = sistema.promedio_estudiante(matricula_buscar)
    
    print("=" * 45)
    print("       SISTEMA DE NOTAS ACADÉMICAS       ")
    print("=" * 45)
    
    notas_alumno = sistema.obtener_notas_estudiante(matricula_buscar)
    if notas_alumno:
        print(f"Estudiante: {notas_alumno[0].estudiante.nombre} ({matricula_buscar})")
        print("-" * 45)
        for n in notas_alumno:
            print(f"Asignatura: {n.asignatura.nombre:<30} | Nota: {n.calificacion}")
        print("-" * 45)
        print(f"PROMEDIO FINAL: {promedio}")
    else:
        print(f"No se encontraron registros para la matrícula {matricula_buscar}")
    print("=" * 45)

if __name__ == "__main__":
    main()