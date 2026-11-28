"""Lanzador de 'Plugins para Spotify'.

Copia el instalador (.hta) y su icono a una carpeta temporal recien creada y lo
abre con mshta.exe. Como el archivo lo crea este programa en el propio equipo
(no viene "de Internet"), Windows NO muestra el aviso de seguridad
"No se pudo comprobar el editor".
"""
import os
import shutil
import subprocess
import sys
import tempfile

HTA = "Instalar-Spicetify.hta"
ICO = "icono.ico"


def recurso(nombre):
    base = getattr(sys, "_MEIPASS", os.path.dirname(os.path.abspath(__file__)))
    return os.path.join(base, nombre)


def main():
    destino = os.path.join(tempfile.gettempdir(), "PluginsParaSpotify")
    os.makedirs(destino, exist_ok=True)
    for nombre in (HTA, ICO):
        shutil.copyfile(recurso(nombre), os.path.join(destino, nombre))

    mshta = os.path.join(os.environ.get("SystemRoot", r"C:\Windows"), "System32", "mshta.exe")
    subprocess.Popen([mshta, os.path.join(destino, HTA)], creationflags=0x08000000)  # sin consola


if __name__ == "__main__":
    main()
