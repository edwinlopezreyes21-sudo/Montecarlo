import numpy as np
import matplotlib.pyplot as plt
import os

# Crear carpeta imagenes si no existe
os.makedirs('../imagenes', exist_ok=True)

class GeneradorCongruencial:
    """Generador de números pseudoaleatorios"""
    def __init__(self, seed=12345, a=1103515245, c=12345, m=2**31):
        self.seed = seed
        self.a = a
        self.c = c
        self.m = m
        self.actual = seed
    
    def next(self):
        self.actual = (self.a * self.actual + self.c) % self.m
        return self.actual / self.m
    
    def generar_secuencia(self, n):
        return [self.next() for _ in range(n)]

def generar_comparacion():
    """Genera la imagen de comparación de generadores"""
    print("Generando comparación de generadores...")
    
    # Generador personalizado
    gen = GeneradorCongruencial(seed=42)
    secuencia_personalizada = gen.generar_secuencia(10000)
    
    # Generador de numpy
    np.random.seed(42)
    secuencia_numpy = np.random.random(10000)
    
    # Crear figura con 4 subplots
    fig, ((ax1, ax2), (ax3, ax4)) = plt.subplots(2, 2, figsize=(12, 10))
    
    # Histograma - Generador personalizado
    ax1.hist(secuencia_personalizada, bins=50, alpha=0.7, 
             color='blue', edgecolor='black', linewidth=0.5)
    ax1.set_title('Histograma - Generador Congruencial', fontsize=12)
    ax1.set_xlabel('Valor', fontsize=10)
    ax1.set_ylabel('Frecuencia', fontsize=10)
    ax1.grid(True, alpha=0.3)
    
    # Histograma - NumPy
    ax2.hist(secuencia_numpy, bins=50, alpha=0.7, 
             color='orange', edgecolor='black', linewidth=0.5)
    ax2.set_title('Histograma - NumPy', fontsize=12)
    ax2.set_xlabel('Valor', fontsize=10)
    ax2.set_ylabel('Frecuencia', fontsize=10)
    ax2.grid(True, alpha=0.3)
    
    # Dispersión - Generador personalizado
    ax3.scatter(secuencia_personalizada[:-1], secuencia_personalizada[1:], 
               s=1, alpha=0.3, color='blue')
    ax3.set_title('Dispersión - Generador Congruencial', fontsize=12)
    ax3.set_xlabel('x_n', fontsize=10)
    ax3.set_ylabel('x_{n+1}', fontsize=10)
    ax3.grid(True, alpha=0.3)
    
    # Dispersión - NumPy
    ax4.scatter(secuencia_numpy[:-1], secuencia_numpy[1:], 
               s=1, alpha=0.3, color='orange')
    ax4.set_title('Dispersión - NumPy', fontsize=12)
    ax4.set_xlabel('x_n', fontsize=10)
    ax4.set_ylabel('x_{n+1}', fontsize=10)
    ax4.grid(True, alpha=0.3)
    
    plt.tight_layout()
    plt.savefig('../imagenes/comparacion_generadores.png', dpi=300, bbox_inches='tight')
    plt.close()
    print("✅ Imagen guardada: imagenes/comparacion_generadores.png")
    
    return True

if __name__ == "__main__":
    print("=" * 50)
    print("  GENERADOR DE COMPARACIÓN DE GENERADORES")
    print("=" * 50)
    generar_comparacion()
    print("=" * 50)
    print("  ¡PROCESO COMPLETADO!")
    print("=" * 50)