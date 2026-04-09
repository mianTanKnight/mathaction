import numpy as np

a = np.array([[1, 2, 3, 4],
              [5, 6, 7, 8],
              [9, 10, 11, 12]])

print(a.shape)
print(a.strides)
print(a.nbytes)
print(a.flags)

"""
第一题（内存理解）：创建一个 shape=(4, 3) 的 float64 数组。不运行代码，先用纸笔算出它的 strides 应该是多少，然后用代码验证
"""
"""
shape 是标准的行列模式也就是说 4是行也就是一维数组数
3是列是这个一维数组的size 
strides 这个一维数组应该是 4*8 = 32(大小) 每个元素的间距是8 
"""

"""
第二题：
  b是视图 c不是 
  从内存模型的角度解释？？

"""


"""
第三题（数学思考）
   如何把它推广到 Rn\mathbb{R}^n
   Rn 空间？你的实现是否已经自然支持了？
"""
def norm(v):
    """
    """
    return np.sqrt(np.sum(v ** 2))


x = np.array([3, 4])
print(f"norm :{norm(x)}")
x = np.array([3, 4, 5])
print(f"norm :{norm(x)}")  