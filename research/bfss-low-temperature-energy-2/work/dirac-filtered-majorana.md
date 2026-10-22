# Dirac-filtered radial Majorana

Status: exact fermionic filtering, a bounded exterior probe with small Yukawa commutator, and an aligned horizontal derivative estimate. The latter has no spectral-cutoff loss at a commuting configuration. These are actual-state bounds on explicit observables and coefficients; they do not prove that the full thermal Hamiltonian almost commutes with the probe.

The [entry](../ENTRY.md) was reread in full. Use the one-particle matrix and coefficient vectors from [Yukawa curvature and cubic current](yukawa-curvature-current.md):

\[
F=-\frac12\psi^{\mathsf T}D_X\psi,
\qquad C_\alpha=c_\alpha^{\mathsf T}\psi,
\qquad
D_Xc_\alpha=-2il_\alpha,
\]

\[
\|c_\alpha\|^2=2W,
\qquad \|D_Xc_\alpha\|^2=8V.
\tag{1}
\]

Here \(D_X\) is Hermitian and imaginary antisymmetric. The vectors \(c_\alpha,l_\alpha\) are real. No curvature term in \(D_X^2\) is discarded.

## Bounded source

Fix \(a>0\), and put

\[
r_a=a(D_X^2+a)^{-1},
\qquad c_{a,\alpha}=r_ac_\alpha,
\qquad C_{a,\alpha}=c_{a,\alpha}^{\mathsf T}\psi.
\]

The complement \(C_\alpha-C_{a,\alpha}\) has square at most \(V/a\), because \(z^2/(z+a)^2\le z/(4a)\) and (1). The full mixed Ward argument of [soft-inertia probe](soft-inertia-supercharge-probe.md) therefore removes its current with envelope

\[
C_I a^{-1/2}s^{-3/4}L(s)^{3/4},
\qquad L(s)=1+\log(1/s).
\tag{2}
\]

The new feature is its relation to the actual Yukawa kernel. Outside \(X=0\), define

\[
S_{a,\alpha}=\frac{C_{a,\alpha}}{\sqrt W},
\qquad
S_\alpha=\frac{C_\alpha}{\sqrt W}.
\tag{3}
\]

The value at the measure-zero origin may be set to zero. The first operator is a Hermitian odd contraction, and \(S_\alpha^2=1\). The CAR and spectral calculus give the pointwise estimates

\[
\boxed{
\|[F,S_{a,\alpha}]\|\le\frac{\sqrt a}{2},
\qquad
\|S_{a,\alpha}-S_\alpha\|^2
\le\min\left\{1,\frac{V}{aW}\right\},
}
\tag{4}
\]

\[
\boxed{
0\le1-S_{a,\alpha}^2
\le\min\left\{1,\frac{8V}{aW}\right\}.
}
\tag{5}
\]

For the first bound, \([F,c^{\mathsf T}\psi]=-(D_Xc)^{\mathsf T}\psi\), and
\(\sup_{d\in\mathbb R}|d|a/(d^2+a)=\sqrt a/2\). A real Majorana linear combination has operator norm equal to its coefficient norm divided by \(\sqrt2\); multiplying the imaginary coefficient by \(i\) gives the same commutator norm. For the second bound, \(\|(1-r_a)c\|^2\le\|D_Xc\|^2/(4a)=2V/a\). Finally \(1-r_a^2\le2D_X^2/a\), which proves (5).

Let \(\chi_s\) be the exterior cutoff supported on \(W/N^2\ge R_s^2\). In the actual Gibbs state, (5) and the known quartic moment give

\[
\left\langle\chi_s(1-S_{a,\alpha}^2)\right\rangle
\le\frac{8v_N(\beta,s)}{aR_s^2}
\le C_I\frac{s^{-1/2}L(s)^{1/2}}{aR_s^2},
\qquad v_N=\frac{\langle V\rangle}{N^2}.
\tag{6}
\]

Thus with \(a=s^\kappa\), \(R_s^2=s^{-\delta}\), and

\[
0<\kappa<\frac12,
\qquad \kappa+\frac12<\delta<1,
\tag{7}
\]

the exterior expectation of the involution defect tends to zero uniformly in rank and compact positive-temperature intervals. The complement-current error (2) is simultaneously integrable. The Yukawa commutator norm in (4) tends to zero without averaging.

These statements concern a bounded contraction whose square is nearly one in the stated exterior mean. Normalizing it further by \((S_{a,\alpha}^2)^{-1/2}\) would introduce an uncontrolled factor where that scalar square is small; no global unitary normalization is used in (4)–(7).

## Aligned horizontal derivative

Write \(D=D_X\), and let \(Y=(Y_i)\) be a real tangent vector to the matrix configuration. Define \(D_Y=dD_X[Y]\) and \(c(Y)=dc_\alpha[Y]\). Clifford multiplication gives the exact bilinear identity

\[
D_Xc(Y)-D_Yc(X)
=2i\sqrt N\,e_\alpha\otimes
\sum_i[X_i,Y_i]_{\mathbb R},
\tag{8}
\]

where \([A,B]_{\mathbb R}=(AB-BA)/i\) is the real compact Lie bracket. A tangent vector is horizontal to the gauge orbit precisely when \(\sum_i[X_i,Y_i]_{\mathbb R}=0\). For such a vector,

\[
D_Yc=Dc(Y).
\tag{9}
\]

This alignment is absent from a generic resolvent derivative estimate. It leads to

\[
\boxed{
d(r_ac)[Y]=(2r_a-1)c(Y)
 +E_a(D_Y)Dc,
}
\tag{10}
\]

\[
E_a(M)=\operatorname{Re}
\bigl[(D+i\sqrt a)^{-1}M(D+i\sqrt a)^{-1}\bigr],
\qquad
\|E_a(M)\|\le\frac{\|M\|}{a}.
\tag{11}
\]

The real part in (11) is the Hermitian part of the matrix. To verify (10), set \(R=(D^2+a)^{-1}\), differentiate \(aRc\), and use (9). The remainder after \((2aR-1)c(Y)\) is

\[
R(D D_YD-aD_Y)R\,Dc,
\]

which is exactly (11) applied to \(Dc\). Both resolvents in (11) have norm at most \(a^{-1/2}\).

At a commuting configuration, \(V=0\) and \(Dc=0\). Therefore (10) becomes the exact spectral-reflection formula

\[
\boxed{d(r_ac)[Y]=(2r_a-1)c(Y),\qquad
\|d(r_ac)[Y]\|\le\sqrt N\,|Y|.}
\tag{12}
\]

There is no \(a^{-1/2}\) loss. After division by \(\sqrt W\), the radial normalization is compatible with this reflection because \(r_ac=c\). It gives

\[
\|dS_{a,\alpha}[Y]\|\le\frac{|Y|}{|X|}
\quad\text{at commuting }X\ne0
\tag{13}
\]

for horizontal \(Y\). The derivative is generally a reflected derivative, rather than zero.

At a general configuration, (10), (1), and the normalization derivative yield

\[
\|dS_{a,\alpha}[Y]\|
\le\frac{2|Y|}{|X|}
+\frac{2\|D_Y\|}{a}\sqrt{\frac VW}.
\tag{14}
\]

One may use \(\|D_Y\|\le3\sqrt2\,|Y|\), from the adjoint spectral-diameter bound and Cauchy–Schwarz over the nine spatial directions. Consequently the horizontal Lipschitz coefficient

\[
\mathcal L_{a,\alpha}(X)
=\sup_{\substack{|Y|=1\\Y\perp T_X(\text{gauge orbit})}}
\|dS_{a,\alpha}[Y]\|
\]

obeys

\[
\boxed{
\mathcal L_{a,\alpha}^2
\le\frac8{|X|^2}+\frac{144V}{a^2W}.
}
\tag{15}
\]

The supremum is understood over the horizontal space at the configuration; no smooth global horizontal frame is chosen. Averaging on the actual exterior gives

\[
\boxed{
\langle\chi_s\mathcal L_{a,\alpha}^2\rangle
\le\frac4{NR_s^2}
+\frac{144v_N(\beta,s)}{a^2R_s^2}.
}
\tag{16}
\]

Thus this coefficient tends to zero uniformly in rank if

\[
0<\kappa<\frac14,
\qquad \frac12+2\kappa<\delta<1.
\tag{17}
\]

The estimate controls an unweighted horizontal derivative coefficient. A commutator with the full kinetic operator also contains momentum contractions, vertical gauge contributions, and second derivatives. Equation (16) alone is not a bound on their actual Gibbs expectations. In particular, it cannot be multiplied by a mean kinetic energy without controlling the resulting correlation.

### Rank-two local formula

The cancellation is explicit on \(X_1=Rt_3,X_2=\varepsilon t_1\), with the remaining matrices zero and \(t_a=\sigma_a/\sqrt2\). For fixed \(\alpha\), put

\[
v_1=\Gamma^1e_\alpha\otimes e_3,
\qquad v_2=\Gamma^2e_\alpha\otimes e_1,
\qquad K=a+2(R^2+\varepsilon^2).
\]

The source is \(c=\sqrt N(Rv_1+\varepsilon v_2)\), and direct diagonalization of the invariant three-dimensional coefficient space gives

\[
r_ac=\sqrt N\left[
\left(R-\frac{4R\varepsilon^2}{K}\right)v_1
+\left(\varepsilon-\frac{4R^2\varepsilon}{K}\right)v_2
\right].
\]

At \(\varepsilon=0\), this yields

\[
\partial_\varepsilon(r_ac)
=\sqrt N\frac{a-2R^2}{a+2R^2}v_2,
\qquad
\|\partial_\varepsilon S_a\|
=\frac1{|R|}\left|\frac{a-2R^2}{a+2R^2}\right|.
\]

The transverse derivative approaches the negative of the unfiltered derivative when \(R^2\gg a\); it is not suppressed to zero. An isolated estimate on the derivative of the filter would instead have a maximum proportional to \(a^{-1/2}\). The exact coefficient above keeps the simultaneous variation of the radial source and cancels that loss.

### Three-axis boundary

A third noncommuting axis gives a genuine cutoff singularity even after the filter is applied to the radial source. Keep fixed \(R,\varepsilon>0\), \(R\ne\varepsilon\), and take

\[
X_1=Rt_3,\qquad X_2=\varepsilon t_1,
\qquad X_3=\zeta t_2.
\]

Add \(v_3=\Gamma^3e_\alpha\otimes e_2\), and identify the full coefficient space with the spinor space tensored with the three color slots specified by \(v_1,v_2,v_3\). With \(J_{123}=\Gamma^1\Gamma^2\Gamma^3\), direct multiplication gives the exact reduction

\[
D=i\sqrt2\,J_{123}\otimes M_\zeta,
\qquad
M_\zeta=\begin{pmatrix}
0&\zeta&\varepsilon\\
\zeta&0&R\\
\varepsilon&R&0
\end{pmatrix},
\qquad D^2=2I\otimes M_\zeta^2.
\]

Here \(J_{123}^2=-I\), and the radial coefficient is \(\sqrt N(R,\varepsilon,\zeta)\) in these three slots. Consequently the filtered coefficient is exactly

\[
r_ac=\sqrt N\,a(aI+2M_\zeta^2)^{-1}
\begin{pmatrix}R\\\varepsilon\\\zeta\end{pmatrix}.
\]

Put \(r^2=R^2+\varepsilon^2\). The characteristic polynomial

\[
\det(\lambda I-M_\zeta)
=\lambda^3-(r^2+\zeta^2)\lambda-2R\varepsilon\zeta
\]

shows that its eigenvalue vanishing at \(\zeta=0\) is

\[
\lambda_0(\zeta)=-\frac{2R\varepsilon}{r^2}\zeta+O(\zeta^3).
\]

The corresponding normalized kernel vector at zero is \(z=(R,-\varepsilon,0)/r\), and the radial source has projection \((R^2-\varepsilon^2)z/r\) onto it. Define

\[
\kappa=\frac{2\sqrt2R\varepsilon}{r^2}.
\]

The small eigenvalue of \(D^2\) is \(\kappa^2\zeta^2+O(\zeta^4)\). At \(\zeta=\sqrt a/\kappa\), differentiating its filter weight therefore gives

\[
\frac{\partial_\zeta(r_ac)}{\sqrt N}
=-\frac{\kappa}{2\sqrt a}
\frac{R^2-\varepsilon^2}{r}z+O(1),
\]

and hence

\[
\boxed{
\frac{\|\partial_\zeta(r_ac)\|}{\sqrt N}
\sim\frac{\sqrt2\,R\varepsilon|R^2-\varepsilon^2|}
{r^3\sqrt a},
\qquad
\|\partial_\zeta S_a\|
\sim\frac{\sqrt2\,R\varepsilon|R^2-\varepsilon^2|}
{r^4\sqrt a}.
}
\]

The finite-dimensional spectral projection and its derivative stay bounded near \(\zeta=0\); the other two eigenvalues stay separated from zero. Their contributions, and the derivative of the source itself, give the displayed \(O(1)\) remainder. The normalization derivative in \(S_a\) is only \(O(\sqrt a)\) on this sequence.

This variation is horizontal at every point of the family: its only component is \(Y_3=t_2\), so \(\sum_i[X_i,Y_i]=[\zeta t_2,t_2]=0\). The example thus rules out a global cutoff-independent horizontal derivative bound, even for the actual filtered radial source. It does not contradict (12), because the limiting two-axis configuration has \(V>0\). Nor does it contradict (16): that is an actual Gibbs average with an expanding exterior cutoff, and the singular spectral layer here has width proportional to \(\sqrt a\). No lower bound on its thermal probability is asserted.

## Complete radial reflection

There is an exact identity retaining angular and cubic terms together for the unfiltered unitary \(S_\alpha=C_\alpha/\sqrt W\). Put

\[
J_{K,\alpha}=i[K_\alpha,C_\alpha],
\qquad J_{L,\alpha}=i[L_\alpha,C_\alpha].
\]

On the physical smooth core away from \(X=0\),

\[
\boxed{
2\sqrt W\,(S_\alpha H_sS_\alpha-H_s)\sqrt W
=J_{K,\alpha}-2J_{L,\alpha}-\frac12.
}
\tag{18}
\]

Indeed,

\[
[C,[H_s,C]]=J_K-2J_L,
\qquad
[\sqrt W,[H_s,\sqrt W]]
=\frac{|\nabla\sqrt W|^2}{N}=\frac12.
\]

Expanding the first double commutator with \(C=\sqrt W S\) proves (18). The positive scalar regulator commutes with \(S\), so it introduces no extra term. Equation (18) packages the angular and cubic current into one actual unitary energy defect, but the combination is \(J_K-2J_L\), whereas the mass Ward current is \(J_K+J_L\).

The fixed-positive-mass Gibbs expectation can equivalently be written

\[
D(S_\alpha\rho S_\alpha\Vert\rho)
=\beta\langle S_\alpha H_sS_\alpha-H_s\rangle
=\frac\beta2\left\langle
\frac{J_{K,\alpha}-2J_{L,\alpha}-1/2}{W}
\right\rangle\ge0.
\tag{19}
\]

The ordering in the final expression is harmless here: the displayed current combination commutes with \(W\). Its finite-mass form expectation follows from \(|\nabla S|=O(|X|^{-1})\), the Hardy inequality in dimension \(9(N^2-1)\ge27\), and the established Gibbs kinetic and polynomial moments. The entropy is preserved under unitary conjugation; (19) does not assume any invariance of the Gibbs state under \(S\).

For a general filtered coefficient, this simple current pairing does not persist. If \(A=C_{a,\alpha}\), \(w_a=A^2\), and \(J_A=i[Q_\alpha,A]\), then

\[
\{J_A,A\}=i[Q_\alpha,w_a]
=\frac1{\sqrt N}
\Gamma^i_{\alpha\gamma}\psi_\gamma^b\,
\partial_{ib}w_a.
\tag{20}
\]

The right side is not generally \(A\). Thus the original radial relation \(SJS=1-J\) cannot be transplanted to a normalized filtered Majorana without the derivative of its scalar square and the associated frame terms.

The new constructive input is (10): physical horizontal alignment cancels the generic spectral-derivative loss at the commuting locus and controls its noncommuting remainder by \(V/W\). Together with (4)–(7), this gives a bounded exterior probe close to an involution and close to commuting with the actual Yukawa operator. Establishing a thermal kinetic estimate for the complete filtered current, or exploiting the different current combination in (18), remains necessary for a full mass-response bound.

The subsequent [full kinetic estimate](dressed-majorana-kinetic.md) controls the bounded probe's complete actual thermal commutator, including second derivatives, vertical gauge directions and Clifford curvature. Its squared norm divided by \(N\) has a uniform mass-integrable envelope. The remaining rank factor and the radius weight in the original current still prevent an unscaled almost-conservation or mass-response conclusion.
