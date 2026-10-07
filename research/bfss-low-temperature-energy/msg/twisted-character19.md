# Rank-two scalar twisted heat positivity at large mass

Canonical version: [twisted-character-positivity.md](../work/twisted-character-positivity.md).

For the actual Hamiltonian and full ordinary Fock trace in [the problem](../input/problem.md), the following positive result holds. It is a finite-rank, large-mass theorem and supplies no prescribed small-mass or planar limit.

**Theorem.** For every fixed \(\beta>0\), there is \(M_\beta<\infty\) such that

\[
\Phi_{2,m,\beta}(g):=\operatorname{Tr}_{\rm ambient}
\bigl(U(g)e^{-\beta H_{2,m}}\bigr)>0
\qquad(m\ge M_\beta,\ g\in SU(2)).
\tag{1}
\]

Consequently, at these parameters, every charged multiplicity heat trace obeys

\[
\frac{Z_j(\beta)}{2j+1}\le Z_{\rm singlet}(\beta).
\tag{2}
\]

This tests the actual integrated scalar character. Neither pathwise positivity nor complete positivity of a bosonic partial heat map is asserted or used. In fact, (1) coexists with the previously established failure of complete positivity at large mass.

The proof handles the zero of the free fermion character through a joint expansion in distance from that zero and \(m^{-1}\). The key estimate is an \(L^2\) bound on integrated Dyson terms, rather than a bound on the absolute value of the pathwise Yukawa action. No large calculation is needed for (1). A separate exact integer computation below also proves positivity of the entire leading effective fermion character.

## Actual oscillator measure

Use \(t^a=\sigma_a/\sqrt2\), so \(f^{abc}=\sqrt2\epsilon^{abc}\), and write \(\gamma_{a\alpha}=\sqrt2\psi^a_\alpha\). Then

\[
F(X)=\sum_{I,a}x_I^a B_{I,a},\qquad
B_{I,a}=\frac i4 f^{abc}\Gamma^I_{\alpha\beta}
\gamma_{b\alpha}\gamma_{c\beta}.
\tag{3}
\]

Let \(g_\theta=\operatorname{diag}(e^{i\theta/2},e^{-i\theta/2})\), \(0\le\theta\le2\pi\). Its adjoint rotates colors 1 and 2 through angle \(\theta\), fixing color 3. The positive scalar oscillator twisted trace is

\[
Z_{\rm osc}(\theta)
=\bigl[2\sinh(\beta m/2)\bigr]^{-9}
\bigl[2(\cosh(\beta m)-\cos\theta)\bigr]^{-9}>0.
\tag{4}
\]

Normalize the Gaussian oscillator bridge measure with endpoint twist \(R_\theta\) by this trace. It is a positive probability measure: the scalar oscillator heat kernel and its twisted diagonal are positive. Write its expectation as \(\mathbb E_\theta\), and set

\[
\mathcal V=\int_0^\beta V(X_s)\,ds\ge0,
\qquad
\mathcal T=\mathcal T\exp\left(-\int_0^\beta F(X_s)\,ds\right).
\]

Matrix Feynman–Kac gives the actual identity

\[
\frac{\Phi_{2,m,\beta}(g_\theta)}{Z_{\rm osc}(\theta)}
=\mathbb E_\theta\left[e^{-\mathcal V}
\operatorname{Tr}_{\mathcal F}(U_F(g_\theta)\mathcal T)\right].
\tag{5}
\]

Here \(\dim\mathcal F=2^{24}\), without a singlet truncation or a graded trace. At fixed positive mass, the usual confining Gaussian domination justifies the matrix Feynman–Kac formula and its Dyson expansion; the estimates below also prove convergence directly in the norms used.

The twisted covariance is the image sum

\[
C_\theta(s,t)
=\frac1{2Nm}\sum_{k\in\mathbb Z}
e^{-m|s-t+k\beta|}R_\theta^k,
\qquad N=2,
\tag{6}
\]

up to the immaterial inverse convention for \(R_\theta\). Different spatial indices have independent covariance. Since each entry of an orthogonal matrix has modulus at most one, every covariance entry is bounded in modulus by the untwisted scalar kernel

\[
C_+(s-t)=\frac1{2Nm}\sum_{k\in\mathbb Z}e^{-m|s-t+k\beta|},
\qquad
\int_0^\beta\!\int_0^\beta C_+(s-t)\,ds\,dt
=\frac\beta{Nm^2}.
\tag{7}
\]

These bounds are uniform in \(\theta\). Also \(C_+(0)=O_\beta(m^{-1})\), and the quartic is a fixed homogeneous degree-four polynomial. Gaussian moment bounds and Cauchy–Schwarz in time therefore give

\[
\|\mathcal V\|_{L^2(\mathbb E_\theta)}=O_\beta(m^{-2})
\tag{8}
\]

uniformly in \(\theta\). The parity transformation \(X\mapsto-X\) preserves the twisted measure and \(\mathcal V\).

## Integrated Dyson bound

Define the signed ordered term

\[
T_n=(-1)^n\int_{0<t_1<\cdots<t_n<\beta}
F(X_{t_n})\cdots F(X_{t_1})\,dt_1\cdots dt_n,
\qquad T_0=1.
\]

Put \(D_F=2^{24}\) and \(L=\sum_{I,a}\|B_{I,a}\|\). For every fixed fermion operator \(A\), Wick's theorem and (7) imply

\[
\left\|\operatorname{Tr}_{\mathcal F}(A T_n)\right\|_{L^2(\mathbb E_\theta)}
\le D_F\|A\|\,
\frac{\sqrt{(2n-1)!!}}{n!}
\left(L\sqrt{\frac\beta N}\frac1m\right)^n.
\tag{9}
\]

For \(n=0\), interpret \((-1)!!=1\). To verify (9), expand the squared absolute value into two ordered simplices and all coordinate labels. The trace coefficients are bounded by \(D_F^2\|A\|^2\) times the product of the \(2n\) operator norms. Summing labels is bounded by \(L^{2n}\). Bound each Wick covariance entry by \(C_+\). The sum of all \((2n-1)!!\) pairings is symmetric in all \(2n\) time variables, so its integral on the product of the two ordered simplices is \(1/(n!)^2\) times its full-cube integral. Each pairing integrates to \((\beta/(Nm^2))^n\). This proves the displayed estimate. The safe constant \(L\), rather than \((\sum\|B_{I,a}\|^2)^{1/2}\), accommodates the mixed-color twisted covariance.

The coefficient series in (9) is summable. Indeed the ratio of successive coefficients \(\sqrt{(2n-1)!!}/n!\) is \(\sqrt{2n+1}/(n+1)\), which tends to zero. Hence, uniformly in \(\theta\), the tail starting at a fixed order \(k\) is \(O_\beta(m^{-k})\) in the scalar \(L^2\) norm. Multiplication by \(e^{-\mathcal V}\), whose modulus is at most one, preserves the resulting \(L^1\) estimates.

## Clifford filtration at the free zero

Let \(\delta=\theta-\pi\), and introduce sixteen complex fermions

\[
c_\alpha=\frac{\gamma_{1\alpha}+i\gamma_{2\alpha}}2,
\qquad \mathsf n=\sum_\alpha c_\alpha^\dagger c_\alpha,
\qquad J=\mathsf n-8.
\]

The remaining sixteen Majoranas of color 3 contribute a factor of dimension \(256\). Choose the harmless gauge-generator orientation so

\[
U_F(g_\theta)=e^{i\theta J},\qquad
U_*:=U_F(g_\pi)=(-1)^{\mathsf n},\qquad
U_F(g_\theta)=U_*e^{i\delta J}.
\tag{10}
\]

Both \(J\) and every \(B_{I,a}\) have Clifford degree at most two. The operator \(U_*\) is, up to its fixed scalar phase, the product of the 32 Majoranas of colors 1 and 2. Orthogonality of Clifford monomials therefore gives the pointwise identity

\[
\operatorname{Tr}_{\mathcal F}
\left(U_*J^r B_{A_n}\cdots B_{A_1}\right)=0
\qquad(r+n<16).
\tag{11}
\]

When \(r+n=16\), the only contributing term has maximal Clifford degree 32 and must contain precisely those 32 Majoranas. Every Yukawa factor must consequently be a \(B_{I,3}\): factors of color 1 or 2 contain a color-3 Majorana and cannot contribute to this maximal-degree trace. The surviving top Clifford symbols are even exterior forms and commute. Thus time ordering can be symmetrized at this degree, replacing each surviving path integral by

\[
Y_I=\int_0^\beta x_I^3(s)\,ds.
\]

The neutral color has no twist, and its covariance with the rotating plane is zero. Therefore, exactly for every \(\theta\),

\[
(Y_1,\ldots,Y_9)\sim
\mathcal N\left(0,\frac\beta{2m^2}1_9\right).
\tag{12}
\]

This independence of the neutral covariance from \(\theta\) avoids differentiating the twisted Gaussian measure in the local expansion.

## Principal polynomial

The actual Yukawa coefficient in (3) gives

\[
B_{I,3}=\frac i{\sqrt2}\gamma_1^{\mathsf T}\Gamma^I\gamma_2
=\sqrt2\,c^\dagger\Gamma^I c.
\tag{13}
\]

The normal-ordering constant vanishes because \(\operatorname{Tr}\Gamma^I=0\). The matrix \(Y_I\Gamma^I\) has eigenvalues \(+|Y|\) and \(-|Y|\), each eight times. Thus the exact finite-dimensional static generating identity is

\[
\begin{aligned}
\operatorname{Tr}_{\mathcal F}
\left(U_*e^{i\delta J}e^{-\sum_IY_I B_{I,3}}\right)
&=256e^{-8i\theta}\det\left(1+e^{i\theta}e^{-\sqrt2Y_I\Gamma^I}\right)\\
&=256\left[2\bigl(\cosh(\sqrt2|Y|)-\cos\delta\bigr)\right]^8.
\end{aligned}
\tag{14}
\]

Its homogeneous term of total degree sixteen in \((\delta,Y)\) is

\[
256(\delta^2+2|Y|^2)^8.
\]

By (11) and the symmetrization argument, its Gaussian expectation is exactly the degree-sixteen principal term of (5). Write

\[
\begin{aligned}
P_{\beta,m}(\delta)
&=256\sum_{k=0}^8\binom8k
\delta^{16-2k}\left(\frac\beta{m^2}\right)^k
\prod_{j=0}^{k-1}(9+2j)\\
&\ge256\left(\delta^2+\frac\beta{m^2}\right)^8
\ge c_\beta\left(|\delta|+m^{-1}\right)^{16},
\end{aligned}
\tag{15}
\]

where the empty product is one and \(c_\beta>0\). All coefficients are positive; this is the precise fact that resolves the apparent difficulty at the free zero.

## Uniform remainder and positivity

Let \(\epsilon=|\delta|+m^{-1}\). First omit \(e^{-\mathcal V}\). For \(0\le n\le16\), Taylor-expand \(e^{i\delta J}\) through order \(16-n\). Equation (11) annihilates all lower orders. The last retained order gives the principal polynomial just computed. The operator-norm Taylor remainder, together with (9), bounds the remaining contribution by

\[
C_{\beta,n}|\delta|^{17-n}m^{-n}\le C_{\beta,n}\epsilon^{17}.
\]

The sum of all terms with \(n\ge17\) is \(O_\beta(m^{-17})\), again by (9). Hence

\[
\mathbb E_\theta\operatorname{Tr}(U_F(g_\theta)\mathcal T)
=P_{\beta,m}(\delta)+O_\beta(\epsilon^{17}),
\tag{16}
\]

uniformly in a fixed sufficiently small neighborhood of \(\delta=0\). No asymptotic replacement of ordered Gaussian contractions has been used.

For the quartic correction, (11), Taylor's formula and (9) also give, for \(n\le16\),

\[
\|\operatorname{Tr}(U_F(g_\theta)T_n)\|_2
\le C_{\beta,n}|\delta|^{16-n}m^{-n}.
\tag{17}
\]

Since \(|1-e^{-\mathcal V}|\le\mathcal V\), Cauchy–Schwarz with (8) bounds the correction to each such term by \(O_\beta(m^{-2}|\delta|^{16-n}m^{-n})\). For the tail use (9) directly. Summing proves

\[
\frac{\Phi_{2,m,\beta}(g_\theta)}{Z_{\rm osc}(\theta)}
=P_{\beta,m}(\delta)+O_\beta(\epsilon^{17}),
\qquad \epsilon=|\delta|+m^{-1},
\tag{18}
\]

with constants independent of \(\theta,m\) in the stated neighborhood and for \(m\ge1\). The quartic correction itself is \(O_\beta(m^{-2}\epsilon^{16})\), which is smaller than the displayed remainder.

The character is real: \(H\) commutes with the gauge representation, and \(g_\theta^{-1}\) is conjugate to \(g_\theta\) in \(SU(2)\). Thus \(\overline{\Phi(g)}=\Phi(g^{-1})=\Phi(g)\). Equations (15) and (18) imply strict positivity throughout a fixed small neighborhood of \(\theta=\pi\) once the neighborhood and then \(m^{-1}\) are sufficiently small.

On the compact complement of that neighborhood, the free fermion character

\[
\chi_F(g_\theta)=256(2+2\cos\theta)^8
\tag{19}
\]

has a strictly positive minimum. Equations (8)–(9), with parity eliminating all odd Dyson terms, give uniformly on the entire angle interval

\[
\Phi_{2,m,\beta}(g_\theta)/Z_{\rm osc}(\theta)
=\chi_F(g_\theta)+O_\beta(m^{-2}).
\]

This proves positivity on the complement as well, hence (1). Haar projection and \(|\chi_j(g)|\le2j+1\) then prove (2). Every occurrence of positivity in this proof concerns a scalar oscillator Gaussian measure, a quartic scalar weight, or the explicitly computed integrated principal polynomial.

At the involution itself, parity improves the remainder to

\[
\boxed{\quad
\frac{\Phi_{2,m,\beta}(g_\pi)}{Z_{\rm osc}(\pi)}
=771008958720\,\frac{\beta^8}{m^{16}}+O_\beta(m^{-18}).
\quad}
\tag{20}
\]

Indeed only the sixteenth Dyson term can contribute at the leading order, its trace is exactly \(2^{16}|Y|^{16}\), and
\(9\cdot11\cdot13\cdot15\cdot17\cdot19\cdot21\cdot23=3011753745\).
The scalar normalization is
\(Z_{\rm osc}(\pi)=[2\sinh(\beta m/2)]^{-9}[2\cosh(\beta m/2)]^{-18}\).

## Exact effective character test

A second, independent calculation tests the complete leading fermion effective interaction

\[
C=\sum_{I,a}B_{I,a}^2.
\]

For rank two its exact Clifford identity is

\[
\boxed{C=720-6\mathbf J^2-8\mathbf K^2,}
\tag{21}
\]

where \(\mathbf J^2\) is the standard color \(SO(3)\) Casimir, with eigenvalue \(j(j+1)\), and \(\mathbf K^2\) is the standard \(\operatorname{Spin}(9)\) Casimir. The physical gauge Casimir with \(\operatorname{Tr}(t^at^b)=\delta_{ab}\) is \(2\mathbf J^2\).

For a direct derivation, put \(Q^a_{\alpha\beta}=\frac i2\gamma_{a\alpha}\gamma_{a\beta}\) for \(\alpha<\beta\), and let \(C_{16}\) be the quadratic \(\mathfrak{so}(16)\) Casimir of \(\sum_a Q^a\). The operator \(A\mapsto\sum_I\Gamma^IA\Gamma^I\) has eigenvalues 5 and \(-3\) on the \(36\)-dimensional span of \(\Gamma^{IJ}\) and the \(84\)-dimensional span of \(\Gamma^{IJK}\), respectively. Expanding each color-pair square in \(C\) then gives

\[
C=108+6C_{16}-8\mathbf K^2.
\]

The local color module has \(C_{16}=30\) and \(\mathbf K^2=18\); its \(\operatorname{Spin}(9)\) character is \(44\oplus84\oplus128\). Finally, direct CAR expansion gives
\(C_{16}+\mathbf J^2=102\): their quartic cross-color terms cancel, while their scalar terms are \(90\) and \(12\). This proves (21). The root independently reproduced the same identity.

The exact character decomposition uses

\[
\mathcal M_j\cong
(44\oplus84\oplus128)\otimes
\left(\Lambda^{8+j}S_{16}-\Lambda^{9+j}S_{16}\right)
\tag{22}
\]

as a character identity, with \(\Lambda^{17}=0\). It is just subtraction of the color Cartan weight-\(j+1\) character from the weight-\(j\) character. The script [twisted-character-decomposition.py](../work/twisted-character-decomposition.py) forms these exact integer weight characters, multiplies by the \(B_4\) Weyl denominator, and reads off the dominant highest-weight coefficients. Weyl dimensions and Casimirs supply the spectrum of (21). The full exact decomposition is recorded in [twisted-character-decomposition.json](../work/twisted-character-decomposition.json). All multiplicities are nonnegative; the total dimension is \(2^{24}\), and \(\operatorname{Tr}C/2^{24}=216\). The maximal eigenvalue is 720 on a unique simultaneous color and Spin(9) singlet. The maximal eigenvalue in each \(j=0,\ldots,8\) sector is

\[
(720,644,612,584,528,476,468,320,144).
\]

In fact the entire effective character, not merely its ground state, is positive:

\[
\Theta_a(g)=\operatorname{Tr}_{\mathcal F}(U_F(g)e^{aC})>0
\quad(a>0,\ g\in SU(2)).
\tag{23}
\]

Here is an exact finite certificate. Set \(q=e^{-4a}\), \(u=(1+\cos\theta)/2\). The integer spectrum gives

\[
e^{-720a}\Theta_a(g_\theta)
=\sum_{k=0}^8 u^k(1-q)^{8-k}R_k(q).
\tag{24}
\]

The script [twisted-character-certificate.py](../work/twisted-character-certificate.py) constructs all polynomials exactly and verifies the following data.

| \(k\) | \(\deg R_k\) | Number of negative coefficients | \(R_k(1)\) |
| ---: | ---: | ---: | ---: |
| 0 | 148 | 7 | 771008958720 |
| 1 | 144 | 5 | 1072708116480 |
| 2 | 143 | 0 | 715138744320 |
| 3 | 142 | 0 | 301111050240 |
| 4 | 143 | 0 | 88562073600 |
| 5 | 144 | 0 | 18893242368 |
| 6 | 145 | 0 | 2906652672 |
| 7 | 143 | 0 | 301989888 |
| 8 | 144 | 0 | 16777216 |

Every prefix sum of the coefficients of every \(R_k\) is nonnegative; for \(R_0\), every prefix sum is at least one. If \(R(q)=\sum_{j=0}^d r_jq^j\) and \(S_j=\sum_{i=0}^jr_i\), then

\[
R(q)=(1-q)\sum_{j=0}^{d-1}S_jq^j+S_dq^d\ge0
\qquad(0\le q\le1).
\]

This verifies (23) by exact arithmetic, with strictness supplied by the \(k=0\) term for \(q<1\). The explicit coefficient file is [twisted-character-polynomial.json](../work/twisted-character-polynomial.json), and the checked certificate is [twisted-character-certificate.json](../work/twisted-character-certificate.json). Reproduce with `uv run work/twisted-character-decomposition.py` followed by `uv run work/twisted-character-certificate.py` from the unit root. Both scripts use only the Python standard library. This calculation is a separate bonus: theorem (1) does not depend on it or on transferring an effective Hamiltonian limit back to the actual heat trace.

## Decision and scope

The natural rank-two large-mass attack does not yield a negative actual character. The actual scalar heat character is strictly positive uniformly over all gauge elements in that regime, and the free zero is lifted with the positive coefficient (20). Both the charged-ground-state test and the full leading effective-character test also give positivity. This is a concrete positive result, not an abstract sufficient condition.

The theorem has fixed \(N=2\), fixed \(\beta\), and an unspecified sufficiently large mass. Its threshold is not uniform in temperature or rank. It proves neither positivity at all positive masses nor positivity for higher rank. It leaves the charged-to-singlet comparison in the prescribed small-mass planar regime, the thermal limits, and the exact low-temperature coefficient open. The sole [focused independent review](twisted-character-review19.md) verifies the actual-character proof through (20), including the uniform remainder and the exact involution coefficient; it requests no further correction. Its scope excludes the separately checked effective-character bonus (21)–(24).
