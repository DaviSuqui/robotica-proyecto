# Modelado matemático del TurtleBot3 Burger

## 1. Parámetros geométricos

- Radio de rueda: r = 0.033 m.
- Separación entre ruedas: L = 0.160 m.
- Ancho de rueda: b = 0.018 m.
- Masa del cuerpo base: 0.82573504 kg.
- Masa total de los componentes declarados: 1.00173292 kg.
- Inercia del cuerpo base respecto al eje Z: 0.0020064271 kg·m².

Fuente: archivo turtlebot3_burger.urdf y complemento turtlebot3_burguer.gazebo del entorno del laboratorio.

## 2. Cinemática directa

Las velocidades tangenciales de las ruedas se obtienen multiplicando el radio por sus velocidades angulares.

$$v_R=r\omega_R$$

$$v_L=r\omega_L$$

La velocidad lineal del robot corresponde al promedio de ambas velocidades. La velocidad angular se obtiene mediante su diferencia dividida para la separación entre ruedas.

$$v=\frac{r}{2}(\omega_R+\omega_L)$$

$$\omega=\frac{r}{L}(\omega_R-\omega_L)$$

Sustituyendo los parámetros:

$$v=0.0165(\omega_R+\omega_L)$$

$$\omega=0.20625(\omega_R-\omega_L)$$

## 3. Cinemática inversa

$$\omega_R=\frac{v+L\omega/2}{r}$$

$$\omega_L=\frac{v-L\omega/2}{r}$$

## 4. Modelo del uniciclo

Se considera movimiento plano, ruedas rígidas, rodadura ideal y ausencia de deslizamiento lateral.

$$\dot{x}=v\cos\theta$$

$$\dot{y}=v\sin\theta$$

$$\dot{\theta}=\omega$$

La restricción no holónoma es:

$$-\dot{x}\sin\theta+\dot{y}\cos\theta=0$$

## 5. Sistemas de referencia

Se asignan un sistema global, un sistema asociado al cuerpo del robot (base_link) y un sistema asociado al LiDAR (base_scan).

El sensor presenta una traslación de -0.032 m en X y 0.172 m en Z, sin rotación relativa respecto al cuerpo.

$$
{}^BT_S=
\begin{bmatrix}
1&0&0&-0.032\\
0&1&0&0\\
0&0&1&0.172\\
0&0&0&1
\end{bmatrix}
$$

## 6. Espacio de estados

El vector de estado representa la pose del robot y el vector de entrada contiene sus velocidades lineal y angular.

$$q=[x,y,\theta]^T$$

$$u=[v,\omega]^T$$

El sistema posee tres estados y dos entradas.

## 7. Equilibrios

Al resolver f(q,u)=0 se obtiene que toda pose constituye un equilibrio cuando ambas entradas son nulas.

$$v_e=0,\qquad\omega_e=0$$

## 8. Linealización

Las matrices jacobianas generales son:

$$
A=
\begin{bmatrix}
0&0&-v\sin\theta\\
0&0&v\cos\theta\\
0&0&0
\end{bmatrix}
$$

$$
B=
\begin{bmatrix}
\cos\theta&0\\
\sin\theta&0\\
0&1
\end{bmatrix}
$$

Para el equilibrio seleccionado en el origen:

$$
A_e=
\begin{bmatrix}
0&0&0\\
0&0&0\\
0&0&0
\end{bmatrix}
$$

$$
B_e=
\begin{bmatrix}
1&0\\
0&0\\
0&1
\end{bmatrix}
$$

## 9. Controlabilidad

$$C=[B_e\quad A_eB_e\quad A_e^2B_e]$$

$$
C=
\begin{bmatrix}
1&0&0&0&0&0\\
0&0&0&0&0&0\\
0&1&0&0&0&0
\end{bmatrix}
$$

El rango de la matriz de controlabilidad es 2, inferior al orden del sistema.

Por tanto, el modelo linealizado alrededor del reposo no es completamente controlable. La aproximación lineal pierde la capacidad de representar el desplazamiento lateral que el sistema no lineal puede conseguir mediante maniobras sucesivas de rotación y traslación.
