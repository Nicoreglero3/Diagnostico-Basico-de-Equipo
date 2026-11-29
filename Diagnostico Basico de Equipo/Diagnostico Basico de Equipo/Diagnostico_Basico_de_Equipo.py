import os
import platform
import shutil
import socket
from datetime import datetime

def hay_internet():
    try:
        socket.create_connection(("8.8.8.8", 53), timeout=3).close()
        return "Sí"
    except OSError:
        return "No"

def main():
    total, usado, libre = shutil.disk_usage(os.path.abspath(os.sep))
    lineas = [
        f"Reporte generado: {datetime.now():%Y-%m-%d %H:%M}",
        f"Equipo: {socket.gethostname()}",
        f"Sistema operativo: {platform.system()} {platform.release()}",
        f"Disco libre: {libre / 1e9:.1f} GB de {total / 1e9:.1f} GB",
        f"Conexión a Internet: {hay_internet()}",
    ]
    texto = "\n".join(lineas)
    print(texto)
    with open("reporte.txt", "w", encoding="utf-8") as f:
        f.write(texto)
    print("\nReporte guardado en reporte.txt")

if __name__ == "__main__":
    main()

