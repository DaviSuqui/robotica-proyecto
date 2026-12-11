import numpy as np
from pathlib import Path

# Parametros verificados
r = 0.033
L = 0.160

# Transformacion del sensor LIDAR
T = np.array([
    [1, 0, 0, -0.032],
    [0, 1, 0,  0.000],
    [0, 0, 1,  0.172],
    [0, 0, 0,  1.000]
])

# Equilibrio seleccionado
x_e = 0.0
y_e = 0.0
theta_e = 0.0

v_e = 0.0
w_e = 0.0

# Matrices jacobianas evaluadas
A = np.array([
    [0, 0, -v_e*np.sin(theta_e)],
    [0, 0,  v_e*np.cos(theta_e)],
    [0, 0, 0]
])

B = np.array([
    [np.cos(theta_e), 0],
    [np.sin(theta_e), 0],
    [0, 1]
])

# Matriz de controlabilidad
C = np.hstack([
    B,
    A @ B,
    A @ A @ B
])

rango = np.linalg.matrix_rank(C)
autovalores = np.linalg.eigvals(A)

# Resultados
resultado = f"""
ANALISIS DEL TURTLEBOT3 BURGER

Radio de rueda: {r} m
Separacion entre ruedas: {L} m

TRANSFORMACION HOMOGENEA DEL LIDAR:
{T}

RESTRICCION NO HOLONOMA:
-x_dot*sin(theta) + y_dot*cos(theta) = 0

VECTOR DE ESTADO:
x = [x, y, theta]

VECTOR DE ENTRADA:
u = [v, omega]

Numero de estados: 3
Numero de entradas: 2

EQUILIBRIOS:
Cualquier pose con v = 0 y omega = 0

EQUILIBRIO SELECCIONADO:
x = {x_e}
y = {y_e}
theta = {theta_e}
v = {v_e}
omega = {w_e}

MATRIZ A:
{A}

MATRIZ B:
{B}

MATRIZ DE CONTROLABILIDAD:
{C}

AUTOVALORES:
{autovalores}

Rango de controlabilidad: {rango}
"""

if rango == 3:
    resultado += "\nEl linealizado es controlable.\n"
else:
    resultado += (
        "\nEl linealizado en reposo "
        "no es completamente controlable.\n"
    )

print(resultado)

carpeta = Path(__file__).resolve().parent
archivo = carpeta / "linealizacion.txt"

archivo.write_text(resultado, encoding="utf-8")

print("Resultados guardados en:", archivo)

