# storage.py

# Módulo csv para trabajar con archivos CSV (Comma Separated Values)
import csv

# Path permite manejar rutas de archivos de forma independiente del sistema operativo
from pathlib import Path


# ======================================================
# RUTAS BASE Y ARCHIVOS CSV
# ======================================================

# Ruta base del proyecto (directorio actual)
BASE = Path('.')

# Archivo donde se guardarán los registros del parqueadero
CSV_PARK = BASE / 'registros_parqueadero.csv'

# Archivo donde se guardarán los registros del resort
CSV_RESORT = BASE / 'registros_resort.csv'


# ======================================================
# EXPORTAR REGISTROS DEL PARQUEADERO A CSV
# ======================================================
def exportar_parqueadero(historico):

    # Encabezados (columnas) del archivo CSV
    headers = [
        'placa',
        'tipo',
        'ingreso',
        'salida',
        'duracion_minutos',
        'total',
        'estado'
    ]

    # Si el archivo NO existe, se debe escribir el encabezado
    write_header = not CSV_PARK.exists()

    # Abre el archivo en modo agregar ('a')
    # newline evita filas en blanco innecesarias
    # encoding utf-8 permite caracteres especiales
    with CSV_PARK.open('a', newline='', encoding='utf-8') as f:

        # Objeto para escribir diccionarios al CSV
        writer = csv.DictWriter(f, fieldnames=headers)

        # Escribe el encabezado solo una vez
        if write_header:
            writer.writeheader()

        # Recorre el historial del parqueadero
        for r in historico:
            # Escribe cada registro como una fila
            writer.writerow(r)


# ======================================================
# EXPORTAR REGISTROS DEL RESORT A CSV
# ======================================================
def exportar_resort(historico):

    # Encabezados del archivo CSV del resort
    headers = [
        'habitacion',
        'huésped',
        'documento',
        'checkin',
        'checkout',
        'noches',
        'subtotal_hab',
        'subtotal_serv',
        'total',
        'estado'
    ]

    # Verifica si el archivo ya existe
    write_header = not CSV_RESORT.exists()

    # Abre el archivo en modo agregar
    with CSV_RESORT.open('a', newline='', encoding='utf-8') as f:

        # Crea el escritor CSV
        writer = csv.DictWriter(f, fieldnames=headers)

        # Escribe el encabezado solo si el archivo es nuevo
        if write_header:
            writer.writeheader()

        # Recorre el historial del resort
        for r in historico:

            # Construye la fila a escribir (sin servicios)
            row = {
                'habitacion': r['habitacion'],
                'huésped': r['huésped'],
                'documento': r['documento'],
                'checkin': r['checkin'],
                'checkout': r['checkout'],
                'noches': r['noches'],
                'subtotal_hab': r['subtotal_hab'],
                'subtotal_serv': r['subtotal_serv'],
                'total': r['total'],
                'estado': r['estado']
            }

            # Escribe la fila en el archivo CSV
            writer.writerow(row)
