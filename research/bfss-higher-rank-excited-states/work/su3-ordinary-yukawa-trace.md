# Ordinary Spin(9) Yukawa trace

Date: 2026-10-20. Batch: 069. Status: an exact torus Wick formula and a new integer calculation of 43 ordinary multiplicity-space traces at rank three. These give full Gaussian second Hamiltonian moments, including leakage outside the observation. They are not eigenvalues or a point-spectrum certificate. The derivation and calculation await independent review.

## Result

Use the normalization of [the fermion Casimir identity](fermion-seed-casimir.md):

$$
\{\theta_\alpha^a,\theta_\beta^b\}
=\delta^{ab}\delta_{\alpha\beta},
\qquad
B_i^a=\frac i2 f_{abc}\theta_\alpha^b
\Gamma^i_{\alpha\beta}\theta_\beta^c,
\qquad
Y=\sum_{i,a}(B_i^a)^2.
\tag{1}
$$

Let \(\mathcal F_3^{SU(3)}=\bigoplus_\lambda V_\lambda\otimes M_\lambda\), and let \(m_\lambda=\dim M_\lambda\). Gauge and Spin(9) invariance of \(Y\) give operators \(Y_\lambda\) on the multiplicity spaces. The new calculation determines

$$
y_\lambda=\operatorname{Tr}_{M_\lambda}Y_\lambda
\quad\text{for every }\lambda_1=16-\frac q2,\quad 0\le q\le6.
\tag{2}
$$

There are 43 nonzero ordinary rows in this range. The complete exact data are in [the result](su3-ordinary-yukawa-trace.json), produced by [the program](su3-ordinary-yukawa-trace.py). The character operations are shared with [the ordinary decomposition program](su3-ordinary-spin9-face.py).

The first new odd rows illustrate the distinction between a trace and a scalar matrix:

| Highest weight \(2\lambda\) | \(m_\lambda\) | \(y_\lambda\) | \(y_\lambda/m_\lambda\) |
| --- | ---: | ---: | ---: |
| \((29,1,1,1)\) | 2 | 1056 | 528 |
| \((29,3,1,1)\) | 1 | 504 | 504 |
| \((29,3,3,3)\) | 1 | 456 | 456 |

The first line does not assert \(Y_\lambda=528\,1\). The calculation does not diagonalize a repeated ordinary type. The two earlier extremal values \(Y_{(16,0,0,0)}=384\) and \(Y_{(15,1,1,0)}=480\) are reproduced as algebraic normalization checks, not claimed as new results.

Let \(S_{\lambda,\omega}\) inject the scalar Gaussian of width \(\omega>0\) tensored with the entire isotypic space. The full moments are

$$
\begin{aligned}
\frac{\operatorname{Tr}(S_{\lambda,\omega}^*H
S_{\lambda,\omega})}{d_\lambda m_\lambda}
&=18\omega+\frac{216}{\omega^2},\\
\frac{\operatorname{Tr}(S_{\lambda,\omega}^*H^2
S_{\lambda,\omega})}{d_\lambda m_\lambda}
&=333\omega^2
+\frac{7344+y_\lambda/(2m_\lambda)}{\omega}
+\frac{52326}{\omega^4}.
\end{aligned}
\tag{3}
$$

The scalar terms are the full Gaussian calculation in [the physical Hermite trace](physical-hermite-character-trace.md#full-degree-zero-second-moment). Thus (3) is the actual image norm \(\|HS_{\lambda,\omega}\|_{\mathrm{HS}}^2\), not the square of a finite compression. Each isotypic component is a legitimate finite physical observation, but an exhaustive capture argument cannot be replaced by choosing a convenient row.

## Polarization and joint character

Polarize the real sixteen-dimensional spinor by the first rotation plane. The complex creation space is the Spin(7) spinor \(S_8\) tensored with the color adjoint. Its spin weights in doubled orthogonal coordinates are

$$
s=(s_1,s_2,s_3)\in\{\pm1\}^3.
\tag{4}
$$

Color weights are

$$
\mathcal A=\{0,\pm(1,0),\pm(0,1),\pm(1,1)\},
\qquad m_0=2,\quad m_\alpha=1\quad(\alpha\ne0).
\tag{5}
$$

Here the nonzero coordinates are simple-root coordinates for \(A_2\), with root inner product

$$
\alpha\cdot\beta
=2\alpha_1\beta_1+2\alpha_2\beta_2
-\alpha_1\beta_2-\alpha_2\beta_1.
\tag{6}
$$

Write

$$
w_{s\alpha}=t x^s z^\alpha,\qquad
n_{s\alpha}=\frac{w_{s\alpha}}{1+w_{s\alpha}},
\qquad
F(t,x,z)=
\prod_{s,\alpha}(1+w_{s\alpha})^{m_\alpha}.
\tag{7}
$$

The vacuum has first Spin(9) weight 16. The coefficient of \(t^q\) therefore has first weight \(16-q/2\). The common vacuum monomial is omitted from \(F\). The two zero-color creation modes have the same formal occupation \(n_{s0}\).

For a diagonal Fock weight, the normalized trace has
\(\langle c_u^\dagger c_v\rangle=\delta_{uv}n_u\), and Wick contraction is an identity of rational functions. Multiplying by \(F\) recovers the finite polynomial character with any polynomial operator insertion.

For the calculation, the uninserted joint coefficient is generated without enumerating subsets of 64 modes:

$$
[t^q]F=
\sum_{\substack{\nu\vdash q\\
\ell(\nu)\le8,\ \nu_1\le8}}
\chi_{\mathbb S_\nu S_8}(x)
\chi_{\mathbb S_{\nu'}\mathrm{ad}_8}(z).
\tag{8}
$$

Jacobi–Trudi determinants, Newton identities and all subsequent coefficients use exact integers or rational numbers.

## Color contraction

Choose an orthonormal complex root basis with conjugation sending weight \(\alpha\) to \(-\alpha\). Aggregate the squared Lie bracket over each weight space:

$$
K_{\alpha\beta}
=\sum_{\substack{b\text{ at }\alpha\\c\text{ at }\beta}}
\|[b,c]\|^2.
\tag{9}
$$

The normalization \(\sum_{b,c}f_{abc}f_{a'bc}=6\delta_{aa'}\) gives

$$
K_{\alpha\beta}=
\begin{cases}
0,&\alpha=\beta=0,\\
2,&\text{exactly one of }\alpha,\beta\text{ is }0,\\
2,&\alpha+\beta=0,\ \alpha\ne0,\\
1,&\alpha,\beta,\alpha+\beta\text{ are nonzero roots},\\
0,&\text{otherwise}.
\end{cases}
\tag{10}
$$

In particular

$$
\sum_{\alpha,\beta}K_{\alpha\beta}=48,
\qquad
\sum_\beta K_{\alpha\beta}=6m_\alpha.
\tag{11}
$$

The first equality is \(\sum_{a,b,c}f_{abc}^2=6\cdot8\). In the complex color basis, the number-preserving matrix element from color weight \(\alpha\) to color weight \(\beta\) has aggregate squared norm \(K_{-\beta,\alpha}\). This minus sign is needed for the Hermitian adjoint on the outgoing index.

## Wick insertion

Let \(s^{(j)}\) denote \(s\) with sign \(j\) reversed, and set \(\gamma_s=s_1s_2s_3\). In the chosen Clifford basis, the six off-diagonal Spin(7) gamma matrices occur in three pairs, each connecting \(s\) to \(s^{(j)}\) with total squared matrix element two. The seventh gamma is diagonal with eigenvalue \(\gamma_s\), up to an irrelevant common sign. The remaining two Spin(9) gamma matrices give the pair creation and pair annihilation terms, connecting \(s\) to \(-s\).

There are three Wick contributions to \(\operatorname{Tr}(RY)/F\), where \(R\) is the diagonal weight in (7).

The two pair terms give

$$
\mathcal P=
\sum_{s,\alpha,\beta}K_{\alpha\beta}
\bigl(1-n_{s\alpha}-n_{-s,\beta}
+2n_{s\alpha}n_{-s,\beta}\bigr).
\tag{12}
$$

The factor is the sum
\((1-n_u)(1-n_v)+n_un_v\), retaining the creation and annihilation contribution. At the vacuum, (12) is \(8\cdot48=384\).

The variance of the number-preserving terms is

$$
\mathcal V=
\sum_{s,\alpha,\beta}K_{-\beta,\alpha}
\left[
n_{s\alpha}(1-n_{s\beta})
+2\sum_{j=1}^3
n_{s\alpha}(1-n_{s^{(j)},\beta})
\right].
\tag{13}
$$

For a number-preserving quadratic form \(c^\dagger A c\), the connected Wick contraction is
\(\sum_{u,v}A_{uv}A_{vu}n_u(1-n_v)\). Equation (13) is this identity summed over the seven gamma matrices and color output.

Only the diagonal gamma and Cartan color matrices have a nonzero one-point function. The square of that mean is

$$
\mathcal M=
\sum_{s,r,\alpha,\beta}
\gamma_s\gamma_r(\alpha\cdot\beta)
n_{s\alpha}n_{r\beta}.
\tag{14}
$$

Thus the exact inserted joint character is

$$
\boxed{\operatorname{Tr}(RY)=F(\mathcal P+\mathcal V+\mathcal M).}
\tag{15}
$$

This formula uses the actual SU(3) bracket. It does not average it over SO(8), so it applies to the \(f\)- and \(d\)-tensor singlets and all other gauge singlets that are absent from the smaller SO(8)-invariant seed space.

By (11), the linear term in \(\mathcal P\) is \(-12\sum_{s,\alpha}m_\alpha n_{s\alpha}\), and that in \(\mathcal V\) is \(42\sum_{s,\alpha}m_\alpha n_{s\alpha}\). Consequently

$$
\begin{aligned}
\mathcal P+\mathcal V+\mathcal M
={}&384+30\sum_{s,\alpha}m_\alpha n_{s\alpha}\\
&+2\sum_{s,\alpha,\beta}
K_{\alpha\beta}n_{s\alpha}n_{-s,\beta}\\
&-\sum_{s,\alpha,\beta}K_{-\beta,\alpha}
\left[n_{s\alpha}n_{s\beta}
+2\sum_jn_{s\alpha}n_{s^{(j)},\beta}\right]\\
&+\mathcal M.
\end{aligned}
\tag{16}
$$

The apparent same-mode terms cancel. For a root mode they are
\(-K_{-\alpha,\alpha}n_{s\alpha}^2=-2n_{s\alpha}^2\) in the number variance and \(+(\alpha\cdot\alpha)n_{s\alpha}^2=+2n_{s\alpha}^2\) in the mean square. At zero color weight both coefficients vanish. The pair contribution never has \(s=-s\). The remaining quadratic terms therefore involve distinct mode classes, so their denominators cancel factors of \(F\).

At the identity, \(n=1/2\), equations (12)–(14) give \(192+672+0=864\), the full ungauged normalized Yukawa-square trace. This is an algebraic normalization check. The gauge-singlet average \(4608/5\) from the earlier full trace is different; the present truncated first-weight calculation does not evaluate that full average again.

## Gauge projection and ordinary extraction

Let \(\Delta_{A_2}(z)=\prod_{\alpha\ne0}(1-z^\alpha)\). The inserted Spin(7) face character is

$$
G_q(x)=\frac16\operatorname{CT}_{z}
\Delta_{A_2}(z)\,[t^q]\operatorname{Tr}(RY).
\tag{17}
$$

The program expands each quadratic occupation product by

$$
n_un_v
=\sum_{a,b\ge1}(-1)^{a+b}w_u^a w_v^b,
\tag{18}
$$

truncated at \(a+b\le q\). It accumulates the full Haar numerator before dividing by six; individual occupation monomials are not gauge invariant and need not have integral individual averages. The linear part of (16) is evaluated as \((384+30q)[t^q]F\), since
\(F\sum m_\alpha n_{s\alpha}=t\partial_tF\).

To pass from the face to the ordinary Spin(9) multiplicity trace, first multiply by the positive roots involving the first coordinate. If \(V_7\) is the Spin(7) vector,

$$
R_q(x)=
\sum_{r=0}^{\min(7,\lfloor q/2\rfloor)}
(-1)^r\chi_{\Lambda^rV_7}(x)G_{q-2r}(x).
\tag{19}
$$

For a dominant doubled tail \(a=(a_1,a_2,a_3)\), put
\(\rho_3=(5,3,1)\). The ordinary trace is then

$$
y_{((32-q),a)/2}
=\sum_{w\in W(B_3)}\det(w)\,
[x^{a+\rho_3-w\rho_3}]R_q(x),
\qquad
32-q\ge a_1\ge a_2\ge a_3\ge0.
\tag{20}
$$

The same calculation with the uninserted face gives \(m_\lambda\). Since \(Y\) commutes with Spin(9), Weyl extraction applies linearly to its character-weighted trace even when \(Y_\lambda\) is a non-scalar matrix.

The implementation checks exact Haar divisibility, nonnegative final weight traces, Spin(7) Weyl invariance and agreement of the nonzero ordinary row support for inserted and uninserted characters. It also retains the exact full isotypic trace \(d_\lambda y_\lambda\) in the result.

## Calculation and remaining interface

The new calculation was run once through \(q=6\):

```sh
uv run research/bfss-higher-rank-excited-states/work/su3-ordinary-yukawa-trace.py \
    --degree 6 \
    --output research/bfss-higher-rank-excited-states/work/su3-ordinary-yukawa-trace.json
```

It completed in about 4.16 seconds. The projected face traces for \(q=0,\ldots,6\) were

$$
384,\quad0,\quad12768,\quad83712,\quad
706272,\quad4817280,\quad29811264.
\tag{21}
$$

The \(q=2\) face decomposes into the seven-dimensional descendant of the vacuum type and the new 21-dimensional highest face. Its trace is
\(7\cdot384+21\cdot480=12768\), agreeing with (21).

These are new second-moment inputs for complete ordinary observations. They do not reduce the physical problem to the 43 displayed types, determine any unknown eigenstate capture constant, or prove a positive eigenvalue. Extending the insertion to the entire ordinary decomposition, to higher Hermite shells, or to higher mixed moments is an available finite algebraic task; the exterior capture estimate remains a separate analytic requirement.
