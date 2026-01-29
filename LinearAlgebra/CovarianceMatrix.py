import numpy as np
import matplotlib.pyplot as plt

"""
  协方差矩阵
"""
d = np.array([[1, 2],
              [2, 4],
              [3, 6],
              [-1, -2],
              [-2, -4]])

"""
  不管方差还是协方差都是实数常量值
 
  什么是方差? 
  d.item 是一个对象  
  例如 item[身高, 体重]
  方差 -> d [:, 0] 和 d [:, 1] 都是同属性操纵
  为什么使用 ** 2 (平方操纵?) 
  因为平方可以解决两个问题
  1: 无视方向问题 平方结果是不存在负数的
  2: 解决和为0的情况 例如 -> 1, -1 ,0 ,0 = 0
  那么方差关注什么呢? 正数性?
  不关注方向(方向会存在 -> <- 这互相抵消) 只关注总量? 
  
  协方差
  item[x, y]
  协方差 = sum (item[x] * item[y])
  从协方差的代数运算规则来看 是属性混合计算
  结果存在正负 是存在方向和互相抵消的概念 
  那么协方差关注什么 ? 例如 x,y 
  如果 x + y 向0两边延长的 那么证明它们存在同方向性质
  如果 x + y 越接近0 那么证明 它们的方向是互相的
      

"""

dx = d[:, 0]
print(f"方差x -> {dx}")
dx_v = sum(x ** 2 for x in dx) / len(dx)
print(f"方差x value-> {dx_v}")

dy = d[:, 1]
print(f"方差y -> {dy}")
dy_v = sum(x ** 2 for x in dy) / len(dy)
print(f"方差y value-> {dy_v}")

"""
Covariance
"""
dc_v = sum((item[0] * item[1]) for item in d) / len(d)
print(f"协方差 value -> {dc_v}")

covarianceMatrix = np.array([[dx_v, dc_v],
                             [dc_v, dy_v]])
print(f"covarianceMatrix : {covarianceMatrix}")

eigvals, eigvectors = np.linalg.eig(covarianceMatrix)
print(f"eigvals : {eigvals}, \n eigvectors : {eigvectors}")

plt.figure(figsize=(10, 10))

plt.plot(0, 0, marker='o', color='red', markersize=10)
for item in d:
    plt.plot(item[0], item[1], marker='o', color='red', markersize=10)

"""
    plt.quiver(0, 0, v[0], v[1], angles='xy', scale_units='xy', scale=1, color=color, label=label)

"""
plt.quiver(0,0,eigvectors[0][0],eigvectors[0][1], angles='xy', scale_units='xy', scale=1, color='gray')
plt.quiver(0,0,eigvectors[1][0],eigvectors[1][1], angles='xy', scale_units='xy', scale=1, color='gray')


plt.xlim(-10, 10)
plt.ylim(-10, 10)
plt.grid(True, alpha=0.3)

plt.show()
