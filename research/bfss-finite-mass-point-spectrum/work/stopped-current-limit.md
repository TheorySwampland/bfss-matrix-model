# Compatibility of the stopped current limit

The thirty-sixth-batch [local diagonal estimate and angular identity](stopped-angular-current.md) give a perturbative diagonal contribution and an exact compact-core cancellation of the common position term. They retain the complete current decomposition proved here and do not yet bound the remaining original angular current.

The thirty-fifth-batch [descendant-current comparison](stopped-descendant-current.md) proves the actual radial comparison on a common output in the canonical and free graphs, yielding the favorable radial square. After summing insertions, its stopped-energy cost is $CN\tau^{-2}E_{\rm stop}$; the spectator cost $C\delta^2\sum_k E_o[\xi_{k,\tau}]$ remains explicit. The angular and local-diagonal descendant currents remain open. This forward update supersedes the radial-gap description below without changing this note's derivation.

## Result and scope

The regularization gap in [Spectator comparison in the actual stopped current](stopped-free-comparison.md) closes. For every original insertion, its common stopped-generator current exists separately and is exactly the sum of its proved ancestor and spectator currents minus an absolutely defined descendant-free current. The proof uses the actual inverse-radius correction, canonical free energy, and an exact rational divided-difference identity. It does not infer limit additivity from the compact-core generator identity.

Write the actual correction and coefficient as

$$
B_\alpha=\sum_{k=0}^{m-1}\mathcal B_{k,\alpha},\qquad
\mathcal B_{k,\alpha}=H_kU_{k,\alpha}H_k^*,\qquad
\eta=\mathfrak F\Psi,\qquad m\le N-1.
\tag{1}
$$

For insertion $k$, let $v=v(k)$ be its marked ancestor. Define $F_v=A_{v,\rm free}$ to dilate all released free coordinates descended from $v$, in their actual terminal labels. Then

$$
\boxed{
\mathcal J_B^{\rm stop}
=\mathcal J_{\rm anc}+\mathcal J_{\rm spec}
-\mathcal J_{\rm desc},
}
\tag{2}
$$

where the first two terms are exactly the currents estimated in the preceding two batches, and

$$
\boxed{
\mathcal J_{\rm desc}
=-\frac{2q}{16}\sum_{k,\alpha}\operatorname{Im}
\langle\Omega\mathcal B_{k,\alpha}\eta\Gamma_\alpha,
\Omega^{-1}F_{v(k)}\eta\rangle.
}
\tag{3}
$$

Every pairing in (3) is an ordinary Hilbert-space pairing. No limit, outer moment, derivative of a discarded vector, or identification between different terminal products is implicit in it. The free generator remains label-dependent and acts on the original final coefficient.

Thus the earlier internal-energy identity becomes

$$
\boxed{
|E_{\rm free}+\mathcal J_{\rm desc}|
\le (\epsilon_{{\rm old},N}+\epsilon_{{\rm anc},N}
+\epsilon_{{\rm spec},N})q^2M^2,
\qquad M=\|\Psi\|.
}
\tag{4}
$$

The three displayed error budgets can be made small at their stated polynomial floors. Equation (4) does not bound the remaining descendant-free current by a small multiple of energy. Its angular and radial coefficient comparison remains a genuine dynamical problem.

This is a thirty-fourth-batch derivation, pending review. The entry was reread in full. The preceding derivations are used with their stated scope. The inputs are [Stopped-child current and internal energy](stopped-child-current.md), [Actual transport of the stopped radial current](stopped-fast-transport.md), [Spectator comparison in the actual stopped current](stopped-free-comparison.md), and the actual source theorem in [Recursive eigenstate source](recursive-eigenstate-source.md).

## Actual weighted domain

Use $R=R_0$, $q=\sqrt\varepsilon$, and

$$
\Omega^2=R^2+\rho^2,
\qquad
\frac{a_*}{2N}\le q^2\le\frac{b_*}{2N}.
$$

The actual forced equation is

$$
(T_\alpha+B_\alpha)\eta
=q\eta\Gamma_\alpha+s_\alpha,
\qquad
\|\Omega^{5/2}s_\alpha\|_{\rm rms}\le S_NM.
\tag{5}
$$

The canonical form decomposes as $E_{\rm can}=E_{\rm stop}+E_{\rm free}$. Above the existing source/current floor,

$$
\|\eta\|\le M,\qquad
E_{\rm can}^{1/2}\le C_{b_*}qM.
\tag{6}
$$

In particular the complete free gradient is in $L^2$. This is a statement about the actual forced coefficient, not a canonical spectral projection assumption.

For any terminal subset $I$ of free coordinates $z$, put

$$
F_I=-i\left(z_I\cdot\partial_{z_I}+\frac{d_I}{2}\right).
$$

Its distributional action satisfies

$$
\boxed{
\|\Omega^{-1}F_I\eta\|
\le C E_{{\rm free},I}^{1/2}
+\frac{d_I}{2R}\|\eta\|,
\qquad d_I\le9(N-1).
}
\tag{7}
$$

The constant $C$ only converts the fixed canonical kinetic normalization to the ordinary Euclidean gradient. Indeed $|z_I|/\Omega\le1$. The same estimate holds in the terminal-label direct sum with its actual subsets. The upper dimension bound is the total number of released relative-center coordinates; it is not the dimension of the stopped matrix factors.

The original local insertion has $\|\Omega U_{k,\alpha}\|\le a_N$. Weighted analysis contractivity and ordinary synthesis contractivity give

$$
\boxed{
\|\Omega\mathcal B_{k,\alpha}\|\le a_N,
\qquad \|\mathcal B_{k,\alpha}\|\le a_N/R.
}
\tag{8}
$$

For example, factor $\Omega H_kU_kH_k^*$ as
$(\Omega H_k\Omega_{k+1}^{-1})(\Omega_{k+1}U_k)H_k^*$.
Consequently (7)--(8) already establish the absolute meaning of (3).

## Bounded total-dilation commutator

Let $D_j$ dilate all surviving canonical coordinates at stage $j$. For one original refinement,

$$
X_j=D_{j+1}G_j-G_jD_j,
\qquad \|X_j\|\le C(n_j+1).
\tag{9}
$$

This is the compatible whole-coordinate row used in the ancestor estimate. In particular the moving radial argument has the exact total Euler derivative

$$
E_{\rm all}\left(\frac r{R_c(s)}\right)
=\frac r{R_c(s)}\frac{R^2}{R_c(s)^2},
\qquad R_c(s)^2=R^2+\delta^2|s|^2.
\tag{10}
$$

The coefficient is between zero and one. The angular factors are homogeneous of degree zero. The original Gaussian squeeze row costs $Cn_j$, the fast-gate row is bounded, and the core contributes its original scalar partition derivative. No omitted fast map or altered stopping rule occurs in (9).

For the suffix in (1), telescoping gives

$$
X_{D,k}=D_mH_k-H_kD_{k+1},
\qquad \|X_{D,k}\|\le CN^2.
\tag{11}
$$

The local insertion also has a bounded total commutator. Split $D_{k+1}=P_{k+1}+O_{k+1}$ into selected-ancestor total and outside total dilation. The selected bound is

$$
\|[U_{k,\alpha},P_{k+1}]\|\le K_N/R
$$

from the ancestor proof. For the outside part use the actual family established in the spectator note:

$$
U_\alpha(s)=\mathsf A_\alpha(\sigma)
+\mathsf B_\alpha(\sigma)c_{o,\alpha}(s),
\qquad \sigma=|s|^2.
\tag{12}
$$

Its parameter derivatives obey

$$
\|\Omega^3\mathsf A'\|
+\|\Omega^2\mathsf B\|
+\|\Omega^4\mathsf B'\|\le p_N.
$$

Taking the outside stopped subset in that note to be the entire outside vector gives

$$
\begin{aligned}
[O_{k+1},U_\alpha]
&=-i\bigl(2\sigma\mathsf A'
+2\sigma\mathsf B'c_o(s)+\mathsf Bc_o(s)\bigr),\\
\|[O_{k+1},U_\alpha]\|&\le Cp_N/R.
\end{aligned}
\tag{13}
$$

Here the operator families retain all selected cross-label kernels. The fixed coordinate Clifford norm and $|s|\le\Omega$ prove the bound. Thus $U_k\in C^1(D_{k+1})$ with commutator norm at most $(K_N+Cp_N)/R$.

Combine (11) and (13) at the original insertion:

$$
\boxed{
\begin{aligned}
[\mathcal B_{k,\alpha},D_m]
={}&H_k[U_{k,\alpha},D_{k+1}]H_k^*\\
&+H_kU_{k,\alpha}X_{D,k}^*
-X_{D,k}U_{k,\alpha}H_k^*,\\
\|[\mathcal B_{k,\alpha},D_m]\|
&\le\frac{K_N+Cp_N+CN^2a_N}{R}.
\end{aligned}
}
\tag{14}
$$

The bounded flow derivatives giving (9), (13) prove the domain inclusions and the $C^1$ assertion. Formula (14) is not a formal commutator on compact tests alone.

At the terminal stage put $P_k=A_{v(k)}^{\rm all}$ and $O_k=D_m-P_k$. The existing ancestor result gives $\mathcal B_k\in C^1(P_k)$. Since $D_m$ and $P_k$ strongly commute, their unitary flows factor and show

$$
\mathcal B_k\in C^1(O_k),\qquad
[\mathcal B_k,D_m]=[\mathcal B_k,P_k]+[\mathcal B_k,O_k].
\tag{15}
$$

Both terms on the right are bounded. Thus their rational-current limits are additive in the ordinary bounded-commutator sense.

## Exact rational comparison on a weighted space

The following lemma is the new limit mechanism. Let $C,A$ be strongly commuting coordinate partial dilations, let $F=C-A$, and suppose a vector $h\in\mathcal H$ satisfies

$$
Fh\in\mathcal H_{-1},\qquad
\mathcal H_{-1}:=L^2(\Omega^{-2}dx).
\tag{16}
$$

The derivative in (16) is distributional. For $0<\epsilon<1/3$, define

$$
f_\epsilon(x)=\frac{x}{1+\epsilon^2x^2},\qquad
Z_{X,\pm}=(1\pm i\epsilon X)^{-1}.
$$

Every partial coordinate dilation has

$$
\|e^{itX}\|_{\mathcal H_{-1}\to\mathcal H_{-1}}
\le e^{|t|}.
\tag{17}
$$

This follows from the ordinary unitary Jacobian and
$e^{-|t|}\Omega(x)\le\Omega(e^{tP_X}x)\le e^{|t|}\Omega(x)$.
The statement is uniform in the terminal labels and their dimensions. Therefore

$$
Z_{X,\pm}
=\int_0^\infty e^{-r}e^{\mp i\epsilon rX}\,dr,
\qquad
\|Z_{X,\pm}\|_{\mathcal H_{-1}\to\mathcal H_{-1}}
\le(1-\epsilon)^{-1}.
\tag{18}
$$

Dominated convergence in this integral gives strong convergence to the identity on $\mathcal H_{-1}$.

The scalar identity

$$
f_\epsilon(c)-f_\epsilon(a)
=\frac12\sum_{\pm}
\frac{c-a}{(1\pm i\epsilon c)(1\pm i\epsilon a)}
$$

and the joint spectral calculus yield the exact weighted identity

$$
\boxed{
\bigl(f_\epsilon(C)-f_\epsilon(A)\bigr)h
=\frac12\sum_{\pm}Z_{C,\pm}Z_{A,\pm}Fh
\quad\text{in }\mathcal H_{-1}.
}
\tag{19}
$$

To justify (19) on precisely the domain (16), choose smooth compactly supported approximate identities $\phi_n$ and use joint group mollifiers

$$
h_n=\iint\phi_n(s)\phi_n(t)e^{isC}e^{itA}h\,ds\,dt.
\tag{20}
$$

They belong to $D(C)\cap D(A)$ and converge to $h$ in the ordinary Hilbert space. Because $F$ commutes with both flows, $Fh_n$ is the same mollification of $Fh$ in $\mathcal H_{-1}$ and converges there. On $h_n$, (19) is the ordinary spectral identity. Its left side passes to the limit in $\mathcal H$, hence also in $\mathcal H_{-1}$; its right side passes by (18). This proves (19) without assuming $Fh\in\mathcal H$.

Equations (18)--(19) imply both

$$
\boxed{
\begin{aligned}
\|\Omega^{-1}(f_\epsilon(C)-f_\epsilon(A))h\|
&\le(1-\epsilon)^{-2}\|\Omega^{-1}Fh\|,\\
\Omega^{-1}(f_\epsilon(C)-f_\epsilon(A))h
&\longrightarrow\Omega^{-1}Fh.
\end{aligned}
}
\tag{21}
$$

The bound is at most $9/4$ times the indicated norm for $\epsilon<1/3$. The convergence is strong; no rate in $\epsilon$ is asserted without an additional dilation moment. Also $f_\epsilon(F)h\to Fh$ in the same weighted space whenever $F$ is itself a partial dilation, by the corresponding two-resolvent formula.

If $B=B^*$ is bounded and $\Omega Bh\in\mathcal H$, (21) can be paired directly with that vector:

$$
\langle Bh,(f_\epsilon(C)-f_\epsilon(A))h\rangle
\longrightarrow
\langle\Omega Bh,\Omega^{-1}Fh\rangle.
\tag{22}
$$

The entire complex difference pairing converges. If $B\in C^1(C)$, its $C$ current already converges to the bounded commutator. Thus (22) proves existence and the value of the $A$ current. No assumption $B\in C^1(A)$ or $B\in C^1(F)$ is needed.

## Application to each actual insertion

For a bounded self-adjoint insertion $B$ and a coordinate dilation $X$, abbreviate

$$
J_{X,\epsilon}(B)
=\frac q{16}\sum_\alpha\operatorname{Re}
\langle\eta\Gamma_\alpha,i[B_\alpha,f_\epsilon(X)]\eta\rangle
=-\frac{2q}{16}\sum_\alpha\operatorname{Im}
\langle B_\alpha\eta\Gamma_\alpha,f_\epsilon(X)\eta\rangle.
\tag{23}
$$

Let $F_{\rm all}$ dilate all terminal free coordinates and put $S=A_{\rm stop}$. On each terminal product the self-adjoint dilations strongly commute and satisfy

$$
D_m=S+F_{\rm all}.
$$

Apply (21)--(22) to $C=D_m$, $A=S$, $F=F_{\rm all}$, using (7)--(8) and (14). For every insertion separately,

$$
\boxed{
J_S(\mathcal B_k)
=J_{D_m}(\mathcal B_k)-j_{F_{\rm all}}(\mathcal B_k),
}
\tag{24}
$$

where $J_X=\lim_{\epsilon\downarrow0}J_{X,\epsilon}$ and

$$
j_F(\mathcal B_k)
=-\frac{2q}{16}\sum_\alpha\operatorname{Im}
\langle\Omega\mathcal B_{k,\alpha}\eta\Gamma_\alpha,
\Omega^{-1}F\eta\rangle.
\tag{25}
$$

This proves more than existence for the finite sum: the common stopped regularization now converges insertion by insertion.

For the same marked ancestor, let $Q_k=A_{v^c,\rm stop}$, and let $F_{o,k}$ dilate its outside free coordinates. Then $O_k=Q_k+F_{o,k}$. Applying the same lemma to this pair, using (15), gives

$$
J_{Q_k}(\mathcal B_k)
=J_{O_k}(\mathcal B_k)-j_{F_{o,k}}(\mathcal B_k).
\tag{26}
$$

The left side is exactly the rationally regularized spectator current in (2) of the preceding note, so its value and perturbative estimate agree by uniqueness. The free pairing (25) is linear in its generator. Finally, $F_{\rm all}=F_{v(k)}+F_{o,k}$ and (15) give

$$
\boxed{
J_S(\mathcal B_k)
=J_{P_k}(\mathcal B_k)+J_{Q_k}(\mathcal B_k)
-j_{F_{v(k)}}(\mathcal B_k).
}
\tag{27}
$$

All currents in this argument may use the same $\epsilon$ before taking their limits. The rational functions have not been declared additive. Their difference is controlled by (21), and additivity is used only for bounded commutators in (15) and the convergent free pairings in (25).

Summing (27) is legitimate because the number of insertions is finite. For each $\epsilon$, (1) makes the sum of $J_{S,\epsilon}(\mathcal B_k)$ exactly the full common stopped-generator current. Its limit is the same $\mathcal J_B^{\rm stop}$ supplied by the corrected forced equation (5) in the stopped-child note. This proves (2) with its original convention and sign.

## Quantitative insertion into the energy identity

The ancestor estimate already gives

$$
|\mathcal J_{\rm anc}|
\le\epsilon_{{\rm anc},N}q^2M^2,
\qquad
\epsilon_{{\rm anc},N}
\le C_{a_*,b_*}\frac{N^{18}}R.
\tag{28}
$$

For completeness, the spectator estimate has the following explicit budget form. With the polynomial constants of that note, put

$$
\begin{aligned}
\mathcal P_N(R)=
&K_{o,N}+a_Nx_N+K_{o,N}D'_NR^{-3/2}\\
&+(a_ND'_N+E_{1,N})
\left(qR^{-1/2}+N^{3/4}+N^2R^{-3/2}\right).
\end{aligned}
$$

Then

$$
|\mathcal J_{\rm spec}|
\le\frac{CqN}{R}\mathcal P_N(R)M^2,
\qquad
\epsilon_{{\rm spec},N}
\le\frac{CN}{qR}\mathcal P_N(R).
\tag{29}
$$

Above its stated source floor, every coefficient in $\mathcal P_N(R)$ has a radius-independent polynomial upper bound. The comparison lemma adds no rank factor or new radius threshold. Together with the pre-existing

$$
|E_{\rm free}-\mathcal J_B^{\rm stop}|
\le\epsilon_{{\rm old},N}q^2M^2,
\qquad
\epsilon_{{\rm old},N}=\delta_N+\beta_N+\zeta_N,
$$

equations (2), (28), and (29) prove (4).

The remaining current is finite with the direct bound

$$
\begin{aligned}
|j_{F_{v(k)}}(\mathcal B_k)|
&\le Cq a_NM\left(E_{{\rm free},v(k)}^{1/2}
+\frac NR M\right),\\
|\mathcal J_{\rm desc}|
&\le Cq a_N\left(NM E_{\rm free}^{1/2}
+\frac{N^2}{R}M^2\right).
\end{aligned}
\tag{30}
$$

For the second line, each released coordinate can belong to at most $N$ marked ancestors; hence $\sum_kE_{{\rm free},v(k)}\le N E_{\rm free}$, and Cauchy--Schwarz gives $\sum_kE_{{\rm free},v(k)}^{1/2}\le N E_{\rm free}^{1/2}$. No number of terminal labels occurs.

The leading term in (30) has no inverse-radius gain. Consequently it is a finiteness estimate, not the estimate needed to force $E_{\rm free}$ to be small. Increasing $R$ alone does not remove it.

## Primitive descendant current with improved error weight

The ordinary pairing in (3) also sharpens the actual primitive reduction. Set $u_k=\eta_{k+1}$ and retain the original suffix discard

$$
d_k=(I-H_k^*H_k)u_k,
\qquad \|\Omega_{k+1}^{3/2}d_k\|\le D_NM.
$$

Exactly,

$$
\mathcal B_{k,\alpha}\eta
=H_kU_{k,\alpha}u_k-H_kU_{k,\alpha}d_k.
\tag{31}
$$

The last term has five-halves weight at most $Ca_ND_NM$. In contrast to a stopped dilation, the free generator only needs the negative-one weight (7). Hence its current error gains three halves of the floor:

$$
\boxed{
\begin{aligned}
\mathcal J_{\rm desc}
={}&-\frac{2q}{16}\sum_{k,\alpha}\operatorname{Im}
\langle\Omega H_kU_{k,\alpha}u_k\Gamma_\alpha,
\Omega^{-1}F_{v(k)}\eta\rangle
+\mathcal R_{\rm comp},\\
|\mathcal R_{\rm comp}|
\le{}&\frac{CqNa_ND_N}{R^{3/2}}M
\left(E_{\rm free}^{1/2}+\frac NR M\right).
\end{aligned}
}
\tag{32}
$$

This substitutes the actual forward coefficient for the backward one with an explicit error; it does not discard the Gram defect. On the massive band, (6) makes its relative energy cost at most
$Ca_ND_NN R^{-3/2}(1+N/(qR))$.

The same improvement applies to the already proved actual radial Clifford transport. For any of its five-halves error rows $e$ with $\|\Omega^{5/2}e\|\le P_NM$,

$$
\boxed{
q|\langle e\Gamma_\alpha,F_{v(k)}\eta\rangle|
\le\frac{CqP_N}{R^{3/2}}M
\left(E_{{\rm free},v(k)}^{1/2}+\frac NR M\right).
}
\tag{33}
$$

Thus the original radial part can be written with the exact terminal rows of (30)--(31) in the radial-transport note, replacing the stopped generator by $F_{v(k)}$:

$$
\frac{2q}{16}\sum_{k,\alpha,j}\operatorname{Im}
\langle-i h_{a(j),\alpha}^{\rm final}\xi_{k,j}\Gamma_\alpha,
F_{v(k),j}\eta_j\rangle
+\mathcal R_{\rm rad},
\tag{34}
$$

with $|\mathcal R_{\rm rad}|$ bounded by the right side of (33), summed over stages, using $P_N+a_ND_N$ in place of $P_N$. The matching rows are summed by Cauchy--Schwarz, not by terminal-label count. The vectors $\xi_{k,j}$ and $\eta_j$ remain the distinct actual vectors from that note; no division by a radial profile has occurred.

Equations (32)--(34) improve the error budget and isolate the same actual first-order radial/angular expression at the free-derivative scale. The inverse-square scalar-profile comparison alone still does not control a free derivative of its mismatch. A sign or a sharper comparison of that expression, retaining the original angular weights and the different descendant free-coordinate sets, is needed to advance (4). The source and compatibility defects are no longer hidden in a regularization issue.
