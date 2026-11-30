# Guion del video explicativo
**Duración sugerida:** 3 a 4 minutos  
**Proyecto:** Sistema inteligente de planificación de rutas - TransMilenio

## Escena 1. Presentación (0:00-0:30)
**En pantalla:** título del proyecto y una breve vista del código.

**Narración:**
"Este proyecto consiste en un prototipo de sistema inteligente desarrollado en
Python para recomendar rutas de menor tiempo estimado entre estaciones de
TransMilenio en Bogotá. El sistema utiliza una base de conocimiento, reglas
lógicas y el algoritmo de búsqueda Dijkstra."

## Escena 2. Estructura del proyecto (0:30-1:00)
**En pantalla:** mostrar los archivos en el explorador de VS Code.

**Narración:**
"El proyecto está dividido en módulos. `base_conocimiento.py` contiene las
estaciones, conexiones y tiempos de ejemplo. `motor_inferencia.py` implementa
las reglas lógicas. `algoritmo_rutas.py` construye la red y ejecuta Dijkstra.
`main.py` permite ingresar el origen y el destino, y `test_rutas.py` contiene
las pruebas automatizadas."

## Escena 3. Reglas y algoritmo (1:00-1:45)
**En pantalla:** abrir `motor_inferencia.py` y `algoritmo_rutas.py`.

**Narración:**
"Primero, el motor de inferencia valida que las estaciones estén registradas.
Después, aplica una penalización cuando el usuario debe cambiar de servicio.
El algoritmo Dijkstra compara los costos acumulados de los recorridos posibles
y selecciona el de menor tiempo estimado. El estado de búsqueda incluye la
estación y el servicio actual para calcular correctamente los transbordos."

## Escena 4. Ejecución y comandos (1:45-2:45)
**En pantalla:** abrir la terminal y ejecutar:

```bash
python main.py --listar-estaciones
python main.py --reglas
python main.py --origen "Portal Norte" --destino "Portal Sur"
```

**Narración:**
"Estos comandos permiten consultar las estaciones, visualizar las reglas
lógicas y calcular una ruta entre Portal Norte y Portal Sur. El resultado
muestra la secuencia de estaciones, los servicios utilizados, los transbordos
y el tiempo total estimado. Los tiempos utilizados son datos demostrativos,
no tiempos oficiales del sistema."

## Escena 5. Pruebas y resultados (2:45-3:20)
**En pantalla:** ejecutar:

```bash
python -m unittest -v
```

**Narración:**
"Finalmente, se ejecutan las pruebas automatizadas. Se verifica que el sistema
encuentre una ruta entre los portales, gestione el caso en que origen y destino
son iguales, rechace estaciones inexistentes y entregue tiempos no negativos.
Estas pruebas ayudan a comprobar el comportamiento básico del prototipo."

## Escena 6. Conclusión (3:20-3:45)
**En pantalla:** mostrar el resultado de una ruta y el nombre del proyecto.

**Narración:**
"Como conclusión, se construyó un prototipo funcional que integra conocimiento
representado mediante reglas lógicas y búsqueda de caminos. Para convertirlo
en una herramienta de uso real sería necesario incorporar la red oficial
completa y datos actualizados de operación, tiempos, cierres y frecuencias."
