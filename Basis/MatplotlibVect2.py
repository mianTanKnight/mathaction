import numpy as np
import matplotlib.pyplot as plt

fig, ax = plt.subplots(figsize=(8, 8))
ax.set_aspect("equal")

x_min, x_max = -5, 5
y_min, y_max = -5, 5
ax.set_xlim(x_min, x_max)
ax.set_ylim(y_min, y_max)

# 1. 画出【旧世界】的标准网格 (灰色的、方方正正的)
ax.set_xticks(np.arange(x_min, x_max + 1, 1))
ax.set_yticks(np.arange(y_min, y_max + 1, 1))
ax.grid(True, color='gray', alpha=0.3)

# 画出旧世界的 X 和 Y 轴
ax.axhline(y=0, color='k', linewidth=1.5)
ax.axvline(x=0, color='k', linewidth=1.5)

# ==========================================
# 核心逻辑：用矩阵 A 扭曲整个宇宙！
# ==========================================
A = np.array([[1, 1],
              [0, 1]])  # 这是一个把空间向右推倾斜的矩阵

# 2. 画出【新世界】的倾斜网格！
# 我们遍历旧世界的每一条网格线，把它们的两头用矩阵 A 算一下新位置，然后连成线
for i in range(-10, 11):
    # 画变形后的竖线 (平行于 Ae2) - 用浅蓝色虚线
    start_point = A @ np.array([i, -10])
    end_point = A @ np.array([i, 10])
    ax.plot([start_point[0], end_point[0]], [start_point[1], end_point[1]], color='blue', alpha=0.2, linestyle='--')

    # 画变形后的横线 (平行于 Ae1) - 用浅红色虚线
    start_point = A @ np.array([-10, i])
    end_point = A @ np.array([10, i])
    ax.plot([start_point[0], end_point[0]], [start_point[1], end_point[1]], color='red', alpha=0.2, linestyle='--')

# 3. 画出【新世界】的主骨架：Ae1 和 Ae2
e1 = np.array([1, 0])
e2 = np.array([0, 1])
Ae1 = A @ e1
Ae2 = A @ e2


# 画出无限延伸的【新 X 轴】(穿过原点和 Ae1 的直线)
# 从向左无限远，画到向右无限远
ax.plot([-10*Ae1[0], 10*Ae1[0]], [-10*Ae1[1], 10*Ae1[1]],
        color='red', linewidth=2, linestyle='-', zorder=4)

# 画出无限延伸的【新 Y 轴】(穿过原点和 Ae2 的直线)
# 从左下无限远，画到右上无限远
ax.plot([-10*Ae2[0], 10*Ae2[0]], [-10*Ae2[1], 10*Ae2[1]],
        color='blue', linewidth=2, linestyle='-', zorder=4)

ax.quiver(0, 0, Ae1[0], Ae1[1], angles='xy', scale_units='xy', scale=1, color='red', width=0.008, zorder=5)
ax.text(Ae1[0], Ae1[1] - 0.4, "New X (Ae1)", color='red', fontsize=12, fontweight='bold')

ax.quiver(0, 0, Ae2[0], Ae2[1], angles='xy', scale_units='xy', scale=1, color='blue', width=0.008, zorder=5)
ax.text(Ae2[0] - 0.5, Ae2[1] + 0.2, "New Y (Ae2)", color='blue', fontsize=12, fontweight='bold')

# ==========================================
# 4. 演示：“如何在这个变化之后的坐标系中运行向量”
# ==========================================
# 假设有一个指令：在新世界里，X走 2 步，Y走 1 步
# (在旧世界，这意味着 v = [2, 1])
v_coords = np.array([2, 1])

# 终极奥义：Av = 2 * Ae1 + 1 * Ae2
Av = A @ v_coords

# 画出最终的向量 Av
ax.quiver(0, 0, Av[0], Av[1], angles='xy', scale_units='xy', scale=1, color='green', width=0.006, zorder=6)
ax.text(Av[0] + 0.1, Av[1], f"Vector v", color='green', fontsize=12, fontweight='bold')


# 画出它是怎么沿着“新网格”走过去的（轨迹）
# 第一步：顺着新 X 轴走 2 步
step1 = 2 * Ae1
ax.plot([0, step1[0]], [0, step1[1]], color='green', linewidth=3, alpha=0.5)
# 第二步：顺着新 Y 轴的方向，走 1 步
ax.plot([step1[0], Av[0]], [step1[1], Av[1]], color='green', linewidth=3, alpha=0.5)

plt.title("Matrix Transformation: The Warped Grid", fontsize=14)
plt.show()