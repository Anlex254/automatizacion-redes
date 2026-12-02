from pathlib import Path
from gestion_datos import (
    cargar_dispositivos,
    buscar_dispositivo,
    validar_dispositivo
)

ruta = (
    Path(__file__).resolve().parents[1]
    / "data"
    / "dispositivos.json"
)

dispositivos = cargar_dispositivos(ruta)
resultado = buscar_dispositivo(dispositivos, 1)

print(resultado)
print("¿Dispositivo válido?:", validar_dispositivo(resultado))