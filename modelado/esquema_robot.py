import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Circle
from pathlib import Path

# Parametros obtenidos del URDF
r = 0.033
L = 0.160
xs = -0.032
zs = 0.172

fig, (ax, ay) = plt.subplots(1, 2, figsize=(12, 6))

# VISTA SUPERIOR
ax.add_patch(Rectangle(
    (-0.102, -0.070), 0.140, 0.140,
    facecolor="lightgray", edgecolor="black"
))

# Ruedas
for y in [L/2, -L/2]:
    ax.add_patch(Rectangle(
        (-r, y-0.009), 2*r, 0.018,
        color="dimgray"
    ))

# Lidar
ax.add_patch(Circle(
    (xs, 0), 0.055,
    fill=False, edgecolor="green"
))

ax.plot(0, 0, "ko")
ax.plot(xs, 0, "go")

# Ejes del cuerpo
ax.quiver(0, 0, 0.12, 0, color="red",
          angles="xy", scale_units="xy", scale=1)

ax.quiver(0, 0, 0, 0.12, color="blue",
          angles="xy", scale_units="xy", scale=1)

ax.text(0.125, 0, "$X_B$", color="red")
ax.text(0, 0.125, "$Y_B$", color="blue")
ax.text(0.005, -0.015, "$O_B$")
ax.text(xs-0.025, 0.015, "LiDAR", color="green")

# Sistema global
ax.annotate("", xy=(-0.12, -0.15),
            xytext=(-0.20, -0.15),
            arrowprops=dict(arrowstyle="->"))

ax.annotate("", xy=(-0.20, -0.07),
            xytext=(-0.20, -0.15),
            arrowprops=dict(arrowstyle="->"))

ax.text(-0.12, -0.16, "$X_G$")
ax.text(-0.22, -0.07, "$Y_G$")
ax.text(-0.22, -0.17, "$O_G$")

# Separacion entre ruedas
ax.annotate("", xy=(0.16, L/2),
            xytext=(0.16, -L/2),
            arrowprops=dict(arrowstyle="<->"))

ax.text(0.175, 0, "L = 0.160 m",
        rotation=90, va="center")

ax.text(-0.01, 0.10, "Rueda izquierda", ha="center")
ax.text(-0.01, -0.11, "Rueda derecha", ha="center")

ax.set_title("Vista superior")
ax.set_xlim(-0.25, 0.23)
ax.set_ylim(-0.20, 0.20)
ax.set_aspect("equal")
ax.axis("off")

# VISTA LATERAL
ay.add_patch(Rectangle(
    (-0.102, -0.0015), 0.140, 0.143,
    facecolor="lightgray", edgecolor="black"
))

ay.add_patch(Circle(
    (0, 0.023), r,
    facecolor="dimgray", edgecolor="black"
))

ay.add_patch(Rectangle(
    (xs-0.04, zs-0.015), 0.08, 0.03,
    facecolor="gray", edgecolor="black"
))

# Sistemas de referencia del cuerpo y sensor
for x, z, nombre, color in [
    (0, 0, "B", "blue"),
    (xs, zs, "S", "green")
]:
    ay.plot(x, z, marker="o", color=color)

    ay.quiver(x, z, 0.09, 0,
              color=color, angles="xy",
              scale_units="xy", scale=1)

    ay.quiver(x, z, 0, 0.06,
              color=color, angles="xy",
              scale_units="xy", scale=1)

    ay.text(x+0.095, z, f"$X_{nombre}$", color=color)
    ay.text(x, z+0.065, f"$Z_{nombre}$", color=color)

# Distancia vertical del sensor
ay.annotate("", xy=(-0.16, zs),
            xytext=(-0.16, 0),
            arrowprops=dict(arrowstyle="<->"))

ay.text(-0.18, zs/2, "0.172 m",
        rotation=90, ha="center", va="center")

ay.text(-0.06, 0.25, "base_scan", color="green")
ay.text(0.05, -0.025, "base_link", color="blue")
ay.text(-0.10, -0.065, "Radio de rueda = 0.033 m")
ay.text(-0.10, -0.09, "Desplazamiento X = -0.032 m")

ay.set_title("Vista lateral")
ay.set_xlim(-0.23, 0.23)
ay.set_ylim(-0.12, 0.29)
ay.set_aspect("equal")
ay.axis("off")

fig.suptitle("TurtleBot3 Burger - Sistemas de referencia",
             fontsize=15)

plt.tight_layout()

carpeta = Path(__file__).resolve().parent.parent / "docs"
carpeta.mkdir(exist_ok=True)

plt.savefig(carpeta / "esquema_robot.png",
            dpi=300, bbox_inches="tight")

plt.show()

