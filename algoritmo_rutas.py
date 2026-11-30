"""Construcción del grafo y búsqueda de menor tiempo mediante Dijkstra."""

import heapq
from collections import defaultdict
from itertools import count

from base_conocimiento import CONEXIONES
from motor_inferencia import MotorInferencia


class PlanificadorRutas:
    def __init__(self):
        self.grafo = defaultdict(list)
        for origen, destino, servicio, minutos in CONEXIONES:
            # La demostración trata cada conexión como utilizable en ambos sentidos.
            self.grafo[origen].append((destino, servicio, minutos))
            self.grafo[destino].append((origen, servicio, minutos))
        self.motor = MotorInferencia()

    def buscar_ruta(self, origen: str, destino: str) -> dict:
        self.motor.validar_puntos(origen, destino)

        if origen == destino:
            return {
                "origen": origen, "destino": destino, "pasos": [],
                "estaciones": [origen], "servicios": [], "transbordos": [],
                "tiempo_min": 0
            }

        # El estado incluye la línea actual: llegar a una estación por líneas
        # distintas puede producir costos futuros diferentes.
        inicio = (origen, None)
        distancias = {inicio: 0}
        anteriores = {}
        secuencia = count()
        cola = [(0, next(secuencia), inicio)]
        estado_final = None

        while cola:
            costo, _, estado = heapq.heappop(cola)
            if costo != distancias.get(estado):
                continue

            estacion, linea_actual = estado
            if estacion == destino:
                estado_final = estado
                break

            for vecina, nueva_linea, minutos in self.grafo[estacion]:
                penalizacion = self.motor.costo_transbordo(
                    linea_actual, nueva_linea
                )
                nuevo_costo = costo + minutos + penalizacion
                nuevo_estado = (vecina, nueva_linea)

                if nuevo_costo < distancias.get(nuevo_estado, float("inf")):
                    distancias[nuevo_estado] = nuevo_costo
                    anteriores[nuevo_estado] = (
                        estado, vecina, nueva_linea, minutos, penalizacion
                    )
                    heapq.heappush(
                        cola, (nuevo_costo, next(secuencia), nuevo_estado)
                    )

        if estado_final is None:
            raise ValueError(
                f"No se encontró una ruta entre '{origen}' y '{destino}'."
            )

        pasos = []
        estado = estado_final
        while estado != inicio:
            previo, vecina, linea, minutos, penalizacion = anteriores[estado]
            pasos.append({
                "desde": previo[0],
                "hasta": vecina,
                "servicio": linea,
                "minutos": minutos,
                "penalizacion_transbordo": penalizacion
            })
            estado = previo
        pasos.reverse()

        estaciones = [origen]
        servicios = []
        transbordos = []
        linea_anterior = None

        for paso in pasos:
            if linea_anterior is not None and paso["servicio"] != linea_anterior:
                transbordos.append({
                    "estacion": paso["desde"],
                    "de": linea_anterior,
                    "a": paso["servicio"]
                })
            if not servicios or servicios[-1] != paso["servicio"]:
                servicios.append(paso["servicio"])
            estaciones.append(paso["hasta"])
            linea_anterior = paso["servicio"]

        return {
            "origen": origen,
            "destino": destino,
            "pasos": pasos,
            "estaciones": estaciones,
            "servicios": servicios,
            "transbordos": transbordos,
            "tiempo_min": distancias[estado_final]
        }
