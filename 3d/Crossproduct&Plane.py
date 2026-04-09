import matplotlib
import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d.art3d import Poly3DCollection
matplotlib.use('TkAgg')
# ==========================================
# 1. 定义两个倾斜的 3D 向量 (不要让它们平躺在地上)
# ==========================================
v1 = np.array([2, 1, 1])  # 向量 1
v2 = np.array([1, 3, 2])  # 向量 2

# 计算平行四边形的第四个顶点
v3 = v1 + v2

# 计算叉积（它将产生垂直于这个平面的新向量）
cross_prod = np.cross(v1, v2)

# ==========================================
# 2. 准备画图
# ==========================================
fig = plt.figure(figsize=(12, 10))
ax = fig.add_subplot(111, projection='3d')
ax.set_box_aspect([1, 1, 1])
# --------------------------------------------------
# 核心一：画出包含这两个向量的“无限延伸的平面”（巨大的玻璃板）
# 数学上，平面就是 v1 和 v2 的所有线性组合： s*v1 + t*v2
# --------------------------------------------------
s = np.linspace(-1.5, 2.5, 10)
t = np.linspace(-1.5, 2.5, 10)
S, T = np.meshgrid(s, t)

# 计算平面上所有网格点的 X, Y, Z 坐标
Plane_X = S * v1[0] + T * v2[0]
Plane_Y = S * v1[1] + T * v2[1]
Plane_Z = S * v1[2] + T * v2[2]

# 画出这个半透明的巨大玻璃板
ax.plot_surface(Plane_X, Plane_Y, Plane_Z, color='lightblue', alpha=0.2,
                edgecolor='none', label='The Infinite Plane')

# --------------------------------------------------
# 核心二：画出由 v1, v2 围成的“平行四边形”（玻璃板上的一块地砖）
# --------------------------------------------------
vertices = [[ [0,0,0], v1, v3, v2 ]]
poly = Poly3DCollection(vertices, alpha=0.7, facecolors='orange', edgecolors='black')
ax.add_collection3d(poly)

# 画出两个原始向量
ax.quiver(0, 0, 0, *v1, color='blue', linewidth=3, arrow_length_ratio=0.1, label='Vector v1')
ax.quiver(0, 0, 0, *v2, color='green', linewidth=3, arrow_length_ratio=0.1, label='Vector v2')
# 画出辅助虚线
ax.plot([v1[0], v3[0]], [v1[1], v3[1]], [v1[2], v3[2]], 'k--')
ax.plot([v2[0], v3[0]], [v2[1], v3[1]], [v2[2], v3[2]], 'k--')

# --------------------------------------------------
# 核心三：画出叉积向量（垂直插在地砖上的钢筋）
# --------------------------------------------------
ax.quiver(0, 0, 0, *cross_prod, color='red', linewidth=4, arrow_length_ratio=0.1, label='Cross Product (Normal)')

# ==========================================
# 3. 设置视角和图表细节
# ==========================================
# 设置一个能看清全貌的坐标系范围
ax.set_xlim([-2, 6])
ax.set_ylim([-2, 6])
ax.set_zlim([-2, 6])

ax.set_xlabel('X Axis')
ax.set_ylabel('Y Axis')
ax.set_zlabel('Z Axis')
ax.set_title("Understanding 'The Plane', The Parallelogram, and The Cross Product", fontsize=14)

# 添加图例
# 注意：plot_surface 的图例在 matplotlib 3d 中有点 bug，我们用代理块代替
import matplotlib.patches as mpatches
plane_patch = mpatches.Patch(color='lightblue', alpha=0.5, label='Infinite Plane (2D glass board)')
para_patch = mpatches.Patch(color='orange', alpha=0.7, label='Parallelogram (Area = Cross Prod Length)')
ax.legend(handles=[plane_patch, para_patch], loc='upper left')

# 加上文字标注
ax.text(*(v1*1.1), 'v1', color='blue', fontsize=12)
ax.text(*(v2*1.1), 'v2', color='green', fontsize=12)
ax.text(*(cross_prod*1.05), 'v1 x v2', color='red', fontsize=14, fontweight='bold')

# 调整初始观察视角 (高度角 15，方位角 45)
ax.view_init(elev=15, azim=45)

plt.show()