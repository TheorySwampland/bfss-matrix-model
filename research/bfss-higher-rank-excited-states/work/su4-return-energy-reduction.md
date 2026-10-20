# SU(4) return energy reduction

Date: 2026-10-20. Batch: 060. Status: the actual extraction form estimate, a weighted high-energy estimate for the direct positive-leaf and finite-child-probe rows, and an exact spectator inheritance lemma for a child high-energy return. These estimates eliminate the high-coordinate-energy block belonging to the direct $211$, both complete $22$, and $W_3$ spectator rows, together with high exterior energy in the entire $31$ row. They do not yet eliminate the high inner energy of the nested $31\to211$ leaf row or construct the complete physical boundary return. The unit [entry](../ENTRY.md) was read in full. These deductions await independent review.

The fixed reference, complete coordinate map, and diagonal coordinate energy are those of [inherited threshold return](su4-inherited-threshold-return.md). In particular

$$
K=H_4+\mathcal J\mathcal J^*,\qquad
M(z)=1-\mathcal J^*(K-z)^{-1}\mathcal J,
\qquad D\ge1.
\tag{1}
$$

All complete children, center Clifford factors, physical symmetry restrictions, repeated chart coordinates, and the finite parent border remain in (1). No Gram entry is discarded.

## Extraction estimate

The actual cut extraction estimate in [double-spectator regularity](su4-double-spectator-regularity.md), equation (8), gives

$$
I_a^*:D((H_m+1)^{1/2})
\longrightarrow D((K_a+1)^{1/2}).
\tag{2}
$$

Apply (2) to each row of $\mathcal J^*$. A direct positive leaf is removed by its finite spectral projection, leaving the complete center graph. A $22$ leaf removal leaves the full other $H_2$ graph and center graph. For a nested leaf apply the outer and inner extractions successively, with the outer spectator unchanged. A finite $B_3^*$ child extraction preserves the exterior center graph; it need not commute with the modified child Hamiltonian. The finite parent row is bounded into its finite-dimensional coordinate.

Since the actual reference penalty is bounded and positive, the physical reference form graph equals the original one. Thus

$$
\boxed{
B:=D^{1/2}\mathcal J^*(K+1)^{-1/2}
\in\mathcal B(\mathcal H_{\rm phys},\mathscr C).
}
\tag{3}
$$

This is the direction needed for energy reduction. It is additional information to $\mathcal JD^{-1/2}:\mathscr C\to D(Q_4)$; that latter map does not imply (3) by adjunction.

Put $Q_\Lambda=\mathbf1_{(\Lambda,\infty)}(D)$. For every fixed smooth compact $\eta$,

$$
\|Q_\Lambda\mathcal J^*\eta(K)\|
\le C_\eta\Lambda^{-1/2},
\qquad
\mathcal JQ_\Lambda\mathcal J^*
\le \frac{\|B\|^2}{\Lambda}(K+1)
\quad\text{as forms}.
\tag{4}
$$

The second inequality follows by taking the squared norm of $Q_\Lambda\mathcal J^*u$. Neither statement controls the singular real-boundary resolvent on its own.

## Regular spectral part

Fix a compact target interval $I\subset(0,\infty)$ and real $\chi\in C_c^\infty(\mathbb R)$ equal to one on a neighborhood of $I$. For $z=E+i\epsilon$, $E\in I$, set

$$
R_{\rm off}(z)=(1-\chi(K)^2)(K-z)^{-1}.
\tag{5}
$$

The scalar function $(\lambda+1)(1-\chi(\lambda)^2)/(\lambda-z)$ is uniformly bounded for $E\in I$ and sufficiently small nonzero $\epsilon$, and has norm-continuous real limits. Using (3) on both sides gives

$$
\boxed{
\|Q_\Lambda\mathcal J^*R_{\rm off}(z)\mathcal JQ_\Lambda\|
\le C_I\Lambda^{-1}.
}
\tag{6}
$$

Indeed insert $(K+1)^{1/2}$ next to both column factors; the remaining middle operator is $(K+1)R_{\rm off}(z)$. This proves a uniform high-energy estimate for the regular spectral part of every actual row, including the nested row.

For the remaining part, a sufficient condition is

$$
\varepsilon_\Lambda
:=
\|\rho^s\chi(K)\mathcal JQ_\Lambda\|
\longrightarrow0,
\qquad s>\tfrac12,
\tag{7}
$$

where $\rho$ is the physical radius used in the reference LAP. That LAP then gives

$$
\|Q_\Lambda\mathcal J^*\chi(K)^2(K-z)^{-1}
\mathcal JQ_\Lambda\|
\le C_{\rm LAP}\varepsilon_\Lambda^2.
\tag{8}
$$

Equations (6) and (8) give a uniform inverse of
$1_{Q_\Lambda\mathscr C}-Q_\Lambda\mathcal J^*(K-z)^{-1}\mathcal JQ_\Lambda$
once their sum is less than one. The inverse is norm-continuous at the selected boundary when the reference boundary map is. The next section proves (7) for the stated actual subset of rows, rather than assuming it for all rows.

## Actual row lemma

Write one proper-channel source row as

$$
J_a=L_a^*C_a,
\qquad
A_a=C_a^*L_a\chi(K).
\tag{9}
$$

Here $L_a$ is the original physical cut extraction and $C_a$ acts only on the internal model variable. Let $k_a=K_a+V_a=b_a+T_{y_a}$ be its complete positive modified product Hamiltonian, and let $D_a$ be the coordinate entry from the inherited-return construction.

Choose a real compact smooth $f$ equal to one near $\operatorname{supp}\chi$. The actual [reference energy insertion](su4-reference-energy-insertion.md), equation (13), gives

$$
E_a=f(k_a)L_a\chi(K)-L_a\chi(K),
\qquad
r_aE_a:\mathcal H_{\rm phys}\longrightarrow\mathcal V_a
\quad\text{bounded},
\tag{10}
$$

where $r_a=\langle y_a\rangle$ and $\mathcal V_a$ is the complete model form graph. A finite parent penalty adds $-L_aW_4$ to the potential defect; its prescribed finite-column moments give the same estimate. The row's internal column map satisfies

$$
C_a^*:\mathcal V_a\longrightarrow D(D_a^{1/2}),
\qquad [C_a^*,r_a]=0.
\tag{11}
$$

Suppose that for some fixed $B_a$,

$$
\mathbf1_{(B_a,\infty)}(D_a)\,C_a^*f(k_a)=0.
\tag{12}
$$

This hypothesis is verified below for the direct leaf and $W_3$ rows.

There is an admissible smooth physical radius $w_a$ which equals the model outer radius on the support of the cut extraction:

$$
L_aw_a=r_aL_a,\qquad
c\rho\le w_a\le C\rho.
\tag{13}
$$

To construct it, use the outer center radius on a padded physical channel chart containing the extraction support and use the full radius outside that chart, with a smooth homogeneous transition. Use the gauge-invariant trace metric and transport this construction to permutation-related chart copies with the same cutoff, so that $w_{\sigma a}(\sigma X)=w_a(X)$. The radius is an admissible scalar on the physical chart, and the finite family respects the prescribed physical symmetry identification; independent nonsymmetric extensions are not used. The original cone bounds every retained child radius by a fixed multiple of $r_a$ and keeps the fast cutoff inside the same padded tube. Hence the interpolated radius is comparable with $\rho$ and has bounded first derivatives. No support assertion is made about the output of a model spectral multiplier.

The scalar spatial calculus applies to this radius:

$$
[\chi(K),w_a]:
\mathcal H_{\rm phys}\longrightarrow D((K+1)^{1/2})
\quad\text{bounded},
\qquad
[r_a,f(k_a)]:
\mathscr H_a\longrightarrow\mathcal V_a
\quad\text{bounded}.
\tag{14}
$$

For the first assertion, $[Q_\alpha,w_a]$ is bounded and $[V_4+W_4,w_a]$ is bounded. The latter follows from the same cut finite-column kernel estimate as the reference spatial calculus: a bounded-gradient scalar radius changes across a kernel by at most a constant times the corresponding coordinate displacement, and the actual leaf and finite probe columns have the required moments. Insert
$[K,w_a]=Q_\alpha[Q_\alpha,w_a]+[Q_\alpha,w_a]Q_\alpha+[V_4+W_4,w_a]$
into the form-resolvent commutator and integrate an almost-analytic extension. Positivity of the reference penalty gives the required two resolvent-to-form bounds. The second assertion is the outer-weight calculation already proved for the modified product; its internal penalty commutes with $r_a$.

Set $b=\rho/w_a$, a bounded multiplier. On a common core,

$$
A_a\rho
=C_a^*r_aL_a\chi(K)b
+C_a^*L_a[\chi(K),w_a]b.
\tag{15}
$$

Use $L_a\chi(K)=f(k_a)L_a\chi(K)-E_a$ in the first term and move $r_a$ through $f(k_a)$. For $Q_{a,\Lambda}=\mathbf1_{(\Lambda,\infty)}(D_a)$, $\Lambda>B_a$, the term
$Q_{a,\Lambda}C_a^*f(k_a)r_aL_a\chi(K)b$
vanishes by (12). Therefore

$$
\begin{aligned}
Q_{a,\Lambda}A_a\rho
={}&Q_{a,\Lambda}C_a^*[r_a,f(k_a)]L_a\chi(K)b\\
&-Q_{a,\Lambda}C_a^*r_aE_ab\\
&+Q_{a,\Lambda}C_a^*L_a[\chi(K),w_a]b.
\end{aligned}
\tag{16}
$$

Each operator after $Q_{a,\Lambda}$ in (16) is bounded into $D(D_a^{1/2})$, by (2), (10), (11), and (14). Thus

$$
\boxed{
\|Q_{a,\Lambda}A_a\rho\|
\le C_a\Lambda^{-1/2},
\qquad
\|\rho\,\chi(K)J_aQ_{a,\Lambda}\|
\le C_a\Lambda^{-1/2}.
}
\tag{17}
$$

The second assertion is the adjoint of the first, with the weighted map defined initially on the natural core and extended by closure. This proves the actual weighted leakage needed in (7), for any fixed $s\in(1/2,1]$. The proof uses the shifted model identity and the physical cutoff placement.

## Application to the direct row

For either $22$ leaf row or the direct $211$ row, $C_a$ contains the positive leaf inclusion $B_2=\sqrt\gamma\,\iota_2$. Its corresponding modified internal energy is at least $\gamma+e$, with $e>0$, while every retained child and center energy is nonnegative. Choose the support of $f$ below $\gamma$, as permitted by the reference choice $\gamma>M$. Then

$$
f(k_a)C_a=0.
\tag{18}
$$

Consequently (12) holds for every $\Lambda$. In the $22$ case, $D_a$ still contains the complete other $H_2$ and the free center energy. No spectator projection has been introduced.

For a finite child probe lifted through a $31$ row,

$$
C_a=B_3\otimes1_y,\qquad
k_a=H_3^{\rm r}+T_y,\qquad
D_a=T_y+m.
\tag{19}
$$

The range of $B_3$ need not be invariant for $H_3^{\rm r}$. Since $H_3^{\rm r}\ge0$, the compact energy factor $f(k_a)$ has exterior momentum support $T_y\le\sup\operatorname{supp}f$. The map $B_3^*$ commutes with $T_y$, so (12) follows with
$B_a=m+\max(0,\sup\operatorname{supp}f)$.
This proves (17) for the actual finite-child-probe spectator row without replacing its full self-energy by a matrix eigenvalue.

The same argument applies to the entire $31$ source row if its cutoff uses only the exterior coordinate energy
$D_{31,\mathrm{out}}=T_y+m$.
Indeed $C_a=\mathcal J_3\otimes1_y$ commutes with $T_y$, its adjoint preserves the exterior form graph, and the same spectral support argument gives (12). This proves (17) for every $31$ coordinate with $Q_{31,\mathrm{out},\Lambda}=\mathbf1_{(\Lambda,\infty)}(T_y+m)$. It does not cut off high inner energy at bounded exterior energy.

Let $Q_{\rm d,\Lambda}$ be the direct sum of the full $D_a$ high-energy projections in the direct leaf rows and the exterior high-energy projection in the whole $31$ row. The child probe is included once in that $31$ row. The finite parent border has $D=1$ and is retained in the complementary block when $\Lambda>1$. The selected exterior projection also obeys the extraction estimate (3), with $D_{31,\mathrm{out}}$ in place of its larger full coordinate energy. Combining (6), (8), and (17) gives

$$
\boxed{
\|Q_{\rm d,\Lambda}\mathcal J^*(K-z)^{-1}
\mathcal JQ_{\rm d,\Lambda}\|
\le C_I\Lambda^{-1}.
}
\tag{20}
$$

The estimate includes every cross entry among these selected rows. Their high block therefore has a uniformly bounded selected boundary inverse for sufficiently large $\Lambda$.

For nonreal $z$, split $\mathscr C=P\mathscr C\oplus Q\mathscr C$ with $Q=Q_{\rm d,\Lambda}$ and $P=1-Q$. The exact Schur operator is

$$
S_P(z)=PM(z)P-PM(z)Q\,[QM(z)Q]^{-1}QM(z)P.
\tag{21}
$$

All Gram and border couplings remain in (21). Equation (20) establishes the inverse used there. It does not by itself give a selected boundary realization of every remaining cross map or prove that $S_P(E\pm i0)$ is Fredholm.

## Nested spectator reduction

The nested leaf has

$$
C_a=\mathcal J_{3,\rm leaf}\otimes1_y,\qquad
D_a=d_3+T_y+m.
\tag{22}
$$

Its $d_3$ contains the inner free center energy. In general
$\mathbf1_{(B,\infty)}(d_3)\mathcal J_{3,\rm leaf}^*f(H_3^{\rm r})$
does not vanish for any finite $B$. Therefore the hypothesis (12) fails in precisely the high-inner-energy direction. The extraction bound (3) supplies small unweighted leakage there, but does not change this exact support fact.

An exact product lemma identifies the appropriate next input. Let

$$
K_0=b+T_y,\quad b\ge0,\qquad
J_0=C\otimes1_y,\qquad
D_0=d+T_y+m,
\tag{23}
$$

on complete child and spectator spaces. Suppose the selected child return has a uniform high-energy estimate

$$
\sup_{\substack{t\le E_{\max}\\0<|\epsilon|\le\epsilon_0}}
\left\|
q_L C^*(b-t-i\epsilon)^{-1}Cq_L
\right\|
\le a(L)\longrightarrow0,
\qquad q_L=\mathbf1_{(L,\infty)}(d).
\tag{24}
$$

One can restrict the supremum to a bounded negative interval and use $b\ge0$ farther below zero. Fourier transformation in $y$ decomposes the product into fibers with kinetic energy $\tau(p)\ge0$. Split them at $\tau(p)=\Lambda/2$.

On $\tau(p)>\Lambda/2$, the fiber resolvent is bounded by $C/\Lambda$, uniformly for $E\le E_{\max}$ and large $\Lambda$. On $\tau(p)\le\Lambda/2$,

$$
Q_\Lambda(p)=\mathbf1_{(\Lambda-\tau(p)-m,\infty)}(d)
\le q_{\Lambda/2-m},
\tag{25}
$$

and the child energy parameter is $t=E-\tau(p)\le E_{\max}$. Compress (24) to the smaller projection in (25). Taking the essential supremum of fiber norms proves

$$
\boxed{
\sup_{\substack{E\le E_{\max}\\0<|\epsilon|\le\epsilon_0}}
\|Q_\Lambda J_0^*(K_0-E-i\epsilon)^{-1}J_0Q_\Lambda\|
\le
\max\!\left\{
a(\Lambda/2-m),\,\frac{C}{\Lambda}
\right\}.
}
\tag{26}
$$

Uniform selected boundary continuity in (24) passes to the product under the same uniformity in its energy parameter. This retains the entire child spectrum and the entire free spectator.

For the finite $B_3$ child coordinate, $d$ is bounded, so the low-outer-energy block in (25) is empty for large $\Lambda$. Formula (26) then gives $O(\Lambda^{-1})$ directly, again without an invariant-span assumption.

For the inherited leaf, (24) is a genuine lower-rank source-return estimate. It is stronger than the lower-rank unweighted extraction estimate and is not proved here. Passing from the exact product (23) to the actual parent reference also requires its decaying outer comparison in the selected boundary spaces.

## Failure of a full-radius shortcut

The full-radius condition (7) is sufficient but is too strong for an untreated persistent inner term. Consider an exact product (23). If

$$
F=\chi(b+T_y)(Cq_L\otimes1_y)
\tag{27}
$$

is nonzero, it commutes with exterior translations. It cannot be bounded from the unweighted coordinate Hilbert space into a positive full-radius weighted space.

Indeed choose $v$ with $Fv\ne0$. If $Fv$ has no positive exterior moment, boundedness already fails. Otherwise translate $v$ by a distance $R$ in $y$. The input norm stays fixed, while the weighted norm of the translated $Fv$ tends to infinity at least along a sequence, since a fixed nonzero portion of its mass moves to radius comparable with $R$.

Thus an inner small factor remains insufficient for (7), however small its nonzero norm is. The exact child return and product reduction (24)--(26) retain the information that this full-radius shortcut loses. This obstruction does not assert that the actual high return itself is unbounded.

## Form-bound counterexample

The extraction estimate, a reference LAP, and smooth individual columns do not imply high-energy invertibility in an abstract positive-penalty problem. Here is an explicit example.

Let $K=-\Delta$ on $L^2(\mathbb R^9)$ and fix $E>0$. Choose disjoint spectral intervals
$I_n=(E+\delta_n,E+2\delta_n)$ with $\delta_n\downarrow0$, and normalized functions $\phi_n$ whose Fourier transforms are smooth and compactly supported in $I_n$. Choose the intervals sufficiently separated to be disjoint. Then the $\phi_n$ are mutually orthogonal Schwartz functions. Define

$$
m_n=\langle\phi_n,(K-E)^{-1}\phi_n\rangle,
\qquad
\frac1{2\delta_n}\le m_n\le\frac1{\delta_n},
\qquad
j_n=m_n^{-1/2}\phi_n.
\tag{28}
$$

Let $J:\ell^2\to L^2(\mathbb R^9)$ have columns $j_n$, and let $De_n=\delta_n^{-1}e_n$. The operator $J$ is compact and

$$
D^{1/2}J^*(K+1)^{-1/2}\in\mathcal B.
\tag{29}
$$

This follows from the disjoint spectral supports and $m_n^{-1}\le2\delta_n$. Set $H=K-JJ^*$. On the spectral subspace of $I_n$, Cauchy--Schwarz in the $K-E$ form gives

$$
|\langle j_n,u\rangle|^2
\le\langle u,(K-E)u\rangle.
\tag{30}
$$

Hence $H\ge E$ on the direct sum of those subspaces, while $H=K\ge0$ on its orthogonal complement. In particular $H\ge0$.

Nevertheless

$$
u_n=(K-E)^{-1}j_n\ne0,\qquad
(H-E)u_n=0,
\qquad
\langle j_n,(K-E)^{-1}j_n\rangle=1.
\tag{31}
$$

Every $u_n$ is Schwartz. For every $\Lambda$, infinitely many of these coordinates belong to $Q_\Lambda\ell^2$. Their scalar entries of the return tend to zero as $z\to E$ from either half-plane. Thus no uniform inverse of the high block exists, although $K$ has the usual positive-energy free LAP and (29) holds.

There is also a version without a kernel at $E$. Replace $j_n$ by
$j_n'=\sqrt{1-a_n}\,j_n$ with $0<a_n\downarrow0$. Then $H'=K-J'J'^*\ge0$, and $E$ is not an eigenvalue: on each $I_n$ the equation at $E$ would require the scalar return entry $a_n$ to vanish, and the free complement has no eigenvector at $E$. The entrywise real return is

$$
M'(E)e_n=a_ne_n.
\tag{32}
$$

It is injective but is not bounded below on any high coordinate tail. Its natural bounded diagonal boundary exists strongly, while operator-norm boundary continuity fails; the hypotheses used in (29) provide no such continuity. This version also shows why removing a point kernel does not supply the missing uniform high-block estimate.

This is an abstract counterexample to an inference, not a BFSS counterexample. The actual geometric insertion used in (10)--(17) is additional structure. It proves the selected reduction (20), while high inner energy in the nested inherited row still requires the exact lower-rank return and the physical outer comparison.
