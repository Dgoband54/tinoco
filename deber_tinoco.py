import numpy as np
import matplotlib.pyplot as plt
import os

# Paso 1: Higiene de terminal
os.system('cls' if os.name == 'nt' else 'clear')

# Paso 2: Definimos nuestra rutina (Función)
def graficar_vector(a, b):
    # --- INICIO DE LA MODIFICACIÓN ---
    # Calculamos la magnitud usando el teorema de Pitágoras (raíz de a^2 + b^2)
    magnitud = np.hypot(a, b) 
    
    # Calculamos el ángulo en radianes y lo convertimos a grados
    angulo_rad = np.arctan2(b, a)
    angulo_deg = np.degrees(angulo_rad)
    
    # Imprimimos los resultados en la terminal
    print(f"Graficando vector con componentes: a={a}, b={b}")
    print(f"Magnitud del vector: {magnitud:.2f}")
    print(f"Dirección (Ángulo): {angulo_deg:.2f}°")
    # --- FIN DE LA MODIFICACIÓN ---

    # Preparamos el lienzo
    plt.figure(figsize=(6, 6))

    # Dibujamos el vector usando quiver
    plt.quiver(0, 0, a, b, angles='xy', scale_units='xy', scale=1, color='blue')

    # Replicamos el gráfico del libro: Dibujamos las líneas punteadas de los componentes
    plt.plot([a, a], [0, b], color='gray', linestyle='--')
    plt.plot([0, a], [0, 0], color='magenta', linewidth=2)

    # Configuramos el plano cartesiano
    # Se ajustan los límites dinámicamente para soportar vectores negativos
    margen_x = abs(a) + 2
    margen_y = abs(b) + 2
    plt.xlim(-margen_x, margen_x)
    plt.ylim(-margen_y, margen_y)

    plt.axhline(0, color='black', linewidth=1) # Eje X
    plt.axvline(0, color='black', linewidth=1) # Eje Y
    plt.grid(True, linestyle=':') # Cuadrícula de fondo
    
    # Añadimos la magnitud y dirección al título para mejor presentación
    plt.title(f"Vector en $R^2$ | Magnitud: {magnitud:.2f} | Dirección: {angulo_deg:.2f}°")
    plt.xlabel("Componente a (Eje X)")
    plt.ylabel("Componente b (Eje Y)")

    # Mostramos el gráfico
    plt.show()

# Paso 3: ¡Usamos nuestra rutina!
graficar_vector(2, 2)