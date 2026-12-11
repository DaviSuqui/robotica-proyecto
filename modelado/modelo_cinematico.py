import math
import csv
from pathlib import Path

# Parametros verificados en el URDF
r = 0.033
L = 0.160


# Cinematica directa
def directa(wR, wL):
    v = r * (wR + wL) / 2
    w = r * (wR - wL) / L
    return v, w


# Cinematica inversa
def inversa(v, w):
    wR = (v + L*w/2) / r
    wL = (v - L*w/2) / r
    return wR, wL


# Modelo cinematico del uniciclo
def modelo(x, y, theta, v, w, t):
    if abs(w) < 1e-9:
        x += v*t*math.cos(theta)
        y += v*t*math.sin(theta)
    else:
        x += (v/w)*(math.sin(theta+w*t)-math.sin(theta))
        y += (v/w)*(math.cos(theta)-math.cos(theta+w*t))

    theta += w*t
    return x, y, theta


# Casos de validacion
pruebas = [
    ("Reposo", 0.0, 0.0, 4.0),
    ("Recta", 0.1, 0.0, 4.0),
    ("Giro", 0.0, 0.5, 4.0)
]

archivo = Path(__file__).parent / "validacion_teorica.csv"

with open(archivo, "w", newline="") as f:
    writer = csv.writer(f)

    writer.writerow([
        "prueba", "v", "omega", "tiempo_s",
        "omega_R", "omega_L", "x", "y", "theta"
    ])

    for nombre, v, w, t in pruebas:

        wR, wL = inversa(v, w)
        v_calc, w_calc = directa(wR, wL)

        x, y, theta = modelo(
            0, 0, 0, v_calc, w_calc, t
        )

        print("\nPRUEBA:", nombre)
        print("Rueda derecha:", round(wR, 6), "rad/s")
        print("Rueda izquierda:", round(wL, 6), "rad/s")
        print("Posicion X:", round(x, 6), "m")
        print("Posicion Y:", round(y, 6), "m")
        print("Orientacion:", round(theta, 6), "rad")

        writer.writerow([
            nombre, v, w, t,
            wR, wL, x, y, theta
        ])

print("\nResultados guardados en:", archivo)
