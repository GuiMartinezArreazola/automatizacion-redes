import unittest
import tempfile
import json
from pathlib import Path

from src.gestion_datos import (
    cargar_dispositivos,
    buscar_dispositivo,
    validar_dispositivo
)


class TestGestionDatos(unittest.TestCase):

    def setUp(self):
        self.dispositivos = [
            {
                "id": 1,
                "nombre": "R1",
                "tipo": "Router",
                "ip": "192.168.2.1",
                "estado": "Activo"
            }
        ]

    def test_buscar_dispositivo_existente(self):
        resultado = buscar_dispositivo(self.dispositivos, 1)
        self.assertEqual(resultado["nombre"], "R1")

    def test_buscar_dispositivo_inexistente(self):
        resultado = buscar_dispositivo(self.dispositivos, 99)
        self.assertIsNone(resultado)

    def test_validar_dispositivo_valido(self):
        dispositivo = self.dispositivos[0]
        self.assertTrue(validar_dispositivo(dispositivo))

    def test_validar_dispositivo_incompleto(self):
        dispositivo = {"nombre": "R1"}
        self.assertFalse(validar_dispositivo(dispositivo))

    def test_cargar_dispositivos_json(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            ruta = Path(temp_dir) / "dispositivos.json"

            with ruta.open("w", encoding="utf-8") as archivo:
                json.dump(self.dispositivos, archivo)

            resultado = cargar_dispositivos(ruta)
            self.assertEqual(len(resultado), 1)
            self.assertEqual(resultado[0]["nombre"], "R1")

    # Pruebas adicionales

    def test_nombre_vacio(self):
        dispositivo = {
            "nombre": "",
            "tipo": "Router",
            "ip": "192.168.2.1",
            "estado": "Activo"
        }
        self.assertFalse(validar_dispositivo(dispositivo))

    def test_ip_vacia(self):
        dispositivo = {
            "nombre": "R1",
            "tipo": "Router",
            "ip": "",
            "estado": "Activo"
        }
        self.assertFalse(validar_dispositivo(dispositivo))

    def test_tipo_incorrecto(self):
        dispositivo = {
            "nombre": "R1",
            "tipo": 123,
            "ip": "192.168.2.1",
            "estado": "Activo"
        }
        self.assertFalse(validar_dispositivo(dispositivo))


if __name__ == "__main__":
    unittest.main()