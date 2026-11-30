"""
Base de conocimiento demostrativa para un prototipo de TransMilenio.
IMPORTANTE: los tiempos y algunas conexiones son hipotéticos, solo para pruebas.
No representan horarios, frecuencias ni tiempos oficiales de TransMilenio.
"""

ESTACIONES = {
    "Portal Norte", "Toberin", "Calle 127", "Calle 100", "Heroes",
    "Flores", "Calle 72", "Calle 76", "Calle 45", "Avenida Jimenez",
    "Ricaurte", "Portal 80", "Quirigua", "Minuto de Dios",
    "Avenida Chile", "CAD", "Paloquemao", "Portal Sur",
    "Comuneros", "Santa Isabel", "General Santander",
    "Escuela Militar", "Polo", "7 de Agosto"
}

# (estacion_origen, estacion_destino, servicio, minutos_estimados)
CONEXIONES = [
    # Corredor demostrativo Norte - centro
    ("Portal Norte", "Toberin", "A", 4),
    ("Toberin", "Calle 127", "A", 5),
    ("Calle 127", "Calle 100", "A", 4),
    ("Calle 100", "Heroes", "A", 4),
    ("Heroes", "Flores", "A", 3),
    ("Flores", "Calle 72", "A", 3),
    ("Calle 72", "Calle 45", "A", 7),
    ("Calle 45", "Avenida Jimenez", "A", 8),
    ("Avenida Jimenez", "Ricaurte", "A", 5),

    # Corredor demostrativo Portal 80 - centro - sur
    ("Portal 80", "Quirigua", "B", 5),
    ("Quirigua", "Minuto de Dios", "B", 4),
    ("Minuto de Dios", "Avenida Chile", "B", 5),
    ("Avenida Chile", "Flores", "B", 6),
    ("Flores", "Calle 45", "B", 8),
    ("Calle 45", "Avenida Jimenez", "B", 7),
    ("Avenida Jimenez", "Ricaurte", "B", 4),
    ("Ricaurte", "CAD", "B", 5),
    ("CAD", "Paloquemao", "B", 4),
    ("Paloquemao", "Portal Sur", "B", 12),

    # Conexión alternativa hacia el sur
    ("Ricaurte", "Comuneros", "C", 4),
    ("Comuneros", "Santa Isabel", "C", 5),
    ("Santa Isabel", "General Santander", "C", 6),
    ("General Santander", "Portal Sur", "C", 10),

    # Ramal demostrativo de conexión al corredor principal
    ("Calle 100", "Escuela Militar", "D", 5),
    ("Escuela Militar", "Polo", "D", 4),
    ("Polo", "7 de Agosto", "D", 5),
    ("7 de Agosto", "Calle 76", "D", 4),
    ("Calle 76", "Flores", "D", 5),
]

PENALIZACION_TRANSBORDO_MIN = 6
