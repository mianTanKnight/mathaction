import numpy as np
import matplotlib.pyplot as plt

plt.rcParams['font.sans-serif'] = [
    'Noto Sans CJK SC',  # 思源黑体（简中）
    'Noto Sans CJK JP',  # 有时系统登记成 JP 名
    'WenQuanYi Zen Hei',  # 文泉驿
    'SimHei',  # 黑体
    'Microsoft YaHei'  # 微软雅黑
]
plt.rcParams['axes.unicode_minus'] = False

"""
一个核心的问题: 特征向量与其他向量的关系
"""
# ==========================================
# 设定一个有强烈拉扯感的矩阵 A
# 这个矩阵的作用是：沿对角线拉伸，同时向某个方向挤压
# ==========================================
A = np.array([[1.25, 0.75],
              [0.75, 1.25]])

# 1. 用 numpy 找出它的“骨架”（特征值和特征向量）
eigenvalues, eigenvectors = np.linalg.eig(A)
lambda_1, lambda_2 = eigenvalues[0], eigenvalues[1]
v1, v2 = eigenvectors[:, 0], eigenvectors[:, 1]
print(f"l1: {lambda_1}, l2: {lambda_2}")
print(f"v1:{v1}, v2:{v2}")

# ==========================================
# 视觉剧本 1：芸芸众生的宿命 (普通向量群体的演化)
# 我们生成一个圆，代表无数个不同方向的“普通向量”
# ==========================================
theta = np.linspace(0, 2 * np.pi, 100)
circle = np.array([np.cos(theta), np.sin(theta)])  # 这是一个 2x100 的矩阵，包含100个普通向量
plt.figure(figsize=(15, 5))

# --- 子图 1：普通向量的群体演化 ---
ax1 = plt.subplot(1, 3, 1)
ax1.set_title("Experiment 1: The Fate of Normal Vectors\n(Applying A repeatedly)")
ax1.axhline(0, color='black', linewidth=0.5)
ax1.axvline(0, color='black', linewidth=0.5)
ax1.grid(color='gray', linestyle='--', linewidth=0.5)
ax1.set_aspect('equal')
# 画出初始的圆（普通向量）
ax1.plot(circle[0, :], circle[1, :], color='blue', alpha=0.3, label='Original Vectors')

# 连续进行 4 次变换 A * x
current_points = circle
print(f"current_points.shape:{current_points.shape}")
"""
取其中一个观察
"""
x = np.array([current_points[0, 2], current_points[1, 2]])
print(f"x.shape:{x.shape}")
cp = x
# 画出初始向量（绿色）
ax1.plot([0, cp[0]], [0, cp[1]], color='green', marker='o', label='Initial x')
for i in range(1, 6):
    cp = A @ cp
    # 把向量归一化（剥离长度放大的影响，只看方向）
    # 这样可以在图上非常直观地看到它如何向 v1 靠拢，而不会飞出画布
    cp_direction = cp / np.linalg.norm(cp)
    print(cp_direction)
    ax1.plot([0, cp_direction[0]], [0, cp_direction[1]], color='red', alpha=0.3 + i * 0.1)
# 画出真正的特征向量 v1 作为参考线（黑色虚线）
ax1.plot([0, v1[0] * 2], [0, v1[1] * 2], color='black', linestyle='--', label='Eigenvector v1')
ax1.legend()
plt.show()

