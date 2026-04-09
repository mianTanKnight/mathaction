import numpy as np
import matplotlib.pyplot as plt

# 1. 定义矩阵 A 和手算出的特征向量
A = np.array([[1, 2],
              [2, 4]])

v1 = np.array([2, -1])  # 对应 lambda=0
v2 = np.array([1, 2])  # 对应 lambda=5

# 计算变换后的向量
Av1 = A @ v1
Av2 = A @ v2

# 2. 设置画布
fig, ax = plt.subplots(figsize=(8, 8))
ax.set_aspect('equal')  # 保持比例，确保垂直看起来是垂直的
ax.grid(False)
ax.set_xlim(-5, 5)
ax.set_ylim(-5, 5)
ax.axhline(0, color='black', linewidth=1)
ax.axvline(0, color='black', linewidth=1)

grid_range = np.linspace(-5, 5, 11)

for i in grid_range:
    ## 固定 x 轴
    ax.plot([-5, 5], [i, i], color='gray', linestyle='--', alpha=0.3)
    ## 固定 y 轴
    ax.plot([i, i], [-5, 5], color='gray', linestyle='--', alpha=0.3)

    ## 构建原网格点和矩阵变化之后的点 矩阵改变的是网格而非向量
    hline = np.array([grid_range, np.full_like(grid_range, i)])
    thline = A @ hline
    ax.plot(thline[0], thline[1], color='dodgerblue', alpha=0.4)
    vline = np.array([np.full_like(grid_range, i), grid_range])
    tvline = A @ vline
    ax.plot(tvline[0], tvline[1], color='dodgerblue', alpha=0.4)

"""
这里很有意思 你会发现Av1 在变化之后在图片找不到了 它是被压缩到零点
也就是 0u = 0
但我们思考 λ = 0 之后 整个平面发生了什么？
1: 的确存在两个特征向量 但其中一个被完全"吞噬"了
所有这个矩阵无法使用特征向量撑起整个平面(换基)
2：它是残缺矩阵吗? 的确找到了2个特征向量  Rank数是正常的
但它应该是属于奇异矩阵(不可逆矩阵 也就是det(A) = 0)
"""
ax.quiver(0, 0, Av1[0], Av1[1], angles='xy', scale_units='xy', scale=1,
          color='blue', alpha=0.3, width=0.02, label=r'$A\vec{v}_1$')
ax.quiver(0, 0, v1[0], v1[1], angles='xy', scale_units='xy', scale=1,
          color='blue', width=0.008, label=r'Original $\vec{v}_1$')

ax.quiver(0, 0, Av2[0], Av2[1], angles='xy', scale_units='xy', scale=1,
          color='red', alpha=0.3, width=0.02, label=r'$A\vec{v}_2$')
ax.quiver(0, 0, v2[0], v2[1], angles='xy', scale_units='xy', scale=1,
          color='red', width=0.008, label=r'Original $\vec{v}_2$')
plt.show()

