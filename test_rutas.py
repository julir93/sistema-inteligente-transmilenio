"""Pruebas automatizadas del prototipo. Ejecutar: python -m unittest -v"""

import unittest

from algoritmo_rutas import PlanificadorRutas


class TestPlanificadorRutas(unittest.TestCase):
    def setUp(self):
        self.planificador = PlanificadorRutas()

    def test_encuentra_ruta_entre_portales(self):
        resultado = self.planificador.buscar_ruta("Portal Norte", "Portal Sur")
        self.assertEqual(resultado["origen"], "Portal Norte")
        self.assertEqual(resultado["destino"], "Portal Sur")
        self.assertGreater(resultado["tiempo_min"], 0)
        self.assertEqual(resultado["estaciones"][0], "Portal Norte")
        self.assertEqual(resultado["estaciones"][-1], "Portal Sur")

    def test_origen_igual_destino(self):
        resultado = self.planificador.buscar_ruta("Ricaurte", "Ricaurte")
        self.assertEqual(resultado["tiempo_min"], 0)
        self.assertEqual(resultado["estaciones"], ["Ricaurte"])

    def test_estacion_inexistente(self):
        with self.assertRaises(ValueError):
            self.planificador.buscar_ruta("Estacion Inventada", "Portal Sur")

    def test_transbordos_no_negativos(self):
        resultado = self.planificador.buscar_ruta("Portal Norte", "Portal Sur")
        self.assertGreaterEqual(len(resultado["transbordos"]), 0)
        self.assertGreaterEqual(resultado["tiempo_min"], 0)


if __name__ == "__main__":
    unittest.main()
