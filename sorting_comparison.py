"""
Laboratorio #1 - Análisis de Algoritmos
Ejercicio 4: Comparación Merge Sort vs Insertion Sort
"""

import time
import random
import matplotlib.pyplot as plt
import seaborn as sns


# ─────────────────────────────────────────
# 1. Merge Sort - O(n log n)
# ─────────────────────────────────────────
def merge_sort(arr):
    if len(arr) <= 1:
        return arr

    mid = len(arr) // 2
    left  = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])
    return merge(left, right)


def merge(left, right):
    result = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    result.extend(left[i:])
    result.extend(right[j:])
    return result


# ─────────────────────────────────────────
# 2. Insertion Sort - O(n²)
# ─────────────────────────────────────────
def insertion_sort(arr):
    arr = arr[:]  # copia para no modificar el original
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = key
    return arr


# ─────────────────────────────────────────
# 3. Medición de tiempos
# ─────────────────────────────────────────
def measure_time(func, arr, repetitions=5):
    times = []
    for _ in range(repetitions):
        start = time.perf_counter()
        func(arr[:])
        end = time.perf_counter()
        times.append(end - start)
    return sum(times) / len(times)


sizes = [10, 50, 100, 500, 1000, 5000]
merge_times     = []
insertion_times = []

for n in sizes:
    arr = [random.randint(-1000, 1000) for _ in range(n)]
    mt = measure_time(merge_sort, arr)
    it = measure_time(insertion_sort, arr)
    merge_times.append(mt)
    insertion_times.append(it)
    print(f"n={n:5d} | Merge Sort: {mt:.6f}s | Insertion Sort: {it:.6f}s")

# ─────────────────────────────────────────
# 4. Gráfica comparativa
# ─────────────────────────────────────────
sns.set_theme(style="whitegrid")
fig, ax = plt.subplots(figsize=(10, 6))

ax.plot(sizes, merge_times,     marker='s', label='Merge Sort O(n log n)', color='#27AE60', linewidth=2)
ax.plot(sizes, insertion_times, marker='o', label='Insertion Sort O(n²)',  color='#E67E22', linewidth=2)

ax.set_title('Comparación de Tiempos: Merge Sort vs Insertion Sort', fontsize=14, fontweight='bold')
ax.set_xlabel('Tamaño de entrada (n)', fontsize=12)
ax.set_ylabel('Tiempo promedio (segundos)', fontsize=12)
ax.legend(fontsize=11)
ax.set_xticks(sizes)

plt.tight_layout()
plt.savefig('grafica_sorting.png', dpi=150)
plt.show()
print("\nGráfica guardada como 'grafica_sorting.png'")
