# Aşağıdakı düsturladan 10-unu seçib, lambda ile funksiyaya cevirin

from functools import reduce
g = 10

# F = m * a
f = lambda m, a: m * a

# a = dv / dt
a = lambda dv,  dt: dv / dt

# Rz = R1 + R2 + ...
rs = list(map(int, input("Enter all the R values that we have: ").split()))
rZ = reduce(lambda r1, r2: r1 + r2, rs)
print(rZ)

# s = a * t ^ 2 / 2
s = lambda a, t: a * t ** 2 / 2

# Ep = m * g * h
ep = lambda m, h: m * g * h

# v = ds / dt
v = lambda ds, dt: ds / dt

# W = F * s
w = lambda f, s: f * s

# T = 1 / f
t = lambda f: 1 / f

# Ek = m * v ^ 2 / 2
ek = lambda m, v: m * v ** 2 / 2

# p = Fn / S
p = lambda fn, s: fn / s

# vsr = stotal / ttotal
vSr = lambda sTot, tTot: sTot / tTot

# dEw = W + Q
dEw = lambda w, q: w + q

# ro = m / V
ro = lambda m, v: m / v

# U = W / q
u = lambda w, q: w / q

# I = q / t
i = lambda q, t: q / t

# W = U * I * t
wBig = lambda u, i, t: u * i * t