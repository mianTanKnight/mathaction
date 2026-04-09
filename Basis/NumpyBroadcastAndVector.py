import numpy as np
import time

"""
Numpy 广播与向量化
"""

"""
L1: Compared with "for"
"""

"for"
a = list(range(1000000))
b = list(range(1000000))
c = []

start = time.time()
for i in range(len(a)):
    c.append(a[i] + b[i])

print(f"For time of {time.time() - start} seconds")
"numpy-vector"

a = np.arange(1000000)
b = np.arange(1000000)
start = time.time()
c = a + b
print(f"Numpy-Vector time of {time.time() - start} seconds")

"""
多维向量与常数运算
"""
a = np.array([[1, 2, 3],
              [4, 5, 6],
              [7, 8, 9]])
## shape -> 3,3
b = 10
## shape -> 1
nc = a + b
print(f"NC-Rs -> {nc}")

"""
多维向量与非维度向量运算
"""
a = np.array([[1, 2, 3],
              [4, 5, 6],
              [7, 8, 9]])
## shape -> 3,3
b = np.array([10, 11, 12])  ## b 会被广播 -> [[10,11,12],[10,11,12],[10,11,12]]
## shape -> 1
nc = a + b
print(f"NC2-Rs -> {nc}")

"""
行向量与列向量的运算
"""
a = np.array([[1], [2], [3]])
### a.shape -> 3,1
b = np.array([1, 2, 3])
### b.shape -> 1,3
"""
那么a会被广播-> [[1,1,1],[2,2,2],[3,3,3]]]
"""
nc = a + b
print(f"NC3-Rs -> {nc}")

"""
那么我们由上面例子分析所得 广播的处理模式就是 向量shape 形状对齐
"""

"""
**第一题（广播推理）**：以下每组运算，先判断能否广播成功，如果能，写出结果的 shape。不要跑代码
(a) (5, 3) + (3,)  -> (5,3) + (1,3)  -> (5,3)
(b) (5, 3) + (5,)  -> (5,3) + (1,5)  -> NO
(c) (4, 1, 3) + (2, 3) -> (4,1,3) +  (1,2,3) -> (4,2,3) 
(d) (4, 1, 3) + (2, 1) ->  (4,1,3) + (1,2,1) -> (4,2,3)
(e) (3,) + (4, 3, 1)  -> (1,1,3) + (4,3,1)  -> (4,3,3)
"""

"""
第二题（向量化实战）：给定一组 2D 向量（存成 shape=(n, 2) 的数组），
写一个函数 normalize(vectors)，把每个向量归一化为单位向量（长度为1）。要求：不用任何循环，纯向量化操作。
"""

vecs = np.array([[3, 4], [0, 1], [0, 2], [5, 12]], dtype=np.float64)


def normalize(vecs):
    """
    vectors: shape (n, 2)
    return: shape (n, 2)，每一行都是单位向量
    """
    """
    解题思路: 我们需要创造一个同维度的数组 但值是模长 并使用广播处理(能否使用meshgrid ?)
    """
    ## 会得到一个模长数组(行模式) 这是一维的
    norms = np.linalg.norm(vecs, axis=1)
    ## 升到2维 和 vecs同维度 shape = (n,1)
    norms_2d = norms.reshape(vecs.shape[0], 1)
    ## 已知 vecs.shape = (n,2)  norms_2d = (n, 1) 支持广播
    return vecs / norms_2d


result = normalize(vecs)
# 验证：每行的范数应该都是1
print(np.linalg.norm(result, axis=1))  # 应该输出 [1. 1. 1. 1.]

"""
第三题（数学 + 代码）：写一个函数，不用循环，计算向量 a⃗\vec{a}
a 在向量 b⃗\vec{b}
b 方向上的投影向量 projb⃗(a⃗)\text{proj}_{\vec{b}}(\vec{a})
projb​(a)。
"""


def proj(a, b):
    """
     返回 a 在 b 方向上的投影向量
     np.dot(a, b) 是点积 我们知道点积是相似度的表达 也就是a,b的相似度
     np.dot(b, b) 是分母 它是一个目标相似度 b和b
     np.dot(a, b) / np.dot(b, b) 就是 相似度的一个比例 和目标相似度的
     它会得到一个常量 常量天然支持和向量的广播
    """
    return (np.dot(a, b) / np.dot(b, b)) * b


a = np.array([3, 7])
b = np.array([4, 1])
p = proj(a, b)
residual = a - p
print(residual)
print(np.dot(residual, b))   # 打印出来，看看是什么

"""
p 是a 在 b上的投影向量
a - p是什么意思？ 两个向量的差 也就说 从p 移动到a的 向量(也可以算出距离(模长))
那么这个向量p和b的点积是0 那么它们是完全垂直的 
但这个垂直又表达了什么呢 为什么和b呢 ？

"""