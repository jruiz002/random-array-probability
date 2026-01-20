# Simulacion de probabilidad con arreglos aleatorios
# Autor: José Gerardo Ruiz García
# Fecha: 2026

import random

# Funcion que simula el shuffle y cuenta coincidencias
def simular_shuffles(tamano, num_simulaciones):
    # Crear el arreglo original
    arreglo_original = []
    for i in range(tamano):
        arreglo_original.append(i + 1)
    
    # Contador de veces que queda igual
    veces_igual = 0
    
    # Hacer las simulaciones
    for i in range(num_simulaciones):
        # Copiar el arreglo y hacer shuffle
        arreglo_nuevo = arreglo_original.copy()
        random.shuffle(arreglo_nuevo)
        
        # Verificar si quedo igual
        if arreglo_nuevo == arreglo_original:
            veces_igual = veces_igual + 1
    
    # Calcular el porcentaje
    porcentaje = (veces_igual / num_simulaciones) * 100
    
    return veces_igual, porcentaje


# PROGRAMA PRINCIPAL
print("=" * 60)
print("SIMULACION: Probabilidad de arreglo aleatorio")
print("=" * 60)
print()

# Configuracion de la simulacion
tamanos = [4, 5, 6]
numeros_simulaciones = [1000, 10000, 100000, 1000000]

# Hacer las simulaciones para cada tamano
for tam in tamanos:
    print(f"ARREGLO DE {tam} POSICIONES")
    print("-" * 60)
    
    # Mostrar probabilidad teorica
    factorial = 1
    for i in range(1, tam + 1):
        factorial = factorial * i
    prob_teorica = (1 / factorial) * 100
    print(f"Probabilidad teorica: 1/{factorial} = {prob_teorica:.4f}%")
    print()
    
    # Hacer simulaciones con diferente cantidad
    for num_sim in numeros_simulaciones:
        coincidencias, porcentaje = simular_shuffles(tam, num_sim)
        
        # Formatear el numero de simulaciones
        if num_sim >= 1000000:
            etiqueta = "1M"
        elif num_sim >= 100000:
            etiqueta = "100k"
        elif num_sim >= 10000:
            etiqueta = "10k"
        else:
            etiqueta = "1k"
        
        print(f"  {etiqueta:>5} simulaciones: {coincidencias:>6} coincidencias ({porcentaje:.4f}%)")
    
    print()

print("=" * 60)
print("Simulacion terminada")
print("=" * 60)