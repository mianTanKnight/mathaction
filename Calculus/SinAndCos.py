import numpy as np
import matplotlib.pyplot as plt

import numpy as np
import matplotlib.pyplot as plt


def visualize_mapping_logic(angle_deg, r=1.0):
    theta = np.radians(angle_deg)
    x = r * np.cos(theta)
    y = r * np.sin(theta)

    fig, ax = plt.subplots(figsize=(10, 8))

    ax.axhline(0, color='black', linewidth=1)
    ax.axvline(0, color='black', linewidth=1)
    circle_angles = np.linspace(0, 2 * np.pi, 100)
    ax.plot(r * np.cos(circle_angles), r * np.sin(circle_angles),
            color='gray', linestyle='--', alpha=0.5, label=f'Circle (r={r})')

    # 4. 绘制核心：直角三角形（映射的本体）
    # 斜边 (r)
    ax.quiver(0, 0, x, y, angles='xy', scale_units='xy', scale=1,
              color='red', label='Radius (r) - The Hypotenuse')

    # x轴上的投影 (影子)
    ax.plot([0, x], [0, 0], color='green', linewidth=4, label='x = r * cos(θ)')
    # y轴上的投影 (影子)
    ax.plot([x, x], [0, y], color='blue', linewidth=2, linestyle=':', label='y = r * sin(θ)')

    # 5. 标注角度
    arc_theta = np.linspace(0, theta, 20)
    ax.plot(0.2 * np.cos(arc_theta), 0.2 * np.sin(arc_theta), color='orange')
    ax.text(0.25, 0.1, f'θ={angle_deg}°', fontsize=12, color='orange')

    # 6. 核心逻辑展示：为什么 x = r * cos(θ)?
    # 我们直接在图上写出计算过程
    text_info = (
        f"Point Creation Logic:\n"
        f"-------------------\n"
        f"Input Radius (r) = {r}\n"
        f"Input Angle (θ)  = {angle_deg}°\n\n"
        f"Cos({angle_deg}°) ratio = {np.cos(theta):.4f}\n"
        f"Result x = r * cos(θ) = {r} * {np.cos(theta):.4f} = {x:.4f}\n\n"
        f"Sin({angle_deg}°) ratio = {np.sin(theta):.4f}\n"
        f"Result y = r * sin(theta) = {r} * {np.sin(theta):.4f} = {y:.4f}"
    )
    plt.text(1.2, 0.5, text_info, transform=ax.transAxes, fontsize=12,
             verticalalignment='center', bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.5))

    # 7. 细节修饰
    ax.set_aspect('equal')
    ax.set_xlim(-r * 1.1, r * 1.1)
    ax.set_ylim(-r * 1.1, r * 1.1)
    ax.set_xlabel('X - Horizontal Dimension')
    ax.set_ylabel('Y - Vertical Dimension')
    ax.legend(loc='upper left')
    plt.grid(True, alpha=0.3)
    plt.title("How the point (x,y) is 'created' by r and θ")

    plt.show()


visualize_mapping_logic(angle_deg=60, r=1.0)
