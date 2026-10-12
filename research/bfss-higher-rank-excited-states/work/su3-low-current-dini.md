# SU(3) low-current regularity

The actual lifted-child gap isolated in this note is now closed in [localized child intertwiner](su3-local-child-intertwiner.md), including the spectral-insertion error. Together with the inputs below, that companion proves the physical weighted LAP on compact intervals in one fixed small positive interval, with weights $s>1/2$. The failed global-filter and ordinary kinetic-comparison arguments remain excluded; no global $C^{1+0}$ inheritance is inferred.

Date: 2026-10-12. Status: new Dini estimates for the globally decaying bulk and neck errors, product-child regularity, a local parent-filter transfer lemma, and a weighted functional-calculus comparison for the actual extraction. The remaining task is regularity of the persistent lifted child contribution under the actual assembled current. Neither a global $C^{1+0}$ assertion nor an SU(3) limiting absorption principle is established here. These deductions await independent review.

The actual self-adjoint current and its first commutators are proved in [low-current domain](su3-low-current-domain.md) and [homogeneous positive current](su3-homogeneous-positive-current.md). The local abstract theorem needed for propagation is now proved separately in [local Mourre criterion](local-mourre-dini-criterion.md). This note identifies which parts of that theorem's remaining hypothesis are available.

## Target

Keep $H=H_3$, $Q^2=H$, $P=1-\Pi_0(H)$, and

$$
A=F(H)P\mathcal A_{\rm raw}PF(H),
\qquad B=i[H,A]\in\mathcal B(\mathcal H).
\tag{1}
$$

Choose a compact interval $I\Subset(0,\delta)$, with $F=1$ on a larger neighborhood. The positive-current result gives a strict Mourre estimate on a neighborhood of $I$, and $H\in C^1(A)$ is established. It is sufficient to prove

$$
\int_0^1
\|e^{itA}\eta(H)B\eta(H)e^{-itA}-\eta(H)B\eta(H)\|
\,\frac{dt}{t}<\infty,
\tag{2}
$$

where $\eta=1$ near $I$. The local theorem cited above proves sufficiency directly using boundedness of the full $B$; it does not identify (2) with local $C^{1+0}$ regularity of every smooth function of $H$.

The proper-child remainder cannot be treated as an error decaying in the full radius. Deep in a $2+1$ channel it retains the actual SU(2) commutator remainder tensored with the outer identity. Its internal compactness does not imply compactness on the parent Hilbert space.

## Decaying remainder

Consider first the bulk error, the principal angular error after signed cancellation, and the generator neck transport. Their actual annular representations are those in [homogeneous extraction](su3-homogeneous-extraction.md) and the positive-current note. Choose the child ground-tail exponent $s=2$ in the neck bound. For these terms, the exterior form error beyond radius $R$ obeys

$$
|\mathfrak b_{>R}[x,y]|
\le CR^{-1/2}\|Qx\|\,\|Qy\|.
\tag{3}
$$

Use the actual bilinear annular decomposition to truncate $\mathfrak b$, rather than placing a cutoff around its bounded Riesz representative. In a proper chart the truncation is in the outer radius $r=\langle y\rangle$. Retain the original cone cutoffs on both physical slots. The conditions $|B|\le Cr$ and compact fast support $|Y|\le C'r$ then put both slots of the truncated form inside $\rho\le C_{\rm cov}R$.

This support statement remains valid for $D_2\otimes1_y$, where $D_2=A_2^0-A_2$. It preserves $y$; the incoming and outgoing cone cutoffs constrain its two internal variables separately. No cone cutoff is commuted through a ground projection. Known chart transitions require only a fixed enlargement of the ball.

The truncated form is represented distributionally by $B_R$. Before integration by parts it has at most one physical derivative on each slot. Transfer derivatives in the first slot to obtain an operator of total order at most two. The finite parameter derivatives, oscillator moments, exact density, and compact fast kernels give

$$
\operatorname{supp} B_Ru,\ \operatorname{supp} B_R^*u
\subset\{\rho\le C_{\rm cov}R\},
\qquad
\|B_Ru\|+\|B_R^*u\|
\le CR^N\|\zeta_Ru\|_{H^2},
\tag{4}
$$

for some fixed $N$ and a slightly enlarged physical cutoff $\zeta_R$. Kernels diagonal in shared slow coordinates are understood as local Sobolev operators in (4), not as Hilbert--Schmidt kernels. If an omitted-mass expression occurs, write $\mathcal M^*\mathcal M=1-\mathcal L^*\mathcal L$ before taking this representation; there is no need to differentiate a square root.

The finite-rank child factors have the required polynomial local Sobolev bounds. For ground vectors these follow from $H_2\phi=0$ and local ellipticity; for $A_2\phi$ they follow by applying the known compact-fast first-order kernel. Both internal variables in (4) have already been truncated.

Let $G_j=g_j(Q)P$ be the smooth compact spectral factors appearing in a fixed-energy commutator or a first-resolvent-commutator formula. The ambient Hamiltonian has constant elliptic principal part and matrix potential of degree at most four. Standard local elliptic estimates consequently give

$$
\|\zeta_RG_j\|_{\mathcal H\to H^2}\le C R^{N_0},
\tag{5}
$$

with a finite exponent; the precise exponent is immaterial. The charge Fourier formula bounds $[\rho,g_j(Q)]$, while the ground moments give $\rho\Pi_0$ bounded. Thus, with $T_R=G_1B_RG_2$,

$$
\|\rho T_R\|+\|\rho T_R^*\|\le CR^M.
\tag{6}
$$

The established $A\rho^{-1}$ bound converts (6) into range membership in $D(A)$ and

$$
\|AT_R\|+\|AT_R^*\|\le CR^M.
\tag{7}
$$

Together with (3), this proves for the bounded decaying-error representative $T$

$$
\begin{aligned}
\|T-T_R\|&\le CR^{-1/2},\\
\|e^{itA}Te^{-itA}-T\|
&\le C(R^{-1/2}+|t|R^M)
\le C|t|^{1/(2M+1)}.
\end{aligned}
\tag{8}
$$

Hence this part of the actual commutator is Dini. Multiplication by $\eta(H)$ preserves the conclusion, since $\eta(H)\in C^1(A)$ has a norm-Lipschitz orbit. This argument does not cover the persistent child remainder.

## Exact product

Put $a_2=A_2^0$, $a=a_2+a_y$, and $K=H_2-\Delta_y/2$. The existing SU(2) theorem implies

$$
\boxed{\qquad H_2\in C^{1+0}(a_2),\qquad K\in C^{1+0}(a).\qquad}
\tag{9}
$$

The ground removal in the first assertion needs only a bounded perturbation argument. Let $R_2=(H_2+1)^{-1}$, $P_2=1-\Pi_{02}$, and $C_2=i[R_2,A_2]$. The established inclusion $\operatorname{Ran}\Pi_{02}\subset D(A_2)$ gives $P_2\in C^1(A_2)$, and

$$
i[R_2,a_2]=P_2C_2P_2.
\tag{10}
$$

Its orbit is Dini under $A_2$. Since $a_2-A_2=D_2$ is bounded, the group difference is bounded by $|t|\|D_2\|$, which transfers that modulus to $a_2$. No assertion $D_2\in C^1(A_2)$ is needed.

For completeness, the product assertion is uniform in the outer kinetic energy. Write

$$
R_\lambda=(H_2+1+\lambda)^{-1},\qquad
C_\lambda=i[R_\lambda,a_2],\qquad\lambda\ge0.
\tag{11}
$$

The inhomogeneous charge-form bound gives $\|C_\lambda\|\le C(1+\lambda)^{-1/2}$. With $B_\lambda=(1+\lambda R_2)^{-1}$ one has $C_\lambda=B_\lambda C_0B_\lambda$. For $\lambda\le L$, its internal orbit modulus is bounded by $\omega_{C_0}(t)+CL|t|$; for $\lambda>L$, use $CL^{-1/2}$. Taking $L=|t|^{-2/3}$ gives a uniform Dini modulus $\omega_{C_0}(t)+C|t|^{1/3}$. Outer dilation rescales $\lambda$, and

$$
\partial_\lambda C_\lambda=-R_\lambda C_\lambda-C_\lambda R_\lambda
\tag{12}
$$

bounds the corresponding derivative after multiplication by $\lambda$. The other product resolvent-commutator term is $-2\lambda R_\lambda^2$ and has bounded internal and outer commutators. This proves the second assertion in (9).

## Local filter transfer

There is a useful exact-product statement which avoids claiming global inheritance under energy filtering. Let $a_F=F(K)aF(K)$ with its self-adjoint realization, and choose real smooth $\chi$ with support strictly inside $\{F=1\}$. On the natural core,

$$
a_F\chi(K)-\chi(K)a=F(K)[a,\chi(K)].
\tag{13}
$$

The right side is bounded by (9). Duhamel's identity therefore gives

$$
\|e^{ita_F}\chi(K)-\chi(K)e^{ita}\|\le C|t|.
\tag{14}
$$

If a bounded product operator $C$ satisfies $C=\chi(K)C\chi(K)$ and is Dini under $a$, (14) transfers that Dini modulus to $a_F$, with an additional $O(|t|)$ term. In particular, a doubly energy-localized product first commutator supported strictly inside the filter plateau has this regularity.

Equation (14) is an intertwining statement for the exact product. Replacing its identification $\chi(K)$ by an actual physical channel embedding requires a new estimate; (14) alone does not make that replacement.

## Actual energy comparison

Some of the needed physical comparison can be proved without higher slow derivatives of an unknown complement. In one fixed proper chart, write

$$
L=J^*\tau,\qquad \mathcal F=SL-LQ,\qquad S^2=K.
\tag{15}
$$

The inhomogeneous raw extraction estimate is

$$
\|r\mathcal Fv\|\le C\|v\|_{D(Q)}.
\tag{16}
$$

It includes the angular source. It follows either by multiplying its $O(r^{-1})$ coefficient by $r$, or from the global proper extraction in [high-superspin first moment](high-superspin-first-moment.md#one-global-extraction). The estimate is an arbitrary-vector statement; its use here does not impose a superspin condition. In contrast to the homogeneous bulk estimate, (16) retains an ordinary $\|v\|$ term and makes no false homogeneous claim about the angular source.

Let $g$ be a smooth compact parent energy factor, with or without $P$, and let $\varphi\in\mathcal S(\mathbb R)$. Define

$$
D_\varphi=\varphi(S)L-L\varphi(Q).
\tag{17}
$$

Since $[S,r]$ is bounded multiplication, the Fourier Duhamel formula and (16) give

$$
\|rD_\varphi g(H)\|\le C_{\varphi,g}.
\tag{18}
$$

Indeed the intertwining integrand is $e^{i(t-s)S}\mathcal F e^{isQ}g(H)$. Commuting $r$ through the first group costs at most $C|t-s|$; the physical group preserves the bounded charge graph norm of $g(H)$. The resulting Fourier integral uses only finite moments of $\widehat\varphi$.

There is also the exact graph identity

$$
S D_\varphi
=D_\varphi Q+\varphi(S)\mathcal F-\mathcal F\varphi(Q).
\tag{19}
$$

The right side has a bounded $r$-weighted norm after multiplication by $g(H)$: use (18) with $Qg(H)$, (16), and boundedness of $[r,\varphi(S)]$. Therefore

$$
\boxed{\quad
\|rD_\varphi g(H)\|+\|rS D_\varphi g(H)\|
\le C_{\varphi,g}.
\quad}
\tag{20}
$$

This proves a weighted graph statement without differentiating $\mathcal Fg(H)$.

Choose $\varphi(q)=f(q^2)$ with $f=1$ on the support of $g$. Then

$$
\|(1-f(K))Lg(H)\|_{D(S);\,r>R}\le C R^{-1}.
\tag{21}
$$

The notation means both the ordinary and $S$-graph exterior output norms. Moreover

$$
S f(K)Lg(H)-f(K)LQg(H)=f(K)\mathcal Fg(H)
\tag{22}
$$

is $O(R^{-1})$ in the same graph norm, because both $f(K)$ and $Sf(K)$ are smooth compact spectral functions of $S$. Thus one may insert a fixed model energy cutoff in the actual extracted charge pair, and then replace its charge image by the model charge, at a radius-decaying graph cost. This cutoff is a device in the regularity proof; it does not change the unfiltered child generator in (1).

The child charge remainder is bounded on $D(S)\times D(S)$. Consequently (21)--(22) provide the appropriate first step for comparing its actual Hamiltonian contribution with the low-model-energy product current. This still does not prove its orbit regularity under the physical $A$.

## Remaining lifted estimate

An internally truncated child remainder has the outer coordinate unrestricted. A useful sufficient route is to represent its physical lift by bounded identifications $T_L$, with internal cutoff scale $L$, and prove

$$
A T_L-T_La\in\mathcal B,
\qquad \|A T_L-T_La\|\le CL^M,
\tag{23}
$$

together with an approximation error $O(L^{-\epsilon})$ for the corresponding bounded localized child current. One natural identification contains an actual extraction adjoint, a parent energy localization inside the plateau, and two model energy factors around the internal cutoff. Equation (23) would transfer model orbit regularity by Duhamel, exactly as (14) does in the exact product, and permit a polynomial truncation argument.

The established form identity for $\mathfrak c_Q(\mathcal A_{\rm raw})$ does not imply (23). The weighted extraction comparison (20) is also not (23): it compares physical and model charges and functional calculi, whereas (23) compares the unbounded dilation generators on the lifted range. No assertion that a child internal cutoff preserves total energy, or that a physical energy cutoff preserves a proper cone, is available.

This is the remaining actual-channel input in this note. The globally decaying error estimate (8), product result (9), local plateau transfer (14), and graph comparison (20) are completed inputs for that calculation. The abstract theorem shows that global regularity outside the plateau need not be supplied.

## Global filtered countermodel

Global product regularity cannot simply be assigned to a parent-filtered generator. An exact model demonstrates the point. On $\mathbb C^2\otimes L^2(\mathbb R,dq)$ put

$$
h=\begin{pmatrix}1&0\\0&2\end{pmatrix},\qquad
a_h=\sigma_x,\qquad T=e^{2q},\qquad a_y=i\partial_q,
\qquad K=h+T,\qquad a=a_h+a_y.
\tag{24}
$$

The variable $q$ is logarithmic outer momentum. Here $K\in C^\infty(a)$, and every child operator is finite dimensional. Write $f_j(q)=F(j+e^{2q})$. Then

$$
a_F=F(K)aF(K)
=\operatorname{diag}(f_j i\partial_q f_j)+f_1f_2\sigma_x.
\tag{25}
$$

The diagonal transport velocities are $f_j^2$. Choose a region where $f_1f_2\ne0$ and $f_1^2\ne f_2^2$. The off-diagonal part of $C=i[(K+1)^{-1},a_F]$ is the nonzero multiplication operator

$$
-r_1r_2f_1f_2\sigma_y,
\qquad r_j=(j+e^{2q}+1)^{-1}.
\tag{26}
$$

Conjugation by the diagonal part of (25) transports this off-diagonal block between different flows. For every sufficiently small $t\ne0$, choose packets supported in an interval narrower than the separation of these two flows. The transported and untransported packets have disjoint supports, giving an orbit norm difference bounded below by a positive constant independent of $t$. The bounded off-diagonal term in (25) changes the conjugation by only $O(|t|)$. Thus $C$ is not norm continuous under $a_F$.

The same example can make a smooth $g(K)$ supported inside $\{F=1\}$ fail $C^{1+0}(a_F)$: its first commutator connects an energy in that support to an energy in the transition of $F$, where the velocities differ. This does not contradict (14), which requires localization of both operator endpoints within the plateau. It explains the value of the separate local-current criterion.

This countermodel disproves an abstract inheritance claim. It is not a proof that the actual BFSS localized current fails (2).

## Ordinary kinetic comparison obstruction

One alternative would be to remove the parent filter and prove self-adjointness of $\mathcal A_{\rm raw}$ using the ordinary comparison $N=1-\Delta_X+\rho^4$. Scale counting of fast derivatives and the quartic weight alone is insufficient for this proposal.

In an exact proper slice, let $s=(B,y)$, let $P_s=|\omega_s\rangle\langle\omega_s|$ be the outer fast projection, and write the slow kinetic principal symbol as

$$
\ell(s,Y;\xi)=g^{ss}(s,Y)\xi\cdot\xi.
\tag{27}
$$

The inverse differential of the intrinsic slice in [intrinsic tube kinetic comparison](intrinsic-tube-kinetic-comparison.md) has a fast-dependent slow metric. The term $Bw=[w,Y]$ in the orbit differential is responsible for this dependence. The outer current has slow symbol $(y\cdot\xi_y)P_s$. Its kinetic commutator therefore contains the third-order slow symbol

$$
i(y\cdot\xi_y)[\ell(s,\cdot;\xi),P_s].
\tag{28}
$$

This symbol is not identically zero. For an internal covector, the inverse differential includes $\xi_\ell=-\mathsf H^{-*}\mathcal A_B^*\xi_B$; its squared norm contributes a nonconstant fast multiplier to (27). Take a residual-gauge-invariant phase $\phi(B,y)=|y|+\lambda|B|^2$ near a small nonzero internal tuple with a transverse spatial component. Then $y\cdot\nabla_y\phi>0$, while the internal correction varies on the fast support.

Set $m(s)=\langle\omega_s,\ell(s,\cdot;d\phi)\omega_s\rangle$ and $h_s=(\ell-m)\omega_s$. For compact slow support in a fixed annulus, the physical smooth vectors

$$
u_k=e^{ik\phi(s)}\zeta(s)(\omega_s+i h_s)
\tag{29}
$$

have a nonzero $k^3$ leading current in (28), since $\langle\omega+ih,i[\ell,P](\omega+ih)\rangle=2\|h\|^2$. In contrast, $\langle u_k,Nu_k\rangle=O(k^2)$. Choose the internal support below the child scalar generator's inner cutoff and inside a proper-channel interior, so no other differential principal symbol cancels this one. The child ground correction has only a finite-rank internal symbol.

Thus the proposed Nelson form bound by $q_N$ fails. A coefficient which is small in the fixed exterior radius cannot dominate arbitrarily large slow frequency. This excludes this ordinary kinetic comparison; it does not exclude another self-adjoint realization of the raw current using a suitably adapted comparison.

## Scope

The actual self-adjoint filtered current, bounded first commutator, and low-energy strict Mourre estimate remain established. This note adds Dini regularity for its globally decaying errors and several concrete inputs for its persistent child term. A local abstract theorem now reduces the remaining propagation task to (2). Estimate (23), or another actual proof of the same localized child regularity, is still needed before an SU(3) limiting absorption or singular-continuous-spectrum conclusion is drawn.
