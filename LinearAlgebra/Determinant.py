import numpy as np
import matplotlib.pyplot as plt
"""
行列式
"""

# 01) 把矩阵 A 的两列当成两个向量 u, v：
#     A = [u  v]，其中 u = A e1, v = A e2
def column_vectors(A: np.ndarray):
    # 02) u 是第一列，v 是第二列
    u = A[:, 0]
    v = A[:, 1]
    return u, v

# 03) 画箭头 + 平行四边形，并展示 det 的“有向面积”含义
def show_columns(A: np.ndarray, title: str) -> None:
    print(f"Input:{A}")
    # 04) 取列向量 u, v
    u, v = column_vectors(A)

    # 05) det(A) 是“有向面积”：正负表示是否翻转（方向）
    detA = float(np.linalg.det(A))

    # 06) 平行四边形四个顶点：0, u, u+v, v
    O = np.array([0.0, 0.0])
    P1 = u
    print(f"P1 {P1}")
    P2 = u + v
    print(f"P2 {P2}")
    P3 = v
    print(f"P3 {P3}")
    poly = np.vstack([O, P1, P2, P3, O])  # 07) 闭合，方便画线

    # 08) 建立画布
    plt.figure()

    # 09) 画基向量 e1,e2（用来对比“单位边”变成了什么）
    e1 = np.array([1.0, 0.0])
    e2 = np.array([0.0, 1.0])
    plt.quiver(0, 0, e1[0], e1[1], angles='xy', scale_units='xy', scale=1, label='e1')
    plt.quiver(0, 0, e2[0], e2[1], angles='xy', scale_units='xy', scale=1, label='e2')

    # 10) 画变换后的两条边：u = A e1, v = A e2（也就是 A 的两列）
    plt.quiver(0, 0, u[0], u[1], angles='xy', scale_units='xy', scale=1, label='u = A e1')
    plt.quiver(0, 0, v[0], v[1], angles='xy', scale_units='xy', scale=1, label='v = A e2')

    # 11) 画平行四边形边界：0 -> u -> u+v -> v -> 0
    plt.plot(poly[:, 0], poly[:, 1], label='parallelogram span(u,v)')

    # 12) 坐标轴
    plt.axhline(0)
    plt.axvline(0)

    # 13) 等比例显示，避免误导
    plt.gca().set_aspect("equal", adjustable="box")

    # 14) 标题：det 就是这个平行四边形的“有向面积”
    plt.title(f"{title}\n det(A)={detA:.6f} (signed area of parallelogram)")

    plt.xlabel("x")
    plt.ylabel("y")
    plt.legend()
    plt.show()

    # 15) 控制台打印关键量，便于对照
    print("\n" + "=" * 70)
    print(title)
    print("A =\n", A)
    print("u (1st col) =", u)
    print("v (2nd col) =", v)
    print("det(A)     =", detA)
    if abs(detA) < 1e-12:
        print("Interpretation: u and v are (almost) collinear -> area ~ 0 -> 'flattened'")

# ====== 例子：正常、翻转、压扁、几乎压扁 ======

A1 = np.array([[2.0, 0.5],
               [0.2, 1.5]])          # det = 2.9

A2 = np.array([[1.0, 0.0],
               [0.0, -1.0]])         # det = -1 (flip)

A3 = np.array([[1.0, 2.0],
               [2.0, 4.0]])          # det = 0 (collinear columns)

A4 = np.array([[1.0, 2.0],
               [2.0, 4.0001]])       # det ~ 0 (nearly collinear)

show_columns(A1, "Case 1: regular (u,v form a fat parallelogram)")
# show_columns(A2, "Case 2: reflection (signed area negative)")
# show_columns(A3, "Case 3: singular (u and v collinear -> area 0)")
# show_columns(A4, "Case 4: near-singular (u and v nearly collinear -> tiny area)")
