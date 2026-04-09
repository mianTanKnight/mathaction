import numpy as np
import matplotlib.pyplot as plt

def f(x):
    return x**4

# 1) 选择“割线的两点”：x0 和 x0+h
x0 = 1.0
h  = 0.6   # h != 0

# 2) 计算两点 P, Q
P = (x0, f(x0))
Q = (x0 + h, f(x0 + h))

# 3) 计算割线斜率，并写出割线函数
m = (Q[1] - P[1]) / (Q[0] - P[0])  # 等价于 (f(x0+h)-f(x0))/h

def secant(x):
    return P[1] + m * (x - P[0])

# 4) 画图范围：围绕 x0 和 x0+h 画一段
xmin = min(x0, x0 + h) - 1.0
xmax = max(x0, x0 + h) + 1.0
xs = np.linspace(xmin, xmax, 400)

plt.figure()
plt.plot(xs, f(xs), label="f(x)=x^4")
plt.plot(xs, secant(xs), label="secant line")

# 标出两点
plt.scatter([P[0], Q[0]], [P[1], Q[1]])
plt.text(P[0], P[1], "  P")
plt.text(Q[0], Q[1], "  Q")

plt.axhline(0)
plt.axvline(0)
plt.legend()
plt.show()
