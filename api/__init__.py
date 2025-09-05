from sodapy import Socrata
import pandas as pd

def consultar_casos(departamento: str, limite: int):
    """
    Consulta los casos de COVID-19 desde la API de datos abiertos de Colombia.

    Parámetros:
        departamento (str): Nombre del departamento a consultar.
        limite (int): Número máximo de registros a obtener.

    Retorna:
        pd.DataFrame: DataFrame con las columnas:
            - ciudad_municipio_nom (Ciudad de ubicación)
            - departamento_nom (Departamento)
            - edad (Edad)
            - fuente_tipo_contagio (Tipo de contagio)
            - estado (Estado actual)
            - pais_viajo_1_nom (País de procedencia, si aplica)
    """

    # Conexión al portal de datos abiertos (sin token → modo público)
    client = Socrata("www.datos.gov.co", None)

    # Filtro de consulta: buscar solo el departamento ingresado
    query = f"departamento_nom = '{departamento.upper()}'"

    # Obtener resultados de la API
    resultados = client.get(
        "gt2j-8ykr",   # ID del dataset de COVID-19
        where=query,
        limit=limite
    )

    # Convertir a DataFrame de pandas
    df = pd.DataFrame.from_records(resultados)

    # Seleccionar solo las columnas necesarias
    columnas = [
        "ciudad_municipio_nom",   # Ciudad de ubicación
        "departamento_nom",       # Departamento
        "edad",                   # Edad
        "fuente_tipo_contagio",   # Tipo de contagio
        "estado",                 # Estado
        "pais_viajo_1_nom"        # País de procedencia
    ]

    # Verificamos que las columnas existan en el dataset
    columnas_existentes = [col for col in columnas if col in df.columns]
    df = df[columnas_existentes]

    return df
