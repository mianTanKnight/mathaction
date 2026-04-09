import numpy as np
import matplotlib.pyplot as plt
import matplotlib as mpl
from PIL.ImageOps import scale

mpl.rcParams['figure.dpi'] = 300

plt.rcParams['font.sans-serif'] = [
    'Noto Sans CJK SC',  # 思源黑体（简中）
    'Noto Sans CJK JP',  # 有时系统登记成 JP 名
    'WenQuanYi Zen Hei',  # 文泉驿
    'SimHei',  # 黑体
    'Microsoft YaHei'  # 微软雅黑
]
plt.rcParams['axes.unicode_minus'] = False
A = np.array([[1.25, 0.75],
              [0.75, 1.25]])
eigenvalues, eigenvectors = np.linalg.eig(A)
lambda_1, lambda_2 = eigenvalues[0], eigenvalues[1]
## 取 第一列和 第二列
v1, v2 = eigenvectors[:, 0], eigenvectors[:, 1]

## Background
x_normal = np.array([-1, 2])
ax2 = plt.subplot(1, 3, 2)
ax2.axhline(0, color="black", linewidth=0.5)
ax2.axvline(0, color="black", linewidth=0.5)
ax2.grid(color="gray", linestyle="--", linewidth=0.5)
ax2.set_aspect("equal")
ax2.set_xlim(-8, 8)
ax2.set_ylim(-8, 8)
## Eigenvector
ax2.plot([v1[0] * 10, -v1[0] * 10], [v1[1] * 10, -v1[1] * 10]
         , color="green", linestyle="--", linewidth=0.5)
ax2.plot([v2[0] * 10, -v2[0] * 10], [v2[1] * 10, -v2[1] * 10], color='purple', linestyle='--', alpha=0.5)
curr_x = x_normal

for i in range(6):
    ax2.quiver(0, 0, curr_x[0], curr_x[1], angles='xy', scale_units='xy', scale=1, color='orange', alpha=0.4 + i * 0.1)
    ax2.text(curr_x[0], curr_x[1], f'Step {i}', fontsize=9)
    curr_x = A @ curr_x

plt.show()
