import numpy as np
import matplotlib.pyplot as plt

M = np.array([[1.05,0.05]
                 ,[0.05,0.95]])

u0 = np.array([100,10])

print(f"Init : Rabbit: {u0[0]}, Fox: {u0[1]}")
print("-" * 40)

"""
 Get feature vals, vector of M
"""
lams, vecs = np.linalg.eig(M)

lam1, lam2 = lams[0], lams[1]
vec1, vec2 = vecs[:,0], vecs[:,1]
print(f"Feature vals vecs -> lam1 : {lam1}, lam2 : {lam2}, vec1 : {vec1}, vec2 : {vec2} ")

"""
  算出u0和vecs的系数关系 
"""
c = np.linalg.solve(vecs,u0)
c1, c2 = c[0], c[1]
print(f"Solve -> c1 : {c1}, c2 : {c2}")

print("[矩阵分析视角]")
print(f"跑道1 (Feature Vector1) :{vec1} -> 每年增长倍数(Feature Val1) : {lam1}")
print(f"跑道2 (Feature Vector2) :{vec2} -> 每年增长倍数(Feature Val2) : {lam2}")
print(f"系数分配: u0 包含{c1:.2f} 份 v1 和 {c2:.2f} 份 v2")

year = 20
history_human = [u0]
u_current = u0.copy()

for t in range(year):
    """
    每一年都使用矩阵运算
    """
    u_current = M.dot(u_current)
    history_human.append(u_current)

final_human = history_human[-1]

part1 =  c1 * (lam1  ** year) * vec1
part2 =  c2 * (lam2  ** year) * vec2

final_human_p = part1 + part2
print(f"使用矩阵迭代法 final_human:{final_human}")


































