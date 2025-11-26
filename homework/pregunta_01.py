"""
Escriba el codigo que ejecute la accion solicitada en cada pregunta.
"""

# pylint: disable=import-outside-toplevel
import pandas as pd
import re

def pregunta_01():
    """
    Construya y retorne un dataframe de Pandas a partir del archivo
    'files/input/clusters_report.txt'. Los requierimientos son los siguientes:

    - El dataframe tiene la misma estructura que el archivo original.
    - Los nombres de las columnas deben ser en minusculas, reemplazando los
      espacios por guiones bajos.
    - Las palabras clave deben estar separadas por coma y con un solo
      espacio entre palabra y palabra.


    """
    with open("files/input/clusters_report.txt", "r", encoding="utf-8") as f:
        lines = [ln.rstrip() for ln in f.readlines()]

    # Saltar encabezado y línea de guiones
    lines = lines[4:]

    data = []
    current = None

    # Regex para detectar inicio de un nuevo cluster
    start_re = re.compile(r"^\s*(?P<cluster>\d+)\s+(?P<cantidad>\d+)\s+(?P<porc>[\d,]+)\s*%\s*(?P<rest>.*)$")

    for line in lines:
        if line.strip() == "":
            continue

        m = start_re.match(line)
        if m:
            # Si había un cluster anterior, guardarlo
            if current is not None:
                # Normalizar texto de palabras clave
                txt = current["principales_palabras_clave"]
                txt = re.sub(r"\s+", " ", txt)
                txt = re.sub(r"\s*,\s*", ", ", txt)
                txt = txt.strip()
                # Quitar punto final si existe
                if txt.endswith("."):
                    txt = txt[:-1]
                current["principales_palabras_clave"] = txt
                data.append(current)

            cluster = int(m.group("cluster"))
            cantidad = int(m.group("cantidad"))
            porc = m.group("porc").replace(",", ".")
            porc = float(porc)
            rest = m.group("rest").strip()

            current = {
                "cluster": cluster,
                "cantidad_de_palabras_clave": cantidad,
                "porcentaje_de_palabras_clave": porc,
                "principales_palabras_clave": rest
            }
        else:
            # Continuación de las palabras clave
            if current is not None:
                added = line.strip()
                current["principales_palabras_clave"] += " " + added

    # Agregar último registro
    if current is not None:
        txt = current["principales_palabras_clave"]
        txt = re.sub(r"\s+", " ", txt)
        txt = re.sub(r"\s*,\s*", ", ", txt)
        txt = txt.strip()
        if txt.endswith("."):
            txt = txt[:-1]
        current["principales_palabras_clave"] = txt
        data.append(current)

    df = pd.DataFrame(data)

    # Asegurar orden de columnas y tipos
    df = df[["cluster", "cantidad_de_palabras_clave", "porcentaje_de_palabras_clave", "principales_palabras_clave"]]
    df["cluster"] = df["cluster"].astype(int)
    df["cantidad_de_palabras_clave"] = df["cantidad_de_palabras_clave"].astype(int)
    df["porcentaje_de_palabras_clave"] = df["porcentaje_de_palabras_clave"].astype(float)

    return df
