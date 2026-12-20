import math
import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def add(a,b):
    return [a[0] + b[0], a[1] + b[1]]

def scale(k,a):
    return[k*a[0], k*a[1]]

def dot(a, b):
    return a[0] * b[0] + a[1] * b[1]

def norm(a):
    return math.sqrt(dot(a, a))

def angle(a, b):
    cos_t = dot(a, b) / (norm(a) * norm(b))
    return math.degrees(math.acos(cos_t))


a= [3,4]
b = [5,6]

print("Add : ",add(a,b))
print("Scale:", scale(2, a))
print("Dot:", dot(a,b))
print("Norm: ", norm(a))
print("angle:", round(angle(a, b), 1))


A, B = np.array(a), np.array(b)
print("np add:", A + B)
print("np scale:", 2 * A)
print("np dot:", np.dot(A, B))
print("np norm:", np.linalg.norm(A))

s = add(a, b)

plt.quiver([0, 0, 0], [0, 0, 0],
           [a[0], b[0], s[0]], [a[1], b[1], s[1]],
           color=["red", "blue", "green"],
           angles="xy", scale_units="xy", scale=1)
plt.xlim(-1, 6)
plt.ylim(-1, 7)
plt.show()