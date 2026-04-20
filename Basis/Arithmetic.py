import numpy as np
#
# A = np.array([[4, 1],
#               [2, 3]])
# v = np.array([1,2])
# c = A @ A @ A @ A @ A @ v
# print(c)
#
# print(2**5)
# print(5**5)

A1 = np.array(([1, 2],[-2, 1]))
A1IV = np.linalg.inv(A1)
print(A1IV)