# SU(3) penalty zero resolvent and current transfer

Batch 069. The actual fixed positive penalty \(h_3=H_3+C_3C_3^*\) has a ground-reduced critical zero-energy LAP and a stronger-weight norm limit. Its complete product resolvent also inherits the small quadratic return of the doubly compressed original-child cutoff current. The proof keeps the persistent source space, its finite border, the lifted original ground directions, and every positive modified-child atom.

The new source input is [low-energy penalty overlap](positive-threshold-low-energy-penalty-overlap.md). The unperturbed zero theorem is [physical current regularity](fixed-rank-physical-current-regularity.md), equations (21)–(22). The current factorization is the accepted [low-energy current return](complete-child-low-energy-current-return.md). No limiting absorption monotonicity under a positive perturbation is assumed.

## Actual source input

Write

$$
H=H_3=q^2,\qquad
\Pi_0=\mathbf1_{\{0\}}(H),\qquad P_0=1-\Pi_0,
\qquad
C=C_3,\quad V=CC^*,\quad h=H+V.
\tag{1}
$$

The fixed bounded map \(C\) contains the complete proper opening source and the prescribed finite probe column. Its source Hilbert space need not be finite dimensional. All cutoffs and source cross couplings remain present.

Let \(\rho=\langle X_3\rangle\). Choose a fixed real smooth \(\chi\), equal to one near zero and supported in a sufficiently small unperturbed zero-energy window. The actual overlap theorem gives, for every \(1<s<3/2\),

$$
\rho^s\chi(H)P_0C\in\mathcal B.
\tag{2}
$$

The same actual weighted column and extraction calculus, together with the established original ground moments, gives

$$
\rho^s P_0V\Pi_0\in\mathcal B
\qquad(0\leq s<5/2).
\tag{3}
$$

Only a value \(1<s<3/2\) is needed in the zero-resolvent proof. Equation (3) is a finite-column assertion, not decay of \(V\) in all child variables. It also follows at \(s\leq2\) from the two bounded scalar commutators of the actual penalty and \(\rho^2\Pi_0\in\mathcal B\).

The column calculus gives the fixed weighted boundedness needed later:

$$
\rho^{-1}V\rho\in\mathcal B.
\tag{4}
$$

The unperturbed zero theorem supplies a uniform critical sandwich with \(\rho^{-1}\) and a norm limit with \(\rho^{-s}\), \(s>1\), on \(P_0\). Its inverse-energy extensions have the same interpretation as in that theorem.

## Exact ground block

Positivity identifies the modified ground space exactly:

$$
\mathcal N=\ker h=\ker H\cap\ker C^*.
\tag{5}
$$

Let \(\Pi_{\mathcal N}\) be its projection and \(Q_h=1-\Pi_{\mathcal N}\). On the original ground space define

$$
C_0=\Pi_0C,\qquad
\mathcal E=\operatorname{Ran}C_0=\ker H\ominus\mathcal N,\qquad
A=C_0C_0^*\big|_{\mathcal E}>0.
\tag{6}
$$

The space \(\mathcal E\) is finite dimensional. If it vanishes, all \(A\)-terms below are omitted. Put

$$
C_1=P_0C,\qquad B=C_1C_0^*:\mathcal E\longrightarrow P_0\mathscr H,
\qquad
\Pi_{\mathcal R}=C_0^*A^{-1}C_0.
\tag{7}
$$

Here \(\Pi_{\mathcal R}\) is the orthogonal projection onto \(\operatorname{Ran}C_0^*\) in the original source space. Define the complete residual source

$$
D=C_1(1-\Pi_{\mathcal R}).
\tag{8}
$$

Neither the source complement in (8) nor the physical space \(P_0\mathscr H\) is made finite dimensional.

In the decomposition \(\mathcal E\oplus P_0\mathscr H\), the exact restriction of \(h\) to \(Q_h\mathscr H\) is

$$
\begin{pmatrix}
A&B^*\\
B&H_{P_0}+C_1C_1^*
\end{pmatrix}.
\tag{9}
$$

For \(|z|\) smaller than half the least eigenvalue of \(A\), its ground-block Schur complement is

$$
\begin{aligned}
S(z)
&=H_{P_0}+C_1C_1^*-z-B(A-z)^{-1}B^*\\
&=H_{P_0}+DD^*-z-zB(A-z)^{-1}A^{-1}B^*.
\end{aligned}
\tag{10}
$$

The second line uses
\(C_1C_1^*-BA^{-1}B^*=DD^*\).
Thus the zero Schur complement is still the original ground-reduced child plus a positive complete penalty. The energy-dependent correction in (10) is retained.

## Positive Birman–Schwinger limit

Embed the resolvent of \(H_{P_0}\) into the physical space and write

$$
R(z)=P_0(H-z)^{-1}P_0,\qquad
H_D=H_{P_0}+DD^*.
\tag{11}
$$

Choose \(\chi\) in (2) as one member of a smooth squared partition
\(\chi^2+\eta^2=1\) on the nonnegative axis, with \(\eta=0\) near zero. Since \(D=P_0D\), the source-space operator is exactly

$$
\begin{aligned}
\mathcal M(z)
&=1+D^*R(z)D\\
&=1+(\chi(H)D)^*R(z)\chi(H)D
+D^*\eta(H)R(z)\eta(H)D.
\end{aligned}
\tag{12}
$$

Equation (2) applies to \(\chi(H)D\) because the source-space projection in (8) is bounded. The first term after the identity in (12) therefore has a norm limit at zero by the unperturbed stronger-weight theorem. The second is norm analytic near zero: its spectral multiplier is separated from zero. Consequently

$$
\mathcal M(z)\longrightarrow
\mathcal M(0)
=1+\bigl(H_{P_0}^{-1/2}D\bigr)^*
\bigl(H_{P_0}^{-1/2}D\bigr)
\geq1
\tag{13}
$$

in operator norm as \(z\to0\) off the real axis. The inverse-energy factor in (13) is bounded; the same low/high decomposition proves this. Thus \(\mathcal M(z)^{-1}\) is uniformly bounded in a fixed nonreal neighborhood of zero.

No compactness of \(C\), \(D\), or the whole source space is required for this step. In particular, no finite-dimensional Fredholm replacement of the persistent source is made. Positivity is used only at the bounded zero limit in (13), where it gives invertibility.

The exact resolvent identity is

$$
R_D(z):=(H_D-z)^{-1}
=R(z)-R(z)D\mathcal M(z)^{-1}D^*R(z).
\tag{14}
$$

The necessary mixed factors are bounded in the appropriate weights. For example, split \(D=\chi(H)^2D+\eta(H)^2D\). In the low term, \(\chi(H)^2D\) has the weight in (2), so the unperturbed critical LAP bounds \(\rho^{-1}R(z)\chi(H)^2D\). The high term is bounded by its spectral gap. The adjoint argument controls the reflected factor. With \(\rho^{-s}\), \(1<s<3/2\), both mixed factors have norm limits at zero by the stronger-weight input and the same gap.

Equation (14) therefore proves a critical zero bound for \(R_D\), and a stronger-weight norm limit. The operators \(P_0\) remain adjacent to \(R(z)\); no spatial weight is commuted through them.

## Reconstruction of the lifted ground direction

Equation (3) applies to the finite column \(B\) in (7). Define

$$
T(z)=(A-z)^{-1}A^{-1},\qquad
\mathcal B(z)=1_{\mathcal E}-zT(z)B^*R_D(z)B.
\tag{15}
$$

The weighted bounds for \(R_D\) and \(B\) make \(B^*R_D(z)B\) uniformly bounded near zero. Hence \(\mathcal B(z)^{-1}\) exists and is uniformly bounded after shrinking that neighborhood. Formula (10) has the exact inverse

$$
S(z)^{-1}
=R_D(z)
+zR_D(z)B\mathcal B(z)^{-1}T(z)B^*R_D(z).
\tag{16}
$$

The second term is \(O(|z|)\) between the admitted weighted spaces. It is not discarded before this estimate.

Let
\(L(z):P_0\mathscr H\to\mathcal E\oplus P_0\mathscr H\)
be the column
\(L(z)=(-(A-z)^{-1}B^*,\,1)^{\mathsf T}\).
The full reduced resolvent is

$$
\boxed{
Q_h(h-z)^{-1}Q_h
=(A-z)^{-1}\big|_{\mathcal E}
+L(z)S(z)^{-1}L(\bar z)^*.
}
\tag{17}
$$

All products involving \(B\) are justified by (3). The finite \(\mathcal E\)-term is analytic at zero. Equations (14), (16), and (17) prove that, for some \(\delta_h>0\),

$$
\boxed{
\sup_{\substack{|\operatorname{Re}z|\leq\delta_h\\
0<|\operatorname{Im}z|\leq1}}
\|\rho^{-1}Q_h(h-z)^{-1}Q_h\rho^{-1}\|<\infty.
}
\tag{18}
$$

The construction first proves the estimate in a small disk. The portion of the displayed rectangle outside that disk has a fixed nonzero imaginary part after \(\delta_h\) is chosen smaller, and is covered by the ordinary resolvent estimate.

For every \(s>1\),

$$
\boxed{
\rho^{-s}Q_h(h-z)^{-1}Q_h\rho^{-s}
\longrightarrow
\bigl(h^{-1/2}Q_h\rho^{-s}\bigr)^*
\bigl(h^{-1/2}Q_h\rho^{-s}\bigr)
\quad(z\to0,\ \operatorname{Im}z\ne0)
}
\tag{19}
$$

in operator norm. The proof above gives this for each \(1<s<3/2\); multiplication by the additional bounded power of \(\rho^{-1}\) gives every larger \(s\). The positive expression on the right is identified by approaching zero along negative real energies, or their nonreal limits, in the nonnegative functional calculus.

Equation (18) excludes a positive \(h\)-atom sufficiently close to zero. It does not remove positive \(h\)-atoms farther away, and none is removed in the current argument below. The only ground projection in (18)–(19) is the actual \(\Pi_{\mathcal N}\) from (5).

## Zero graph estimate with the original charge

For a nonnegative complete independent spectator \(S_0\), put

$$
\mathbb K_h=h+T_y+S_0,\qquad
\mathbb G_h(z)=(\mathbb K_h-z)^{-1},\qquad
W=\rho^{-1}.
\tag{20}
$$

Negative shifted child energies below the zero window have an ordinary gap. Thus (18), the negative-energy bound, and the spectral theorem give a constant \(\delta_h'>0\) such that

$$
\sup_{\substack{\operatorname{Re}z\leq\delta_h'\\
\operatorname{Im}z\ne0}}
\|WQ_h\mathbb G_h(z)Q_hW\|<\infty .
\tag{21}
$$

Take \(D_0=1,D_1=q,D_{j+1}=p_{y,j}/\sqrt2\). Although \(q\) need not commute with \(h\), it does commute with \(Q_h\), because \(\mathcal N\subset\ker q\). The weighted identity used in [charge graph resolvent](complete-child-charge-graph-resolvent.md) now reads, after dropping the nonnegative \(S_0\)-term,

$$
\sum_{i\geq1}\|D_i(Wu)\|^2
\leq
\operatorname{Re}\langle W^2u,\mathbb K_hu\rangle
-\operatorname{Re}\langle Wu,WVW^{-1}Wu\rangle
+C\|Wu\|^2 .
\tag{22}
$$

The additional penalty term is bounded by (4). The one-charge energy estimate, its adjoint, and the source-side energy estimate therefore prove

$$
\boxed{
\sup_{\substack{\operatorname{Re}z\leq\delta_h'\\
\operatorname{Im}z\ne0}}
\|WD_iQ_h\mathbb G_h(z)Q_hD_jW\|
<\infty
\qquad(0\leq i,j\leq d+1).
}
\tag{23}
$$

The proof needs \(D_iQ_h=Q_hD_i\), not \(D_i\mathbb G_h=\mathbb G_hD_i\). Formula (23) is a low-total-energy graph estimate with the original physical charge. It is not a claim about moving \(q\) through a spectral factor of \(h\) at positive total energy.

## Original low-energy leakage into the modified high spectrum

Choose a fixed real smooth modified-child factor \(\psi_h(h)\), equal to one near zero and supported inside the interval of (18), and put

$$
\eta_h(h)=\bigl(1-\psi_h(h)^2\bigr)^{1/2}.
\tag{24}
$$

It can be chosen as part of a smooth squared partition. In particular \(\eta_h(h)h^{-1}\) is bounded. All constants in this section refer to this fixed modified-child split.

Use the original low-child factors from batch 068,

$$
F_\delta=P_0 f(H/\delta),
\tag{25}
$$

and choose a broader smooth contraction \(F_\delta^+\) on the original ground complement, equal to one on the spectral support of \(F_\delta\), with support in \([0,c\delta]\). For sufficiently small \(\delta\), the fixed low factor in (2) is one on both supports.

Equation (2) and the original zero Green bound give
\(H_{P_0}^{-1/2}\chi(H)P_0C\in\mathcal B\).
Consequently

$$
\|C^*F_\delta^+\|\leq C\sqrt\delta,\qquad
\|VF_\delta^+\|\leq C\sqrt\delta,\qquad
\|[V,F_\delta]\|\leq C\sqrt\delta .
\tag{26}
$$

For the first estimate, write \(F_\delta^+C\) as
\(H_{P_0}^{1/2}F_\delta^+\,
H_{P_0}^{-1/2}\chi(H)P_0C\).
The second uses boundedness of \(C\), and the third follows by taking the adjoint of the same estimate.

The following exact formula handles the change of child spectral decomposition:

$$
\eta_h(h)F_\delta^+
=\eta_h(h)h^{-1}(H+V)F_\delta^+.
\tag{27}
$$

Since \(HF_\delta^+=O(\delta)\), equation (26) proves

$$
\|\eta_h(h)F_\delta^+\|
+\|F_\delta^+\eta_h(h)\|
\leq C\sqrt\delta.
\tag{28}
$$

Retaining the broad original factor in its proper slot gives the stronger charge leakage estimate

$$
\boxed{
\|F_\delta\eta_h(h)\|\leq C\sqrt\delta,\qquad
\|qF_\delta\eta_h(h)\|
=\|qF_\delta F_\delta^+\eta_h(h)\|
\leq C\delta.
}
\tag{29}
$$

These are bounded spectral leakage estimates. A small norm of \([V,F_\delta]\) alone would not justify replacing
\([F_\delta,\mathbb G_h]=\mathbb G_h[V,F_\delta]\mathbb G_h\)
by a small boundary error. No such replacement is made.

## Exact compressed current

Keep the original Hamiltonian in the cutoff current:

$$
\begin{aligned}
K_H&=H+T_y+S_0,\qquad
E_\delta=F_\delta\kappa(T_y),\\
\mathcal C_{\delta,R,\epsilon}
&=E_\delta[K_H,\chi_{R,\epsilon}]E_\delta,\qquad
L=\epsilon R.
\end{aligned}
\tag{30}
$$

Here \(\kappa\) is the fixed compact kinetic cap and \(\chi_{R,\epsilon}\) is the actual annular conic cutoff of the batch-068 theorem. An additional spectator \(S_0\) is unchanged by the cutoff. There is no new term \([V,\chi_{R,\epsilon}]\) in (30).

That theorem gives the exact bounded factorization

$$
\begin{aligned}
\mathcal C_{\delta,R,\epsilon}&=X_{\delta,R,\epsilon}w_L,
\qquad w_L=(\rho+L)^{-1},\\
\|X_{\delta,R,\epsilon}\|
&\leq C\nu,\qquad
\nu=\sqrt\delta+L^{-1}
+\epsilon(1+\delta^{-1/2}L^{-1}).
\end{aligned}
\tag{31}
$$

It retains both terms of each first-order current. Define
\(a=[q,\chi_{R,\epsilon}]\) and
\(b_j=[p_{y,j},\chi_{R,\epsilon}]\).
Their actual supports give

$$
\|ar\|\leq C\epsilon^{-1},\qquad
\|b_jr\|\leq C,\qquad r=\langle y\rangle.
\tag{32}
$$

The fixed kinetic multipliers satisfy
\(\|r^{-1}\kappa(T_y)r\|+\|r^{-1}p_y\kappa(T_y)r\|\leq C_\kappa\).

Suppressing the argument \(h\) of \(\eta_h\), the four types of terms in \(\mathcal C_{\delta,R,\epsilon}\eta_h r\) have the following exact placements:

$$
\begin{aligned}
(qE_\delta)aE_\delta\eta_h r
&=(qE_\delta)(ar)(F_\delta\eta_h)
(r^{-1}\kappa r),\\
E_\delta a(qE_\delta)\eta_h r
&=E_\delta(ar)(qF_\delta\eta_h)
(r^{-1}\kappa r),\\
(p_{y,j}E_\delta)b_jE_\delta\eta_h r
&=(p_{y,j}E_\delta)(b_jr)(F_\delta\eta_h)
(r^{-1}\kappa r),\\
E_\delta b_j(p_{y,j}E_\delta)\eta_h r
&=E_\delta(b_jr)(F_\delta\eta_h)
(r^{-1}p_{y,j}\kappa r).
\end{aligned}
\tag{33}
$$

The outer terms carry the original factor \(1/2\). Only child/outer tensor commutations are used here; no coefficient \(a,b_j\) is moved through a child spectral factor. Equations (29), (32), and (33) give

$$
\boxed{
\|\mathcal C_{\delta,R,\epsilon}\eta_h(h)r\|
\leq C\left(\frac{\delta}{\epsilon}+\sqrt\delta\right).
}
\tag{34}
$$

Every modified high-child spectral component is retained in this estimate.

## Full modified-product return

The smooth squared partition in (24) gives the exact identity

$$
\begin{aligned}
\mathcal C\mathbb G_h(z)\mathcal C^*
={}&
\mathcal C\psi_h(h)\mathbb G_h(z)\psi_h(h)\mathcal C^*\\
&+\mathcal C\eta_h(h)\mathbb G_h(z)\eta_h(h)\mathcal C^*.
\end{aligned}
\tag{35}
$$

The factors \(\psi_h,\eta_h\) commute with the modified product resolvent. They are not commuted through \(\mathcal C\).

Because \(\mathcal N\subset\ker H\), both endpoint factors \(F_\delta\) annihilate \(\mathcal N\). Hence
\(\mathcal C\Pi_{\mathcal N}=\Pi_{\mathcal N}\mathcal C=0\).
The fixed low-energy insertion theorem applied to (18) gives

$$
\sup_{\operatorname{Im}z\ne0}
\|\rho^{-1}Q_h\psi_h(h)\mathbb G_h(z)
\psi_h(h)Q_h\rho^{-1}\|<\infty .
\tag{36}
$$

This is the complete spectator direct integral of a fixed smoothly filtered modified-child estimate. Equations (31) and (36), with \(w_L\rho\) a contraction, bound the first line of (35) by \(C\nu^2\).

For the second line use the already established critical free-center estimate

$$
\sup_{\operatorname{Im}z\ne0}
\|r^{-1}(h+T_y+S_0-z)^{-1}r^{-1}\|\leq C_{\rm free}.
\tag{37}
$$

It is the complete direct integral of the free estimate and requires no child boundary theorem. This is the same [complete-product input](complete-product-radiation-free-division.md) used in the earlier product constructions. In particular, (37) includes every positive \(h\)-atom and the entire modified-child continuum.

Insert \(r\) at the two endpoints of the high term in (35), and use (34). The result is

$$
\boxed{
\sup_{\operatorname{Im}z\ne0}
\|\mathcal C_{\delta,R,\epsilon}
(h+T_y+S_0-z)^{-1}
\mathcal C_{\delta,R,\epsilon}^*\|
\leq C\left[
\nu^2+\left(\frac{\delta}{\epsilon}+\sqrt\delta\right)^2
\right].
}
\tag{38}
$$

For
\(0<\delta\leq\epsilon^2\)
and
\(L\sqrt\delta\geq1\),
this gives the same useful smallness scale as the original product:

$$
\boxed{
\sup_{\operatorname{Im}z\ne0}
\|\mathcal C_{\delta,R,\epsilon}
(h+T_y+S_0-z)^{-1}
\mathcal C_{\delta,R,\epsilon}^*\|
\leq C(\delta+\epsilon^2+L^{-2}),
\qquad L=\epsilon R.
}
\tag{39}
$$

The fixed reference and the fixed modified-child low split are chosen first. Then choose \(\epsilon\), choose \(\delta\leq\epsilon^2\) inside the fixed original low window, and finally take \(R\) so that \(\epsilon R\sqrt\delta\geq1\). No constant in (38) depends on the resulting \(\delta,\epsilon,R\).

## Spectral and transport scope

The zero theorem concerns the actual \(h_3\), with ground kernel \(\mathcal N\), the complete persistent \(C_3\), and its original finite border. The current theorem concerns the exact doubly compressed original-\(H_3\) current in (30), now returned through the actual modified product resolvent.

Positive \(h_3\)-atoms are not subtracted in (35)–(39). They are absent in the fixed zero window by (18); every other point branch remains in the high term and is controlled through the independent free center and the leakage estimate (29). The ground branch is removed by the exact current range, not by an assumed equality of the two ground projections.

The result does not assert a uniform child-weighted bound for the bare compression
\(\rho^{-1}F_\delta(H)(h+T_y-z)^{-1}F_\delta(H)\rho^{-1}\).
A nonzero overlap with a positive modified-child atom can still produce an outer on-shell singularity in that expression. The cutoff coefficients and the endpoint placements in (33) are essential to the current-return theorem.

No equality \([F_\delta,V]=0\) is used. Equations (10), (26), (27), and (33) retain respectively the ground mixing, the penalty coupling, the original-to-modified spectral leakage, and the actual current coefficient order. Transport through the remaining physical oblique extraction and the global coherent return remains a separate task.
