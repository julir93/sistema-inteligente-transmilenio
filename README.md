
# sistema-inteligente-transmilenio 1 
Sistema inteligente de planificación de rutas de TransMilenio desarrollado en Python.

# Sistema inteligente de planificación de rutas - TransMilenio

## 1. Descripción

Prototipo académico en Python que recomienda una ruta de menor tiempo estimado
entre dos estaciones de una red demostrativa inspirada en TransMilenio.

Combina:
- Base de conocimiento: estaciones, conexiones, servicios y tiempos.
- Reglas lógicas: validación de estaciones y penalización por transbordo.
- Motor de búsqueda: algoritmo de Dijkstra.
- Interfaz: consola.
- Pruebas: `unittest`.

**Advertencia sobre los datos:** los tiempos, conexiones y servicios incluidos son
hipotéticos y sirven para demostrar el funcionamiento del algoritmo. No son
datos oficiales ni información operacional en tiempo real. La red está
simplificada y no representa todas las rutas ni estaciones reales.

## 2. Requisitos

- Python 3.10 o superior.
- No requiere instalar librerías externas.

Verificar Python:

```bash
python --version
```

En algunos equipos Windows puede ser necesario usar `py` en lugar de `python`.

## 3. Preparación

Abrir una terminal en la carpeta del proyecto:

```bash
cd sistema_transmilenio
```

Opcional: crear un entorno virtual.

Windows:

```bash
py -m venv .venv
.venv\Scripts\activate
```

macOS/Linux:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

No es necesario instalar dependencias. `requirements.txt` documenta esta decisión.

## 4. Comandos de ejecución

Ejecutar en modo interactivo:

```bash
python main.py
```

Consultar una ruta directamente:

```bash
python main.py --origen "Portal Norte" --destino "Portal Sur"
```

Listar las estaciones disponibles:

```bash
python main.py --listar-estaciones
```

Consultar las reglas lógicas:

```bash
python main.py --reglas
```

Ejecutar las pruebas:

```bash
python -m unittest -v
```

## 5. Ejemplo de prueba manual

Entrada:

```text
Origen: Portal Norte
Destino: Portal Sur
```

El programa debe:
1. Validar que ambas estaciones existan.
2. Explorar conexiones posibles.
3. sumar el tiempo de los tramos y los costos por transbordo.
4. Seleccionar la alternativa con menor costo.
5. Mostrar estaciones, servicios, transbordos y tiempo estimado.

El valor exacto se calcula con los datos definidos en `base_conocimiento.py`.
No debe interpretarse como duración real de un viaje.

## 6. Reglas lógicas

- R1: el origen y el destino deben existir en la base de conocimiento.
- R2: cada conexión tiene un costo temporal en minutos.
- R3: cambiar de servicio agrega una penalización de transbordo.
- R4: se elige el camino con menor suma de tiempos y penalizaciones.
- R5: si no existe camino, se informa que no se encontró una ruta.

## 7. ¿Cómo funciona Dijkstra?

El algoritmo mantiene el menor costo conocido para cada estado.
En este proyecto el estado es `(estación, servicio actual)`. Esto es necesario
porque llegar a una misma estación por servicios diferentes puede cambiar el
costo futuro de un transbordo.

En cada iteración se extrae de una cola de prioridad el estado con menor costo,
se examinan sus conexiones y se actualizan los costos si se encuentra una
alternativa mejor. Cuando se alcanza el destino con el menor costo, se reconstruye
el recorrido usando los estados predecesores.

## 8. Limitaciones y mejoras

- La red es una muestra reducida y simplificada.
- Los tiempos son datos simulados.
- No se consultan cierres, congestión, frecuencia, horarios ni posición de buses.
- La penalización por transbordo es fija.
- Para una versión real se necesitarían datos oficiales y actualizados de
  estaciones, servicios, sentidos, horarios, tiempos y novedades operativas.
- Se podría incorporar una interfaz gráfica o web, mapas y datos en tiempo real.

## 9. Archivos

- `main.py`: interfaz de consola.
- `base_conocimiento.py`: estaciones, conexiones y tiempos.
- `motor_inferencia.py`: reglas lógicas.
- `algoritmo_rutas.py`: grafo y algoritmo Dijkstra.
- `test_rutas.py`: pruebas automatizadas.
- `requirements.txt`: dependencias.
- `guion_video.md`: guía para grabar la explicación.
>>>>>>> f2f5555 (Primer commit: sistema inteligente de rutas TransMilenio)
