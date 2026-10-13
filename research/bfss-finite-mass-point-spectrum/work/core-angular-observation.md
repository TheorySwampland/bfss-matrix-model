# Exponential angular observation in the natural core

## Result

The thirty-first batch adds a matching lower-degree exclusion: the [two-sided angular band](core-angular-band.md) confines the observed core between two positive multiples of $N^2$. A separate [potential observation](core-potential-observation.md) gives exponential suppression above angular quartic scale $O(N^{-1})$.

The actual global low spectral subspace has an exponentially small high-angular tail in every fixed natural-radius ball. The proof combines a scalar angular energy barrier, a paired angular cutoff commuting with one radial Clifford multiplier, and the invariance of the original spectral subspace under that physical supercharge.

Put

$$
d=N^2-1,\qquad D=9d,\qquad
\mathfrak s_N=\sqrt d\,N^{-1/6},\qquad
\Pi_{N,b}=\mathbf1_{[0,b/(2N)]}(H_N).
\tag{1}
$$

For fixed $b,\rho>0$, there are rank-independent constants such that at sufficiently large rank

$$
\boxed{
\left\|\mathbf1_{\{r\le\rho\mathfrak s_N\}}
\mathbf1_{\{\ell\ge L_\rho d\}}\Pi_{N,b}\right\|
\le C_{b,\rho}e^{-c_{b,\rho}\sqrt{Nd}}.
}
\tag{2}
$$

Here $\ell$ is ordinary harmonic degree, including the complete fermion fiber, and the exponent is of order $N^{3/2}$. Every Spin(9) type, both fermion parities and the continuous spectral subspace are included. The estimate supplies no lower bound on a vector's radial mass in the ball.

A smooth ordinary angular cutoff at another fixed multiple of $d$ has both core norm error and core charge error bounded by the same type of exponential. This strengthens the preceding [power-law observation](core-angular-transfer.md#vanishing-angular-tail-of-the-actual-low-window), using only its angular algebra and a local scalar energy bound. No global radial derivative estimate is needed. A separate Dirichlet argument is in [Chiral core coercivity](core-chiral-coercivity.md). These are thirtieth-batch derivations, pending independent review.

## Paired angular variable

Fix one real unit-spinor physical charge $Q$, with $Q^2=H_N$. In radial half-density coordinates,

$$
\widetilde Q=-\frac{i}{\sqrt2}C
\left(\partial_r-\frac{A+r^3B}{r}\right),
\quad C^2=I,\quad CAC=-A,\quad CBC=-B.
\tag{3}
$$

Set $a=(D-1)/2$ and $\mathsf K=|A|-a$. On ordinary degree $\ell$, this nonnegative paired monogenic degree equals either $\ell$ or $\ell-1$, according to the Dirac branch; the latter branch starts at $\ell=1$. It commutes with ordinary harmonic projections and satisfies

$$
[A,\mathsf K]=[C,\mathsf K]=0.
\tag{4}
$$

The [exact branch rule](core-angular-transfer.md#chiral-angular-pencil) says that $B$ changes $\mathsf K$ by at most two: its same-branch block changes degree by $\pm1$, and its opposite-branch block by $0,\pm2$. Moreover $\|B\|\le2\sqrt2/3$, independently of rank. Decomposing it into those five integer shifts gives, for a fixed smooth $g$ equal to zero below zero and to one above one,

$$
G(t,w)=g((\mathsf K-t)/w),\quad 0\le g\le1,\quad w\ge1,
\qquad
\boxed{
\|[B,G(t,w)]v\|
\le C_gw^{-1}\|\mathbf1_{\{\mathsf K\ge t-2\}}v\|.
}
\tag{5}
$$

Each shift is bounded by a universal multiple of $\|B\|$, by orthogonality of its degree blocks. Its coefficient difference is bounded by $2\|g'\|_\infty/w$. Below input degree $t-2$ both cutoff values vanish, which proves the support restriction in (5). No angular multiplicity factor is introduced.

These angular operators are contractions for the scalar gradient form on a ball. They act within ordinary harmonic degrees, commute with radius and contract each angular fiber. They preserve gauge invariance. They need not commute with Spin(9) for the selected charge label; the final projection in (2) does.

## High-angular form gap

Fix $0<\rho_0<\rho_1$, put $R=\rho_1\mathfrak s_N$, $r_{\rm in}=\rho_0\mathfrak s_N$ and $L_0=\lceil\Lambda d\rceil$. The exact physical form, using $V\ge0$ and $F(X)\ge-\kappa_Nr$ with $\kappa_N=4\sqrt{2Nd}$, gives

$$
q_H[w]\ge
\left(\frac{L_0(L_0+D-2)}{2R^2}-\kappa_NR\right)\|w\|^2
\tag{6}
$$

whenever $w$ is supported in $B_R$ and has ordinary degree at least $L_0$. Choose the fixed $\Lambda$ with a strict margin in

$$
\Lambda(\Lambda+9)>8\sqrt2\,\rho_1^3.
\tag{7}
$$

Since $\kappa_N\mathfrak s_N^3=4\sqrt2\,d^2$, at sufficiently large rank this gives

$$
\boxed{
q_H[w]\ge \gamma_{\rho_1}\frac{d^2}{R^2}\|w\|^2
=:\nu_N^2\|w\|^2.
}
\tag{8}
$$

The same estimate applies to paired degree at least $L_0$, which implies the stated ordinary degree restriction. Thus $\nu_N\asymp N^{7/6}$. This is a local form estimate, not a global gap.

On the bounded ball, the matrix potential is bounded and the physical compact form domain is the gauge-invariant part of $H^1_0$. The angular contractions and radial Lipschitz multipliers preserve it. Hence (6)--(8) apply to their products with global form vectors. The commutator formulas below hold first on smooth annular cores and extend by the gradient contraction and form closure. Exhaustion toward the origin is legitimate in dimension $D>2$; no boundary condition is added to the original global operator.

## Nested cutoff

Take an integer $1\le J\le d/8$, and set

$$
w=\frac d{2J}\ge4,\qquad
h=\frac{R-r_{\rm in}}J,\qquad r_j=R-jh.
\tag{9}
$$

Choose radial contractions $\chi_j$ equal to one for $r\le r_j$, zero for $r\ge r_{j-1}$, with $|\chi_j'|\le C/h$. Define

$$
t_j=L_0+(j-1)(w+2),\qquad
G_j=g((\mathsf K-t_j)/w),\qquad
X_j=\chi_jG_j\quad(1\le j\le J),\qquad X_0=I.
\tag{10}
$$

For $j\ge2$, $\chi_{j-1}$ is one on the support of $\chi_j$ and its derivative. Also $G_{j-1}=1$ at paired degrees at least $t_j-2$. Therefore every input of the commutator can be inserted through the previous cutoff. Equations (3)--(5) give exactly

$$
[\widetilde Q,X_j]
=-\frac{i}{\sqrt2}C\chi_j'G_j
+\frac{i}{\sqrt2}C\chi_jr^2[B,G_j],
\qquad
\boxed{
\|[\widetilde Q,X_j]u\|
\le C(h^{-1}+R^2w^{-1})\|X_{j-1}u\|.
}
\tag{11}
$$

There is no angular first-order term or derivative of the input vector, because $G_j$ commutes with both $A$ and $C$. The degree margin of two in (10) is required for the exact support insertion. At the first step the same bound holds with the full input norm.

## Actual spectral absorption

Let $E=b/(2N)$ and $m_j=\|X_j\Pi_{N,b}\|$, with $m_0=1$. The physical identity $Q^2=H_N$ implies that $Qu$ lies in the same original spectral subspace whenever $u$ does, and $\|Qu\|\le\sqrt E\|u\|$. For a unit vector in that subspace,

$$
\begin{aligned}
\nu_N\|X_ju\|
&\le\|QX_ju\|\\
&\le\|X_jQu\|+
 C(h^{-1}+R^2w^{-1})\|X_{j-1}u\|\\
&\le\sqrt E\,m_j+C(h^{-1}+R^2w^{-1})m_{j-1}.
\end{aligned}
\tag{12}
$$

Taking the supremum before absorption proves

$$
\boxed{
m_j\le
\frac{C(h^{-1}+R^2w^{-1})}{\nu_N-\sqrt E}\,m_{j-1}.
}
\tag{13}
$$

For large rank, $\sqrt E\le\nu_N/2$. The spectral term in (12) uses the same observation norm $m_j$ as the left side. In particular, no local pointwise inequality for $H_Nu$ is assumed.

The ratio in (13) is bounded by

$$
C_{\rho_0,\rho_1}J\left(\frac1d+\frac{R^3}{d^2}\right)
=C_{\rho_0,\rho_1}J
\left(\frac1d+\frac{\rho_1^3}{\sqrt{Nd}}\right).
\tag{14}
$$

Choose $J=\lfloor c_{\rho_0,\rho_1}\sqrt{Nd}\rfloor$, with a sufficiently small fixed positive coefficient. At large rank this obeys $J\le d/8$ and makes (14) at most $1/2$. Consequently

$$
m_J\le2^{-J}\le C e^{-c\sqrt{Nd}}.
\tag{15}
$$

The final angular transition ends below a fixed multiple of $d$:

$$
t_J+w=L_0+d/2+2(J-1)\le L_0+3d/4.
\tag{16}
$$

Thus $G_J=1$ whenever $\mathsf K\ge L_0+d$, while $\chi_J=1$ inside $r_{\rm in}$. Ordinary degree sufficiently larger than $L_0+d$ lies in this region since $\mathsf K$ equals $\ell$ or $\ell-1$. The corresponding radial-angular observation is supported where $X_J=I$, and (15) proves (2), taking for example $\rho_0=\rho$, $\rho_1=2\rho$.

The proof uses only one charge and no Clifford trace. The final observation is symmetry invariant and applies on the full original physical Hilbert space.

## Charge-accurate finite angular observation

Let $P_L=p(\ell/L)$ be a smooth ordinary degree cutoff, equal to one below $L$ and zero above $2L$. Choose $L$ to be a fixed multiple of $d$ strictly beyond the threshold in (2). The cubic ordinary harmonic bandwidth and exact angular charge identity give

$$
\begin{aligned}
\|[P_L,B_\alpha]v\|
&\le CL^{-1}\|\mathbf1_{\{\ell\ge L-3\}}v\|,\\
\widetilde Q_\alpha P_L
&=C_\alpha P_LC_\alpha\widetilde Q_\alpha
-\frac{i}{\sqrt2}C_\alpha r^2[P_L,B_\alpha].
\end{aligned}
\tag{17}
$$

It follows that

$$
\boxed{\begin{aligned}
\|\mathbf1_{\{r\le\rho\mathfrak s_N\}}(I-P_L)\Pi_{N,b}\|
&\le C e^{-c\sqrt{Nd}},\\
\|\mathbf1_{\{r\le\rho\mathfrak s_N\}}
r^2[P_L,B_\alpha]\Pi_{N,b}\|
&\le C e^{-c\sqrt{Nd}}.
\end{aligned}}
\tag{18}
$$

The prefactor $R^2/L=O(N^{-1/3})$ is harmless, and the constant can be chosen uniformly over the sixteen basis charges. For a real radial cutoff $\chi$ supported in that ball and $|\chi|\le1$, this proves on the actual spectral range

$$
\sqrt{q_H[P_L\chi u]}
\le\sqrt{q_H[\chi u]}+
C e^{-c\sqrt{Nd}}\|u\|.
\tag{19}
$$

A radial cutoff scaled with $\mathfrak s_N$ has its own scalar charge cost $O(\mathfrak s_N^{-1})$. The angular error is exponentially smaller. The absolute norm estimate (18) does not make $P_L\chi$ injective on the global low band, because vectors may have negligible mass in the ball.

## Scope

This result supplies neither a low-level count in the retained angular system nor an outer-radius bound or a distinction between point and continuous spectrum. A conclusion about exact positive eigenvalues still needs the unresolved radial capture or propagation argument and the retained interacting core dynamics.

The spectral absorption in (12)--(13) cannot be copied to an arbitrary Dirichlet low eigenspace by using its formal selected charge: that charge need not preserve the Dirichlet Hamiltonian domain or its spectral range. The companion Dirichlet estimate uses its own Hamiltonian argument. Both statements retain their actual operator realizations.
