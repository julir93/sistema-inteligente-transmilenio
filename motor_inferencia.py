"""Motor sencillo de reglas lógicas para validar y evaluar recorridos."""

from base_conocimiento import ESTACIONES, PENALIZACION_TRANSBORDO_MIN


class MotorInferencia:
    """Aplica reglas explícitas antes y durante la búsqueda."""

    @staticmethod
    def validar_puntos(origen: str, destino: str) -> None:
        # Regla 1: origen y destino deben pertenecer a la base de conocimiento.
        if origen not in ESTACIONES:
            raise ValueError(f"La estación de origen '{origen}' no está registrada.")
        if destino not in ESTACIONES:
            raise ValueError(f"La estación de destino '{destino}' no está registrada.")

    @staticmethod
    def costo_transbordo(linea_actual: str | None, nueva_linea: str) -> int:
        # Regla 2: cambiar de servicio genera un costo adicional estimado.
        if linea_actual is not None and linea_actual != nueva_linea:
            return PENALIZACION_TRANSBORDO_MIN
        return 0

    @staticmethod
    def explicar_reglas() -> list[str]:
        return [
            "R1: solo se aceptan estaciones registradas en la base de conocimiento.",
            "R2: cada conexión tiene un tiempo estimado expresado en minutos.",
            "R3: cambiar de servicio agrega una penalización de transbordo.",
            "R4: se selecciona el recorrido con menor suma de tiempos y penalizaciones.",
            "R5: si no existe conexión entre origen y destino, se informa que no hay ruta.",
        ]
