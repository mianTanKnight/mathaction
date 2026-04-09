import numpy as np
import matplotlib.pyplot as plt


def solve_addition_formula(alpha_deg, beta_deg):
    alpha = np.radians(alpha_deg)
    beta = np.radians(beta_deg)

    # 1. 旋转后的基向量 i' 和 j'
    i_prime = np.array([np.cos(alpha), np.sin(alpha)])
    j_prime = np.array([-np.sin(alpha), np.cos(alpha)])

    # 2. 在 alpha 坐标系中，走 beta 步
    step1 = np.cos(beta) * i_prime  # 沿着 i' 走的位移
    step2 = np.sin(beta) * j_prime  # 沿着 j' 走的位移

    final_pos = step1 + step2

    # 绘图观察
    plt.figure(figsize=(8, 8))
    plt.quiver(0, 0, i_prime[0], i_prime[1], angles='xy', scale_units='xy', scale=1, color='gray', alpha=0.3,
               label="New axis i'")
    plt.quiver(0, 0, j_prime[0], j_prime[1], angles='xy', scale_units='xy', scale=1, color='gray', alpha=0.3,
               label="New axis j'")

    # 画出两步走的路径
    plt.quiver(0, 0, step1[0], step1[1], angles='xy', scale_units='xy', scale=1, color='blue',
               label="Step 1 (cos beta * i')")
    plt.quiver(step1[0], step1[1], step2[0], step2[1], angles='xy', scale_units='xy', scale=1, color='red',
               label="Step 2 (sin beta * j')")

    # 最终点
    plt.scatter(final_pos[0], final_pos[1], color='black', zorder=5)
    plt.quiver(0, 0, final_pos[0], final_pos[1], angles='xy', scale_units='xy', scale=1, color='black', alpha=0.5,
               label="Final vector (alpha+beta)")

    plt.xlim(-1.2, 1.2);
    plt.ylim(-1.2, 1.2)
    plt.axhline(0, color='black');
    plt.axvline(0, color='black')
    plt.grid(True, alpha=0.3)
    plt.legend()
    plt.show()


solve_addition_formula(30, 45)  # 先转30度，再相对于它转45度