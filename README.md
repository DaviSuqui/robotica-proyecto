# Robot móvil diferencial para transporte autónomo de materiales

**Escuela Politécnica Nacional**  
Facultad de Ingeniería Eléctrica y Electrónica  
Robótica – IEAD842 – Período 2026-B  
Modalidad B: Simulación  
Hito 1: Informe de avance – Semana 8

## 1. Descripción del proyecto

El proyecto plantea el modelado y control de un robot móvil diferencial TurtleBot3 Burger para el transporte autónomo de materiales entre estaciones de trabajo en entornos industriales, considerando la futura incorporación de detección de obstáculos y replanificación de rutas.

## 2. Alcance del primer avance

- Identificación de los parámetros físicos del robot.
- Asignación de sistemas de referencia.
- Transformaciones homogéneas.
- Modelado cinemático directo e inverso.
- Validación numérica y mediante simulación.
- Análisis en espacio de estados.
- Equilibrios, linealización y controlabilidad.

El modelo dinámico, los controladores y la planificación de rutas corresponden a etapas posteriores.

## 3. Entorno de desarrollo

| Herramienta | Versión |
|---|---|
| Ubuntu | 24.04.5 LTS |
| ROS 2 | Jazzy |
| Gazebo Harmonic | 8.15.0 |
| Lenguaje | Python 3 |
| Editor | Gedit |
| Robot | TurtleBot3 Burger |
| Paso máximo de integración | 0.01 s |

## 4. Estructura del repositorio

- **modelado/**: modelo cinemático, validación teórica y linealización.
- **parametros/**: parámetros físicos obtenidos del URDF.
- **simulacion/**: scripts de lanzamiento, validación y generación de gráficas.
- **resultados/**: datos CSV y gráficas comparativas.

## 5. Ejecución del proyecto

Requisitos: disponer de ROS 2 Jazzy, Gazebo Harmonic, NumPy, Matplotlib y el entorno de robótica del laboratorio instalado en `~/lab_robotics_environment`.

Clonar el repositorio:

    git clone https://github.com/DaviSuqui/robotica-proyecto.git
    cd robotica-proyecto

Terminal 1 – Lanzamiento de Gazebo:

    ./simulacion/iniciar.sh

Terminal 2 – Validación cinemática:

    cd ~/robotica-proyecto
    source simulacion/entorno.sh
    python3 simulacion/validacion_gazebo.py

Modelo cinemático:

    python3 modelado/modelo_cinematico.py

Linealización y controlabilidad:

    python3 modelado/linealizacion.py

Generación de gráficas:

    python3 simulacion/graficas_validacion.py

## 6. Resultados de validación

| Ensayo | Modelo teórico | Odometría simulada | Error absoluto |
|---|---:|---:|---:|
| Reposo | 0 m | ≈ 0 m | ≈ 0 m |
| Recta | 0.400 m | 0.399 m | 0.001 m |
| Giro | 2.000 rad | 1.995 rad | 0.005 rad |

El error relativo obtenido en los ensayos de traslación y rotación fue aproximadamente del 0.25 %.

La validación utiliza odometría simulada, no una medición independiente de la posición del robot.

## 7. Análisis de controlabilidad

El modelo cinemático posee tres estados y dos entradas. La linealización alrededor del reposo presenta una matriz de controlabilidad de rango 2, por lo que el sistema linealizado no es completamente controlable en dicho equilibrio.

## 8. Contribuciones

- David Alejandro Suquillo Barreno: configuración del simulador, implementación de las pruebas cinemáticas, obtención de resultados y gráficas.
- Carla Nahomi Salas Herrera: extracción de parámetros físicos, modelo cinemático, transformaciones homogéneas, linealización y análisis de controlabilidad.

Las contribuciones se encuentran registradas en el historial de Git.

## 9. Estado del proyecto

Hito 1: modelado cinemático y validación desarrollados.

Proyecto académico de la asignatura de Robótica, período 2026-B.
