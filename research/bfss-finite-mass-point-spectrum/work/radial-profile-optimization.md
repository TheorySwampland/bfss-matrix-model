# Radial profile optimization

## Result

The subsequent [actual radial charge profile](radial-charge-profile.md) expresses the remaining BFSS profile term as $-\langle M_\xi'\rangle$ for every real charge label and retains all 135 polarized angular constraints. Their common principal-symbol vacuum prevents an immediate elliptic angular bound. That new structure has not yet improved the rank estimate; the scalar limitation established here remains in force for these scalar inputs.

Optimizing the radial multiplier does not evade the scalar limitation in [Radial energy from negative weight](radial-negative-weight.md). In that exact comparison, even the infimum over all nonzero compactly supported smooth radial multipliers has the same leading energy:

$$
\boxed{
\inf_\chi
\frac{2\|\chi\Phi_{\rm c}'+\chi'\Phi_{\rm c}/2\|^2}
{\|\chi\Phi_{\rm c}\|^2}
=\left(4\,3^{1/3}+o(1)\right)N^{1/3}.
}
\tag{1}
$$

Thus the limitation concerns the whole optimized radial family, not only the uncut state. The comparison is scalar, not a BFSS state. Equation (1) gives no lower bound for the actual BFSS family.

For the actual zero state, there is an exact one-dimensional profile identity retaining both radial probability and the changing angular spinor. It identifies the additional information that would be needed to improve the trial estimate. These are twenty-third-batch derivations, pending independent review.

## Actual profile form

Let $\mathcal K$ be the spherical fermion Hilbert space and write

$$
\Phi(r)=r^{(D-1)/2}\Omega_N(r\cdot)\in\mathcal K,
\qquad
f(r)=\|\Phi(r)\|_{\mathcal K},
\qquad
v(r)=\Phi(r)/f(r).
\tag{2}
$$

Work on an interval where $f>0$, with compactly supported real $\chi$. Local smoothness justifies the following differentiations on that interval. No global positivity or quantitative estimate for $f$ is needed for the local identity. Define

$$
h=\frac{f'}f,\qquad
G=\|v'\|_{\mathcal K}^2,\qquad
k=\chi f,\qquad
m_\chi=\|\chi\Phi\|^2=\|k\|^2.
\tag{3}
$$

Normalization gives $\operatorname{Re}\langle v,v'\rangle=0$. Exactly,

$$
\chi\Phi'+\frac{\chi'}2\Phi
=\frac12(k'+hk)v+kv'.
\tag{4}
$$

Consequently the actual radial trial budget from [Selected ground energy equivalence](selected-ground-equivalence.md) is

$$
\boxed{
s_\chi^2:=2\left\|\chi\Phi'+\frac{\chi'}2\Phi\right\|^2
=\frac12\int|k'+hk|^2\,dr
+2\int G|k|^2\,dr.
}
\tag{5}
$$

The angular spinor derivative is retained in $G$. The derivative of the scalar radial probability alone does not equal the complete trial energy.

Put $A=\partial_r+h$ and $A^*=-\partial_r+h$ on the compact interval core. The exact factorization identity is

$$
A^*A=AA^*-2h',
\qquad
\|A^*k\|^2=\int|\chi'|^2f^2\,dr=:b_\chi^2.
\tag{6}
$$

Integrating by parts in (5) therefore gives the useful alternative

$$
\boxed{
s_\chi^2
=\frac12b_\chi^2
+\int(2G-h')|k|^2\,dr.
}
\tag{7}
$$

In particular,

$$
\frac{s_\chi^2}{m_\chi}
\ge\inf_{\operatorname{supp}\chi}(2G-h').
\tag{8}
$$

The infimum in (8) need not be positive for an arbitrary actual profile. The exact nonnegative expression is (5). Neither the negative-moment estimates nor the radial barrier determine the sign or size of $h'$ or the function $G$.

Conversely, a successful choice of $k$ must control both terms of (5), as well as the cutoff budget needed by the selected trial. In the same notation that budget is

$$
\frac{b_\chi^2+c_\chi^2}{m_\chi}
=
\frac{\|A^*k\|^2+\|r^{-1}k\|^2}{\|k\|^2},
\qquad c_\chi=\|\chi\Phi/r\|.
\tag{9}
$$

The actual comparison
$s_\chi^2-C(b_\chi^2+c_\chi^2)\le\mathfrak E_\chi
\le15s_\chi^2+C(b_\chi^2+c_\chi^2)$
therefore cannot be turned into a low-energy trial by optimizing a scalar probability factor while discarding the angular spinor derivative or cutoff cost. Equations (5)--(9) give the complete radial variational problem on each positive-profile interval; they do not solve it for BFSS.

## Optimized scalar comparison

For the scalar factorization already constructed, the normalized half-density is

$$
f_{\rm c}(r)=C r^{(D-1)/2}e^{-gr^3/3},
\qquad g=\frac{2\kappa_N}{D+1},
\qquad G=0.
\tag{10}
$$

It is positive for all $r>0$. Thus

$$
h=\frac{D-1}{2r}-gr^2,
\qquad
-h'=\frac{D-1}{2r^2}+2gr.
\tag{11}
$$

The latter function has its unique minimum at
$r_c^3=(D-1)/(2g)$, with value

$$
\mu_N=3\,2^{-1/3}g^{2/3}(D-1)^{1/3}.
\tag{12}
$$

The square in (7) is nonnegative. Therefore every compactly supported nonzero $\chi$ obeys

$$
\boxed{\quad
s_\chi^2/m_\chi\ge\mu_N.
\quad}
\tag{13}
$$

This lower bound uses the full derivative square through the factorization; merely discarding the derivative term in the expanded Schrödinger potential would lose a factor two.

For the matching upper bound, exhaust the constant multiplier $\chi=1$ by compact radial cutoffs. The scalar state decays exponentially at infinity and has regular power behavior at the origin, so the derivative cutoff costs vanish. The exact uncut calculation from the preceding note gives

$$
\inf_\chi\frac{s_\chi^2}{m_\chi}
\le\mathfrak D_{\rm c}
=\frac{3D-5}{2}
\left(\frac{2g}{3}\right)^{2/3}
\frac{\Gamma((D-2)/3)}{\Gamma(D/3)}.
\tag{14}
$$

With $D=9(N^2-1)$ and $\kappa_N=4\sqrt{2N(N^2-1)}$, direct scaling and the gamma ratio give

$$
\mu_N=\left(4\,3^{1/3}+o(1)\right)N^{1/3},
\qquad
\mathfrak D_{\rm c}=\left(4\,3^{1/3}+o(1)\right)N^{1/3}.
\tag{15}
$$

The two-sided bound (13)--(15) proves (1). It covers multipliers depending on $N$ and arbitrary radial support; imposing additional annular-mass or cutoff-cost constraints cannot lower this infimum.

## Scope

The scalar comparison satisfies the weighted homogeneous equation, sharp Yukawa norm bound, and full radial response identities recorded in the preceding note. Even optimizing the entire radial multiplier family under those inputs does not improve the rank power. It has no actual BFSS matrix algebra, fermion module or sixteen-charge realization, so it supplies no negative conclusion about the BFSS optimized family.

For BFSS, (7) isolates a concrete remaining quantity: the competition between the radial logarithmic curvature $-h'$ and the angular spinor variation $2G$, together with the derivative cutoff cost. A proved matrix-specific profile estimate could change the conclusion. The existing inverse moments and radial derivative upper bound do not yet provide one, and even a successful trial estimate would require a separate argument for exact positive point spectrum.
