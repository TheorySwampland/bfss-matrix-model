# Four-color obstruction

Date: 2026-10-12. Status: a new complete algebraic derivation, pending independent review. The root [ENTRY.md](../ENTRY.md) and current [STATUS.md](../STATUS.md) were read in full. The normalization is that of [the research problem](../input/69-bfss-higher-rank-excited-states.md). This note extends the earlier [family-specific obstruction](anisotropic-binding.md) to every paired, trace-orthogonal SU(3) color four-frame. It proves no absence theorem for the full quantum Hamiltonian.

## Result

Let $A_0,A_1,A_2,A_3$ be pairwise trace-orthogonal traceless Hermitian $3\times3$ matrices. Order their squared norms as

$$
q_0\ge q_1\ge q_2\ge q_3\ge0,
\qquad q_i=\operatorname{Tr}A_i^2.
$$

Then the quartic potential satisfies the sharp inequality

$$
\boxed{
V:=\frac12\sum_{i<j}\|[A_i,A_j]\|_{\mathrm{HS}}^2
\ge q_2q_3+\frac{q_0q_1}{q_0+q_1}(q_2+q_3).
}
\tag{1}
$$

The zero configuration uses the continuous convention for the fraction. Consequently every paired four-plane configuration with complete angular spectrum $\lambda_1\ge\lambda_2\ge\lambda_3\ge\lambda_4\ge0$ satisfies

$$
\boxed{
H_{\mathrm{paired}}\ge F(\lambda_2,\lambda_3,\lambda_4),
}
\tag{2}
$$

where $F$ is the exact SU(2) classical minimum in [su2-classical-minimum.md](su2-classical-minimum.md). The right side is the exact classical SU(2)+1 breakup infimum and the sharp leading coefficient of the ordinary quantum SU(3) exterior threshold, as derived in [su2-semiclassical-trial.md](su2-semiclassical-trial.md).

For $\lambda_3>0$, inequality (2) is strict at every finite paired configuration. Its infimum is nevertheless exactly $F(\lambda_2,\lambda_3,\lambda_4)$, approached by the reducible channel. Thus changing the color four-frame, its radii, or the angular anisotropy cannot produce classical binding anywhere in the paired ansatz. This includes all earlier paired numerical searches.

## Trace identity

Every traceless Hermitian $3\times3$ matrix obeys

$$
\operatorname{Tr}A^4=\frac12(\operatorname{Tr}A^2)^2.
\tag{3}
$$

Indeed, its real eigenvalues $x,y,z$ satisfy $x+y+z=0$, and the scalar fourth-power identity follows by substituting $z=-x-y$. No assumption about a shared eigenbasis for different matrices is used.

Polarize (3) in $A+tB$. The coefficient of $t^2$ gives

$$
4\operatorname{Tr}(A^2B^2)+2\operatorname{Tr}(ABAB)
=\operatorname{Tr}A^2\operatorname{Tr}B^2
+2(\operatorname{Tr}AB)^2.
$$

When $\operatorname{Tr}AB=0$, this yields

$$
\|[A,B]\|_{\mathrm{HS}}^2
=2\operatorname{Tr}(A^2B^2)-2\operatorname{Tr}(ABAB)
=6\operatorname{Tr}(A^2B^2)-q_Aq_B.
\tag{4}
$$

Let

$$
Q=\sum_iq_i,\qquad S=\sum_iA_i^2,
\qquad D_i=A_i^2-\frac{q_i}{3}\mathbf1.
$$

Summing (4), then applying (3) individually, gives the exact identity

$$
\begin{aligned}
V
&=\frac32\operatorname{Tr}(S^2)-\frac12\sum_iq_i^2-\frac{Q^2}{4}\\
&=\frac{Q^2}{4}-\frac12\sum_iq_i^2
 +\frac32\left\|\sum_iD_i\right\|_{\mathrm{HS}}^2.
\end{aligned}
\tag{5}
$$

Moreover each $D_i$ is traceless Hermitian and

$$
\|D_i\|_{\mathrm{HS}}^2
=\operatorname{Tr}A_i^4-\frac{q_i^2}{3}
=\frac{q_i^2}{6}.
\tag{6}
$$

## Potential bound

Write $a=q_0,b=q_1,c=q_2,d=q_3$ and first suppose $a\ge b+c+d$. By the reverse triangle inequality and (6),

$$
\frac32\left\|\sum_iD_i\right\|_{\mathrm{HS}}^2
\ge\frac14(a-b-c-d)^2.
$$

Substitution in (5) simplifies to

$$
V\ge bc+bd+cd
\ge\frac{ab}{a+b}(c+d)+cd.
\tag{7}
$$

Now suppose $a\le b+c+d$. Set

$$
p=a+b,\qquad r=a-b,\qquad s=c+d.
$$

Ordering implies $p\ge s$, while this case gives $s\ge r\ge0$. Drop the nonnegative squared norm from (5), and denote the remaining term by $L=Q^2/4-\tfrac12\sum_iq_i^2$. A direct factorization gives

$$
L-\left[cd+\frac{ab}{a+b}(c+d)\right]
=\frac{(p-s)(ps-r^2)}{4p}\ge0.
\tag{8}
$$

The last sign follows from $p\ge s\ge r\ge0$. Equations (7) and (8) prove (1), including zero radii by continuity.

If $q_2>0$, equality in (1) requires all four radii to be equal and $S$ to be scalar. To see this, the first case has the strictly positive excess $(b-ab/(a+b))(c+d)$. In the second case, $ps-r^2>0$ when $b,c>0$, so (8) can vanish only if $p=s$. The ordered radii then all agree. Equality in (5) also requires $\sum_iD_i=0$.

## Sharpness

The equal-radius equality case is explicit. Let $\omega=e^{2\pi i/3}$, let $Z=\operatorname{diag}(1,\omega,\omega^2)$, and let $X$ be the cyclic shift matrix on $\mathbb C^3$. Define

$$
B_0=\frac{Z+Z^\dagger}{\sqrt6},\quad
B_1=\frac{Z-Z^\dagger}{i\sqrt6},\quad
B_2=\frac{X+X^\dagger}{\sqrt6},\quad
B_3=\frac{X-X^\dagger}{i\sqrt6}.
$$

These four matrices are traceless Hermitian and trace orthonormal. The first two commute, the last two commute, and

$$
\sum_{i=0}^3 B_i^2=\frac43\mathbf1.
$$

For $A_i=\sqrt q B_i$, equation (5) gives $V=2q^2$, exactly the right side of (1). They are two orthogonal Cartan planes in the color algebra. This supplies an exact realization of the equal-radius finite shape observed in the earlier numerical search.

For four unit paired angular momenta, its energy is $2/q+2q^2$, minimized at $q=2^{-1/3}$ with value $3\,2^{1/3}$. This verifies the old finite-well coefficient algebraically. It is above the breakup coefficient $9\,2^{-4/3}$ by the ratio $2^{5/3}/3\simeq1.058267$.

## Energy comparison

At one instant, the paired ansatz has one coordinate color matrix $A_i$ in each of four orthogonal spatial two-planes and the corresponding momentum $\lambda_i A_i/q_i$ in its partner direction. It satisfies Gauss law termwise. Its kinetic energy is

$$
T=\frac12\sum_{i=0}^3\frac{l_i^2}{q_i},
$$

where $(l_i)$ is some assignment of the ordered angular values $(\lambda_1,\lambda_2,\lambda_3,\lambda_4)$. Rearrangement assigns larger angular values to larger radii to obtain a lower bound. Then $\lambda_1\ge\lambda_2$ gives

$$
\begin{aligned}
T
&\ge\frac{\lambda_1^2}{2q_0}+\frac{\lambda_2^2}{2q_1}
 +\frac{\lambda_3^2}{2q_2}+\frac{\lambda_4^2}{2q_3}\\
&\ge\frac{\lambda_2^2}{2h}
 +\frac{\lambda_3^2}{2q_2}+\frac{\lambda_4^2}{2q_3},
\qquad h=\frac{q_0q_1}{q_0+q_1}.
\end{aligned}
$$

Combining this with (1) produces precisely one admissible value of the SU(2) minimization functional:

$$
H\ge\frac{\lambda_2^2}{2h}+\frac{\lambda_3^2}{2q_2}
 +\frac{\lambda_4^2}{2q_3}+h(q_2+q_3)+q_2q_3
\ge F(\lambda_2,\lambda_3,\lambda_4).
$$

No ordering of the effective radii $(h,q_2,q_3)$ is required to invoke this last infimum.

For positive threshold, $\lambda_3>0$ and a finite paired configuration has $q_2>0$. Energy equality would require equality in the potential bound, hence $q_i=q>0$, and would require $(h,q_2,q_3)=(q/2,q,q)$ to minimize $F$ for $(\lambda_2,\lambda_3,\lambda_4)$. Its stationarity equations would imply

$$
\lambda_2^2=q^3,\qquad
\lambda_3^2=3q^3,
$$

contradicting $\lambda_2\ge\lambda_3>0$. If $\lambda_4=0$, a positive third effective radius cannot minimize $F$ either. Thus every finite paired configuration has strict excess. A commuting U(1) radius tending to infinity in an SU(2)$\oplus$U(1) frame gives the sharp infimum.

## Full-coordinate scope

Identity (5) and the reverse-triangle estimate hold for any number of trace-orthogonal traceless Hermitian SU(3) matrices. An orthogonal spatial rotation diagonalizes the coordinate Gram matrix of an arbitrary nine-matrix configuration, leaving at most eight nonzero orthogonal color matrices. Thus every SU(3) coordinate configuration obeys

$$
V\ge\frac{Q^2}{4}-\frac12\sum_iq_i^2
 +\frac14\left(q_{\max}-\sum_{j\ne\max}q_j\right)_+^2.
\tag{9}
$$

In particular, if the largest radius dominates the sum of all others, (9) becomes the sum of pair products among the remaining radii.

The step that remains special to the paired ansatz is the kinetic estimate. General Gauss law is only the vanishing of the SU(3) commutator projection of $X^TP$; it does not make the entire matrix $X^TP$ symmetric. Momentum can lie within the coordinate span and still satisfy Gauss law. Such motion changes the relation between the coordinate radii and the four skew singular values of angular momentum. Neither (1) nor (9) supplies the missing general kinetic reduction.

The subsequent [full classical obstruction](full-classical-obstruction.md) closes this gap by nuclear majorization and exchange concavity, without asserting the paired kinetic estimate for general momenta. It proves the same energy bound for arbitrary SU(3) coordinates and momenta, even without Gauss law, and establishes strictness at every finite configuration when $\lambda_3>0$.

The [focused search](focused-anisotropic-search.md) retains numerical tests of that additional freedom and an explicit exactly Gauss-constrained construction. They found no subthreshold point but do not establish a global full-phase-space inequality. The subsequent [unpaired relative equilibrium](unpaired-relative-equilibrium.md) gives exact stationary solutions with four positive angular values and $X^TP\ne0$, while proving an energy excess for that family. Thus stationarity alone does not force paired geometry. A reduction using the minimizing property, or a new kinetic inequality using the weaker SU(3) Gauss constraint, is still needed before claiming a global classical SU(3) obstruction.
