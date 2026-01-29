import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon, Rectangle

plt.rcParams['font.sans-serif'] = [
    'Noto Sans CJK SC',  # 思源黑体（简中）
    'Noto Sans CJK JP',  # 有时系统登记成 JP 名
    'WenQuanYi Zen Hei',  # 文泉驿
    'SimHei',  # 黑体（如果有）
    'Microsoft YaHei'  # 微软雅黑（如果有）
]
plt.rcParams['axes.unicode_minus'] = False  # 解决负号显示为方块


def columnVectors4M(M: np.ndarray):
    Mi = M[:, 0]
    Mj = M[:, 1]
    return Mi, Mj


def visualize_determinant_proof(M: np.ndarray):
    Mi, Mj = columnVectors4M(M)
    fig, ax = plt.subplots(figsize=(10, 8))

    origin = np.array([0, 0])
    p1 = Mi
    p2 = Mj
    p_sum = p1 + p2

    # -----------------------------------------------------------
    # 1. 画出包围整个图形的“大矩形” (背景)
    # 宽 = (a+b), 高 = (c+d)
    # 总面积 = ac + ad + bc + bd
    # -----------------------------------------------------------
    large_rect = Rectangle((0, 0), p_sum[0], p_sum[1],
                           facecolor='#f0f0f0', edgecolor='black', linestyle='--', linewidth=1,
                           label='大矩形 (a+b)(c+d)')
    ax.add_patch(large_rect)

    # -----------------------------------------------------------
    # 2. 画出我们要算的“平行四边形” (主角)
    # -----------------------------------------------------------
    parallelogram = Polygon([origin, p1, p_sum, p2],
                            facecolor='#FFD700', edgecolor='black', alpha=0.9, linewidth=2, label='行列式 (目标面积)')
    ax.add_patch(parallelogram)

    # -----------------------------------------------------------
    # 3. 填充“切掉的部分” (Waste)
    # 我们需要切掉两对三角形和两个小矩形
    # -----------------------------------------------------------

    # A. 切掉红色三角形 (跟 a*c 有关)
    # 左下角的一个 + 右上角的一个
    # 面积 = 0.5*a*c + 0.5*a*c = ac
    tri_ac_1 = Polygon([origin, [p1[0], 0], p1], facecolor='#ff9999', alpha=0.6)
    tri_ac_2 = Polygon([p2, [p2[0], p_sum[1]], p_sum], facecolor='#ff9999', alpha=0.6, label='减去: 两个红三角 (ac)')
    ax.add_patch(tri_ac_1)
    ax.add_patch(tri_ac_2)

    # # B. 切掉蓝色三角形 (跟 b*d 有关)
    # # 左上角的一个 + 右下角的一个
    # # 面积 = 0.5*b*d + 0.5*b*d = bd
    tri_bd_1 = Polygon([origin, [0, p2[1]], p2], facecolor='#9999ff', alpha=0.6)
    ax.add_patch(tri_bd_1)
    tri_bd_2 = Polygon([p1, [p_sum[0], p1[1]], p_sum], facecolor='#9999ff', alpha=0.6, label='减去: 两个蓝三角 (bd)')
    ax.add_patch(tri_bd_2)

    # # C. 切掉深灰色小矩形 (跟 b*c 有关)
    # # 这就是公式里 "-bc" 的来源！
    # # 左上角的空隙 + 右下角的空隙 (宽b, 高c)
    # # 面积 = b*c + b*c = 2bc
    ## 我们把向量 简化成 x,y 那么 rect_bc_1的长就是 p1[0] (X) 宽就是 p2[1] (Y)
    rect_bc_1 = Rectangle((0, p2[1]), p2[0], p1[1], facecolor='#888888', alpha=0.6)
    ax.add_patch(rect_bc_1)

    rect_bc_2 = Rectangle((p1[0], 0), p2[0], p1[1], facecolor='#888888', alpha=0.6)
    ax.add_patch(rect_bc_2)

    # # -----------------------------------------------------------
    # # 4. 绘制向量和辅助线
    # # -----------------------------------------------------------
    # # 绘制 v1 和 v2 向量箭头
    ax.arrow(0, 0, p1[0], p1[1], head_width=0.2, head_length=0.3, fc='red', ec='red', length_includes_head=True)
    ax.arrow(0, 0, p2[0], p2[1], head_width=0.2, head_length=0.3, fc='blue', ec='blue', length_includes_head=True)
    ax.text(p1[0] / 2, p1[1] / 2 - 0.3, f'v1({p1[0]},{p1[1]})', color='red', fontsize=12, fontweight='bold')
    ax.text(p2[0] / 2 - 0.5, p2[1] / 2 + 0.5, f'v2({p2[0]},{p2[1]})', color='blue', fontsize=12, fontweight='bold')

    # -----------------------------------------------------------
    det_value = p1[0] * p2[1] - p2[0] * p1[1]

    formula_text = (
        f"大矩形面积 = (a+b)(c+d)\n"
        f"----------------------------------------\n"
        f"减去红色部分(ac) 和 蓝色部分(bd)\n"
        f"减去灰色矩形(2bc)\n"
        f"----------------------------------------\n"
        f"剩余面积 (行列式) = ad - bc\n"
        f"计算: {p1[0]}*{p2[1]} - {p2[0]}*{p1[1]}\n"  # 注意这里是交叉相乘
        f"结果: {det_value}"
    )
    ax.text(p1[0] + p1[1] + 1, (p2[0] + p2[1]) / 2, formula_text, fontsize=12,
            bbox=dict(boxstyle="round", fc="white", ec="black"))

    # 设置图形属性
    ax.set_xlim(0, p_sum[0] + 3)
    ax.set_ylim(0, p_sum[1] + 3)
    ax.set_aspect('equal')
    ax.grid(True, linestyle='--', alpha=0.3)
    ax.legend(loc='upper right')
    ax.set_title(f'行列式图解证明: det(M) = ad - bc', fontsize=15)

    plt.show()

def visualize_collapse():
    points = np.random.rand(2,500)
    M_singular = np.array([[1,2],[2,4]])

    transformed_points = M_singular @ points
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5))
    # 图1：原始世界
    ax1.scatter(points[0], points[1], c=points[0] + points[1], cmap='viridis', alpha=0.6)
    ax1.set_title("原始空间 (2D Area)", fontsize=14)
    ax1.grid(True)
    ax1.set_xlim(-0.5, 1.5)
    ax1.set_ylim(-0.5, 1.5)

    # 图2：变换后的世界
    ax2.scatter(transformed_points[0], transformed_points[1], c=points[0] + points[1], cmap='viridis', alpha=0.6)
    ax2.set_title("变换后: 维度退化 (1D Line)\n Det=0 -> Area=0", fontsize=14)
    ax2.grid(True)

    # 画出那条直线 y = 2x
    x_vals = np.linspace(0, 3, 100)
    ax2.plot(x_vals, 2 * x_vals, 'r--', alpha=0.5, label='所有点都被压到了这条线上')
    ax2.legend()

    plt.show()

visualize_determinant_proof(np.array([[4, 2], [1, 3]]))
visualize_collapse()