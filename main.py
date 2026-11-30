"""Punto de entrada del prototipo de planificación de rutas."""

import argparse

from base_conocimiento import ESTACIONES
from algoritmo_rutas import PlanificadorRutas
from motor_inferencia import MotorInferencia


def mostrar_resultado(resultado: dict) -> None:
    print("\n========== RESULTADO DEL PLANIFICADOR ==========")
    print(f"Origen:  {resultado['origen']}")
    print(f"Destino: {resultado['destino']}")
    print("\nRecorrido:")
    print(" -> ".join(resultado["estaciones"]))

    if resultado["pasos"]:
        print("\nDetalle de tramos:")
        for paso in resultado["pasos"]:
            print(
                f"  {paso['desde']} -> {paso['hasta']} | "
                f"Servicio {paso['servicio']} | "
                f"{paso['minutos']} min"
            )
            if paso["penalizacion_transbordo"]:
                print(
                    "    + "
                    f"{paso['penalizacion_transbordo']} min "
                    "por transbordo (estimación)"
                )

    print(f"\nServicios utilizados: {', '.join(resultado['servicios']) or 'Ninguno'}")
    print(f"Número de transbordos: {len(resultado['transbordos'])}")
    print(f"Tiempo total estimado: {resultado['tiempo_min']} minutos")
    print("================================================\n")


def main():
    parser = argparse.ArgumentParser(
        description="Planificador demostrativo de rutas de TransMilenio."
    )
    parser.add_argument("--origen", help="Nombre exacto de la estación de origen.")
    parser.add_argument("--destino", help="Nombre exacto de la estación de destino.")
    parser.add_argument(
        "--listar-estaciones", action="store_true",
        help="Muestra las estaciones registradas."
    )
    parser.add_argument(
        "--reglas", action="store_true",
        help="Muestra las reglas lógicas del sistema."
    )
    args = parser.parse_args()

    if args.listar_estaciones:
        print("Estaciones disponibles:")
        for estacion in sorted(ESTACIONES):
            print(f"- {estacion}")
        return

    if args.reglas:
        print("Base de conocimiento - reglas:")
        for regla in MotorInferencia.explicar_reglas():
            print(regla)
        return

    origen = args.origen or input("Ingrese la estación de origen: ").strip()
    destino = args.destino or input("Ingrese la estación de destino: ").strip()

    try:
        planificador = PlanificadorRutas()
        resultado = planificador.buscar_ruta(origen, destino)
        mostrar_resultado(resultado)
    except ValueError as error:
        print(f"\nNo fue posible calcular la ruta: {error}")


if __name__ == "__main__":
    main()
