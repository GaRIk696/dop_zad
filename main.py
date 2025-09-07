import numpy as np
import matplotlib.pyplot as plt

x = np.arange(0, 2 * np.pi, 0.01)
y = x ** 3 - 1

plt.figure(figsize=(12, 6))
plt.plot(x, y, 'b-', linewidth=2, label='y = x³ - 1')

plt.xlabel('x (радианы)', fontsize=12)
plt.ylabel('y', fontsize=12)
plt.title('График кубической функции y = x³ - 1 на интервале [0, 2π]', fontsize=14)

plt.xticks([0, np.pi / 2, np.pi, 3 * np.pi / 2, 2 * np.pi], ['0', 'π/2', 'π', '3π/2', '2π'])

plt.grid(True, alpha=0.3)
plt.legend()

plt.show()