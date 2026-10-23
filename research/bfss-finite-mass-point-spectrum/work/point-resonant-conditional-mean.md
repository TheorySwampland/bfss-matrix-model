# The physical resonant conditional mean

## Result and scope

The simultaneous resonant projection of a scalar position response is an actual completely positive conditional mean over the normalized physical charges. Its positive mean is carried by the original physical energy atom. Its Kadison variance is exactly the response lost to the other charge polarizations, including the zero-energy component. These identities explain why positivity and a lower bound for the whole response outside the energy atom do not yet force a nonzero resonant Ward source.

Fix a primitive positive physical point multiplet

$$
H\Psi=E\Psi,\qquad E=q^2>0,\qquad
Q_\alpha\Psi=q\Psi\Gamma_\alpha,\qquad
\|\Psi\|_{\rm col}=1.
\tag{1}
$$

The charge multiplet need not be irreducible. All traces below use its normalized column convention. Put

$$
P_+=\mathbf1_{(0,\infty)}(H),\qquad
L_\alpha=Q_\alpha H^{-1/2}P_+,\qquad
f=r^2/2,\quad F=f\Psi,\quad a=\langle f\rangle_\Psi=m_2/2.
\tag{2}
$$

The $L_\alpha$ are unitary Clifford generators on $\mathcal H_+=P_+\mathcal H$. For an ordered subset $A=\{a_1<\cdots<a_k\}$ of $\{1,\ldots,16\}$, write $L_A=L_{a_1}\cdots L_{a_k}$, and use $L_\varnothing=I_{\mathcal H_+}$. Define, initially for bounded operators $B$ on the full physical Hilbert space,

$$
\mathcal E(B)=2^{-16}\sum_A L_A(P_+BP_+)L_A^*.
\tag{3}
$$

This is a unital completely positive map into the commutant of all $L_\alpha$ on $\mathcal H_+$. Its restriction to operators on $\mathcal H_+$ is the conditional expectation onto that commutant. On the actual point multiplet,

$$
\boxed{
\mathcal E(f)\Psi=\mathscr P^{\rm ph}F,\qquad
\langle\Psi,\mathcal E(f)\Psi\rangle_{\rm col}=a,\qquad
\langle\Psi,\mathcal E(f^2)\Psi\rangle_{\rm col}=\|F\|_{\rm col}^2.
}
\tag{4}
$$

The unbounded meanings in (4) are specified below. In particular,

$$
\boxed{
\langle\Psi,\mathcal E(f^2)\Psi\rangle_{\rm col}
-\|\mathcal E(f)\Psi\|_{\rm col}^2
=\|(I-\mathscr P^{\rm ph})F\|_{\rm col}^2.
}
\tag{5}
$$

The physical zero component belongs to the right side. It is not removed by silently replacing $f^2$ with $(P_+fP_+)^2$.

This is a batch-82 derivation, pending independent review. It uses the actual physical charge representation, primitive domains, and [quadratic Ward identity](point-quadratic-ward-resonance.md), without a substitute spectral measure or a model state.

## Finite charge averaging and domain

Conjugation by different $L_\alpha$ commutes, since their Clifford sign disappears under conjugation. Averaging those sixteen commuting involutions gives (3). Its fixed operators commute with every $L_\alpha$. Each summand is completely positive, and $\mathcal E(I_{\mathcal H})=I_{\mathcal H_+}$. This proves the stated bounded-operator assertions.

Let $\Gamma_A=\Gamma_{a_1}\cdots\Gamma_{a_k}$. The exact point equation implies

$$
L_A^*\Psi=\Psi\Gamma_A^*.
\tag{6}
$$

Consequently, for every bounded physical operator $B$,

$$
\mathcal E(B)\Psi
=2^{-16}\sum_A L_AP_+B\Psi\Gamma_A^*
=\mathscr P^{\rm ph}(B\Psi).
\tag{7}
$$

The last equality is the finite-group formula for the orthogonal projection onto the simultaneous left/right intertwiner space. It agrees with the product of the sixteen commuting charge involution projections. Taking the normalized column trace and using cyclicity under every right $\Gamma_A$ gives

$$
\langle\Psi,\mathcal E(B)\Psi\rangle_{\rm col}
=\langle\Psi,B\Psi\rangle_{\rm col}.
\tag{8}
$$

For $f\ge0$, use the bounded truncations $f_L=\min(f,L)$. The nonnegative forms

$$
\mathfrak e_f[u]
=2^{-16}\sum_A\|f^{1/2}P_+L_A^*u\|^2,
\qquad u\in\mathcal H_+,
\tag{9}
$$

with their common maximal form domain, are the monotone limit of $\mathcal E(f_L)$. Their finite sum is closed. Its domain is dense for these actual charges: take $u=b(H)v$, with $b\in C_c^\infty((0,\infty))$ and $v$ in the compact smooth physical core. Each $L_A b(H)$ is a finite product of smooth charge functions with energy support away from zero. The accepted finite-propagation radial locality of those functions gives every polynomial position moment on such compact input. These vectors therefore belong to all the form domains in (9), and their union is dense in $\mathcal H_+$ as the filters exhaust positive energy. This uses the actual smooth charge calculus, as in [total-coordinate transport](stopped-free-clifford-transport.md#a-physical-radial-graph-estimate), rather than an abstract assertion about intersections of dense domains. The associated positive operator is denoted by $\mathcal E(f)$.

For the particular point multiplet no abstract domain inference is needed. Primitive regularity gives $f\Psi,f^2\Psi\in L^2$, and (6) shows that every term $L_AP_+fP_+L_A^*\Psi$ is an actual $L^2$ vector. Testing (9) against its form domain identifies their finite sum as the operator value on $\Psi$. Thus $\Psi\in D(\mathcal E(f))$ and similarly $\Psi\in D(\mathcal E(f^2))$. Dominated convergence of the finite sums proves (4).

The two expectations in (5) are therefore well defined without assigning $\Psi$ an unnecessary domain for $\mathcal E(f)^2$. The squared norm $\|\mathcal E(f)\Psi\|^2$ is its quadratic-form meaning.

## Positive variance and the zero component

For bounded real $B$, the Schwarz inequality for (3) reads

$$
\mathcal E(B^2)-\mathcal E(B)^2\ge0.
\tag{10}
$$

A direct proof uses the isometry from $\mathcal H_+$ into the direct sum of $2^{16}$ copies of the full physical Hilbert space with components $2^{-8}P_+L_A^*$. Compression of diagonal multiplication by $B$ gives (3); the difference in (10) is the compression of $B(I-VV^*)B$ and is nonnegative.

Apply this construction to $f_L$ and then use the actual point-domain convergence. Equations (4) and (7), together with orthogonality of $\mathscr P^{\rm ph}$, prove (5). The underlying compression is from the full physical Hilbert space. In particular,

$$
P_+f^2P_+
=(P_+fP_+)^2+P_+fP_0fP_+,
\qquad P_0=I-P_+,
\tag{11}
$$

as forms on the required domain. The second nonnegative term contributes the physical zero-state response. Formula (11) is why a conditional mean formed only from $(P_+fP_+)^2$ would not give (5).

Let $P_E=\mathbf1_{\{E\}}(H)$ and denote

$$
\begin{aligned}
s_{\rm all}&=\|(I-P_E)F\|^2,\\
s_{\rm res}&=\|(I-P_E)\mathscr P^{\rm ph}F\|^2,\\
D_f&=\|(I-\mathscr P^{\rm ph})F\|^2,\qquad
D_{f,E}=\|P_E(I-\mathscr P^{\rm ph})F\|^2.
\end{aligned}
\tag{12}
$$

The physical spectral projections commute with the charge polarization. Exact orthogonal decomposition gives

$$
\boxed{s_{\rm res}=s_{\rm all}-D_f+D_{f,E}.}
\tag{13}
$$

Thus positivity of the conditional mean does not identify the whole off-atom response with its resonant part.

## Actual bound on the polarization variance

Set $\mathcal D_\alpha=Q_\alpha-q\mathsf R_\alpha$, where $\mathsf R_\alpha T=T\Gamma_\alpha$. The actual scalar symbol gives

$$
\operatorname{av}_\alpha\|\mathcal D_\alpha F\|^2
=\operatorname{av}_\alpha\|[Q_\alpha,f]\Psi\|^2
=a.
\tag{14}
$$

On a positive-energy joint sector with $j\ge1$ negative charge signs and $s=\sqrt\lambda$, the normal-operator coefficient is

$$
d_j(s)=(s-q)^2+\frac{qs}{4}j
\ge d_1(s)
=\left(s-\frac{7q}{8}\right)^2+\frac{15q^2}{64}.
\tag{15}
$$

At the separate physical zero atom the coefficient is $q^2$, which also exceeds $15q^2/64$. Hence the complete nonresonant complement obeys

$$
\boxed{
\operatorname{av}_\alpha\mathcal D_\alpha^2
\ge\frac{15E}{64}(I-\mathscr P^{\rm ph}),
\qquad
D_f\le\frac{64a}{15E}.
}
\tag{16}
$$

This improves the coarser normal-gap constant without imposing a fermion-parity or Spin(9) restriction. It is an actual operator inequality. The location of its scalar minimum is not asserted to be a BFSS response state.

The [whole off-atom response theorem](point-reduced-quadratic-response.md) supplies $s_{\rm all}\ge B(a,c,E)$ from $c=9\langle V_B\rangle+E$, where its explicit lower bound always satisfies $B(a,c,E)<3a/E$. Substituting only that bound and (16) into (13) cannot force $s_{\rm res}>0$: the resulting lower estimate is at most $(3-64/15)a/E<0$ before the nonnegative but uncontrolled $D_{f,E}$ is added. This is a precise limitation of those actual estimates. It does not assert that the true resonant response vanishes, or that the separate bounds can be simultaneously saturated by a physical state.

## The positive mean is at the killed atom

The positive expectation in (4) has an exact location:

$$
\langle\Psi,\mathcal E(f)\Psi\rangle_{\rm col}
=\langle\Psi,P_E\mathcal E(f)P_E\Psi\rangle_{\rm col}
=a>0.
\tag{17}
$$

Both outer vectors lie in the original energy atom. Therefore this positive mean supplies no expectation outside that atom. This remains true for every bounded positive physical multiplier and for admissible unbounded positive multipliers by the same finite-group domain argument. Merely replacing $r^2/2$ by another positive scalar observable does not change that location.

Since $H$ commutes with all $L_A$ and $[H,f]=-iA$, the point-domain identity is

$$
(H-E)\mathcal E(f)\Psi=-i\mathcal E(A)\Psi,
\qquad
W=-\frac i3(\sqrt H-q)\mathcal E(A)\Psi.
\tag{18}
$$

Here $\mathcal E(A)\Psi$ means the finite sum of the actual vectors $L_AP_+AP_+L_A^*\Psi$; it is not a positive operator. Primitive regularity and (6) justify each term. Consequently,

$$
\boxed{
W=0
\quad\Longleftrightarrow\quad
(I-P_E)\mathcal E(f)\Psi=0
\quad\Longleftrightarrow\quad
\mathcal E(A)\Psi=0.
}
\tag{19}
$$

The spectral factors have their sole zero on $\mathcal H_+$ at $E$. Equation (19) identifies the remaining actual off-atom condition, rather than assuming it follows from positivity. No theorem here excludes a point multiplet from that condition, and no nonzero charge-scale lower bound for a shrinking-shell Ward source is obtained.

## Provenance

The own-unit entry was reread in full. The finite normalized-charge average, point-domain extension, exact polarization variance, sharp nonresonant normal coefficient and energy-atom location are derived above. The accepted primitive domain and physical quadratic Ward algebra are used without a broad independent review. No external source, numerical calculation, other research unit, forum action, old-note edit, shared metadata edit or commit is involved. The original finite-mass question remains open, and these new conclusions await independent review.
