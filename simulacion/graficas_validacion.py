import csv
import matplotlib.pyplot as plt
from pathlib import Path

# Directorio de resultados
carpeta = Path(__file__).resolve().parent.parent
carpeta = carpeta / "resultados"

# Seleccionar el ultimo CSV generado
archivos = sorted(carpeta.glob("validacion_gazebo_*.csv"))

if not archivos:
    raise FileNotFoundError("No hay resultados CSV")

archivo = archivos[-1]

with open(archivo, newline="") as f:
    datos = {
        fila["prueba"]: fila
        for fila in csv.DictReader(f)
    }


def graficar(valores, titulo, unidad, nombre):

    plt.figure(figsize=(7, 5))

    barras = plt.bar(
        ["Modelo cinematico", "Gazebo"],
        valores,
        color=["steelblue", "seagreen"],
        width=0.45
    )

    plt.bar_label(barras, fmt="%.3f", padding=5)
    plt.ylabel(unidad)
    plt.title(titulo)
    plt.ylim(0, max(valores)*1.20)
    plt.grid(axis="y", alpha=0.3)
    plt.tight_layout()

    plt.savefig(carpeta / nombre, dpi=300)


# Movimiento rectilineo
recta = datos["Recta"]

graficar(
    [
        float(recta["distancia_teorica_m"]),
        float(recta["distancia_medida_m"])
    ],
    "Validacion del movimiento rectilineo",
    "Desplazamiento [m]",
    "validacion_recta.png"
)

# Giro sobre el propio eje
giro = datos["Giro"]

graficar(
    [
        float(giro["giro_teorico_rad"]),
        float(giro["giro_medido_rad"])
    ],
    "Validacion del movimiento angular",
    "Orientacion [rad]",
    "validacion_giro.png"
)

print("CSV utilizado:", archivo.name)
print("Graficas guardadas en:", carpeta)

plt.show()
