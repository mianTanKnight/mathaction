import numpy as np
import matplotlib as mpl
import matplotlib.pyplot as plt
plt.rcParams['font.sans-serif'] = [
    'Noto Sans CJK SC',      # 思源黑体（简中）
    'Noto Sans CJK JP',      # 有时系统登记成 JP 名
    'WenQuanYi Zen Hei',     # 文泉驿
    'SimHei',                # 黑体（如果有）
    'Microsoft YaHei'        # 微软雅黑（如果有）
]
plt.rcParams['axes.unicode_minus'] = False  # 解决负号显示为方块

def visualize_matrix_transformation(matrix):
    """
    可视化矩阵变换的核心函数
    matrix: 2x2 numpy array
    """

    # 1. 准备数据
    # -------------------------------------
    # 生成一个单位圆上的点，以及内部的网格点，用来观察整体变形
    theta = np.linspace(0, 2 * np.pi, 100)
    circle_x = np.cos(theta)
    circle_y = np.sin(theta)

    # 生成网格线 (Grid lines)
    grid_range = np.linspace(-2, 2, 10)
    grid_lines = []
    # 横线
    for y in grid_range:
        grid_lines.append((np.linspace(-2, 2, 100), np.full(100, y)))
    # 竖线
    for x in grid_range:
        grid_lines.append((np.full(100, x), np.linspace(-2, 2, 100)))

    # 两个基向量 (标准的 x轴 和 y轴)
    basis_i = np.array([1, 0])
    basis_j = np.array([0, 1])

    # 2. 进行矩阵变换
    # -------------------------------------
    # 变换圆
    transformed_circle = matrix @ np.array([circle_x, circle_y])

    # 变换基向量 (这就是矩阵的列!)
    col_1 = matrix @ basis_i  # 也就是 matrix[:, 0]
    col_2 = matrix @ basis_j  # 也就是 matrix[:, 1]

    # 3. 绘图
    # -------------------------------------
    fig, (ax1, ax2, ax3) = plt.subplots(1, 3, figsize=(18, 6))

    # === 图1: 原始世界 (Input Space) ===
    ax1.set_title("1. 原始世界 (输入)", fontsize=14)
    ax1.set_xlim(-3, 3);
    ax1.set_ylim(-3, 3)
    ax1.set_aspect('equal')
    ax1.grid(True, alpha=0.3)
    ax1.axhline(0, color='black', linewidth=1)
    ax1.axvline(0, color='black', linewidth=1)

    # 画原始网格
    for gx, gy in grid_lines:
        ax1.plot(gx, gy, 'gray', alpha=0.2)
    # 画原始圆
    ax1.plot(circle_x, circle_y, 'b--', alpha=0.5, label='单位圆')
    # 画原始基向量
    ax1.quiver(0, 0, 1, 0, angles='xy', scale_units='xy', scale=1, color='red', width=0.015, label='i (x轴)')
    ax1.quiver(0, 0, 0, 1, angles='xy', scale_units='xy', scale=1, color='green', width=0.015, label='j (y轴)')
    ax1.legend(loc='upper left')

    # === 图2: 变换后的世界 (Output Space) ===
    ax2.set_title("2. 变换后的世界 (输出)", fontsize=14)
    ax2.set_xlim(-3, 3);
    ax2.set_ylim(-3, 3)
    ax2.set_aspect('equal')
    ax2.grid(True, alpha=0.3)
    ax2.axhline(0, color='black', linewidth=1)
    ax2.axvline(0, color='black', linewidth=1)

    # 画变换后的网格
    for gx, gy in grid_lines:
        # 把每一条网格线上的点都乘矩阵
        points = np.array([gx, gy])
        trans_points = matrix @ points
        ax2.plot(trans_points[0], trans_points[1], 'gray', alpha=0.2)

    # 画变换后的圆 (椭圆)
    ax2.plot(transformed_circle[0], transformed_circle[1], 'b-', linewidth=2, label='变换后的圆')

    # 画变换后的基向量 (这就是矩阵的列向量!)
    ax2.quiver(0, 0, col_1[0], col_1[1], angles='xy', scale_units='xy', scale=1, color='red', width=0.015,
               label='列1 (变换后的i)')
    ax2.quiver(0, 0, col_2[0], col_2[1], angles='xy', scale_units='xy', scale=1, color='green', width=0.015,
               label='列2 (变换后的j)')

    # 标注文字
    ax2.text(col_1[0], col_1[1], f" Col1\n{matrix[:, 0]}", color='red')
    ax2.text(col_2[0], col_2[1], f" Col2\n{matrix[:, 1]}", color='green')
    ax2.legend(loc='upper left')

    # === 图3: 行与列的几何解剖 ===
    ax3.set_title("3. 深度解剖: 行 vs 列", fontsize=14)
    ax3.set_xlim(-3, 3);
    ax3.set_ylim(-3, 3)
    ax3.set_aspect('equal')
    ax3.grid(True, alpha=0.3)
    ax3.axhline(0, color='black')
    ax3.axvline(0, color='black')

    # 再次画出列向量 (骨架)
    ax3.quiver(0, 0, col_1[0], col_1[1], angles='xy', scale_units='xy', scale=1, color='red', alpha=0.5,
               label='列向量(骨架)')
    ax3.quiver(0, 0, col_2[0], col_2[1], angles='xy', scale_units='xy', scale=1, color='green', alpha=0.5)

    # 画出行向量 (法线/扫描仪)
    # 行向量通常定义了垂直于它的线
    row_1 = matrix[0, :]
    row_2 = matrix[1, :]

    ax3.quiver(0, 0, row_1[0], row_1[1], angles='xy', scale_units='xy', scale=1, color='orange', width=0.01,
               label='行向量1 (测量x)')
    ax3.quiver(0, 0, row_2[0], row_2[1], angles='xy', scale_units='xy', scale=1, color='purple', width=0.01,
               label='行向量2 (测量y)')

    ax3.text(-2.5, 2.5, "列: 决定网格歪向哪\n行: 决定如何扫描输入", fontsize=10,
             bbox=dict(facecolor='white', alpha=0.8))
    ax3.legend()

    plt.tight_layout()
    plt.show()


# ==========================================
# 在这里修改矩阵，观察不同的几何效果！
# ==========================================

print("案例 1: 剪切矩阵 (Shear)")
# 这是一个非常经典的矩阵，x轴不动，y轴倒向x轴
M1 = np.array([[1, 1],
               [0, 1]])
visualize_matrix_transformation(M1)

print("案例 2: 旋转矩阵 (Rotation 45度)")
# 整个空间旋转，形状不变
theta = np.pi / 4
M2 = np.array([[np.cos(theta), -np.sin(theta)],
               [np.sin(theta), np.cos(theta)]])
visualize_matrix_transformation(M2)

print("案例 3: 奇异矩阵 (Singular) - 降维打击")
# 两个列向量共线，二维空间被压扁成一条线
M3 = np.array([[1, 5],
               [2, 2]])
visualize_matrix_transformation(M3)