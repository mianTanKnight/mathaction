import numpy as np
import matplotlib.pyplot as plt

"""
 复合变换
"""


def rotation(theta_deg: float) -> np.ndarray:
    """
     逆时针旋转 n Deg
    """
    t = np.deg2rad(theta_deg)
    return np.array(([np.cos(t), -np.sin(t)],
                     [np.sin(t), np.cos(t)]), dtype=float)


def shear(k: float) -> np.ndarray:
    """
    沿着x轴上扯 k
    """
    return np.array(([1.0, k],
                     [0.0, 1.0]), dtype=float)


def make_grid(extent=1.0, n_lines=9, samples=200):
    # 09  lines 用来存每一条线（一条线是一堆点）
    lines = []
    ps = np.linspace(-extent, extent, samples)
    for c in np.linspace(-extent, extent, n_lines):
        ds =  np.full_like(ps,c)
        lines.append(np.vstack([ds,ps]))
        lines.append(np.vstack([ps,ds]))
    return lines

def apply(M: np.ndarray, lines):
    return [M @ c for c in lines]

def plot(lines: list, title: str):
    plt.figure()
    for pts in lines:
        plt.plot(pts[0], pts[1])

    plt.axhline(0)
    plt.axvline(1)

    plt.gca().set_aspect("equal", adjustable="box")

    plt.title(title)
    plt.xlabel("x")
    plt.ylabel("y")
    plt.show()

ls: list = make_grid()

plot(ls,"Base")

R = rotation(30)
rls = apply(R,ls)
plot(rls,"Rotation")

S = shear(2)
sls = apply(S,ls)
plot(sls,"Shear")


SR = apply(S,apply(R,ls))
plot(SR,"SR")


V_SR_ = S @ R
vsrs = apply(V_SR_,ls)
plot(vsrs,"VSR")


V_RS_ = R @ S
vrss = apply(V_RS_,ls)
plot(vrss,"VRS")