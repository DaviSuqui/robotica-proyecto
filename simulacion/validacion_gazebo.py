import rclpy
from rclpy.node import Node
from rclpy.qos import qos_profile_sensor_data
from geometry_msgs.msg import Twist
from nav_msgs.msg import Odometry

import math
import csv
import time
from pathlib import Path
from datetime import datetime


def normalizar(a):
    return math.atan2(math.sin(a), math.cos(a))


class Validacion(Node):

    def __init__(self):
        super().__init__("validacion_cinematica")

        self.pub = self.create_publisher(
            Twist, "/cmd_vel", 10
        )

        self.sub = self.create_subscription(
            Odometry,
            "/odom",
            self.odometria,
            qos_profile_sensor_data
        )

        self.pose = None
        self.t = None

    def odometria(self, msg):
        p = msg.pose.pose.position
        q = msg.pose.pose.orientation

        theta = math.atan2(
            2*(q.w*q.z + q.x*q.y),
            1 - 2*(q.y*q.y + q.z*q.z)
        )

        self.pose = (p.x, p.y, theta)

        self.t = (
            msg.header.stamp.sec
            + msg.header.stamp.nanosec*1e-9
        )

    def velocidad(self, v, w):
        cmd = Twist()
        cmd.linear.x = float(v)
        cmd.angular.z = float(w)
        self.pub.publish(cmd)

    def esperar_datos(self):
        limite = time.monotonic() + 20

        while self.pose is None or \
                self.pub.get_subscription_count() == 0:

            rclpy.spin_once(self, timeout_sec=0.1)

            if time.monotonic() > limite:
                raise RuntimeError(
                    "No hay comunicacion con Gazebo"
                )

    def mover(self, v, w, duracion):
        inicio = self.t
        limite = time.monotonic() + 120

        while self.t - inicio < duracion:

            self.velocidad(v, w)
            rclpy.spin_once(self, timeout_sec=0.1)

            if time.monotonic() > limite:
                raise RuntimeError(
                    "Simulacion pausada o demasiado lenta"
                )

        self.velocidad(0, 0)

    def prueba(self, nombre, v, w):

        # Estabilizar el robot
        self.mover(0, 0, 1.0)

        x0, y0, theta0 = self.pose
        t0 = self.t

        # Ejecutar durante 4 segundos simulados
        self.mover(v, w, 4.0)

        x1, y1, theta1 = self.pose
        dt = self.t - t0

        # Modelo teorico
        if abs(w) < 1e-9:
            dx = v*dt*math.cos(theta0)
            dy = v*dt*math.sin(theta0)
        else:
            dx = (v/w)*(
                math.sin(theta0+w*dt)
                - math.sin(theta0)
            )
            dy = (v/w)*(
                math.cos(theta0)
                - math.cos(theta0+w*dt)
            )

        giro_teorico = w*dt

        # Resultados medidos
        dx_real = x1 - x0
        dy_real = y1 - y0

        distancia_teorica = math.hypot(dx, dy)
        distancia_real = math.hypot(dx_real, dy_real)

        giro_real = normalizar(theta1 - theta0)

        error_pos = math.hypot(
            dx_real-dx, dy_real-dy
        )

        error_ang = abs(normalizar(
            giro_real-giro_teorico
        ))

        print("\nPRUEBA:", nombre)
        print(f"Tiempo: {dt:.4f} s")
        print(f"Distancia teorica: {distancia_teorica:.6f} m")
        print(f"Distancia medida: {distancia_real:.6f} m")
        print(f"Giro teorico: {giro_teorico:.6f} rad")
        print(f"Giro medido: {giro_real:.6f} rad")
        print(f"Error posicion: {error_pos:.6f} m")
        print(f"Error angular: {error_ang:.6f} rad")

        return [
            nombre, v, w, dt,
            distancia_teorica, distancia_real,
            giro_teorico, giro_real,
            error_pos, error_ang
        ]


def main():

    rclpy.init()
    nodo = Validacion()

    carpeta = Path(__file__).resolve().parent.parent
    carpeta = carpeta / "resultados"
    carpeta.mkdir(exist_ok=True)

    fecha = datetime.now().strftime("%Y%m%d_%H%M%S")
    archivo = carpeta / f"validacion_gazebo_{fecha}.csv"

    try:
        nodo.esperar_datos()

        pruebas = [
            ("Reposo", 0.0, 0.0),
            ("Recta", 0.1, 0.0),
            ("Giro", 0.0, 0.5)
        ]

        with open(archivo, "w", newline="") as f:
            writer = csv.writer(f)

            writer.writerow([
                "prueba",
                "v",
                "omega",
                "tiempo_s",
                "distancia_teorica_m",
                "distancia_medida_m",
                "giro_teorico_rad",
                "giro_medido_rad",
                "error_posicion_m",
                "error_angular_rad"
            ])

            for prueba in pruebas:
                writer.writerow(nodo.prueba(*prueba))
                f.flush()

        print("\nResultados guardados en:", archivo)

    finally:
        if rclpy.ok():
            for _ in range(5):
                nodo.velocidad(0, 0)
                time.sleep(0.05)

        nodo.destroy_node()

        if rclpy.ok():
            rclpy.shutdown()


if __name__ == "__main__":
    main()
