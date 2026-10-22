# Full-nine spinor compression counterexample

## Result

The stronger pointwise-in-spinor majorization conjecture is false for general self-adjoint color operators. There are nine real-linearly independent self-adjoint Gaussian-integer matrices $D_i\in M_4(\mathbb C)$, an actual real Spin(9) Clifford representation, and a real unit spinor $v\in S_+$ such that

$$
2\lambda_1(B_v^*B_v)
-\lambda_1(A^2)-\lambda_2(A^2)>31,
\qquad
A=\sum_{i=1}^9\gamma_i\otimes D_i,
\quad B_v=(I-P_v)AR_v.
\tag{1}
$$

Thus the spectrum of $A^2$ with eight appended zeros does not majorize two copies of the spectrum of $B_v^*B_v$. A particular concave function witnessing failure is

$$
\varphi(s)=\min(s,7785):
\qquad
\frac12\operatorname{Tr}\varphi(A^2)
-\operatorname{Tr}\varphi(B_v^*B_v)>\frac{31}{2}.
\tag{2}
$$

The certificate below uses only exact integer arithmetic. Numerical optimization supplied the example but is not a premise of (1) or (2).

This does not disprove the original comparison with $M=L^*L$, which is the spinor average of $B_v^*B_v$. It does not disprove the pointwise logarithmic-determinant or logcosh comparison. Finally, these four-dimensional self-adjoint color matrices have not been identified with a BFSS adjoint tuple. In particular (1) is not an actual-adjoint counterexample.

This is independent seventy-first-batch algebra exploration, pending independent review. The exact unit `ENTRY.md` was reread in full. The seventieth-batch result is used only to identify the conjecture; no unchanged result was reaudited. The helper wrote only the temporary source of this note; the root copied the completed derivation into the unit. The original increasing-rank positive spectral question is not settled.

## Clifford convention

Let $E_0=I_8$. For $a=1,\ldots,7$, let $E_a$ be left multiplication by the imaginary octonion unit $e_a$ on the ordered real basis $1,e_1,\ldots,e_7$. Use the positively oriented triples

$$
(1,2,3),\ (1,4,5),\ (1,7,6),\ (2,4,6),\ (2,5,7),\ (3,4,7),\ (3,6,5).
\tag{3}
$$

Equivalently, $(E_a)_{a0}=1$, $(E_a)_{0a}=-1$, and $(E_a)_{cb}=\epsilon_{abc}$ on imaginary indices. Set

$$
\gamma_{a+1}=\begin{pmatrix}0&E_a\\E_a^{\mathsf T}&0\end{pmatrix}
\quad(0\le a\le7),\qquad
\gamma_9=\operatorname{diag}(I_8,-I_8).
\tag{4}
$$

These are real symmetric Clifford matrices. Take $v$ to be the first coordinate vector of $S_+$. The vectors $\gamma_i v$, $i\le8$, are a signed permutation of the standard basis of $S_-$, while $\gamma_9v=v$. Consequently the singular spectrum of $B_v$ is the spectrum of the matrix obtained by taking the first four and last thirty-two columns of $A$ and setting its first four rows to zero. The omitted signed permutation is unitary on its domain and does not affect $B_v^*B_v$.

## Integer color tuple

Each $D_i$ is specified by its four real diagonal entries and its six upper-triangular complex entries in the order $(01,02,03,12,13,23)$. The lower triangle is the conjugate transpose. The exact data appear in the certificate code below as `diagonal` and `upper`; an upper entry is recorded as its integer pair `(real, imaginary)`.

The tuple has real spatial rank nine. More specifically, take the nine real coordinates

$$
(D_{00},D_{11},D_{22},D_{33},
\operatorname{Re}D_{01},\operatorname{Re}D_{02},\operatorname{Re}D_{03},
\operatorname{Re}D_{12},\operatorname{Re}D_{13}).
\tag{5}
$$

The determinant of the nine-by-nine matrix having these coordinate rows for $D_1,\ldots,D_9$ is exactly $-995920832$, so this is genuinely a full-nine tuple in the chosen spatial decomposition.

## Exact spectral certificate

Let $H_A=A^2$ and $H_B=B_v^*B_v$, of sizes 64 and 36. The exact inertia computations give

| Hermitian matrix | Positive eigenvalue | Negative eigenvalue | Zero eigenvalue |
| --- | ---: | ---: | ---: |
| $8112I_{64}-H_A$ | 64 | 0 | 0 |
| $7785I_{64}-H_A$ | 63 | 1 | 0 |
| $H_B-7964I_{36}$ | 1 | 35 | 0 |

In particular,

$$
\lambda_1(H_A)<8112,\qquad
\lambda_2(H_A)<7785,\qquad
\lambda_1(H_B)>7964.
\tag{6}
$$

Equation (1) follows because $2(7964)-8112-7785=31$. The first two traces also obey the exact identity $\tfrac12\operatorname{Tr}H_A=\operatorname{Tr}H_B$. Only one eigenvalue of $H_A$ exceeds 7785, so

$$
\begin{aligned}
\frac12\operatorname{Tr}\min(H_A,7785)
-\operatorname{Tr}\min(H_B,7785)
&=\operatorname{Tr}(H_B-7785)_+
-\frac12\operatorname{Tr}(H_A-7785)_+\\
&>(7964-7785)-\frac12(8112-7785)
=\frac{31}{2}.
\end{aligned}
\tag{7}
$$

The following complete certificate requires only Python's arbitrary-precision integers. In its Hermitian Bareiss elimination, each division is asserted exact. No pivot is zero. The signs of the successive real pivot ratios are the signs in a congruent diagonal $LDL^*$ factorization, so their counts give the inertia. The printed signs are also recorded after the code.

```python
diagonal = [
    [5, 3, 1, -4], [-7, -20, 7, 0], [-6, 4, -4, -6],
    [-7, -9, -3, -5], [10, -1, -8, -18], [-1, 3, -3, -2],
    [3, 1, 1, 17], [-3, 12, -15, 1], [15, 14, 15, 14],
]
upper = [
    [(1,-3),(-2,7),(10,-7),(10,3),(-10,2),(-6,-5)],
    [(-6,-3),(2,-1),(-1,0),(3,-6),(-2,-2),(1,11)],
    [(-1,-3),(-3,11),(-4,-6),(-8,-9),(-7,-2),(-7,3)],
    [(-4,-12),(1,-10),(-4,1),(-3,5),(2,9),(-7,-1)],
    [(4,3),(7,-9),(0,-4),(9,-4),(-2,-2),(-5,8)],
    [(2,-2),(6,-7),(11,-1),(5,-11),(-1,-2),(11,4)],
    [(6,0),(0,-1),(2,4),(-10,-9),(11,-4),(-3,-4)],
    [(12,-6),(3,15),(1,-8),(-3,13),(2,-2),(2,3)],
    [(1,-1),(-2,1),(0,2),(0,0),(-1,2),(1,0)],
]

def zeros(n, m=None):
    return [[0] * (n if m is None else m) for _ in range(n)]

def trans(a):
    return [list(x) for x in zip(*a)]

def mul(a, b):
    bt = trans(b)
    return [[sum(x*y for x,y in zip(row,col)) for col in bt]
            for row in a]

def combine(a, b, sign=1):
    return [[x+sign*y for x,y in zip(ar,br)] for ar,br in zip(a,b)]

def shifted(a, c, sign=1):
    return [[sign*x + (c if i == j else 0)
             for j,x in enumerate(row)] for i,row in enumerate(a)]

epsilon = {}
triples = [(1,2,3),(1,4,5),(1,7,6),(2,4,6),
           (2,5,7),(3,4,7),(3,6,5)]
for a,b,c in triples:
    for i,j,k in [(a,b,c),(b,c,a),(c,a,b)]:
        epsilon[i,j,k] = 1
        epsilon[j,i,k] = -1
E = [[[int(i == j) for j in range(8)] for i in range(8)]]
for a in range(1,8):
    x = zeros(8)
    x[a][0], x[0][a] = 1, -1
    for b in range(1,8):
        for c in range(1,8):
            x[c][b] = epsilon.get((a,b,c),0)
    E.append(x)
gamma = []
for e in E:
    x = zeros(16)
    for i in range(8):
        for j in range(8):
            x[i][8+j] = e[i][j]
            x[8+j][i] = e[i][j]
    gamma.append(x)
gamma.append([[int(i == j)*(1 if i < 8 else -1)
               for j in range(16)] for i in range(16)])
for i in range(9):
    assert gamma[i] == trans(gamma[i])
    for j in range(9):
        anticom = combine(mul(gamma[i],gamma[j]),mul(gamma[j],gamma[i]))
        assert anticom == [[2*int(i == j)*int(a == b)
                            for b in range(16)] for a in range(16)]

dr, di = [], []
slots = [(0,1),(0,2),(0,3),(1,2),(1,3),(2,3)]
for diagonal_row, upper_row in zip(diagonal,upper):
    r, s = zeros(4), zeros(4)
    for j,x in enumerate(diagonal_row):
        r[j][j] = x
    for (i,j),(x,y) in zip(slots,upper_row):
        r[i][j] = r[j][i] = x
        s[i][j], s[j][i] = y, -y
    dr.append(r)
    di.append(s)
ar, ai = zeros(64), zeros(64)
for k in range(9):
    for a in range(16):
        for b in range(16):
            coefficient = gamma[k][a][b]
            if coefficient:
                for i in range(4):
                    for j in range(4):
                        ar[4*a+i][4*b+j] += coefficient*dr[k][i][j]
                        ai[4*a+i][4*b+j] += coefficient*di[k][i][j]
ha_r = combine(mul(ar,ar),mul(ai,ai),-1)
ha_i = combine(mul(ar,ai),mul(ai,ar))
columns = list(range(4))+list(range(32,64))
br = [[ar[i][j] if i >= 4 else 0 for j in columns] for i in range(64)]
bi = [[ai[i][j] if i >= 4 else 0 for j in columns] for i in range(64)]
hb_r = combine(mul(trans(br),br),mul(trans(bi),bi))
hb_i = combine(mul(trans(br),bi),mul(trans(bi),br),-1)
assert sum(ha_r[i][i] for i in range(64)) == 2*sum(hb_r[i][i] for i in range(36))

def inertia(real, imaginary):
    a, b = [row[:] for row in real], [row[:] for row in imaginary]
    n, previous, signs = len(a), 1, []
    for k in range(n):
        pivot = a[k][k]
        assert b[k][k] == 0 and pivot != 0
        signs.append('+' if pivot*previous > 0 else '-')
        for i in range(k+1,n):
            for j in range(i,n):
                product_r = a[i][k]*a[j][k]+b[i][k]*b[j][k]
                product_i = b[i][k]*a[j][k]-a[i][k]*b[j][k]
                numerator_r = pivot*a[i][j]-product_r
                numerator_i = pivot*b[i][j]-product_i
                assert numerator_r % previous == numerator_i % previous == 0
                a[i][j] = numerator_r//previous
                b[i][j] = numerator_i//previous
                a[j][i], b[j][i] = a[i][j], -b[i][j]
        previous = pivot
    return signs.count('+'), signs.count('-'), ''.join(signs)

neg_ha_i = [[-x for x in row] for row in ha_i]
certificates = [
    inertia(shifted(ha_r,8112,-1),neg_ha_i),
    inertia(shifted(ha_r,7785,-1),neg_ha_i),
    inertia(shifted(hb_r,-7964),hb_i),
]
assert [(p,n) for p,n,_ in certificates] == [(64,0),(63,1),(1,35)]
for certificate in certificates:
    print(certificate)

minor = [d+[entry[0] for entry in row[:5]] for d,row in zip(diagonal,upper)]
previous = 1
for k in range(8):
    pivot = minor[k][k]
    assert pivot != 0
    for i in range(k+1,9):
        for j in range(k+1,9):
            numerator = pivot*minor[i][j]-minor[i][k]*minor[k][j]
            assert numerator % previous == 0
            minor[i][j] = numerator//previous
    previous = pivot
assert minor[8][8] == -995920832
print('spatial minor determinant:', minor[8][8])
```

The respective pivot-sign strings are 64 plus signs; 28 plus signs, one minus sign, and 35 plus signs; and 35 minus signs followed by one plus sign. The certificate executes without floating-point arithmetic or numerical eigenvalue calls.

## Scope of the obstruction

The failed assertion is the full concave-function comparison for every fixed $v$. It would have been sufficient for averaging, but it is stronger than the original desired trace comparison with $M$. The counterexample forces any such majorization proof to use the spinor average in a substantive way, or to exploit an additional property of the actual adjoint representation.

For orientation only, exploratory eigenvalues for the displayed integer tuple are

$$
\lambda_1(H_A)\simeq8111.649042,
\quad \lambda_2(H_A)\simeq7784.256892,
\quad \lambda_1(H_B)\simeq7964.843446.
\tag{8}
$$

The sampled pointwise logcosh differences at $c=0.01,0.03,0.1,0.3,1$ were all negative. These samples prove no all-time sign. They are included only to prevent the majorization counterexample from being misreported as a logarithmic-determinant or logcosh counterexample.

## Actual-adjoint Pfaffian reduction

There is a structural difference in the BFSS adjoint problem. In a real trace-orthonormal color basis, its Hermitian color matrices can be written $D_i=iK_i$ with $K_i$ real skew symmetric. Since the gamma matrices are real symmetric,

$$
A=i\mathscr K,\qquad
\mathscr K=\sum_i\gamma_i\otimes K_i,
\qquad \mathscr K^{\mathsf T}=-\mathscr K.
\tag{9}
$$

Consequently $A$ has paired positive and negative eigenvalues. For every $u\ge0$,

$$
\boxed{\qquad
\frac12\log\det(I+uA^2)
=\log\det(I+\sqrt u\,\mathscr K).
\qquad}
\tag{10}
$$

The determinant on the right is positive, because a real skew matrix has imaginary-conjugate eigenvalue pairs. The real spinor maps also give $B_v=i\mathscr C_v$ with a real rectangular $\mathscr C_v$. The pointwise determinant conjecture is therefore exactly

$$
\det(I+t\mathscr K)
\le\det(I+t^2\mathscr C_v^{\mathsf T}\mathscr C_v),
\qquad t\ge0.
\tag{11}
$$

The coefficients of its two sides have explicit positive formulas:

$$
\begin{aligned}
\det(I+t\mathscr K)
&=\sum_{r\ge0}t^{2r}
  \sum_{|I|=2r}\operatorname{Pf}(\mathscr K_{I,I})^2,\\
\det(I+t^2\mathscr C_v^{\mathsf T}\mathscr C_v)
&=\sum_{r\ge0}t^{2r}
  \sum_{|I|=|J|=r}\det((\mathscr C_v)_{I,J})^2.
\end{aligned}
\tag{12}
$$

The first is the principal-minor expansion and the skew determinant–Pfaffian identity; the second is Cauchy–Binet. Formula (12) gives an actual-adjoint algebraic route: a coefficientwise comparison of these sums would prove (11), hence the desired logcosh comparison by its positive determinant product. No such comparison is proved here. In particular pairing of the eigenvalues alone is insufficient to infer every partial-sum inequality for a rectangular compression.

The counterexample above relies on a nonpaired top spectrum, so its first-partial-sum mechanism cannot transfer directly to (9): there $\lambda_1(A^2)=\lambda_2(A^2)$ and $\lambda_1(B_v^*B_v)\le\lambda_1(A^2)$ by compression. Higher partial sums and the determinant comparison remain genuinely open in this note.

## Seventy-second-batch continuation

The [actual-adjoint extension](core-skew-pressure-comparison.md) now gives an exact full-nine SU(5) pointwise concave-majorization counterexample with capped-function defect greater than 264. It also proves realification and adjoint spectator-amplification reductions. Thus actual-adjoint structure does not rescue the stronger pointwise concave proposal; logarithmic-determinant, logcosh and averaged-M comparisons are still distinct open questions.
