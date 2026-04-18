"""
Laboratorio #1 - Análisis de Algoritmos
Ejercicio 3: Problema del Subarreglo Máximo
Fuerza Bruta vs Divide y Vencerás
"""

import time
import random
import matplotlib.pyplot as plt
import seaborn as sns

# ─────────────────────────────────────────
# 1. Fuerza Bruta - O(n²)
# ─────────────────────────────────────────
def max_subarray_brute(arr):
    n = len(arr)
    max_sum = float('-inf')
    best_l, best_r = 0, 0
    for i in range(n):
        current = 0
        for j in range(i, n):
            current += arr[j]
            if current > max_sum:
                max_sum = current
                best_l, best_r = i, j
    return max_sum, best_l, best_r


# ─────────────────────────────────────────
# 2. Divide y Vencerás - O(n log n)
# ─────────────────────────────────────────
def max_crossing_subarray(arr, low, mid, high):
    """Calcula el máximo subarreglo que cruza el punto medio."""
    left_sum = float('-inf')
    total = 0
    max_left = mid
    for i in range(mid, low - 1, -1):
        total += arr[i]
        if total > left_sum:
            left_sum = total
            max_left = i

    right_sum = float('-inf')
    total = 0
    max_right = mid + 1
    for j in range(mid + 1, high + 1):
        total += arr[j]
        if total > right_sum:
            right_sum = total
            max_right = j

    return left_sum + right_sum, max_left, max_right


def max_subarray_dc(arr, low, high):
    """Encuentra el máximo subarreglo usando Divide y Vencerás."""
    # Caso base: un solo elemento
    if low == high:
        return arr[low], low, high

    mid = (low + high) // 2

    # Caso 1: subarreglo máximo en la mitad izquierda
    left_sum, ll, lr = max_subarray_dc(arr, low, mid)
    # Caso 2: subarreglo máximo en la mitad derecha
    right_sum, rl, rr = max_subarray_dc(arr, mid + 1, high)
    # Caso 3: subarreglo máximo cruza el punto medio
    cross_sum, cl, cr = max_crossing_subarray(arr, low, mid, high)

    # Comparación final
    if left_sum >= right_sum and left_sum >= cross_sum:
        return left_sum, ll, lr
    elif right_sum >= left_sum and right_sum >= cross_sum:
        return right_sum, rl, rr
    else:
        return cross_sum, cl, cr


# ─────────────────────────────────────────
# 3. Medición de tiempos
# ─────────────────────────────────────────
def measure_time(func, arr, *args, repetitions=5):
    times = []
    for _ in range(repetitions):
        start = time.perf_counter()
        func(arr, *args)
        end = time.perf_counter()
        times.append(end - start)
    return sum(times) / len(times)


sizes = [10, 50, 100, 200, 500, 1000]
brute_times = []
dc_times = []

for n in sizes:
    arr = [random.randint(-100, 100) for _ in range(n)]
    bt = measure_time(max_subarray_brute, arr)
    dt = measure_time(max_subarray_dc, arr, 0, n - 1)
    brute_times.append(bt)
    dc_times.append(dt)
    print(f"n={n:5d} | Fuerza Bruta: {bt:.6f}s | Divide y Vencerás: {dt:.6f}s")

# ─────────────────────────────────────────
# 4. Gráfica comparativa
# ─────────────────────────────────────────
sns.set_theme(style="whitegrid")
fig, ax = plt.subplots(figsize=(10, 6))

ax.plot(sizes, brute_times, marker='o', label='Fuerza Bruta O(n²)', color='#E74C3C', linewidth=2)
ax.plot(sizes, dc_times,    marker='s', label='Divide y Vencerás O(n log n)', color='#2980B9', linewidth=2)

ax.set_title('Comparación de Tiempos: Subarreglo Máximo', fontsize=14, fontweight='bold')
ax.set_xlabel('Tamaño de entrada (n)', fontsize=12)
ax.set_ylabel('Tiempo promedio (segundos)', fontsize=12)
ax.legend(fontsize=11)
ax.set_xticks(sizes)

plt.tight_layout()
plt.savefig('grafica_subarreglo.png', dpi=150)
plt.show()
print("\nGráfica guardada como 'grafica_subarreglo.png'")
