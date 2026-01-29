import matplotlib
import numpy as np
import matplotlib.pyplot as plt
from sympy.abc import alpha
from sympy.printing.pretty.pretty_symbology import line_width


def plot_diagonal_matrix_effect():
    """
    Init V = [1, 1]  45度角
    """
    v = np.array([1, 1])
    """
    对角矩阵
    [3,0]  -> x 拉伸 3倍
    [0,1]  -> y 保持不变
    """
    DM = np.array([[3, 0],
                   [0, 1]])
    r = DM @ v
    print(f"DM @ v, Result -> {r}")

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(16, 6))

    ax1.set_title("1 : When a vector is' decoupled ',x becomes longer while y remains unchanged")
    ax1.set_xlim(-0.5, 4)
    ax1.set_ylim(-0.5, 2)
    ax1.grid(True, linestyle='-', alpha=0.3)
    ax1.axhline(0, color='black', linewidth=1)
    ax1.axvline(0, color='black', linewidth=1)

    ax1.quiver(0, 0, v[0], v[1], angles='xy', scale_units='xy', scale=1, color='blue',
               alpha=0.3, label='v [1,1]', width=0.015)
    ax1.quiver(0, 0, r[0], r[1], angles='xy', scale_units='xy', scale=1, color='red',
               alpha=0.3, label='r [3,1]', width=0.015)
    ax1.plot([v[0], v[1]], [0, v[1]], "b:", linewidth=2)
    ax1.plot([0, v[0]], [0, 0], 'b', linewidth=4, alpha=0.3)

    ax1.plot([r[0], r[0]], [0, r[1]], 'r--', linewidth=2)  # 垂线
    ax1.plot([0, r[0]], [0, 0], 'r', linewidth=4, alpha=0.5)  # 地面影子

    """
    y
    """
    ax1.plot([0, v[0]], [v[1], v[1]], 'b:', linewidth=2)
    ax1.plot([0, r[0]], [r[1], r[1]], 'r--', linewidth=2)

    ax1.legend()
    ax1.text(0.2, 1.2, "45°", color='blue', fontsize=12)
    ax1.text(1.5, 0.5, "Not in a straight line!", color='red', fontsize=12, fontweight='bold')

    ax2.set_title("2: Spatial Transformation (Square to Rectangle)")
    ax2.set_xlim(-0.5, 4)
    ax2.set_ylim(-0.5, 2)
    ax2.grid(True, linestyle='-', alpha=0.3)
    ax2.axhline(0, color='black', linewidth=1)
    ax2.axvline(0, color='black', linewidth=1)

    square_x = [0, 1, 1, 0, 0]
    square_y = [0, 0, 1, 1, 0]
    ax2.plot(square_x, square_y, "b--", alpha=0.4)

    new_square_x = []
    new_square_y = []

    for i in range(len(square_x)):
        vec =  np.array([square_x[i],square_y[i]])
        res = DM @ vec
        new_square_x.append(res[0])
        new_square_y.append(res[1])

    ax2.plot(new_square_x,new_square_y, "r-",linewidth=2)
    # 再次画出向量，放在网格背景里
    ax2.quiver(0, 0, v[0], v[1], angles='xy', scale_units='xy', scale=1, color='blue', alpha=0.3, width=0.015)
    ax2.quiver(0, 0, r[0], r[1], angles='xy', scale_units='xy', scale=1, color='red', width=0.015)

    ax2.legend()
    ax2.text(0.5, 1.5, "x轴拉伸 x3", color='red', fontsize=10, ha='center')
    ax2.text(3.5, 0.5, "y轴 x1 (没变)", color='red', fontsize=10, rotation='vertical', va='center')

    plt.tight_layout()
    plt.show()




    plt.show()


plot_diagonal_matrix_effect()
