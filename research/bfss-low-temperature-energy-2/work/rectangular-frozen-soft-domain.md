# Rectangular frozen soft domain

A frozen linear Clifford–Dirac operator may use a different number of fermion modes and bosonic coordinates. Its nonzero fermion and boson frequencies still match exactly. A trace formula with an explicit factor \(2^{s-d}\) keeps the complete zero-frequency bookkeeping even when \(s<d\); in that case compensating padded zero-mode factors are essential. On a bounded original coordinate domain, a scalar harmonic regulator controls the remaining soft modes. A trace-inverse estimate replaces the largest coefficient norm by the Hilbert–Schmidt norm of the entire multiplication matrix, so different color roots may mix.

If the total fermion and boson dimensions, the squared coordinate radius and the multiplication-coefficient norm have their natural \(N^2\) bounds, the resulting logarithmic heat cost is \(CN^2+CR\log(\mathrm e+D)\), where \(R\) is the number of uncontrolled soft oscillator modes. No factorization into independent root pairs is required.

The [entry](../ENTRY.md) was read in full, and the Markdown style skill was applied. This extends the square-matrix [frozen soft-mode domain bound](frozen-soft-mode-domain.md) to a rectangular coefficient matrix and strengthens its radius accounting. The proof is given directly below. It is a frozen operator statement and supplies no transfer from an actual variable-coefficient gauge chart. These deductions have not undergone independent review.

## Rectangular Clifford square

Let \(d,s\ge1\), and let \(\theta_1,\ldots,\theta_{2s}\) be Majoranas on the irreducible complex Clifford space of dimension \(2^s\), with

\[
\{\theta_a,\theta_b\}=\delta_{ab}.
\]

On \(L^2(\mathbb R^d)\) let \(\xi=(p,q)\), \(p=-i\nabla_q\), and write \([\xi_\mu,\xi_\nu]=iJ_{\mu\nu}\) for the standard real orthogonal symplectic matrix in this order. Fix a real matrix

\[
C=(A\ B)\in\mathbb R^{2s\times2d},
\qquad
Q=\theta^{\mathsf T}C\xi.
\tag{1}
\]

On the Schwartz–Clifford core,

\[
\boxed{
Q^2=\frac12\xi^{\mathsf T}G\xi+F,
\qquad
G=C^{\mathsf T}C,\qquad
F=\frac i2\theta^{\mathsf T}K\theta,\qquad
K=CJC^{\mathsf T}.
}
\tag{2}
\]

The bosonic expression is Weyl ordered. The matrix \(K\) is real skew-symmetric, of size \(2s\). Finite Hermite–Clifford vectors are analytic for the linear operator \(Q\), so its closure is self-adjoint and (2) identifies its square on the common oscillator core.

First suppose that \(C\) has full column rank, which necessarily implies \(s\ge d\). Then \(G>0\), and the polar factorization is

\[
C=UG^{1/2},\qquad U^{\mathsf T}U=I_{2d}.
\]

Hence

\[
K=U(G^{1/2}JG^{1/2})U^{\mathsf T}.
\tag{3}
\]

Its nonzero eigenvalues are exactly the \(d\) pairs \(\pm i\nu_j\) of the bosonic frequency matrix \(G^{1/2}JG^{1/2}\). There are \(2(s-d)\) additional zero eigenvalues. Orthogonal Clifford diagonalization therefore gives

\[
\operatorname{Tr}_{\mathrm F}e^{-\beta F}
=2^{s-d}\prod_{j=1}^d2\cosh(\beta\nu_j/2).
\tag{4}
\]

The bosonic oscillator has ground energy \(\frac12\sum_j\nu_j\), while the lowest fermionic energy is its negative. Thus the full square has zero ground energy and the exact ordinary full-space trace

\[
\boxed{
\operatorname{Tr}e^{-\beta Q^2}
=2^{s-d}\prod_{j=1}^d\coth(\beta\nu_j/2).
}
\tag{5}
\]

The structural zero-mode multiplicity is retained in (5). There is no assumption that the unused fermions are in a chosen state or can be omitted from the trace.

If \(C\) is singular, the nonzero spectrum of \(K=CJC^{\mathsf T}\) still equals the nonzero spectrum of \(JG\), by the equality of the nonzero spectra of the two finite products \(C(JC^{\mathsf T})\) and \((JC^{\mathsf T})C\). Let \(\ell=\operatorname{rank}K/2\le\min\{s,d\}\), and denote the positive frequency parameters by \(\nu_1\ge\cdots\ge\nu_d\ge0\), padding with \(d-\ell\) zeros. The actual fermion trace is

\[
2^{s-\ell}\prod_{j=1}^{\ell}2\cosh(\beta\nu_j/2)
=2^{s-d}\prod_{j=1}^d2\cosh(\beta\nu_j/2).
\tag{5a}
\]

Thus formula (4), interpreted with the padded list, remains valid for every rectangular \(C\). When \(s<d\), the formal factor \(2^{s-d}<1\) is compensated by at least \(d-s\) padded zero numerators. It is not a fractional physical multiplicity. The unregulated bosonic trace need not be finite; \(C\) cannot have full column rank when \(s<d\).

## Original bounded domain

Assume from now on that the physical momentum coefficient is uniformly elliptic:

\[
A^{\mathsf T}A\succeq\kappa I_d,\qquad \kappa>0.
\tag{6}
\]

Let \(\Omega\subset\{|q|\le L\}\) be any bounded open set. Define \(H^D\) as the closure of the nonnegative form \(\|Q\psi\|^2\) on compactly supported smooth Clifford-valued functions in \(\Omega\). The principal second-order form is \(\frac12p^{\mathsf T}A^{\mathsf T}Ap\); the remaining coefficients are bounded on this domain. Thus the closed form has the usual Dirichlet Sobolev domain and compact resolvent.

For \(a>0\), add

\[
H_a=Q^2+\frac a2|q|^2,\qquad
G_a=G+a
\begin{pmatrix}0&0\\0&I_d\end{pmatrix}.
\tag{7}
\]

The ellipticity condition implies \(d\le2s\), but does not require \(d\le s\). The matrix \(G_a\) is positive definite by (6). On the original domain,

\[
H^D\succeq H_a^D-\frac a2L^2.
\]

Min-max and enlargement to the full regulated form domain prove

\[
\boxed{
\operatorname{Tr}e^{-\beta H^D}
\le e^{\beta aL^2/2}\operatorname{Tr}e^{-\beta H_a}.
}
\tag{8}
\]

The domain is never transformed by a symplectic change of variables.

Write \(\omega_1(a)\ge\cdots\ge\omega_d(a)>0\) for the regulated bosonic frequencies. Positive-semidefinite monotonicity of symplectic frequencies gives

\[
\omega_j(a)\ge\nu_j,\qquad 1\le j\le d.
\tag{9}
\]

One direct proof for positive matrices writes the two Hermitian skew-frequency matrices as a congruence \(THT^*\), with \(s_{\min}(T)\ge1\), and applies Hermitian min-max on their positive spectral subspaces. Approximating \(G\) and \(G_a\) by \(G+\epsilon I\) and \(G_a+\epsilon I\), respectively, gives (9) in the singular case.

The fermion matrix is unchanged by the scalar regulator. Consequently

\[
\boxed{
\operatorname{Tr}e^{-\beta H_a}
=2^{s-d}
\exp\!\left[-\frac\beta2
\sum_{j=1}^d(\omega_j(a)-\nu_j)\right]
\prod_{j=1}^d
\frac{1+e^{-\beta\nu_j}}{1-e^{-\beta\omega_j(a)}}.
}
\tag{10}
\]

The ground-energy shift is nonnegative. In particular, the regulator does not introduce an unaccounted negative zero-point cost. As \(a\downarrow0\), the bottom of the unregulated square is zero, by continuity of the frequency sums and \(0\le Q^2\le H_a\). This does not assert existence of a normalizable ground vector when \(C\) is singular.

## Trace inverse instead of a largest coefficient

Put

\[
M=A^{\mathsf T}A,\qquad
T=M^{-1}A^{\mathsf T}B,\qquad
S=B^{\mathsf T}(I-P_A)B+aI_d,
\tag{11}
\]

where \(P_A=A(A^{\mathsf T}A)^{-1}A^{\mathsf T}\) is the orthogonal projection onto the range of \(A\). Then \(S\succeq aI_d\), and the block inverse of \(G_a\) is

\[
G_a^{-1}=
\begin{pmatrix}
M^{-1}+TS^{-1}T^{\mathsf T}&-TS^{-1}\\
-S^{-1}T^{\mathsf T}&S^{-1}
\end{pmatrix}.
\tag{12}
\]

Since \(\|T\|_{\mathrm{HS}}\le\kappa^{-1/2}\|B\|_{\mathrm{HS}}\), its trace obeys

\[
\boxed{
\operatorname{Tr}G_a^{-1}
\le \frac d\kappa+\frac da
+\frac{\|B\|_{\mathrm{HS}}^2}{\kappa a}
=:\mathcal T_a.
}
\tag{13}
\]

The frequencies satisfy a compatible trace-inverse bound:

\[
\boxed{
2\sum_{j=1}^d\omega_j(a)^{-1}
\le\operatorname{Tr}G_a^{-1}.
}
\tag{14}
\]

Indeed, the singular values of
\(G_a^{-1/2}JG_a^{-1/2}\)
are the reciprocals of the regulated frequencies, each twice. Schatten Hölder gives

\[
\begin{aligned}
2\sum_j\omega_j(a)^{-1}
&=\|G_a^{-1/2}JG_a^{-1/2}\|_1\\
&\le\|G_a^{-1/2}J\|_2\|G_a^{-1/2}\|_2
=\operatorname{Tr}G_a^{-1}.
\end{aligned}
\tag{15}
\]

Equations (13)–(15) retain all coefficient mixing. They do not require \(B\) to split into root blocks, and they do not replace its Hilbert–Schmidt norm by \(d\|B\|_{\mathrm{op}}^2\).

## Hard and soft heat factor

Suppose a subset of \(d-R\) positive unregulated frequencies has a known heat product. Relabel these as the hard frequencies; no positive lower bound is assumed for the remaining \(R\) frequencies. By (9), each hard factor in (10) is at most \(\coth(\beta\nu_j/2)\). Each soft factor is at most

\[
2(1-e^{-\beta\omega_j(a)})^{-1}
\le2\left(1+\frac1{\beta\omega_j(a)}\right).
\]

Concavity of \(\log(1+x)\), followed by (13)–(14), gives, when \(R>0\),

\[
\sum_{\text{soft }j}
\log\left(1+\frac1{\beta\omega_j(a)}\right)
\le
R\log\left(1+\frac{\mathcal T_a}{2\beta R}\right).
\tag{16}
\]

Dropping only the nonpositive exponential in (10), the resulting original-domain estimate is

\[
\boxed{
\begin{aligned}
\log\operatorname{Tr}e^{-\beta H^D}
\le{}&
\frac{\beta aL^2}{2}
+(s-d)\log2
+\sum_{\text{hard }j}\log\coth(\beta\nu_j/2)\\
&+R\log2
+R\log\left(1+\frac{\mathcal T_a}{2\beta R}\right).
\end{aligned}
}
\tag{17}
\]

For \(R=0\), the last two terms are defined to be zero. This convention agrees with their limit. In particular (17) accommodates singular \(C\), provided every zero frequency is among the soft modes.

## Rank and radius budget

Let \(\beta\) range over a compact positive interval \(I\), and suppose

\[
s,d\le c_0N^2,\qquad
L^2\le c_1N^2D^2,\qquad
\|B\|_{\mathrm{HS}}^2\le c_2N^2D^2,
\qquad \kappa\ge\kappa_0>0.
\tag{18}
\]

Assume also that the hard logarithmic product is at most \(c_3N^2\), uniformly on \(I\). Set

\[
a=(1+D^2)^{-1}.
\tag{19}
\]

Then the regulator cost is \(O_I(N^2)\), and the Clifford contribution is bounded above by \((s-d)_+\log2=O(N^2)\), while

\[
\mathcal T_a\le C N^2(1+D^2)^2.
\]

Using

\[
\begin{aligned}
R\log\left(1+\frac{CN^2(1+D^2)^2}{R}\right)
&\le R\log\left(1+\frac{CN^2}{R}\right)
+2R\log(1+D^2)\\
&\le CN^2+4R\log(\mathrm e+D),
\end{aligned}
\tag{20}
\]

where \(\log(1+x)\le x\) bounds the first term, proves

\[
\boxed{
\log\operatorname{Tr}e^{-\beta H^D}
\le C_I N^2+C_I R\log(\mathrm e+D).
}
\tag{21}
\]

There is no \(N^2\log N\) loss from a rare large coefficient. The complete Hilbert–Schmidt budget in (18), together with concavity over only the \(R\) soft modes, supplies the needed rank accounting.

If an independent spectral estimate gives \(R\le C N^2\varepsilon^{2p}\), then

\[
\log\operatorname{Tr}e^{-\beta H^D}
\le C_I N^2+
C_{I,p}N^2\varepsilon^{2p}\log(\mathrm e+D).
\tag{22}
\]

Thus \(\varepsilon^{2p}\log(\mathrm e+D)\le C\) is sufficient for an extensive frozen heat bound, without a common positive gap for every mode.

## Selected-root application and boundary

Put \(g=N^2-1\). For a selected fast normal coordinate subspace of real dimension \(d=8m\), retaining the entire original fermion module gives \(s=8g\ge d\). If \(f=g-m\), its structural factor is \(2^{s-d}=2^{8f}\). The coefficient matrix may have \(2s\) rows even when its bosonic variables comprise only the selected roots. All unused or mixed fermionic directions are already included in (10).

The same lemma also covers the full partial normal space of dimension \(d=9g-m=8g+f\), with the same \(s=8g\). Here the formal factor is \(2^{-f}\), and the padded bosonic frequency list has at least \(f\) zeros. Their numerator factors in (10) compensate that negative exponent exactly. Any hard/soft decomposition must therefore have \(R\ge f\). No fermion is removed to make the coefficient matrix square.

In physical canonical coordinates \(q=\sqrt N\,Y\), a normal radius bound \(|Y|^2\le CND^2\) gives the coordinate bound in (18). For an orthogonal compression of the original linear bracket multiplier, the adjoint Casimir identity

\[
\sum_a\|[X,t_a]\|_{\mathrm{HS}}^2=2N\|X\|_{\mathrm{HS}}^2
\]

and the fixed number of spatial and spinor indices give

\[
\|B\|_{\mathrm{HS}}^2
\le C N\sum_I\|X_I\|_{\mathrm{HS}}^2
\le C N^2D^2.
\tag{23}
\]

The particular frozen momentum graph must separately satisfy (6); a graph with \(T_X^*T_X\succeq I\) supplies \(\kappa=1\). Equation (23) is not asserted for an arbitrary nonorthogonal coordinate transformation without its norm factor.

This is the promised extension to selected-root coefficients that mix the full color Clifford space. It needs no independent-root tensor product. It still requires an actual hard-frequency estimate, an actual coordinate radius bound, and the frozen momentum ellipticity. It does not control slow derivatives, the variation of the coefficient matrix across a chart, scalar or spin connection terms, nonlinear normal multiplication, or the common Gauss constraint in a kinetic comparison. No physical interacting heat bound is inferred solely from the rectangular oscillator calculation.
