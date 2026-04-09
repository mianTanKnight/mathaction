import numpy as np
import matplotlib.pyplot as plt

# """
# 第一题（面积验证）：写一个函数，输入 2×2 矩阵 AA
# A，画出单位正方形（四个顶点 (0,0),(1,0),(1,1),(0,1)(0,0), (1,0), (1,1), (0,1)
# (0,0),(1,0),(1,1),(0,1)）变换前后的形状。用
# ax.fill() 给变换后的平行四边形上色。在图上标注变换前面积（=1）和变换后面积（=∣det⁡(A)∣|\det(A)|
# ∣det(A)∣）。
# 用这三个矩阵分别测试，观察面积变化：
# pythonA1 = np.array([[2, 0], [0, 3]])      # det = 6
# A2 = np.array([[1, 1], [0, 1]])      # det = 1，剪切
# A3 = np.array([[1, 2], [2, 4]])      # det = 0
# 创建画布和坐标系
# """
fig, ax = plt.subplots(figsize=(8, 8))

ax.set_aspect("equal")
"""
x,y 轴范围
"""
x_min, x_max = -10, 10
y_min, y_max = -10, 10

ax.set_xlim(x_min, x_max)
ax.set_ylim(y_min, y_max)
"""

网格刻度和x,y轴线
"""
ax.set_xticks(np.arange(x_min, x_max + 1, 1))
ax.set_yticks(np.arange(y_min, y_max + 1, 1))

ax.grid(True, alpha=0.1)
ax.axhline(y=0, color='k', linewidth=0.5)
ax.axvline(x=0, color='k', linewidth=0.5)

ax.spines['left'].set_position('zero')
ax.spines['bottom'].set_position('zero')
ax.spines['right'].set_visible(False)
ax.spines['top'].set_visible(False)


def transition(M: np.ndarray) -> np.ndarray:
    """
    M.shape -> 2,2
    vn.shape -> 4,2
    行列是匹配的 可以使用@
    """
    return vn @ M


def drawQuadrilateral(qv: np.ndarray, color: str, label: str) -> None:
    ax.plot([qv[0][0], qv[1][0]], [qv[0][1], qv[1][1]]
            , color=color, linewidth=4, alpha=0.6, label=label)
    ax.plot([qv[0][0], qv[3][0]], [qv[0][1], qv[3][1]]
            , color=color, linewidth=4, alpha=0.6, label=label)
    ax.plot([qv[3][0], qv[2][0]], [qv[3][1], qv[2][1]]
            , color=color, linewidth=4, alpha=0.6, label=label)
    ax.plot([qv[2][0], qv[1][0]], [qv[2][1], qv[1][1]]
            , color=color, linewidth=4, alpha=0.6, label=label)


vn = np.array([[0, 0], [1, 0], [1, 1], [0, 1]])
A1 = np.array([[2, 0], [0, 3]])  # det = 6
A2 = np.array([[1, 1], [0, 1]])  # det = 1，剪切 沿y轴上拉
A3 = np.array([[1, 2], [2, 4]])  # det = 0 压扁 降维

R = np.array([[1, 0], [0, -1]])

drawQuadrilateral(vn, 'red', f"Original")
"""
det = 6 明显的面积扩大了6倍
"""
drawQuadrilateral(transition(A1), 'blue', f"M->{A1}")
"""
det = 1 证明面积并没有发生倍数变化 但行为是存在的 -> ，剪切 沿y轴上拉
"""
drawQuadrilateral(transition(A2), 'pink', f"M->{A2}")
"""
det = 0 图像很明显 不存在面积这个维度了 被拍扁成一条直线了
"""
drawQuadrilateral(transition(A3), 'black', f"M->{A3}")


"""
det = -1
沿着x轴翻转 顺时针
"""
drawQuadrilateral(transition(R), 'green', f"M->{R}")

plt.savefig('axes.png', dpi=150, bbox_inches='tight')
plt.show()
