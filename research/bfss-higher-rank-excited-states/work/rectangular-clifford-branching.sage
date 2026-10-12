from sage.all import WeylCharacterRing, QQ

R = WeylCharacterRing("B4", style="coroots")
F = R(2,0,0,0) + R(0,0,1,0) + R(1,0,0,1)
k = QQ(5)

def orth(weight):
    return tuple(weight.to_vector())

C = F * R(0,0,0,2*k)
rows = sorted((orth(w), m) for w,m in C.monomial_coefficients().items())
print("Number of distinct ordinary constituents:", len(rows))
print("Offset from (k,k,k,k) | multiplicity")
for weight,multiplicity in rows:
    print(tuple(x-k for x in weight), "|", multiplicity)
print("Dimension identity:", C.degree() == 256*R(0,0,0,2*k).degree())

endpoint = R(2,0,0,2*k)
print("Endpoint inverse-neighbor count:", len((F*endpoint).monomial_coefficients()))
print("Endpoint inverse neighbors as offsets from k:")
for w,m in sorted((orth(w),m) for w,m in (F*endpoint).monomial_coefficients().items()):
    print(tuple(x-k for x in w), "|", m)
