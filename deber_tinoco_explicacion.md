# Explicación detallada de `deber_tinoco.py`

Este documento describe cada parte del archivo `deber_tinoco.py` y para qué sirve en el programa.

## 1. Importaciones

```python
import numpy as np
import matplotlib.pyplot as plt
import os
```

- `import numpy as np`
  - Importa la biblioteca NumPy con el alias `np`.
  - NumPy ofrece funciones matemáticas y de álgebra lineal eficientes.
  - En este script se usa para calcular la magnitud del vector y su ángulo.

- `import matplotlib.pyplot as plt`
  - Importa `pyplot` de Matplotlib con el alias `plt`.
  - `pyplot` se utiliza para dibujar gráficos en 2D.
  - Aquí se usa para generar el gráfico del vector en el plano cartesiano.

- `import os`
  - Importa el módulo `os` de Python.
  - Se usa para ejecutar comandos del sistema operativo.
  - En este caso, se limpia la terminal antes de mostrar la salida.

## 2. Limpieza de la pantalla

```python
os.system('cls' if os.name == 'nt' else 'clear')
```

- Esta línea borra el contenido previo de la terminal antes de operar.
- `os.name == 'nt'` detecta si el sistema operativo es Windows.
- Si es Windows, ejecuta el comando `cls`.
- En otros sistemas (Linux/macOS), ejecuta `clear`.
- No es necesario para el cálculo, pero mejora la presentación de la salida.

## 3. Definición de la función `graficar_vector(a, b)`

```python
def graficar_vector(a, b):
```

- Define una función que recibe dos parámetros:
  - `a`: componente del vector en el eje X.
  - `b`: componente del vector en el eje Y.
- Dentro de esta función se calcula información clave del vector y se dibuja su representación gráfica.

### 3.1 Cálculo de la magnitud

```python
magnitud = np.hypot(a, b)
```

- `np.hypot(a, b)` calcula la raíz cuadrada de `a**2 + b**2`.
- Esto representa la longitud del vector en el plano.
- Equivale a usar el teorema de Pitágoras.

### 3.2 Cálculo del ángulo

```python
angulo_rad = np.arctan2(b, a)
angulo_deg = np.degrees(angulo_rad)
```

- `np.arctan2(b, a)` devuelve el ángulo en radianes entre el eje X y el vector.
- Esta función considera correctamente el signo de `a` y `b` para determinar el cuadrante.
- `np.degrees(...)` convierte el ángulo de radianes a grados.
- El resultado `angulo_deg` es más intuitivo para leer en pantalla.

### 3.3 Impresión de resultados

```python
print(f"Graficando vector con componentes: a={a}, b={b}")
print(f"Magnitud del vector: {magnitud:.2f}")
print(f"Dirección (Ángulo): {angulo_deg:.2f}°")
```

- Estas líneas muestran en la terminal:
  - los valores de `a` y `b`,
  - la magnitud del vector con dos decimales,
  - la dirección del vector en grados con dos decimales.
- Esto sirve para verificar los datos antes de mostrar el gráfico.

## 4. Configuración del gráfico

### 4.1 Crear la figura

```python
plt.figure(figsize=(6, 6))
```

- Crea un lienzo gráfico de 6x6 pulgadas.
- Esto garantiza un cuadro cuadrado donde se puedan comparar escalas X y Y sin distorsión.

### 4.2 Dibujar el vector

```python
plt.quiver(0, 0, a, b, angles='xy', scale_units='xy', scale=1, color='blue')
```

- `plt.quiver` dibuja un vector desde el punto `(0, 0)` hasta `(a, b)`.
- `angles='xy'` y `scale_units='xy'` aseguran que el vector respete las unidades del plano.
- `scale=1` evita que Matplotlib escale el vector automáticamente.
- `color='blue'` pinta el vector de azul.

### 4.3 Dibujar las líneas de componente

```python
plt.plot([a, a], [0, b], color='gray', linestyle='--')
plt.plot([0, a], [0, 0], color='magenta', linewidth=2)
```

- La primera línea es el segmento vertical que conecta `(a, 0)` con `(a, b)`.
- La segunda línea es el segmento horizontal desde el origen `(0, 0)` hasta `(a, 0)`.
- Estas líneas ayudan a visualizar las componentes `a` y `b` del vector.

### 4.4 Ajuste de límites y ejes

```python
margen_x = abs(a) + 2
margen_y = abs(b) + 2
plt.xlim(-margen_x, margen_x)
plt.ylim(-margen_y, margen_y)

plt.axhline(0, color='black', linewidth=1)
plt.axvline(0, color='black', linewidth=1)
plt.grid(True, linestyle=':')
```

- `margen_x` y `margen_y` añaden espacio alrededor del vector.
- Los límites se calculan en función de los valores absolutos de `a` y `b`.
- `plt.axhline(0)` dibuja el eje X.
- `plt.axvline(0)` dibuja el eje Y.
- `plt.grid(True, linestyle=':')` activa una cuadrícula de fondo.

### 4.5 Títulos y etiquetas

```python
plt.title(f"Vector en $R^2$ | Magnitud: {magnitud:.2f} | Dirección: {angulo_deg:.2f}°")
plt.xlabel("Componente a (Eje X)")
plt.ylabel("Componente b (Eje Y)")
```

- El título muestra información del vector en el gráfico.
- Las etiquetas identifican los ejes X e Y.
- Esto hace que el gráfico sea más fácil de interpretar.

### 4.6 Mostrar el gráfico

```python
plt.show()
```

- Muestra la ventana con el gráfico.
- El programa se detiene hasta que el usuario cierre esta ventana.

## 5. Llamada a la función

```python
graficar_vector(2, 2)
```

- Esta línea ejecuta la función definida arriba.
- Usa el vector con componentes `a = 2` y `b = 2`.
- Como resultado, el programa imprime datos y muestra el gráfico de ese vector.

## 6. Propósito general del programa

- El script calcula la magnitud y la dirección de un vector en el plano.
- También genera una representación gráfica del vector y sus componentes.
- Es útil para estudiar vectores en física, matemáticas o dibujo técnico.

## 7. Posibles mejoras futuras

- Permitir entrada de valores interactiva desde el usuario.
- Añadir más vectores al mismo gráfico.
- Guardar la imagen resultante en disco con `plt.savefig(...)`.
