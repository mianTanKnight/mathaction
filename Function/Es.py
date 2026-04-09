import numpy as np
import matplotlib.pyplot as plt

# ================= 1. 定义一个产生"剧烈变化"的矩阵 =================
# 矩阵 A：特征值为 3 和 -2
A = np.array([[1, 3],
              [2, 0]])

# 确切的特征向量
e1 = np.array([3, 2])  # 对应特征值 λ1 = 3 (正向拉长)
e2 = np.array([-1, 1])  # 对应特征值 λ2 = -2 (反向倒车并拉长)
lambda1, lambda2 = 3, -2

# 定义绝对存在的出发点 v
# (故意让它等于 1个e1 + 2个e2，方便观察路线)
v = 1 * e1 + 2 * e2  # 结果是 [1, 4]

# 计算目的地 v_new (绝对地址)
v_new = A @ v  # 结果是 [13, 2]

# ================= 2. 开始作图：重叠双重网格 =================
fig, ax = plt.subplots(figsize=(16, 10))
ax.set_title("Chaos vs Order: The Ultimate Route Comparison", fontsize=20, fontweight='bold', pad=20)
ax.set_aspect('equal')

# 设置极其宽广的视野，展现跨度
ax.set_xlim(-6, 16)
ax.set_ylim(-3, 10)

# ----------------- 网格 A：标准的正方形网格 (灰色) -----------------
# 我们手动密集地画出正方形网格，代表 XY 视角的度量标尺
for i in range(-10, 20):
    ax.axhline(i, color='lightgrey', lw=0.8, zorder=0)
    ax.axvline(i, color='lightgrey', lw=0.8, zorder=0)

# ----------------- 网格 B：特征平行四边形网格 (彩色虚线) -----------------
# 我们手动铺满由 e1 和 e2 编织的倾斜网格
for i in range(-15, 15):
    # 平行于 e1 的网格线 (顺着 e2 方向平移)
    start_point1 = i * e2 - 10 * e1
    end_point1 = i * e2 + 10 * e1
    ax.plot([start_point1[0], end_point1[0]], [start_point1[1], end_point1[1]], color='lightblue', lw=0.8, zorder=1)

    # 平行于 e2 的网格线 (顺着 e1 方向平移)
    start_point2 = i * e1 - 10 * e2
    end_point2 = i * e1 + 10 * e2
    ax.plot([start_point2[0], end_point2[0]], [start_point2[1], end_point2[1]], color='lightgreen', lw=0.8, zorder=1)

# 加粗特征网格的主轴 (穿过原点的那两条)
ax.plot([-30, 30], [-20, 20], color='blue', lw=1.5, alpha=0.5)  # e1 轴
ax.plot([10, -10], [-10, 10], color='green', lw=1.5, alpha=0.5)  # e2 轴

# ----------------- 3. 钉下绝对实体 (起点与终点) -----------------
ax.quiver(0, 0, v[0], v[1], angles='xy', scale_units='xy', scale=1, color='black', width=0.006, zorder=5,
          label='Absolute Vector $v$')
ax.quiver(0, 0, v_new[0], v_new[1], angles='xy', scale_units='xy', scale=1, color='red', width=0.006, zorder=5,
          label='Absolute Vector $v_{new}$ (A@v)')
ax.plot(v[0], v[1], 'ko', markersize=8, zorder=6)
ax.plot(v_new[0], v_new[1], 'ro', markersize=8, zorder=6)

# ================= 4. 路线大比拼 =================

# --- 路线 A：XY 视角的繁琐迷踪步 ---
# 去往 v: 右走 1，上走 4
ax.plot([0, v[0]], [0, 0], color='dimgrey', linestyle='-', lw=4, zorder=4, label='XY Route to $v$')
ax.plot([v[0], v[0]], [0, v[1]], color='dimgrey', linestyle='-', lw=4, zorder=4)

# 去往 v_new: 右走 13，上走 2
# 注意：这条路线和上一条路线在几何上没有任何比例/延展的关系，完全是跳跃的！
ax.plot([0, v_new[0]], [0, 0], color='salmon', linestyle='-', lw=4, zorder=4,
        label='XY Route to $v_{new}$ (MESSY & COUPLED)')
ax.plot([v_new[0], v_new[0]], [0, v_new[1]], color='salmon', linestyle='-', lw=4, zorder=4)

# --- 路线 B：特征视角的绝对秩序 (按比例拉伸/翻转) ---
# 去往 v (成分: 1个e1, 2个e2)
leg1_v = 1 * e1
ax.plot([0, leg1_v[0]], [0, leg1_v[1]], color='blue', linestyle='--', lw=4, zorder=5,
        label='Eigen Route to $v$ (Step 1)')
ax.plot([leg1_v[0], v[0]], [leg1_v[1], v[1]], color='green', linestyle='--', lw=4, zorder=5,
        label='Eigen Route to $v$ (Step 2)')

# 去往 v_new (成分: 3个e1, -4个e2)
leg1_vnew = lambda1 * 1 * e1
# 【震撼 1】去往 v_new 的第一步，完美覆盖原路线，仅仅是沿着蓝色网格线拉长了 3 倍！
ax.plot([0, leg1_vnew[0]], [0, leg1_vnew[1]], color='cyan', lw=3, zorder=6,
        label='Eigen Route to $v_{new}$ (Stretch Step 1 by $\lambda_1=3$)')

# 【震撼 2】由于特征值 λ2 = -2。去往 v_new 的第二步，不仅绝对平行于原路线的第二步，
# 而且是沿着绿色网格线，朝着【反方向】倒车，长度是原来的 2 倍！
ax.plot([leg1_vnew[0], v_new[0]], [leg1_vnew[1], v_new[1]], color='lime', lw=3, zorder=6,
        label='Eigen Route to $v_{new}$ (Flip & Stretch Step 2 by $\lambda_2=-2$)')

ax.axhline(0, color='black', lw=1.5, zorder=3)
ax.axvline(0, color='black', lw=1.5, zorder=3)

# 整理图例位置
ax.legend(loc='upper left', fontsize=10, framealpha=0.9)
plt.show()