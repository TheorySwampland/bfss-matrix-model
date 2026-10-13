# SU(3) homogeneous zero-current input

Date: 2026-10-12. Status: a mixed generator bound and relative Dini regularity of the already decaying current errors are proved below. They supply two inputs to a zero-uniform weak-current argument. The persistent child contribution and its model-energy insertion have not been proved regular in the homogeneous norm, so this note does not establish an actual SU(3) zero-uniform limiting absorption principle. These deductions await independent review.

Continuation, 2026-10-13: the [compact ground-annihilating cutoff](ground-preserving-homogeneous-cutoff.md) supplies the homogeneous identification and polynomial generator comparison formulated below in (9)--(10). The subsequent [relative child-current calculation](relative-child-current-tail.md) proves its quantitative approximation and the relative model and actual orbit moduli. The [homogeneous insertion calculation](homogeneous-model-energy-insertion.md) supplies separated model-energy insertion and charge-pair conversion, retaining the actual angular geometry. The [assembled zero-uniform application](su3-zero-uniform-lap.md) now gives the actual reduced SU(3) theorem. The historical gap discussion below explains the obstructions addressed by those constructions.

## Homogeneous space

Keep the actual operator and notation of [low-current domain](su3-low-current-domain.md): $H=Q^2$, $P=1-\Pi_0(H)$, $C=P\mathcal A_{\rm raw}P$, and $A=\overline{F(H)CF(H)}$. Choose the fixed upper filter inside the already proved small positive-current range. Inverse powers below are initially defined with a positive lower spectral cutoff and then extended through the displayed bounds. They act on $P\mathcal H$; no removal of the positive point subspace is implicit.

Let $\dot{\mathcal Q}$ be the completion of $D(Q)\cap P\mathcal H$ for the norm $\|Qu\|$. The actual homogeneous charge identity gives

$$
B=i[H,A]=F\bigl(2H+H\widehat KQ+Q\widehat KH\bigr)F,
\qquad \widehat K\in\mathcal B.
\tag{1}
$$

In particular $|B[u,v]|\le C\|Qu\|\|Qv\|$ globally, since $F$ has fixed compact energy support. The usual bounded spectral regularization and Gronwall argument show that $e^{itA}$ extends to a strongly continuous group on $\dot{\mathcal Q}$, locally uniformly bounded in $t$. Its dual group is bounded on $\dot{\mathcal Q}^{\,*}$.

## Mixed generator bound

The homogeneous extraction estimate includes

$$
\sum_a\|r_a^{-1}a_aL_au\|^2\le C\|Qu\|^2,
\qquad u\perp\ker H.
\tag{2}
$$

On the output support of the **cut** embedding $I_a=L_a^*$, the physical radius is comparable to $r_a$. This remains true after the nonlocal child generator because the same left cone cutoff is retained. Thus (2) implies

$$
\|\rho^{-1}\mathcal A_{\rm raw}u\|\le C\|Qu\|,
\qquad u\in D(Q)\cap P\mathcal H.
\tag{3}
$$

The parent ground subtraction is harmless in this stronger norm. The annular raw estimate applied to a ground vector $\phi$ gives $\|a_aL_a\phi\|_{r_a\asymp R}\le C\|\phi\|_{\rho\asymp R}$: every localized charge is a cutoff commutator of size $R^{-1}$. Multiplying the annular estimate by $R$ and summing proves $\rho\mathcal A_{\rm raw}\phi\in\mathcal H$, using the known first ground moment. Ground-shift Hardy then gives

$$
\bigl|\langle\mathcal A_{\rm raw}\phi,u\rangle\bigr|
\le\|\rho\mathcal A_{\rm raw}\phi\|\,\|\rho^{-1}u\|
\le C_\phi\|Qu\|.
\tag{4}
$$

Finite dimensionality of the ground space controls the full subtraction. Spatial charge functional calculus makes $\rho^{-1}F(H)\rho$ bounded. Since $F(H)$ commutes with $Q$, (3)--(4) prove

$$
\boxed{\quad
\rho^{-1}A Q^{-1}P\in\mathcal B,
\qquad P Q^{-1}A\rho^{-1}\in\mathcal B.
\quad}
\tag{5}
$$

The second statement is the adjoint of the first. These are bounded extensions, not assertions that an arbitrary vector belongs to the unweighted domain of $Q^{-1}$. They are stronger than separately knowing $A\rho^{-1}$ bounded and $Q^{-1}P\rho^{-1}$ bounded; those two earlier bounds alone cannot be composed to obtain (5).

## Relative regularity of the decaying error

Let $E$ be one of the low-energy-filtered bulk, omitted-mass, or signed neck remainders whose **homogeneous** annular tail is $O(R^{-1/2})$ in the completed [homogeneous current calculation](su3-homogeneous-positive-current.md). Truncate its original form in both physical slots, as in [low-current Dini](su3-low-current-dini.md#decaying-remainder), obtaining $E_R$. The homogeneous estimate gives

$$
\|Q^{-1}P(E-E_R)PQ^{-1}\|\le CR^{-1/2}.
\tag{6}
$$

The compact kernel has differential order at most two and polynomial coefficient bounds. Ground-shift Hardy bounds the local $L^2$ norm of $F(H)PQ^{-1}$ polynomially in $R$, while $HF(H)PQ^{-1}=QF(H)P$ is bounded. Local ellipticity therefore gives polynomial local $H^2$ bounds. The same compact-output argument used for the ordinary Dini estimate now yields

$$
\|\rho E_RPQ^{-1}\|+\|\rho E_R^*PQ^{-1}\|\le CR^M.
\tag{7}
$$

Use (5) on the remaining generator factor. On homogeneous core approximants,

$$
\|Q^{-1}P[A,E_R]PQ^{-1}\|
\le C\bigl(\|\rho E_RPQ^{-1}\|+\|\rho E_R^*PQ^{-1}\|\bigr)
\le CR^M.
\tag{8}
$$

The homogeneous group bound following (1) justifies integration of (8). Optimizing between (6) and $|t|R^M$ gives a positive Hölder exponent for the orbit of $E$ in $\mathcal B(\dot{\mathcal Q},\dot{\mathcal Q}^{\,*})$. Thus these errors satisfy the relative Dini hypothesis needed by the [relative zero criterion](relative-mourre-zero-criterion.md). Ordinary Dini regularity alone would not give this conclusion.

## Remaining child comparison

For a proper model $K=S^2=H_2+T_y$, let $C_0$ denote the doubly model-energy-localized child Hamiltonian remainder. A lift $V=T C_0T^*$ is naturally a homogeneous form when

$$
\|S T^*Q^{-1}P\|=\|PQ^{-1}TS\|<\infty.
\tag{9}
$$

The relevant generator comparison is consequently

$$
\boxed{\quad
\|PQ^{-1}(AT_L-T_La_F)S\|\le C(1+L)^M,
\quad}
\tag{10}
$$

where the model generator $a_F$ must itself act on the homogeneous model space. The completed ordinary comparison $\|AT_L-T_La\|\le CL^M$ does not imply (10). Its compact-total-radius geometric part can use (5) and Hardy, but the spectral commutator and persistent internal factors need their own homogeneous estimates.

There is a concrete cutoff issue. If the child has a nonzero ground vector $\phi_0$, an ordinary spatial cutoff $\kappa_L$ generally satisfies $Q_2\kappa_L\phi_0\ne0$. For outer packets with kinetic energy tending to zero,

$$
\|S(\phi_0\otimes v_\epsilon)\|\longrightarrow0,
\qquad
\|S\kappa_L(\phi_0\otimes v_\epsilon)\|
\ge\|Q_2\kappa_L\phi_0\|>0.
\tag{11}
$$

Thus a fixed ordinary cutoff need not be bounded on the homogeneous product space. The child remainder annihilates the child ground projection on both sides. The natural amendment is to work on its complement and replace $\kappa_L$ by $P_2\kappa_LP_2$. Child Hardy then controls its homogeneous cutoff commutators. This amendment has noncompact ground tails, so the exact deep-cone identity used in the ordinary proof must also be replaced by a controlled tail comparison. Neither domain claim may be skipped.

Finally, the ordinary model-energy insertion estimate used an inhomogeneous bound $\|r(SL-LQ)v\|\le C\|v\|_{D(Q)}$. Substituting $v=g(H)Q^{-1}u$ is not justified: the unweighted norm can diverge, and the retained angular source contains $r^{-1}L v$. A relative insertion estimate requires exploiting the fixed spectral separation and the actual angular structure. It is not supplied by (6), which applies only to the already homogeneous decaying terms.

Equations (9)--(10), the relative model-current modulus, and this homogeneous energy-insertion estimate are the precise remaining operator task. Until they are proved, the relative zero criterion is conditional for actual SU(3). The separate [zero product/gluing note](su3-zero-product-gluing.md) proves a full physical product-model zero limit and identifies the critical angular transport in the alternative resolvent construction.
