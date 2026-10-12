# Selected Lie coercivity

Twenty-second-batch continuation: [Shifted fermion coercivity](shifted-fermion-coercivity.md) removes the cubic loss retained here and replaces it by a positive cubic term, with a rank-independent inverse-radius remainder. [Selected ground energy equivalence](selected-ground-equivalence.md) then proves a two-sided comparison with radial spinor energy. The required $O(N^{-1})$ upper bound remains open.

## Result

The actual perpendicular-fermion algebra gives a rank-independent coercivity estimate for the integrated selected radial differential expression. No compact-Lie-group elliptic theorem is needed for this result. The cancellation is explicit: the antisymmetric part of the selected row Gram matrix sees a commutator of perpendicular fermion multipliers, and that commutator is linear in the same multipliers up to a uniformly bounded error.

Use the radial expression $\mathsf L$ and the fiber $\Phi=r^{(9(N^2-1)-1)/2}\Omega(rn)$ of [The complete selected radial form](selected-radial-form.md). For a fixed angle $n$, let $H_I$ be its actual Hermitian perpendicular-fermion multiplier, and put

$$
a_I=-\frac9{16}\quad(|I|=2),\qquad
a_I=\frac3{16}\quad(|I|=3),\qquad
g_I(r)=a_IH_I+3r^3\tau_I(n)\mathbf1_{|I|=3}I.
\tag{1}
$$

There is an absolute finite constant $C$, independent of $N$, $n$, the fermion multiplicity, and the compact radial support, such that

$$
\boxed{
\begin{aligned}
\int\|\mathsf L\psi\|_{\mathscr Y}^2\,dr
\ge{}&\int\|\psi'\|^2\,dr
+\frac18\sum_{|I|=2,3}\int\frac{\|g_I(r)\psi\|^2}{r^2}\,dr\\
&-C\int\left(\frac1{r^2}+r|\tau(n)|\right)\|\psi\|^2\,dr,
\qquad \psi\in H^1_0(J;\mathcal F_N),
\quad J\Subset(0,\infty).
\end{aligned}
}
\tag{2}
$$

The statement holds for every compact radial fiber function for the differential expression obtained after the actual singlet substitution. It does not impose a ground-state Gram relation or a state-dependent Ward identity on $\psi$. For an arbitrary spatial field without the singlet condition, this radial differential expression is not asserted to equal its original selected trial rows.

The genuine new estimate is this uniform coefficient-level radial-form inequality and its shifted perpendicular-fermion graph term. The actual-state derivative corollary is consistent with the independent ground-state polarization identity; it is not by itself a new rank-scaling theorem. The cubic remainder $r|\tau|$ is still present. The selected trial upper bound at order $N^{-1}$ and Physics Atlas #70 remain unresolved. This is a new twenty-first-batch derivation, pending independent review.

## Actual perpendicular algebra

The algebraic input is derived in [Selected perpendicular algebra](selected-perpendicular-algebra.md). For completeness, its normalization and rank independence are recorded here. Let $\mathcal V=\mathbb R^{N^2-1}\otimes\mathbb R^{16}$ be the real one-fermion space, let $P=P(n)$ be the rank-$16$ radial projector, and write $Q_\perp=1-P$. The radial Clifford generators lie in $P\mathcal V$. With $A_I=1\otimes\gamma^I$ and the convention $\{\theta(v),\theta(w)\}=\langle v,w\rangle$, the actual multiplier is

$$
H_I=i\theta^tQ_\perp A_IQ_\perp\theta.
\tag{3}
$$

It commutes with every radial Clifford matrix. The 36 two-forms and 84 three-forms $\gamma^I$ form an orthogonal basis of $\mathfrak{so}(16)$ with $\|\gamma^I\|=1$. Their brackets are zero or a single $\pm2\gamma^K$. Quadratic CAR algebra gives

$$
\boxed{
[H_I,H_J]=2i\sum_K c_{IJ}^K H_K+E_{IJ},
\qquad [\gamma^I,\gamma^J]=\sum_Kc_{IJ}^K\gamma^K,
\qquad \|E_{IJ}\|\le32.
}
\tag{4}
$$

The error is the compression defect in the bracket of $Q_\perp A_IQ_\perp$ and $Q_\perp A_JQ_\perp$. It contains the finite-rank factors $Q_\perp A_IPA_JQ_\perp$ and $Q_\perp A_JPA_IQ_\perp$. The trace-norm estimate for a fermion quadratic form bounds its norm by a constant times $\operatorname{rank}P=16$, rather than by $N^2-1$. In particular,

$$
\|[H_I,H_J]u\|
\le4\max_K\|H_Ku\|+32\|u\|.
\tag{5}
$$

If the gamma bracket is zero, the first term can simply be omitted. Equation (4) is an actual operator relation on the finite fermion fiber at each angle. It is stronger than an unrestricted assignment of 120 arbitrary Hermitian matrices. The exact total generators $i\theta^tA_I\theta$ differ from $H_I$ by norm at most $16$, but that comparison is not used below; in particular no false claim that total generators commute with radial Clifford matrices is needed.

## Selected Gram identity

Retain the actual maps $\mathsf B,\mathsf V_I$ and the weighted target $\mathscr Y$ from [The complete selected radial form, (3)--(10)](selected-radial-form.md#derivative-gram-matrix). They satisfy

$$
\mathsf B^*\mathsf B=1,
\qquad
\mathsf V_I^*\mathsf V_J=\delta_{IJ}+Q_{IJ},
\qquad
Q_{IJ}=-\frac1{64}W_{[\gamma^I,\gamma^J]}.
\tag{6}
$$

Thus $Q_{II}=0$, $Q_{JI}=-Q_{IJ}=Q_{IJ}^*$, and $\|Q_{IJ}\|\le1$. The last bound also follows immediately from the fact that every $\mathsf V_I$ is an isometry. Every $Q_{IJ}$ is a radial Clifford matrix, and hence commutes with every $H_K$ and $g_K$.

Set $t=r^3$, $T=|\tau(n)|$, and

$$
\mathsf G(r)=\sum_I\mathsf V_Ig_I(r),
\qquad
S_r(u)=\sum_I\|g_I(r)u\|^2.
\tag{7}
$$

The real scalar shift in (1) does not change a commutator. Using the antisymmetry in (6), one obtains the exact identity

$$
\boxed{
\|\mathsf G(r)u\|_{\mathscr Y}^2
=S_r(u)
+\frac12\sum_{I,J}
\langle u,Q_{IJ}a_Ia_J[H_I,H_J]u\rangle.
}
\tag{8}
$$

The sum on the right is real. This step uses commutation of the actual perpendicular multipliers with the radial coefficients. It is not a positivity assertion for the full matrix-index Gram tensor, which would be incompatible with the unrestricted algebraic witness.

Since $\min_I|a_I|=3/16$, equation (1) gives

$$
\max_I\|H_Iu\|
\le\frac{16}{3}\left(S_r(u)^{1/2}+3tT\|u\|\right).
\tag{9}
$$

There are exactly $m=120$ indices, independent of rank. For example, define the finite numerical bound

$$
L_0=\frac{m(m-1)}2\left(\frac9{16}\right)^2.
\tag{10}
$$

Equations (5), (8), and (9) imply

$$
\left|\|\mathsf G(r)u\|^2-S_r(u)\right|
\le\frac{64L_0}{3}S_r(u)^{1/2}\|u\|
+L_0(32+64tT)\|u\|^2.
\tag{11}
$$

Young's inequality absorbs the first term into half of $S_r(u)$. Thus, for one fixed numerical $C_G$,

$$
\boxed{
\|\mathsf G(r)u\|^2
\ge\frac12S_r(u)-C_G(1+tT)\|u\|^2.
}
\tag{12}
$$

The constants in (10)--(12) are deliberately crude. Their role is to establish independence from rank and fermion multiplicity. Optimizing the finite Clifford contractions is not required for (2).

## Radial connection

Put

$$
\mathsf R=\sum_{|I|=2}\mathsf V_IR_I,
\qquad S_I=\mathsf B^*\mathsf V_I=\frac{i}{32}W_I,
\qquad R_0=\sum_{|I|=2}S_IR_I.
\tag{13}
$$

Each $S_I$ is Hermitian with norm at most one. The radial rotation satisfies $\|R_I\|\le2$, so

$$
\|\mathsf R\|\le72,\qquad \|R_0\|\le72.
\tag{14}
$$

The exact radial expression and its Hermitian connection are

$$
\begin{aligned}
\mathsf L\psi&=\mathsf B\psi'
+r^{-1}(\mathsf G(r)-\mathsf R)\psi,\\
A(r)&=r^{-1}\left(\sum_IS_Ig_I(r)-R_0\right)
=r^2A_3+r^{-1}A_1,
\end{aligned}
\tag{15}
$$

with $A_3=3\sum_{|I|=3}\tau_IS_I$. The preceding actual selected computation supplies $\|A_3\|\le a_*T$, where $a_*=3/2+3\sqrt2/8<3$. Hermiticity of $A_1$ and $A_3$ was established there by the actual Spin(9) contraction. In particular the mixed derivative integrates exactly, with no norm-preserving gauge removal of a Hermitian connection:

$$
\int\|\mathsf L\psi\|^2dr
=\int\left[\|\psi'\|^2
+\left\langle\psi,
\left(r^{-2}(\mathsf G-\mathsf R)^*(\mathsf G-\mathsf R)-A'(r)\right)\psi
\right\rangle\right]dr.
\tag{16}
$$

The required derivative of the connection has the useful shifted form

$$
-r^2A'(r)=\sum_IS_Ig_I(r)-R_0-3tA_3.
\tag{17}
$$

The extra $-3tA_3$ accounts for both differentiating $r^2A_3$ and rewriting $A_1$ in terms of the shifted $g_I$. Omitting it would falsely remove the cubic remainder.

## Uniform potential estimate

By $\|x-y\|^2\ge\|x\|^2/2-\|y\|^2$, equations (12) and (14) give

$$
\|(\mathsf G-\mathsf R)u\|^2
\ge\frac14S_r(u)
-\left[\frac{C_G}{2}(1+tT)+72^2\right]\|u\|^2.
\tag{18}
$$

For the first term in (17), Cauchy--Schwarz over the 120 indices and Young's inequality yield

$$
\left|\left\langle u,\sum_IS_Ig_Iu\right\rangle\right|
\le\sqrt{120}\,S_r(u)^{1/2}\|u\|
\le\frac18S_r(u)+240\|u\|^2.
\tag{19}
$$

The two remaining terms in (17) are bounded by $(72+3a_*tT)\|u\|^2$. Combining (17)--(19) proves the pointwise matrix-form estimate

$$
\boxed{
\left\langle u,
\left[(\mathsf G-\mathsf R)^*(\mathsf G-\mathsf R)-r^2A'(r)\right]u
\right\rangle
\ge\frac18S_r(u)-C(1+tT)\|u\|^2.
}
\tag{20}
$$

For instance, one may take $C$ at least the maximum of $C_G/2+72^2+72+240$ and $C_G/2+3a_*$. Substitution in (16), using $t/r^2=r$, proves (2).

This proof uses the exact actual bracket (4), the exact selected contraction (6), and bounded radial rotation matrices. No eigenvalue distribution of the perpendicular fermion representation, no assumption on a Gram eigenvector, and no positivity of a generic matrix-index principal symbol enters.

## Actual cutoff consequence

For a real compact radial cutoff $\chi$, the actual selected row identity is

$$
\mathsf L(\chi\Phi)=\chi\mathsf L\Phi+\mathsf B\chi'\Phi.
\tag{21}
$$

Apply (2) to $\psi=\chi\Phi$, retain the derivative term, and use $\|\chi\Phi'\|^2\le2\|(\chi\Phi)'\|^2+2\|\chi'\Phi\|^2$. After integration in the angle, this gives

$$
\boxed{
\begin{aligned}
\|\chi\Phi'\|^2
\le{}&4\sum_jj\,\ell_j(\chi)^2
+6\|\chi'\Phi\|^2\\
&+2C\int\chi^2
\left(r^{-2}+r|\tau(n)|\right)\|\Phi(r,n)\|^2\,dr\,dn.
\end{aligned}
}
\tag{22}
$$

All norms and angular integrals use the radially conjugated physical measure. Equation (2) also retains the nonnegative shifted graph $\sum_I\|\chi g_I\Phi/r\|^2/8$ before these elementary cutoff estimates. In particular, it controls the actual two-form perpendicular multipliers and the three-form multipliers shifted by the cubic field, modulo the same residual.

The earlier direct estimate [The complete selected radial form, (30a)--(30b)](selected-radial-form.md#quantitative-residual) used $\|\mathsf F\|\le72+288(N^2-1)$. Equation (22) replaces that crude statewise operator-norm remainder by the rank-independent inverse-radius and cubic terms for the integrated radial form. It does not show that the cubic expectation has the size required for an order-$N^{-1}$ selected trial. The ground-state polarization identity already relates an actual radial derivative to the signed cubic observable; (22) supplies a stronger coefficient-level statement with a shifted fermion graph, rather than claiming that the statewise cubic difficulty has disappeared.

## Scope

The proof is local on a compact radial annulus and pointwise in the angle. Its constants are uniform because the radial projection always has rank 16 and the selected Clifford factor always has dimension 256. Smooth angular dependence, gauge equivariance, and the accepted local regularity of the actual zero state permit integration and compact cutoffs. For fixed $N$ the finite coefficients are bounded on such an annulus; density extends (16) and (2) from smooth compact radial functions to $H^1_0$. No endpoint term is discarded for a function with nonzero boundary trace.

Equation (20) is a lower bound on the integrated potential after the radial derivative has been integrated by parts. It is not a pointwise bound of $\|\mathsf L\Phi\|$ on $\|\Phi'\|$, and it is not yet uniform coercivity of the normal projection $P_\perp\sum_I\mathsf V_Ig_I$. Establishing that stronger normal estimate would require further use of the actual representation; scalar ellipticity alone would not justify treating the matrix-index Gram as positive. The explicit integrated argument is sufficient for (2) and does not rely on that unfinished strengthening.
