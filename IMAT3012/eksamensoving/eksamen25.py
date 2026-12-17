# ----------------------------------------
#               Oppgave 5
# ----------------------------------------
import sympy as sp

x, y, z = sp.symbols("x, y, z")

f = 8 * sp.exp(x + y + z)

svar = sp.integrate(f, (z, 0, x + y), (y, 0, x), (x, 0, 2))
print(sp.simplify(svar))