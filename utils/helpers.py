import json
import csv
from pathlib import Path



def leer_usuarios_csv():
    ruta = Path(__file__).resolve().parent.parent / "datos" / "usuarios.csv"

    with open(ruta, mode="r", encoding="utf-8-sig", newline="") as archivo:

        muestra = archivo.read(2048)
        archivo.seek(0)

        try:
            dialecto = csv.Sniffer().sniff(muestra, delimiters=",;")
        except csv.Error:
            dialecto = csv.excel

        lector = csv.DictReader(archivo, dialect=dialecto)

        # Eliminar espacios de los nombres de columnas
        lector.fieldnames = [
            nombre.strip() for nombre in lector.fieldnames
        ]

        return list(lector)

def leer_posts_json():
    ruta = Path(__file__).resolve().parent.parent / "datos" / "posts.json"

    with open(ruta, mode="r", encoding="utf-8") as archivo:
        return json.load(archivo)

