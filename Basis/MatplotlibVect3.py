import numpy as np
import matplotlib.pyplot as plt

"""
准备画布
"""
fig, ax = plt.subplots(figsize=(10, 10))
ax.set_aspect('equal')

lim = 5
ax.set_xlim(-lim, lim)
ax.set_ylim(-lim, lim)

"""
标准坐标轴
"""
ax.set_xticks(np.arange(-lim, lim + 1, step=1))
ax.set_yticks(np.arange(-lim, lim + 1, step=1))
ax.grid(True, color='gray', alpha=0.3)
ax.axhline(y=0, color='k', linewidth=1)
ax.axvline(x=0, color='k', linewidth=1)

"""
A-M 
"""
A = np.array([[1, 2],
              [0.5, 1]])
Basis = np.array([[1, 0],
                  [0, 1]])

grid_vals = np.arange(-10, 11)
ten = np.full_like(np.zeros_like(grid_vals), 10)
"""
堆叠起来 2个n一维堆叠成 (n,2)的数组
"""
old_v_starts = np.vstack((grid_vals, -ten))
old_v_ends = np.vstack((grid_vals, ten))

old_h_starts = np.vstack((-ten, grid_vals))
old_h_ends = np.vstack((ten, grid_vals))

"""
矩阵作用于每个点(也是向量)
这里改变的是基环境(所有点)
每个点都会参与Aei 和 Aej的运算
"""
new_v_starts, new_v_ends, new_h_starts, new_h_ends = A @ old_v_starts, A @ old_v_ends, A @ old_h_starts, A @ old_h_ends

"""
画出新的"A世界"的网格图
"""
ax.plot(np.vstack((new_v_starts[0], new_v_ends[0])),
        np.vstack((new_v_starts[1], new_v_ends[1])), color='blue', alpha=0.15, linestyle='--')
ax.plot(np.vstack((new_h_starts[0], new_h_ends[0])),
        np.vstack((new_h_starts[1], new_h_ends[1])), color='red', alpha=0.15, linestyle='--')

"""
中间相交的线就是新的轴线
"""
idx_0 = 10
"""
新y轴线
"""
ax.plot([new_v_starts[0, idx_0], new_v_ends[0, idx_0]],
        [new_v_starts[1, idx_0], new_v_ends[1, idx_0]], color='blue', linewidth=2, zorder=3)
"""
新x轴线
"""
ax.plot([new_h_starts[0, idx_0], new_h_ends[0, idx_0]],
        [new_h_starts[1, idx_0], new_h_ends[1, idx_0]], color='red', linewidth=2, zorder=3)

"""新世界的'度量单位'(基向量)"""
Ae1, Ae2 = A @ np.array([1, 0]), A @ np.array([0, 1])
ax.quiver(0, 0, Ae1[0], Ae1[1], angles='xy', scale_units='xy', scale=1, color='red', width=0.012, zorder=5)
ax.text(Ae1[0], Ae1[1] - 0.1, "New Unit X (Ae1)", color='red', fontsize=11, fontweight='bold')

ax.quiver(0, 0, Ae2[0], Ae2[1], angles='xy', scale_units='xy', scale=1, color='blue', width=0.012, zorder=5)
ax.text(Ae2[0] - 0.5, Ae2[1] + 0.2, "New Unit Y (Ae2)", color='blue', fontsize=11, fontweight='bold')

"""
Action:
A矩阵和基础矩阵对同一个v 做运算
我们需要画出 v 是怎么随着基向量(新旧)的变化
"""
v_coords = np.array([2, 1.5])
Av = A @ v_coords
Basis_v = Basis @ v_coords

ax.quiver(0, 0, Av[0], Av[1],
          angles='xy', scale_units='xy', scale=1,
          color='green', width=0.009, zorder=6)
ax.text(Av[0] + 0.1, Av[1], f"A@v [2,1.5]", color='green', fontsize=11, fontweight='bold')

ax.quiver(0, 0, Basis_v[0], Basis_v[1],
          angles='xy', scale_units='xy', scale=1,
          color='pink', width=0.009, zorder=6
          )
ax.text(Basis_v[0] + 0.1, Basis_v[1], f"Basis@v [2,1.5]", color='pink', fontsize=11, fontweight='bold')

step_x_n = v_coords[0] * Ae1
"""
(0,0) -> step_x_n
"""
ax.plot([0, step_x_n[0]], [0, step_x_n[1]], color='green', linewidth=4, alpha=0.6, label="Walk along New X")
"""
step_x_n -> Av 虚线
"""
ax.plot([step_x_n[0], Av[0]], [step_x_n[1], Av[1]], color='green', linewidth=4, alpha=0.6, linestyle=':')

step_x_b = v_coords[0] * np.array([1, 0])
ax.plot([0, step_x_b[0]], [0, step_x_b[1]], color='pink', linewidth=4, alpha=0.6, label="Walk along Basis X")
ax.plot([step_x_b[0], Basis_v[0]], [step_x_b[1], Basis_v[1]], color='pink', linewidth=4, alpha=0.6, linestyle=':')

"""
step_y_n, 0, step_x_n, Av
构成一个平行四边形
"""
step_y_n = v_coords[1] * Ae2
ax.plot([0, step_y_n[0]], [0, step_y_n[1]], color='green',  linewidth=4, alpha=0.6, label="Walk along New Y")
ax.plot([step_y_n[0],Av[0]], [step_y_n[1],Av[1]], color='green', linewidth=4, alpha=0.6, linestyle=':')

"""
step_y_b, 0, step_x_b, Av
构成一个正长方形(也是平行四边形的形态之一)
"""
step_y_b = v_coords[1] * np.array([0, 1])
ax.plot([0, step_y_b[0]], [0, step_y_b[1]], color='pink', linewidth=4, alpha=0.6, label="Walk along Basis Y")
ax.plot([step_y_b[0], Basis_v[0]], [step_y_b[1], Basis_v[1]], color='pink', linewidth=4, alpha=0.6, linestyle=':')

"""
平行四边形是两种路线的几何表达(由两个直角三角形组成)
可以从x出发 也可以从y出发
"""

plt.title("Matrix Transformation: Vectorized Warped Grid & Basis", fontsize=14)
plt.show()
