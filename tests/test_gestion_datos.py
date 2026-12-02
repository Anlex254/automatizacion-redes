import json
import tempfile
import unittest
from pathlib import Path
from src.gestion_datos import (
    cargar_dispositivos,
    buscar_dispositivo,
    validar_dispositivo
)


class TestGestionDatos(unittest.TestCase):
    def setUp(self):
        """Prepara datos de prueba para cada caso."""
        self.dispositivos = [
            {
                "id": 1,
                "nombre": "R1",
                "tipo": "Router",
                "ip": "192.168.37.19",
                "estado": "Activo"
            },
            {
                "id": 2,
                "nombre": "R1-CORE",
                "tipo": "Router",
                "ip": "10.0.0.1",
                "estado": "Activo"
            }
        ]

    # --- 5 Pruebas Base ---
    def test_buscar_dispositivo_existente(self):
        resultado = buscar_dispositivo(self.dispositivos, 1)
        self.assertEqual(resultado["nombre"], "R1")

    def test_buscar_dispositivo_inexistente(self):
        resultado = buscar_dispositivo(self.dispositivos, 99)
        self.assertIsNone(resultado)

    def test_validar_dispositivo_correcto(self):
        dispositivo = {
            "nombre": "R1-LAN",
            "tipo": "Router",
            "ip": "192.168.10.1",
            "estado": "Activo"
        }
        self.assertTrue(validar_dispositivo(dispositivo))

    def test_validar_dispositivo_incompleto(self):
        dispositivo = {
            "nombre": "R1-LAN",
            "tipo": "Router",
            "ip": "192.168.10.1"
        }
        self.assertFalse(validar_dispositivo(dispositivo))

    def test_cargar_dispositivos(self):
        with tempfile.TemporaryDirectory() as carpeta:
            ruta = Path(carpeta) / "datos.json"
            with ruta.open("w", encoding="utf-8") as archivo:
                json.dump(self.dispositivos, archivo)
            resultado = cargar_dispositivos(ruta)
            self.assertEqual(len(resultado), 2)
            self.assertEqual(resultado[0]["nombre"], "R1")

    # --- 3 Pruebas Adicionales ---
    def test_validar_nombre_vacio(self):
        dispositivo = {
            "nombre": "   ",
            "tipo": "Router",
            "ip": "192.168.10.1",
            "estado": "Activo"
        }
        self.assertFalse(validar_dispositivo(dispositivo))

    def test_validar_ip_vacia(self):
        dispositivo = {
            "nombre": "R1-LAN",
            "tipo": "Router",
            "ip": "",
            "estado": "Activo"
        }
        self.assertFalse(validar_dispositivo(dispositivo))

    def test_validar_campo_tipo_incorrecto(self):
        dispositivo = {
            "nombre": 12345,
            "tipo": "Router",
            "ip": "192.168.10.1",
            "estado": "Activo"
        }
        self.assertFalse(validar_dispositivo(dispositivo))


if __name__ == "__main__":
    unittest.main()