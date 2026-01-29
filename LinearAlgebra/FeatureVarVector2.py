import numpy as np
import matplotlib.pyplot as plt


def plot_vector(v, color, label):
    plt.quiver(0, 0, v[0], v[1], angles='xy', scale_units='xy', scale=1, color=color, label=label)


A = np.array([[0, -1], [1, 0]])

eigvals, eigvecs = np.linalg.eig(A)
print(f"Matrix A:\n", A)
print(f"Eigenvals:\n", eigvals)
print(f"Eigenvectors:\n", eigvecs)

eigv1 = eigvals[0]
eigvec1 = eigvecs[:, 0]

print(f"First eigenval:\n", eigv1)
print(f"First eigenvector:\n", eigvec1)

"""
 A是矩阵规则
 eigvec1 是 A的第一个特征矩阵
 A @ eigvec1 表示什么? 
"""
Av = A @ eigvec1
print(f"A @ eigvec1:\n", Av)
lambda_v = eigv1 * eigvec1
print(f"lambda_v @ eigvec1:\n", lambda_v)
print(f"equal ? {np.allclose(Av, lambda_v)}")

plt.figure(figsize=(6, 6))

x = np.array([1, 0])
Ax = A @ x
plot_vector(x, color='blue', label="x [No eigenvector]")
plot_vector(Ax, color='lightblue', label=" A @ x [Direction changed]")

plot_vector(eigvec1, color='red', label="Eigenvector 1")
plot_vector(Av, color='darkred', label="A @ x (Same direction)")

plt.xlim(-4,4)
plt.ylim(-4,4)
plt.grid()
plt.legend()
plt.title(f"Eigenvector: Direction stays same, Length scales by {eigv1:.2f}")
plt.show()

