from faulthandler import is_enabled
"""
Root(根) 与 残疾矩阵 
"""
import numpy as np
import matplotlib.pyplot as plt
import matplotlib as mpl
mpl.rcParams['figure.dpi'] = 300
plt.rcParams['font.sans-serif'] = [
    'Noto Sans CJK SC',  # 思源黑体（简中）
    'Noto Sans CJK JP',  # 有时系统登记成 JP 名
    'WenQuanYi Zen Hei',  # 文泉驿
    'SimHei',  # 黑体
    'Microsoft YaHei'  # 微软雅黑
]
plt.rcParams['axes.unicode_minus'] = False

fig, ax = plt.subplots(figsize=(8, 8))
ax.axhline(y=0, color='black', linewidth=1)
ax.axvline(x=0, color='black', linewidth=1)
ax.grid(True, linestyle='-', alpha=0.6)


def plot_transformation(matrix, title, is_defective=False):
    # 圆 -> 弧长
    angles = np.linspace(0, 2 * np.pi, 12, endpoint=False)
    for angle in angles:
        # to /vec{v}: [x, y]
        v_orig = np.array([np.cos(angle), np.sin(angle)])
        # M @ /vec{v}
        v_trans = matrix @ v_orig
        is_eigen = True if not is_defective else np.isclose(v_orig[1], 0)
        orig_color = 'lightgray'
        trans_color = 'green' if is_eigen else 'red'
        zorder = 5 if is_eigen else 3

        ax.quiver(0, 0, v_orig[0], v_orig[1], angles='xy', scale_units='xy', scale=1,
                  color=orig_color, width=0.005, linestyle='dashed')
        ax.quiver(0, 0, v_trans[0], v_trans[1], angles='xy', scale_units='xy', scale=1,
                  color=trans_color, width=0.005 * (2 if is_eigen else 1), zorder=zorder)

        ax.plot([v_orig[0],v_trans[0]], [v_orig[1],v_trans[1]],  color='blue', linestyle=':', alpha=0.3)
    # 设置图表属性
    limit = 4
    ax.set_xlim(-limit, limit)
    ax.set_ylim(-limit, limit)
    ax.set_aspect('equal')
    ax.set_title(title, fontsize=14, fontweight='bold')

    # 添加图例说明
    from matplotlib.lines import Line2D
    legend_elements = [
        Line2D([0], [0], color='lightgray', lw=2, linestyle='dashed', label='原始向量 (Original)'),
        Line2D([0], [0], color='green', lw=3, label='特征向量: 方向不变 (Eigenvectors)'),
        Line2D([0], [0], color='red', lw=1.5, label='非特征向量: 方向改变 (Changed)'),
        Line2D([0], [0], color='blue', lw=1, linestyle=':', label='运动轨迹 (Trajectory)')
    ]
    ax.legend(handles=legend_elements, loc='upper right')

# ==========================================
# 1. 运行 Task 2.1 (健康的放大矩阵)
# ==========================================
# C = np.array([[3, 0],
#               [0, 3]])
# plot_transformation(C, "Task 2.1: Healthy Matrix (Uniform Scaling)", is_defective=False)


D = np.array([[1, 1],
              [0, 1]])
plot_transformation(D, "Task 2.2: Defective Matrix (Horizontal Shear)", is_defective=True)
fig.show()