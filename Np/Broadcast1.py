import numpy as np

"""
已知一维数组 u（shape 为 (m,)）和 v（shape 为 (n,)）。
请禁止使用矩阵乘法 @ 和 np.outer，仅利用切片构造新维度（None / np.newaxis）与算术乘法 *（即纯广播机制），写出计算外积 A的一行 NumPy 代码，并给出断言验证其 shape 和结果。
"""
M = 3
N = 2
mv = np.random.randn(M)
nv = np.random.randn(N)
mv_cp = mv
nv_cp = nv
print(mv)
print(nv)
r = mv[:, None] * nv[None, :]
# mv = mv[:, None][:, [0] * N]
# nv = nv[None, :][[0] * M, :]
# r = mv * nv
r1 = mv_cp[:,None] @ np.transpose(nv_cp[:,None])
print(r)
print(r1)
assert np.allclose(r1, r)