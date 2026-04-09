import numpy as np
import matplotlib.pyplot as plt


def proj(a, b):
    """
     返回 a 在 b 方向上的投影向量
     np.dot(a, b) 是点积 我们知道点积是相似度的表达 也就是a,b的相似度
     np.dot(b, b) 是分母 它是一个目标相似度 b和b
     np.dot(a, b) / np.dot(b, b) 就是 相似度的一个比例 和目标相似度的
     它会得到一个常量 常量天然支持和向量的广播
    """
    return (np.dot(a, b) / np.dot(b, b)) * b


"""
创建画布和坐标系
"""
fig, ax = plt.subplots(figsize=(8, 8))

ax.set_aspect("equal")
"""
x,y 轴范围
"""
x_min, x_max = -10, 10
y_min, y_max = -10, 10

ax.set_xlim(x_min, x_max)
ax.set_ylim(y_min, y_max)
"""

网格刻度和x,y轴线
"""
ax.set_xticks(np.arange(x_min, x_max + 1, 1))
ax.set_yticks(np.arange(y_min, y_max + 1, 1))

ax.grid(True, alpha=0.1)
ax.axhline(y=0, color='k', linewidth=0.5)
ax.axvline(x=0, color='k', linewidth=0.5)

ax.spines['left'].set_position('zero')
ax.spines['bottom'].set_position('zero')
ax.spines['right'].set_visible(False)
ax.spines['top'].set_visible(False)

"""
第一题（搭积木）：把上面的坐标系代码跑通，然后用 ax.quiver() 在上面画出两个向量 a⃗=[3,1]\vec{a} = [3, 1]
a=[3,1] 和 b⃗=[−1,2]\vec{b} = [-1, 2]
b=[−1,2]，用不同颜色。
"""

### v[3,1]
# ax.quiver(0, 0, 3, 1,
#           angles='xy', scale_units='xy', scale=1,
#           color='blue', width=0.005
#           )
### v[-1,2]
# ax.quiver(0, 0, -1, 2,
#           angles='xy', scale_units='xy', scale=1,
#           color='red', width=0.005
#           )

"""
第二题（投影图）：在同一张图上画出：

向量 a⃗=[3,4]\vec{a} = [3, 4]
a=[3,4]（红色）

向量 b⃗=[4,1]\vec{b} = [4, 1]
b=[4,1]（蓝色）

a⃗\vec{a}
a 在 b⃗\vec{b}
b 上的投影向量（绿色）

残差向量 a⃗−proj\vec{a} - \text{proj}
a−proj（橙色，起点在投影终点）

给每个向量加上标签
"""
va = np.array([3, 4])
vb = np.array([4, 1])
## /vector_a: [3, 4], red
ax.quiver(0, 0, va[0], va[1],
          angles='xy', scale_units='xy', scale=1,
          color='red', width=0.005)
ax.text(va[0] + 0.1, va[1] + 0.1, f"vector_a:[{va[0]},{va[1]}]"
        , color='red')
## /vector_b: [4, 1], blue
ax.quiver(0, 0, vb[0], vb[1],
          angles='xy', scale_units='xy', scale=1,
          color='blue', width=0.005)
ax.text(vb[0] + 0.1, vb[1] + 0.1, f"vector_b:[{vb[0]},{vb[1]}]", color='blue')

## va在 vb上的投影
projc = proj(va,vb)
ax.quiver(0, 0, projc[0], projc[1],
          angles='xy', scale_units='xy', scale=1,
          color='green', width=0.005)
ax.text(projc[0] - 0.5, projc[1] - 0.8, f"projc:[{projc[0]:.2f},{projc[1]:.2f}]", color='green')

## 残差向量 a⃗−proj\vec{a} - \text{proj}
"""
这里我们要重点理解 什么叫残差向量 residual = va - projc 
也就说 residual是 va 到 projc 的方向和步伐(向量)
或者说 projc 怎么走到 va 起点是projc 
"""
residual = va - projc
ax.quiver(projc[0], projc[1], residual[0], residual[1],
          angles='xy', scale_units='xy', scale=1,
          color='orange', width=0.005)
ax.text(residual[0] + 4.5, residual[1] -0.1,   f"residual:[{residual[0]:.2f}, {residual[1]:.2f}]", color='orange')

plt.savefig('axes.png', dpi=150, bbox_inches='tight')
plt.show()
