# Python Statistics & NumPy — Complete Examples (Day 24)
# Prepared for: Estiak Ahamed Tasin

import numpy as np

# ==========================================
# 1. CREATING NUMPY ARRAYS & ATTRIBUTES
# ==========================================
print("NumPy version:", np.__version__)

python_list = [1, 2, 3, 4, 5]
np_int = np.array(python_list)
np_float = np.array(python_list, dtype=float)
np_bool = np.array([0, 1, -1, 0, 0], dtype=bool)
two_d = np.array([[0, 1, 2], [3, 4, 5], [6, 7, 8]])

print("Int array   :", np_int, "| dtype:", np_int.dtype)
print("Float array :", np_float, "| dtype:", np_float.dtype)
print("Bool array  :", np_bool, "| dtype:", np_bool.dtype)
print("2D Shape    :", two_d.shape, "| Size:", two_d.size)
print("Back to list:", np_int.tolist())


# ==========================================
# 2. MATHEMATICAL OPERATIONS
# ==========================================
print("\n--- Mathematical Operations ---")
print("arr + 10 :", np_int + 10)
print("arr - 10 :", np_int - 10)
print("arr * 10 :", np_int * 10)
print("arr / 10 :", np_int / 10)
print("arr % 3  :", np_int % 3)
print("arr // 10:", np_int // 10)
print("arr ** 2 :", np_int ** 2)


# ==========================================
# 3. SLICING, RESHAPING & STACKING
# ==========================================
m = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]])
print("\nFirst row   :", m[0])
print("First column:", m[:, 0])
print("Top-left 2x2:\n", m[0:2, 0:2])
print("Reversed    :\n", m[::-1, ::-1])

reshaped = np.array([(1, 2, 3), (4, 5, 6)]).reshape(3, 2)
print("Reshaped (3x2):\n", reshaped)
print("Flattened     :", reshaped.flatten())

a, b = np.array([1, 2, 3]), np.array([4, 5, 6])
print("hstack:", np.hstack((a, b)))
print("vstack:\n", np.vstack((a, b)))


# ==========================================
# 4. SEQUENCES, RANDOM, STATS & LINEAR ALGEBRA
# ==========================================
print("\narange  :", np.arange(0, 11, 2))
print("linspace:", np.linspace(1.0, 5.0, num=5))
print("logspace:", np.round(np.logspace(2, 4.0, num=4), 2))
print("tile    :", np.tile([1, 2, 3], 2))
print("repeat  :", np.repeat([1, 2, 3], 2))

np.random.seed(42)
normal_sample = np.random.normal(5, 0.5, 1000)
print(f"\nNormal Dist -> min: {np.min(normal_sample):.3f}, max: {np.max(normal_sample):.3f}, mean: {np.mean(normal_sample):.3f}, median: {np.median(normal_sample):.3f}, std: {np.std(normal_sample):.3f}")

f, g = np.array([1, 2, 3]), np.array([4, 5, 3])
print("Dot product (f . g):", np.dot(f, g))

h, i = np.array([[1, 2], [3, 4]]), np.array([[5, 6], [7, 8]])
print("Matmul (h @ i):\n", np.matmul(h, i))
print("Determinant(i):", round(np.linalg.det(i), 2))
