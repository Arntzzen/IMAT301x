# ----------------------------------------
#               Oppgave 1
# ----------------------------------------
# # a)
# import random as rnd

# rnd.seed(0)
# numSim = 1000000
# numHit = 0

# xmin = -2
# xmax = 4
# ymin = -2
# ymax = 2

# for i in range(numSim):
#     x = rnd.random() * (xmax - xmin) + xmin
#     y = rnd.random() * (ymax - ymin) + ymin
#     f1 = x**2 + y**2
#     f2 = (x - 2)**2 + y**2
#     if f1 <= 4 and f2 <= 4:
#         numHit += 1

# area = (xmax - xmin) * (ymax - ymin)
# svarA = area * (numHit / numSim)

# print(f"svar A: {svarA}")

# # b)
# import random as rnd

# rnd.seed(0)

# numSim = 1000000
# sumHit = 0

# xmin, xmax = -2, 2
# ymin, ymax = -2, 2

# for i in range(numSim):
#     x = rnd.random() * (xmax - xmin) + xmin
#     y = rnd.random() * (ymax - ymin) + ymin
#     z1 = x**2 + y**2
#     z2 = x**2 + y**2 + 2
#     if z1 <= 4 and z2 <= 6:
#         sumHit += x**2 + y**2 + 2

# area = (xmax - xmin) * (ymax - ymin)
# svarB = area * (sumHit / numSim)
# print(f"svar B: {svarB}")


# ----------------------------------------
#               Oppgave 2
# ----------------------------------------
# # a)
# import numpy as np

# xmin = -2
# xmax = 2
# ymin = -1
# ymax = 1

# numVal = 1000

# dx = (xmax - xmin) / numVal
# dy = (ymax - ymin) / numVal
# dA = dx * dy

# xv = np.linspace(xmin, xmax, numVal, endpoint=False)
# yv = np.linspace(ymin, ymax, numVal, endpoint=False)

# x, y = np.meshgrid(xv, yv)

# svarA = np.sum(np.exp(x**2 + y**2)) * dA
# print(svarA)

# # b)
# import numpy as np

# xmin = -1
# xmax = 1
# ymin = -1
# ymax = 1

# numVal = 1000

# dx = (xmax - xmin) / numVal
# dy = (ymax - ymin) / numVal
# dA = dx * dy

# xv = np.linspace(xmin, xmax, numVal, endpoint=False)
# yv = np.linspace(ymin, ymax, numVal, endpoint=False)

# x, y = np.meshgrid(xv, yv)

# px = x[x*x + y*y < 1]
# py = y[x*x + y*y < 1]

# svarB = np.sum(np.sin(px**2 + py)) * dA
# print(svarB)


# ----------------------------------------
#               Oppgave 3
# ----------------------------------------
# # a)
# from scipy.integrate import dblquad

# xmin = 2
# xmax = 3
# ymin = 0
# ymax = 1

# f = lambda x, y: x * y**2

# dx = xmax - xmin
# dy = ymax - ymin

# Ia = dblquad(f, ymin, ymax, xmin, xmax)[0]
# print(abs(Ia - dblquad(lambda x, y : x*y*y, 0, 1, 2, 3)[0])<0.001)

# # b)
# from scipy.integrate import dblquad
# from math import sin

# a = -1
# b = 1
# c = 0
# d = 1

# f = lambda y, x: sin(x**4 + 2 * y**2)

# Ib = dblquad(f, a, b, c, d)[0]

# # c)
# from scipy.integrate import dblquad

# a = 0
# c = 0
# d = 1

# f = lambda x, y: x * y**2

# Ic = dblquad(f, 0, 1, lambda y: 0, lambda y: y)[0]

# # d)
# from scipy.integrate import dblquad
# from math import sin

# g = lambda y, x: sin(x**4 + 2 * y**2)

# Id = dblquad(g, 0, 1, lambda x: 0, lambda x: 1 - x)


# ----------------------------------------
#               Oppgave 10
# ----------------------------------------
# a)
# import sympy as sp

# r, theta, a = sp.symbols("r, theta, a")

# f = r**4 * (sp.cos(theta))**2 * sp.sin(theta)

# svar = sp.integrate(f, (r, 0, a), (theta, sp.pi, 2*sp.pi))
# print(svar)

# x, y, a = sp.symbols("x, y, a")

# g = x**2 * y

# svar2 = sp.integrate(g, (y, -sp.sqrt(a**2 - x**2), 0), (x, -a, a))
# print(f"svar2: {svar2}")

# b)
# import sympy as sp

# x, y, a = sp.symbols("x, y, a", positive=True)

# f = x + a

# svar = sp.integrate(f, (y, -sp.sqrt(a**2 - x**2), sp.sqrt(a**2 - x**2)), (x, -a, a))
# print(svar)


# ----------------------------------------
#               Oppgave 11
# ----------------------------------------
# import matplotlib.pyplot as plt
# import numpy as np

# x = np.linspace(-1, 4, 20)
# y = np.linspace(-1,4, 20)
# x,y = np.meshgrid(x,y)
# f = 6 - x - y
# plt.axes(projection="3d").plot_surface(x,y,f)
# plt.show()


# ----------------------------------------
#               Oppgave 13
# ----------------------------------------
# b)
# import sympy as sp

# x, y = sp.symbols("x, y")

# f = x * y**2

# area = 40.5

# svar = sp.integrate(f, (x, y/2, 3), (y, 0, 6))
# print(svar / area)


# ----------------------------------------
#               Oppgave 14
# ----------------------------------------
# import sympy as sp

# r, theta = sp.symbols("r, theta")

# f = r**3

# a = sp.integrate(f, (r, 0, 2*sp.sin(theta)), (theta, 0, sp.pi/4))
# b = sp.integrate(f, (r, 0, 2*sp.cos(theta)), (theta, sp.pi/4, sp.pi/2))

# svar = a + b
# print(a)
# print(b)
# print(svar)


# ----------------------------------------
#               Oppgave 16
# ----------------------------------------
# a)
# import sympy as sp

# x, y = sp.symbols("x, y")

# f = y**2

# svar = sp.integrate(f, (x, -sp.sqrt(9 - y**2), sp.sqrt(9 - y**2)), (y, -3, 3))
# print(svar)


# ----------------------------------------
#               Oppgave 17
# ----------------------------------------
# from matplotlib import pyplot as plt
# import numpy as np
# import sympy as sp

# pts = np.array([[0,0],[0,1],[1,0],[1,1],[2,0],[2,1],[3,0],[3,1]])
# triangles = np.array([[0,1,2], [1,2,3], [2,3,4], [3,4,5], [4,5,6], [5,6,7]])

# # plt.triplot(pts[:,0], pts[:,1], triangles)
# # plt.scatter(pts[:,0], pts[:,1])
# # plt.show()

# p = pts[3]
# q = pts[4]
# r = pts[5]
# print(p)
# print(q)
# print(r)

# u = q - p
# v = r - p
# print(u)
# print(v)
# A = np.column_stack((u, v))

# determ = sp.det(sp.Matrix(A))
# dA = abs(determ) / 2
# print(dA)

# avg = 1/3 * (p+q+r)
# x, y = sp.symbols("x, y")

# f = avg[0]**2 * avg[1]
# svar = f * dA
# print(svar)

# import numpy as np
# from matplotlib import pyplot as plt

# pts = np.array([[0,0],[0,1],[1,0],[1,1],[2,0],[2,1],[3,0],[3,1]])
# triangles = np.array([[0,1,2], [1,2,3], [2,3,4], [3,4,5], [4,5,6], [5,6,7]])

# p = pts[triangles[:,0]]
# q = pts[triangles[:,1]]
# r = pts[triangles[:,2]]
# n = len(p)

# avg = 1/3 * (p + q + r)
# x = avg[:,0]
# y = avg[:,1]
# f = x**2*y

# u = q - p
# v = r - p

# Muv = np.column_stack((u,v)).reshape(n,2,2)
# dA = np.abs(1/2*np.linalg.det(Muv))

# svar = np.sum(dA*f)
# print(svar)


