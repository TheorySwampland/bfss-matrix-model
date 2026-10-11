# Finite superspin filter for the ordinary seed

Status: exact finite representation calculation and algebraic interpolation, pending review. Operator-domain and nonvanishing questions for a specific trial are separate from this calculation.

## Result

Fix the ordinary Spin(9) type \(\lambda=(8,8,8,0)\), in orthonormal highest-weight coordinates. Its possible positive-energy superspins are contained in

\[
V_\lambda\otimes F_1,\qquad
F_1=V_{(2,0,0,0)}\oplus V_{(1,1,1,0)}
\oplus V_{(3/2,1/2,1/2,1/2)}=44\oplus84\oplus128.
\]

There are 31 distinct candidate superspins, with total multiplicity 36. Their third coordinates are exactly

\[
\{6,13/2,7,15/2,8,17/2,9\}.
\]

The quadratic Casimir has 30 distinct eigenvalues. Its only collision is

\[
\kappa=(8,8,8,2),\ (9,8,7,0),\qquad C_2=318.
\]

A quartic central element separates this pair and, in the normalization below, already has 31 distinct eigenvalues. No central element of degree six or eight is needed to distinguish the candidate superspin types. A central projector cannot distinguish repeated copies of the same type.

The particularly useful support filter is

\[
\boxed{P_7(C_2)=(C_2-265)(C_2-278)(C_2-288)(C_2-309).}
\tag{1}
\]

It kills exactly the four candidate types with \(\kappa_3<7\), and is nonzero on every candidate with \(\kappa_3\ge7\). It is a support filter, not an idempotent projector. It can still annihilate a particular trial if that trial has no component in the retained superspins.

## Exact spectrum

Use

\[
\rho=(7/2,5/2,3/2,1/2),\qquad
c_2(\kappa)=\sum_{i=1}^4\kappa_i(\kappa_i+9-2i),
\]

and define the quartic central element by its Harish–Chandra polynomial

\[
c_4(\kappa)=\sum_{i=1}^4[(\kappa_i+\rho_i)^4-\rho_i^4].
\tag{2}
\]

Thus \(C_4\) below means this specific central normalization; a naive ordered fourth power of the generators need not have eigenvalue (2).

The three multiplicity columns record the separate tensor products with 44, 84, and 128. This row order is also used by the interpolation certificate below.

| \(\kappa\) | \(m_{44}\) | \(m_{84}\) | \(m_{128}\) | \(c_2\) | \(c_4\) |
| --- | ---: | ---: | ---: | ---: | ---: |
| \((7,7,7,0)\) | 0 | 1 | 0 | 252 | 25326 |
| \((15/2,15/2,13/2,1/2)\) | 0 | 0 | 1 | 265 | 114175/4 |
| \((15/2,15/2,15/2,1/2)\) | 0 | 0 | 1 | 282 | 124035/4 |
| \((15/2,15/2,15/2,3/2)\) | 0 | 0 | 1 | 285 | 124095/4 |
| \((8,7,7,1)\) | 0 | 1 | 0 | 276 | 30666 |
| \((8,8,6,0)\) | 1 | 0 | 0 | 278 | 32615 |
| \((8,8,7,0)\) | 0 | 1 | 0 | 294 | 34671 |
| \((8,8,7,1)\) | 1 | 1 | 0 | 296 | 34676 |
| \((8,8,8,0)\) | 1 | 1 | 0 | 312 | 37596 |
| \((8,8,8,1)\) | 0 | 1 | 0 | 314 | 37601 |
| \((8,8,8,2)\) | 1 | 0 | 0 | 318 | 37635 |
| \((17/2,15/2,13/2,1/2)\) | 0 | 0 | 1 | 288 | 138555/4 |
| \((17/2,15/2,15/2,1/2)\) | 0 | 0 | 2 | 305 | 148415/4 |
| \((17/2,15/2,15/2,3/2)\) | 0 | 0 | 1 | 308 | 148475/4 |
| \((17/2,17/2,13/2,1/2)\) | 0 | 0 | 1 | 309 | 157119/4 |
| \((17/2,17/2,15/2,1/2)\) | 0 | 0 | 2 | 326 | 166979/4 |
| \((17/2,17/2,15/2,3/2)\) | 0 | 0 | 1 | 329 | 167039/4 |
| \((17/2,17/2,17/2,1/2)\) | 0 | 0 | 1 | 345 | 180735/4 |
| \((17/2,17/2,17/2,3/2)\) | 0 | 0 | 1 | 348 | 180795/4 |
| \((9,7,7,0)\) | 0 | 1 | 0 | 298 | 37585 |
| \((9,8,7,0)\) | 1 | 0 | 0 | 318 | 41595 |
| \((9,8,7,1)\) | 0 | 1 | 0 | 320 | 41600 |
| \((9,8,8,0)\) | 0 | 1 | 0 | 336 | 44520 |
| \((9,8,8,1)\) | 1 | 1 | 0 | 338 | 44525 |
| \((9,9,7,0)\) | 0 | 1 | 0 | 340 | 46930 |
| \((9,9,8,1)\) | 0 | 1 | 0 | 360 | 49860 |
| \((9,9,9,0)\) | 0 | 1 | 0 | 378 | 53865 |
| \((19/2,15/2,15/2,1/2)\) | 0 | 0 | 1 | 330 | 179715/4 |
| \((19/2,17/2,15/2,1/2)\) | 0 | 0 | 1 | 351 | 198279/4 |
| \((19/2,17/2,17/2,1/2)\) | 0 | 0 | 1 | 370 | 212035/4 |
| \((10,8,8,0)\) | 1 | 0 | 0 | 362 | 53321 |

The character dimension is

\[
61\,072\,935\cdot256=15\,634\,671\,360,
\]

and equals the sum of the dimensions of the rows with their displayed multiplicities.

The computation uses exact rational arithmetic and the Brauer–Klimyk tensor-product algorithm in [Sage's Weyl character ring](https://doc.sagemath.org/html/en/reference/combinat/sage/combinat/root_system/weyl_characters.html). A short reproduction, to be run with Sage's Python, is:

```python
from sage.all import QQ, WeylCharacterRing

B = WeylCharacterRing("B4")  # Orthonormal coordinates, not Dynkin labels.
lam = B(8, 8, 8, 0)
factors = [B(2, 0, 0, 0), B(1, 1, 1, 0),
           B(QQ(3)/2, QQ(1)/2, QQ(1)/2, QQ(1)/2)]
terms = [(lam * f).monomial_coefficients() for f in factors]
weights = set().union(*(set(t) for t in terms))
rho = [QQ(i)/2 for i in (7, 5, 3, 1)]
for w in sorted(weights, key=lambda w: tuple(w.to_vector())):
    kappa = tuple(w.to_vector())
    casimir = [sum((kappa[i] + rho[i])**j - rho[i]**j
                   for i in range(4)) for j in (2, 4)]
    print(kappa, [int(t.get(w, 0)) for t in terms], casimir)
```

Equivalently, take each weight \(\nu\) of a small factor, move \(\lambda+\nu+\rho\) into the dominant chamber by signed permutation, discard wall points, subtract \(\rho\), and sum with the signed Weyl multiplicity. This finite procedure independently specifies the exact calculation without constructing the 15-billion-dimensional tensor product.

## Idempotent projector

Let \(\mathcal C\) be the set of 30 distinct quadratic eigenvalues in the table, and define

\[
E_c(x)=\prod_{b\in\mathcal C\setminus\{c\}}\frac{x-b}{c-b}.
\tag{3}
\]

For every noncollision type, \(E_{c_2(\kappa)}(C_2)\) is its exact central projector on the finite candidate support. It has degree 29. The two collision projectors are

\[
\begin{aligned}
P_{(8,8,8,2)}&=E_{318}(C_2)\frac{41595-C_4}{3960},\\
P_{(9,8,7,0)}&=E_{318}(C_2)\frac{C_4-37635}{3960}.
\end{aligned}
\tag{4}
\]

Alternatively, Lagrange interpolation in \(C_4\) alone gives every individual projector with degree 30. The set of degree-two and degree-four central invariants suffices for all projections; no stronger central signature is required.

The projector onto \(\kappa_3\ge7\) is

\[
\Pi_{\ge7}=1-E_{265}(C_2)-E_{278}(C_2)-E_{288}(C_2)-E_{309}(C_2).
\tag{5}
\]

The exact projector onto \(\kappa_3\ge8\) is the sum of the noncollision projectors for the retained rows, together with \(P_{(8,8,8,2)}\). It cannot be a polynomial in \(C_2\) alone, since it must separate the two types with eigenvalue 318. Finally,

\[
P_{(9,9,9,0)}=E_{378}(C_2)
\]

isolates the unique candidate with \(\kappa_3\ge9\), using degree 29.

For the two grouped projectors, exact bivariate interpolation reduces the formal central weight. Assign \(\operatorname{wt}x=1\), \(\operatorname{wt}z=2\), with \(x=C_2,z=4C_4\). Both group indicators \(\kappa_3\ge7\) and \(\kappa_3\ge8\) have minimal weighted polynomial degree ten. The 30 monomials of weight at most nine evaluate with rank 30 on the full table, whereas appending either indicator raises the rank to 31; these ranks already hold modulo 101. At weight ten, the following 31 monomials give an invertible evaluation matrix B:

\[
M=(1,x,\ldots,x^{10};\ z,xz,\ldots,x^8z;\ z^2,xz^2,\ldots,x^6z^2;\ z^3,xz^3,x^2z^3,x^3z^3).
\]

The determinant satisfies \(\det B\equiv15\pmod{101}\). If \(v_a\) is the column of the indicator \(1_{\kappa_3\ge a}\), in table order, then \(M B^{-1}v_a\) is the exact grouped idempotent. The quadratic-only projector (5) has minimal degree 29: its leading coefficient is nonzero, with reduction 100 modulo 101.

## Low-degree support filter

If an idempotent is unnecessary, (1) is substantially shorter than (5). It has the least possible degree among nonzero univariate quadratic-Casimir filters vanishing on all four excluded types, since their quadratic eigenvalues are distinct.

There is also a smaller bivariate filter in the formal weighting \(\operatorname{wt}x=1\), \(\operatorname{wt}y=2\), with \(x=C_2,y=C_4\):

\[
\begin{aligned}
f_7(x,y)={}&-3469x^3+2994958x^2+104xy\\
&-871047823x+104y+84273902370.
\end{aligned}
\tag{6}
\]

It vanishes exactly on the four unwanted rows and on no retained row. Its weighted degree is three; the evaluation matrix on the unwanted rows has no nonzero kernel at weighted degree at most two. This algebraic weighting counts central degrees only and does not assert the power of H needed to clear the particular differential realization of \(C_4\).

For \(\kappa_3\ge8\), an exact filter of minimal weighted degree eight has a compact rational interpolation certificate. Put \(x=C_2,z=4C_4\), and list the 20 monomials of weighted degree at most seven in this order:

\[
M_7=(1,x,\ldots,x^7;\ z,xz,\ldots,x^5z;\ z^2,xz^2,x^2z^2,x^3z^2;\ z^3,xz^3).
\]

Let A evaluate this row of monomials on the 20 excluded table rows \(\kappa_3<8\), in their displayed order. Let b be their values of \(x^8\). Then

\[
f_8(x,z)=x^8-M_7(x,z)A^{-1}b
\tag{7}
\]

vanishes on every excluded row and is nonzero on each of the eleven retained rows. The following small exact modular certificate avoids displaying large rational coefficients:

\[
\det A\equiv5\pmod{101},
\]

\[
A^{-1}b\equiv(18,69,90,90,23,54,34,13,81,81,14,30,62,20,21,17,66,87,99,1)^t\pmod{101},
\]

and the residuals of (7) on the retained rows, again in table order, are

\[
(16,31,52,50,63,18,87,11,81,57,37)\pmod{101}.
\]

Every residual is nonzero. Invertibility of A also proves that no nonzero filter of weighted degree at most seven can vanish on all excluded rows. Equation (7), together with the table, defines the exact rational polynomial without a numerical fit.

The [certificate script](superspin-projector-certificate.py), using the [exact spectrum](superspin-8880-spectrum.json), verifies these modular determinants, all stated nonzero residuals, the group-projector rank obstructions, and both explicit filters for \(\kappa_3\ge7\). Its successful [output](superspin-projector-certificate.json) is retained. Run it from the unit root with `uv run --no-project python work/superspin-projector-certificate.py`.

## Ordinary-type isolation by a charge tensor

There is a useful alternative to a high-degree central projector. For \(\mu=(10,10,10,0)\), the exact tensor incidence is

\[
\dim\operatorname{Hom}_{\mathrm{Spin}(9)}(V_\mu,F_1\otimes V_\kappa)
=\begin{cases}1,&\kappa=(9,9,9,0),\\0,&\text{all other 30 rows.}\end{cases}
\tag{8}
\]

Consequently, starting from an ordinary \((8,8,8,0)\) vector, any charge-algebra operation followed by ordinary-type projection to \((10,10,10,0)\) isolates superspin \((9,9,9,0)\), provided the resulting vector is nonzero. This uses that the normalized charge algebra acts in the \(F_1\) factor and preserves superspin.

The tensor \((2,2,2,0)\), needed to raise the ordinary highest weight from \(\lambda\) to \(\mu\), occurs with multiplicity one in \(\Lambda^8(16)\) and does not occur in grades zero through seven. This is visible without decomposing all exterior powers: for \(h=e_1+e_2+e_3\), the sixteen spinor weights have charges \(3/2\) twice, \(1/2\) six times, \(-1/2\) six times, and \(-3/2\) twice. The maximal charges in even grades zero, two, four, and six are \(0,3,4,5\), all below the target charge six. Odd grades have half-integral weights. In grade eight, the unique wedge of all eight positive-charge spinor weights has weight \((2,2,2,0)\) and is a highest-weight vector. Positive roots with positive h raise beyond the maximum; the zero-h positive roots act inside the occupied subspace and have zero trace on its top exterior power.

The tensor incidence (8) follows from the same exact small-factor multiplication as the table. The separate [eight-charge trial construction](superspin-eight-charge-trial.md) now proves nonvanishing on every radial Gaussian width of the extremal fermion seed, with normalized operator $\mathcal T=2^{-4}D(v_1)\cdots D(v_8)$. It supplies the local differential expression, the exact superspin highest-weight proof, domain control, and a finite Gaussian/Wick evaluation recurrence. This representation catalogue alone does not establish those analytic statements.

More specifically, if the initial trial is an ordinary highest vector and the grade-eight operator is the highest component of \((2,2,2,0)\), a nonzero output is already an ordinary highest vector of weight \((10,10,10,0)\). In that case no additional ordinary-type projection is required.

## Denominator removal

On the fixed ordinary type, all three constituents of \(F_1\) have quadratic Casimir 18. If \(J=W+S\) denotes ordinary spin as the sum of superspin and the Clifford spin action, then

\[
C_2(W)=C_2(J)+C_2(S)-2J\mathbin{\cdot}S
=330-2J\mathbin{\cdot}S.
\]

The Clifford generators S are bilinear in normalized supercharges, so the formal polynomial numerator \(A=H C_2(W)\) contains only two unnormalized supercharges. Since H commutes with the central action, the support filter (1) can be homogenized as

\[
H^4P_7(C_2(W))=(A-265H)(A-278H)(A-288H)(A-309H).
\tag{9}
\]

Equation (9) contains no inverse or inverse square root of H. It specifies a finite algebraic operator on a common invariant core. Its use as a trial still requires an actual nonzero resulting vector and the appropriate form-domain control. The spectrum table by itself proves neither of those analytic statements.
