# Validación cinemática del TurtleBot3 Burger

## Configuración experimental

- Fecha de ejecución: 10 de diciembre de 2026.
- Simulador: Gazebo Harmonic 8.15.0.
- ROS 2: Jazzy.
- Entorno: Ubuntu 24.04.5 LTS.
- Mundo: empty.sdf.
- Paso máximo de integración: 0.01 s.
- Factor de tiempo real configurado: 1.0.
- Duración de cada ensayo: 4 segundos.
- Entrada de velocidad: /cmd_vel.
- Medición de pose: /odom.

## Casos de prueba

| Ensayo | v [m/s] | ω [rad/s] | Tiempo [s] |
|---|---:|---:|---:|
| Reposo | 0 | 0 | 4 |
| Recta | 0.1 | 0 | 4 |
| Giro | 0 | 0.5 | 4 |

## Resultados

| Ensayo | Valor teórico | Valor simulado | Error absoluto |
|---|---:|---:|---:|
| Reposo | 0 m | ≈ 0 m | ≈ 0 m |
| Recta | 0.400 m | 0.399 m | 0.001 m |
| Giro | 2.000 rad | 1.995 rad | 0.005 rad |

## Gráficas comparativas

![Validación rectilínea](../resultados/validacion_recta.png)

![Validación angular](../resultados/validacion_giro.png)

## Discusión

Los resultados presentan concordancia entre el modelo cinemático ideal y la odometría obtenida en Gazebo. Los ensayos de traslación y rotación presentan un error relativo aproximado del 0.25 %.

Las diferencias pueden estar relacionadas con la discretización temporal y la aplicación de las consignas de velocidad. No se ha aislado experimentalmente la contribución de cada factor.

La validación se realizó mediante odometría simulada y no mediante una medición independiente de la pose del robot.

## Archivos de respaldo

- [Datos originales CSV](../resultados/validacion_gazebo_20261210_231718.csv)
- [Programa de validación](../simulacion/validacion_gazebo.py)
- [Programa de gráficas](../simulacion/graficas_validacion.py)
- [Modelo cinemático](../modelado/modelo_cinematico.py)
