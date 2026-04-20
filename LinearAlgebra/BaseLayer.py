import numpy as np
import matplotlib.pyplot as plt

plt.rcParams['font.sans-serif'] = [
    'Noto Sans CJK SC',  # 思源黑体（简中）
    'Noto Sans CJK JP',  # 有时系统登记成 JP 名
    'WenQuanYi Zen Hei',  # 文泉驿
    'SimHei',  # 黑体（如果有）
    'Microsoft YaHei'  # 微软雅黑（如果有）
]
plt.rcParams['axes.unicode_minus'] = False  # 解决负号显示为方块
"""
 对于 PDP^{-1} P基底的观察
 思考题：P 的两个列向量作为新基底，画出它们构成的平行四边形网格，和标准基的正方形网格对比。A 在标准基下是"斜着拉伸"的，在特征基下呢？
"""

A = np.array([[4, 1], [2, 3]])

"""
step1: 算 P
"""
egi, egv = np.linalg.eig(A)

"""
step2: 画出以标准基的坐标图像
"""
fig, ax = plt.subplots(figsize=(10, 10))
ax.set_aspect('equal')
ax.grid(True, color='gray', linestyle='--', linewidth=0.5, alpha=0.6)
ax.axhline(0, color='black', linewidth=1.5)
ax.axvline(0, color='black', linewidth=1.5)
ax.spines['left'].set_position('zero')
ax.spines['bottom'].set_position('zero')
ax.spines['right'].set_color('none')
ax.spines['top'].set_color('none')
ax.set_xticks(np.linspace(-5, 5, 11))
ax.set_yticks(np.linspace(-5, 5, 11))
ax.set_xlim(-5, 5)
ax.set_ylim(-5, 5)

"""
step3: 怎么画出以P为基底的图像? 思路是什么 ?
"""
"""
v1,v2 列
"""
v1 = egv[:, 0]
v2 = egv[:, 1]

"""
step3.1 在标准坐标系中 横线和竖线是怎么画的 ?
  横线: 沿着 v_y = [0,1] 方向走n 步, 画水平直线 走 y 沿 i 
  竖线: 沿着 v_x = [1,0] 方向走n 步, 画垂直直线 走 i 沿 y
  
  对于 plt 绘图是基于标准坐标系的 而 v1,v2 也是基于标准坐标系表述的
  v1,v2 是 P 翻译成标准坐标系的具体表现
"""
"""
step3.2 画出前几个点
"""
# fvy = v1 * 1 + v2 * 1
# plt.scatter(fvy[0], fvy[1], color='red')
# fv2y = v1 * 1 + v2 * 2
# plt.scatter(fv2y[0], fv2y[1], color='red')
#
# fvx = v1 * 1 + v2 * 1
# plt.scatter(fvx[0], fvx[1], color='red')
# fv2x = v1 * 2 + v2 * 1
# plt.scatter(fv2x[0], fv2x[1], color='red')
"""
公式 npy = k * v1 + t * v2
    npx = k * v2 + t * v1
npy 和 npx 是点(也是向量) 我们已知 v1 和 v2 是基于基坐标的翻译 
k,t 就是 P 的 x, y 
也就是说 npy 和 npx 是 P 翻译成标准坐标的点
"""
for k in range(-10, 10):
    start_point = k * v1 + (-10) * v2
    end_point = k * v1 + (10) * v2
    plt.plot([start_point[0], end_point[0]],
             [start_point[1], end_point[1]],
             color='red', linestyle='--', alpha=0.5)
for k in range(-10, 10):
    start_point = k * v2 + (-10) * v1
    end_point = k * v2 + (10) * v1
    plt.plot([start_point[0], end_point[0]],
             [start_point[1], end_point[1]],
             color='red', linestyle='--', alpha=0.5)

"""
 step4 : A 在标准基下是"斜着拉伸"的，在特征基下呢？
"""
bv = np.array([0.5,0.2]) # 标准基下的向量
abv = A @ bv

"""
 step4.1: 我们在标准坐标系中画出bv 和 abv 两个向量
"""
plt.quiver(0,0,bv[0], bv[1],angles='xy', scale_units='xy', scale=1, color='red')
plt.quiver(0,0,abv[0], abv[1],angles='xy', scale_units='xy', scale=1, color='green')

"""
使用虚线连接 表明矩阵变化
"""
plt.plot([bv[0],abv[0]],[bv[1],abv[1]],linestyle='--',  # 虚线
         color='gray',
         linewidth=1.5)


"""
这里我们要弄清楚P 和 P^{-1}
P和P^{-1} 都是翻译器 
只不过是输入和输出的区别
P 是 接受 P环境的向量 翻译成 标准基的向量位置
P^{-1} 是 接受 标准基的向量位置 翻译成 P环境的向量
不管是 输入和输出 怎么不相同 但它们所处于的 绝对向量地址是同一个位置
"""
P = egv
PINV = np.linalg.inv(P)

"""
bv_p 是什么 ? 它是P环境下的 bv
"""
bv_p =  PINV @ bv

"""
那么我们再思考一个问题 A矩阵 在 P环境下是什么?
因为 Av = lambda v 
是 D
"""
basis = np.identity(2)
D = basis * egi

P = egv
PINV = np.linalg.inv(P)

c1 = bv_p[0]  # 在 v1 方向的原始坐标
c2 = bv_p[1]  # 在 v2 方向的原始坐标
step1_vector = (2 - 1) * c1 * v1
step2_vector = (5 - 1) * c2 * v2
mid_point = bv + step1_vector
plt.plot([bv[0], mid_point[0]], [bv[1], mid_point[1]],
         color='blue', linewidth=3, linestyle='-.', zorder=5, label='Step 1: 沿 v1 拉伸的增量')
plt.plot([mid_point[0], abv[0]], [mid_point[1], abv[1]],
         color='orange', linewidth=3, linestyle='-.', zorder=5, label='Step 2: 沿 v2 拉伸的增量')
plt.legend()

"""
 我还是没明白 
 1: bv_p 是什么? 它是基于P 基底的向量 它和 bv 是同样一个绝对向量地址 
 所以我们需要画出P基底的路径 
 2: step1_vector 和 step2_vector 是什么 它是基于 P基底的路线吗 ?
"""


fig.show()
