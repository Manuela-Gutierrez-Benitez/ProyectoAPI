def pedir_datos():
    """
    Solicita al usuario los parámetros de búsqueda:
    - Nombre del departamento
    - Número de registros a consultar

    Retorna:
        tuple: (departamento (str), limite (int))
    """
    departamento = input("Ingrese el nombre del departamento a consultar: ")
    limite = int(input("Ingrese el número de registros a obtener: "))
    return departamento, limite


def mostrar_resultados(df):
    """
    Muestra en pantalla los resultados obtenidos desde la API
    en un formato de tabla alineada.

    Parámetros:
        df (pd.DataFrame): DataFrame con los resultados de la consulta.
                           Debe contener las columnas:
                           - ciudad_municipio_nom
                           - departamento_nom
                           - edad
                           - fuente_tipo_contagio
                           - estado
                           - pais_viajo_1_nom
    """

    # Si el DataFrame está vacío, informamos al usuario
    if df.empty:
        print("\nNo se encontraron resultados.\n")
        return

    print("\nResultados obtenidos:\n")

    # Imprimir los encabezados de las columnas alineados
    print("{:<25} {:<15} {:<5} {:<20} {:<10} {:<20}".format(
        "Ciudad", "Departamento", "Edad", "Tipo", "Estado", "País de procedencia"
    ))

    # Imprimir cada fila del DataFrame con el mismo formato
    for _, fila in df.iterrows():
        print("{:<25} {:<15} {:<5} {:<20} {:<10} {:<20}".format(
            fila.get("ciudad_municipio_nom", ""),
            fila.get("departamento_nom", ""),
            fila.get("edad", ""),
            fila.get("fuente_tipo_contagio", ""),
            fila.get("estado", ""),
            fila.get("pais_viajo_1_nom", "")
        ))
