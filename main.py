from api import consultar_casos
from ui import pedir_datos, mostrar_resultados

def main():
    """
    Función principal del programa.

    Flujo:
    1. Solicita al usuario un departamento y un número de registros.
    2. Llama al módulo API para consultar los casos de COVID-19.
    3. Muestra los resultados en pantalla usando el módulo UI.
    4. Pregunta si el usuario desea realizar otra consulta.
       - Si responde "si", repite el proceso.
       - Si responde "no", finaliza la aplicación.
    """
    while True:  # Bucle principal para repetir consultas
        # Pedimos datos al usuario
        departamento, limite = pedir_datos()

        # Consultamos la API con los parámetros dados
        resultados = consultar_casos(departamento, limite)

        # Mostramos los resultados obtenidos
        mostrar_resultados(resultados)

        # Preguntar si desea hacer otra consulta
        otra = input("\n¿Desea realizar otra consulta? (si/no): ").strip().lower()
        if otra != "si":
            print("Gracias por usar la aplicación. ¡Hasta luego!")
            break


# Punto de entrada de la aplicación
if __name__ == "__main__":
    main()
