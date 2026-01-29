import numpy as np
import matplotlib.pyplot as plt

# 选一个函数：你可以随便改
import math

def inv_parabola_pos(y):
    if y < 0:
        return None
    return math.sqrt(y)


x = np.linspace(-6, 6, 2000)

y      = inv_parabola_pos(x)        # 原函数
y_x2   = inv_parabola_pos(-x)    # 水平左移2
# y_y2   = f(x) + 2    # 竖直上移2

plt.figure(figsize=(8,5))
plt.plot(x, y, label='f(x)')
plt.plot(x, y_x2, label='f(-x)')
# plt.plot(x, y_y2, label='f(x)+2  (up 2)')
plt.axhline(0); plt.axvline(0)
plt.grid(True)
plt.legend()
plt.show()