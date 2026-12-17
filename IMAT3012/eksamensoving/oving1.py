# ----------------------------------------
#               Oppgave 1
# ----------------------------------------
# a)
# ----------- Under her er eksmepelene fra øvingen -----------
import numpy as np

# # Numpy linspace løsning
# a = -1
# b = 1
# numval = 1000
# x = np.linspace(a, b, numval)
# dx = (b - a) / numval
# y = x**2
# ans = np.sum(y) * dx
# print(f"Svaret med numpy linspace: {ans}")

# # Numpy arange løsning
# a = -1
# b = 1
# numval = 1000
# dx = (b - a) / numval
# x = np.arange(a, b, dx)
# y = x**2
# ans = np.sum(y) * dx
# print(f"Svaret med numpy arange: {ans}")


# --------- Dette er oppgaven som løses ---------
# # Numpy linspace løsning
# a = -10
# b = 10
# numval = 1000
# x = np.linspace(a, b, numval)
# dx = (b - a) / numval
# y = np.exp(1 - x**2)
# svar = np.sum(y) * dx
# # print(f"Svaret med numpy linspace: {svar}")

# # Numpy arange løsning
# a = -10
# b = 10
# numval = 1000
# dx = (b - a) / numval
# x = np.arange(a, b, dx)
# y = np.exp(1 - x**2)
# svar = np.sum(y) * dx
# # print(f"Svaret med numpy arange: {svar}")


# b)
# --------- Under her er eksmepelene fra øvingen ---------
# # --------- Med vanlig funksjonsdefinering ---------
# from scipy import integrate

# def f(x):
#     return x**2

# svar, feil = integrate.quad(f, -1, 1)

# # print(f"Svaret er: {svar}")
# # print(f"Feilen er: {feil}")

# # --------- Med lambda-funksjon ---------
# from scipy import integrate

# f = lambda x: x**2

# svar, feil = integrate.quad(f, -1, 1)

# # print(f"Svaret er: {svar}")
# # print(f"Feilen er: {feil}")


# # --------- Dette er oppgaven som løses ---------
# from scipy import integrate
# import math as m
# import numpy as np

# f = lambda x: m.exp(1 - x**2)

# svar, feil = integrate.quad(f, -10, 10)

# # print(f"Svaret er: {svar}")
# # print(f"Feilen er: {feil}")


# ----------------------------------------
#               Oppgave 2
# ----------------------------------------
# import numpy as np
# import numpy.linalg as linalg

# # x og y verdier
# x_vec = np.linspace(0, 1, 100)
# y_vec = np.linspace(0, 1, 100)

# # Matrix A
# A = np.array([[1, 2], [-4, 10]])

# xy_vec = np.array([x_vec, y_vec])

# # a) Lag funksjonsverdiene til funksjonen 
# f = A @ xy_vec

# # b) Finn inversmatrisen til A.
# A_inverse = linalg.inv(A)

# # c) Finn vektoren (x,y) slik at (1,2).
# vector = np.array([1, 2])
# solution = A_inverse @ vector

# # d) Finn determinanten og den transponerte av A.
# determinant_A = linalg.det(A)
# transpose_A = A.T
# print(transpose_A)


# ----------------------------------------
#               Oppgave 4
# ----------------------------------------
# import numpy as np
# import matplotlib.pyplot as plt

# xv = np.linspace(0, 2, 100)
# yv = np.linspace(0, 4, 200)

# x, y = np.meshgrid(xv, yv)
# f = np.exp(-x) * np.sin(y)

# fig = plt.figure(figsize=(15, 15))
# ax = fig.add_subplot(111, projection='3d')
# ax.plot_surface(x,y,f)
# plt.xlabel("x")
# plt.ylabel("y")
# plt.show() 


# ----------------------------------------
#               Oppgave 5
# ----------------------------------------
# import numpy as np

# xv = np.linspace(1, 2, 50)
# yv = np.linspace(2, 3, 100)

# x, y = np.meshgrid(xv, yv)

# f = np.exp(-2 * x) * np.cos(y)
# # print(f)
# # print(f.shape)

# dx = xv[1] - xv[0]
# dy = yv[1] - yv[0]

# fx = (f[:, 2:] - f[:, :-2]) / (2 * dx)
# fy = (f[1:, :] - f[:-1, :]) / dy


# ----------------------------------------
#               Oppgave 6
# ----------------------------------------
# #import matplotlib.pyplot as plt # Pakke brukt til plotting
# import numpy as np # Pakke brukt til numeriske beregninger
# import matplotlib.pyplot as plt

# # a) Lag 102 punkter i intervallet som starter 0 og 2pi.
# t = np.linspace(0, 2*np.pi, 102)

# # b) Lag x- og y-koordinaten til kurven gamma.
# gamma_1 = np.exp(t)
# gamma_2 = np.cos(2*t)

# plt.plot(gamma_1, gamma_2)
# plt.show()



# ----------------------------------------
#               Oppgave 8
# ----------------------------------------
# # d)
# import numpy as np
# print(np.cos(np.pi / 6))

# # e)
# print(1.5 * np.cos(2.3 * 1.5))
# print(2.3 * np.cos(2.3 * 1.5))


# ----------------------------------------
#               Oppgave 9
# ----------------------------------------
# import numpy as np
# import numpy.linalg as linalg

# # Vektorene u og v
# u = np.array([-3, 4, -4])
# v = np.array([-3, 1, 2])

# # Utregninger
# lengde_u = linalg.norm(u)
# lengde_v = linalg.norm(v)
# skalarprodukt = np.dot(u, v)
# kryssprodukt_u_v = np.cross(u, v)
# kryssprodukt_v_u = np.cross(v, u)
# para_areal = linalg.norm(kryssprodukt_u_v)

# # Printinger
# print(f"\nLengden på vektor u er: {lengde_u}")
# print(f"Lengden på vektor v er: {lengde_v}")
# print(f"Skalarproduktet er: {skalarprodukt}")
# print(f"Kryssproduktet u og v er: {kryssprodukt_u_v}")
# print(f"Kryssproduktet v og u er: {kryssprodukt_v_u}")
# print(f"Arealet av parallellogrammet utspent av v og u er: {para_areal}\n")



# ----------------------------------------
#               Oppgave 15
# ----------------------------------------
# a)
# import sympy as sp

# t = sp.symbols("t")

# x = sp.cos(t) * 3
# y = sp.sin(t) * 2

# velx = sp.diff(x, t)
# vely = sp.diff(y, t)

# print(velx, vely)

# b)
import sympy as sp

x = sp.symbols("x")

y = sp.sin(x)

area = sp.integrate(y, (x, 0, sp.pi))

print(area)