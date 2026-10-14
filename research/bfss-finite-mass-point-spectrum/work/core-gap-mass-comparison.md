# Core-gap mass comparison

The actual complete complementary charge admits an exact slow-target Schur response with energy at the original mass scale. Its Hamiltonian form differs from the square of that response by an explicitly positive target metric $1+O(s^{-1})$ and a retained Dirichlet range defect. At the frozen slow symbol, the derivative-coupled fast oscillator has an exact simple ground line for every covector. The full frozen Schur response is a scalar multiplier $\mu\ge1$ times the complete canonical slow charge, and the corresponding Hamiltonian symbol is $\mu$ times the canonical charge square. Thus the principal response cannot lower that canonical square.

These are fiftieth-batch derivations. [The preceding note](core-gap-effective-charge.md) supplies the accepted tube form, capture bound, Gaussian section, fixed-window row estimate, diagonal cancellation and full complementary Hamiltonian gap. Those inputs are not re-audited. The original physical Gauss constraint, slice density and force-scale width are retained. The exact first subprincipal coefficients have mass-compatible bounds, but a uniform estimate for the remaining quantization and complementary response is still missing. This note does not prove $q_{\rm slow}\le C(\mathcal Q+h^2\mathcal M)$ or decide the original positive point-spectrum problem. The final source record includes two literature comparisons and a reported scope incident.

## Setting

Use the accepted normalization

$$
h=(N^2-1)^{-1},\qquad s=\sqrt{(N^2-1)/N},\qquad
\lambda=hs,\qquad k\le K.
$$

Fix one enlarged bounded true-gap Dirichlet tube and its normalized, cut Gaussian section $J=J_R$. Write $P=JJ^*$, $Q=1-P$. All Hilbert spaces below are physical residual-gauge spaces. Let $D=\mathscr Q_v$ denote the closed minimal selected charge with Dirichlet form domain $\mathcal F$; its closed form is $q[u]=\|Du\|^2$. No self-adjointness of this first-order Dirichlet realization is assumed.

In the exact slice normalization,

$$
D=E+D_s+R_{\rm der}+R_{\rm curv}+h\mathcal C_v.
$$

Here the density cancellation is already incorporated into the full cubic-spin multiplier $\mathcal C_v$. The physical slow charge $D_s$ includes both child blocks and the free relative center. For an actual packet, write $\mathcal Q=q[u]$ and $\mathcal M=\|u\|^2$. The mass energy is $\varepsilon=O(h^{5/3})$, whereas $\lambda=hs\asymp h^{3/4}$. All constants below may depend on the fixed rank bound $K$, component gap $g>0$, slow support bound $B$, and enlarged-tube constants, but not on $N$ or a fast occupation cutoff.

The even, neutral, equivariant section satisfies $P\mathcal F\subset\mathcal F$. Thus

$$
\mathcal F_Q=\mathcal F\cap Q\mathcal H,
\qquad
\mathcal F_s=\{\eta:J\eta\in\mathcal F\}
$$

are legitimate inherited domains. The accepted full complementary form gap is

$$
q[w]\ge c\lambda\|w\|^2\qquad(w\in\mathcal F_Q). \tag{1}
$$

In particular (1) involves the full derivative, curvature and cubic-spin terms, not the fast oscillator alone.

## Relative row and a first-charge singular gap

The accepted projected-row argument can be applied to every $w\in\mathcal F_Q$, without a low-energy premise. The normal-connection and static rows cost $Ch\|w\|^2$. The derivative row is first shielded to the fixed fast window, after which the accepted Gaussian localization estimate gives

$$
\|J^*Dw\|^2
\le C\left[h\|w\|^2+\frac hs\bigl(Nq[w]+\|w\|^2\bigr)\right]. \tag{2}
$$

The cut Gaussian adds exponentially small graph-norm errors to (2). Its fast-charge error is also exponentially small. All required section derivatives have only polynomial prefactors at fixed gap, so these terms can be absorbed after reducing the Gaussian exponent. The section cutoff preserves fast parity, neutrality and gauge equivariance. Equation (2) therefore holds with a changed uniform constant for the exact cut section.

Combining (1) and (2) yields

$$
\|J^*Dw\|^2\le\theta_N q[w],
\qquad
\theta_N\le C\left(s^{-1}+s^{-2}+hN/s\right)\le C/s. \tag{3}
$$

Take $N$ large enough that $\theta_N<1/2$. Define the exact block maps

$$
A\eta=J^*DJ\eta,\quad B\eta=QDJ\eta,
\quad Rw=J^*Dw,\quad Cw=QDw. \tag{4}
$$

Here $A,B$ have domain $\mathcal F_s$, and $R,C$ have domain $\mathcal F_Q$. Symmetry of the original minimal charge gives $R=B^*|_{\mathcal F_Q}$ in the pairing sense; the row notation $R$ avoids imposing any extra adjoint domain. Orthogonality of $P,Q$ gives exactly

$$
\|Cw\|^2=q[w]-\|Rw\|^2
\ge(1-\theta_N)q[w]
\ge c(1-\theta_N)\lambda\|w\|^2. \tag{5}
$$

The operator $C$ is closed: if $w_j\to w$ and $Cw_j\to f$, (5) makes $Dw_j$ Cauchy; closedness of $D$ then gives $w\in\mathcal F_Q$ and $Cw=f$. Consequently $C$ is injective and has closed range

$$
\mathcal R=\operatorname{Ran}C\subset Q\mathcal H.
$$

Let $\Pi$ be the orthogonal projection onto $\mathcal R$. Its Moore–Penrose inverse is the bounded map

$$
C^\dagger=C^{-1}\Pi:Q\mathcal H\longrightarrow\mathcal F_Q,
\qquad
\|C^\dagger\|\le[c(1-\theta_N)\lambda]^{-1/2}. \tag{6}
$$

It is bounded also for the $D$ graph norm. One has $C^\dagger C=1$ on $\mathcal F_Q$ and $CC^\dagger=\Pi$. Define

$$
T=RC^\dagger:Q\mathcal H\longrightarrow\mathcal H_s.
$$

Equations (3) and (5) imply the dimension-uniform estimate

$$
T=T\Pi,\qquad
\|T\|^2\le\frac{\theta_N}{1-\theta_N}=O(s^{-1}). \tag{7}
$$

Neither onto-ness nor self-adjointness of $C$ or $C^\dagger$ has entered.

## Exact slow-target charge and range defect

For $\eta\in\mathcal F_s$ define

$$
S\eta=(A-TB)\eta,
\qquad
 d\eta=(1-\Pi)B\eta. \tag{8}
$$

For every actual $u=J\eta+w\in\mathcal F$, $w\in\mathcal F_Q$, its complementary equation is $QDu=B\eta+Cw$. Applying $C^\dagger$ gives the exact reconstruction

$$
w=C^\dagger QDu-C^\dagger B\eta. \tag{9}
$$

Substituting into the slow row and projecting the complementary equation onto the range defect gives

$$
\boxed{
 S\eta=J^*Du-TQDu,
 \qquad d\eta=(1-\Pi)QDu.
} \tag{10}
$$

The second equation must be kept. Without it the first-charge elimination can admit coefficients whose source $B\eta$ lies outside the range of the Dirichlet complementary charge. It is a genuine slow-target corrected charge $S$, accompanied by an explicit compatibility column $d$.

Because $T$ vanishes on $\mathcal R^\perp$, the operator taking $(J^*Du,\Pi QDu,(1-\Pi)QDu)$ to $(S\eta,d\eta)$ has squared norm at most $1+\|T\|^2$. Hence

$$
\boxed{
\|S\eta\|^2+\|d\eta\|^2
\le\frac{q[u]}{1-\theta_N}.
} \tag{11}
$$

The factor is $1+O(s^{-1})$, rather than the weaker factor obtained by a triangle inequality. The construction preserves the complete original residual Gauss law. It does not identify $S$ with the canonical child charge.

## Exact relation to the full Hamiltonian Schur form

The first-charge formula gives a precise form factorization. Put

$$
e=Cw+\Pi B\eta\in\mathcal R,
\qquad
L=1_{\mathcal R}+T^*T|_{\mathcal R}.
$$

For arbitrary inherited $\eta,w$, the two orthogonal rows of $Du$ give the exact identity

$$
q[J\eta+w]=\|S\eta+Te\|^2+\|e\|^2+\|d\eta\|^2. \tag{12}
$$

Every $e\in\mathcal R$ is available in this minimization, because $C^\dagger$ maps it into $\mathcal F_Q$. Completing the square yields

$$
q[J\eta+w]
=\mathfrak q_0[\eta]
+\bigl\|L^{1/2}(e+L^{-1}T^*S\eta)\bigr\|^2, \tag{13}
$$

where

$$
\boxed{
\mathfrak q_0[\eta]
=\inf_{w\in\mathcal F_Q}q[J\eta+w]
=\|(1+TT^*)^{-1/2}S\eta\|^2+\|d\eta\|^2.
} \tag{14}
$$

The exact minimizing complement is

$$
w_*(\eta)=-C^\dagger\left(\Pi B\eta+L^{-1}T^*S\eta\right). \tag{15}
$$

Thus the full Hamiltonian response and the slow-target first-charge response differ by a bounded positive metric on the slow target and the explicit range-defect column. In particular

$$
(1-\theta_N)\|S\eta\|^2+\|d\eta\|^2
\le\mathfrak q_0[\eta]
\le\|S\eta\|^2+\|d\eta\|^2. \tag{16}
$$

If $I_0\eta=J\eta+w_*(\eta)$, then (13) can equally be written

$$
q[u]=\mathfrak q_0[\eta]+q[u-I_0\eta], \tag{17}
$$

since $u-I_0\eta$ lies in the complete physical complement. This is the exact zero-regularization version of the batch-49 identity, now with its charge-level target displayed explicitly. No replacement of the complementary Hamiltonian inverse by $E^{-2}$ has been made.

Equations (14)-(17) are inherited-domain identities. They do not assert that the unregularized shorted form is closed: a general coefficient Cauchy sequence need not control $C^\dagger B\eta$. The accepted positive regularization remains useful. Its full-complement variational form satisfies

$$
\mathfrak q_z[\eta]
=\inf_w\{q[J\eta+w]+z\|w\|^2\}\ge\mathfrak q_0[\eta],
$$

and on every actual packet

$$
\|S\eta\|^2+\|d\eta\|^2
\le(1-\theta_N)^{-1}\mathfrak q_z[\eta]
\le(1-\theta_N)^{-1}\bigl(q[u]+z\|w\|^2\bigr). \tag{18}
$$

The accepted capture estimate bounds the last penalty by $Cz(q[u]/\lambda+s^{-1}\|u\|^2)$. Therefore the same mass-scale choice of $z$ gives a mass-order genuine slow-target charge and a mass-order compatibility defect, with no occupation restriction.

## Exact derivative-coupled fast line

Take the distinguished spatial axis to be $e=9$ and choose the selected unit spinor with $\gamma^8v=v$. Let $K_i=\operatorname{ad}(b_i)|_{\mathfrak n}$ in the accepted real off-block convention, with $\|K_e^{-1}\|\le g^{-1}$. For an actual slow semiclassical covector $\xi$—the symbol of $-ih\partial_b$, not an unscaled derivative—put

$$
X_r=\xi_r/s,\qquad T_r=\operatorname{ad}(X_r)|_{\mathfrak n},\qquad r\ne e.
$$

The $T_r$ are real skew matrices. After $t=\sqrt{h/s}\,z$, the original off-block Gauss equation changes the eliminated fast momentum exactly to

$$
\pi_e^\xi
=-K_e^{-1}\sum_{r\ne e}K_rp_r
+K_e^{-1}\sum_{r\ne e}T_rz_r.
\tag{19a}
$$

This keeps the order of $K_e^{-1}$ and all color matrices. Reversing the global bracket convention reverses all $T$ terms and leaves the conclusions unchanged. The full frozen fast operator is a real linear Dirac oscillator

$$
E_\xi=E+R_{\rm der}(\xi)
=\sqrt\lambda\,\theta_f\cdot L_\xi(b)(p,z).
\tag{19b}
$$

No slow Clifford potential has been substituted for $R_{\rm der}$.

The spin decomposition used in the accepted fast normal form gives the output coordinates of $L_\xi$ explicitly. With $a=1,\ldots,7$,

$$
\begin{aligned}
f_a&=p_a-K_az_8+K_8z_a,\\
f_e&=\pi_e^\xi-K_ez_8,\qquad g_8=p_8,\\
\mathbf h&=\left(K_e\otimes I_7+\sum_{i=1}^7K_i\otimes J_i\right)z_\perp.
\end{aligned}
\tag{19c}
$$

The last block is unchanged by $\xi$. Its accepted accretive-component estimate yields $\|z_\perp\|\le g^{-1}\|\mathbf h\|$. Set

$$
A_0=-\sum_{a\in\{1,\ldots,7,e\}}K_a^2\ge g^2I.
$$

Substitution of the first line of (19c) into $f_e$ gives

$$
(A_0+T_8)z_8
=K_ef_e+\sum_{a=1}^7K_af_a+K_8g_8
-\sum_{a=1}^7(K_aK_8+T_a)z_a.
\tag{19d}
$$

Since $T_8$ is real skew, $\|(A_0+T_8)^{-1}\|\le g^{-2}$. Equations (19c)–(19d) determine every coordinate and momentum, and prove

$$
\begin{aligned}
\|L_\xi^{-1}\|
&\le C_{g,B}\left(1+\max_{a=1,\ldots,7}\|\xi_a\|_{\rm op}/s\right),\\
\|L_\xi\|
&\le C_{g,B}\left(1+\max_{r\ne e}\|\xi_r\|_{\rm op}/s\right).
\end{aligned}
\tag{19e}
$$

The off-block adjoint norm can replace the slow-color operator norm in these upper bounds. No smallness assumption on $\xi$ is needed for invertibility; the distinguished component $\xi_8$ does not degrade the inverse estimate.

The exact oscillator normal form therefore has a unique full-space fast kernel $P_\xi$ and an all-occupation gap

$$
E_\xi^2\ge c_{g,B}\lambda
\left(1+\max_{a=1,\ldots,7}\|\xi_a\|_{\rm op}/s\right)^{-2}(1-P_\xi).
\tag{19f}
$$

Along the path $t\xi$ the kernel stays simple, so its parity and central character remain the accepted even and neutral values. The family is equivariant under simultaneous residual block transformations of $b,\xi$. This argument does not impose a classical replacement for the original quantum Gauss constraint.

## Frozen principal comparison

Write $F_\xi=E_\xi$ and keep the complete canonical selected slow symbol

$$
C_s(b,\xi)=\theta_s\cdot\left(
\sum_i\gamma^iv\,\xi_i
-s\sum_{i<j}\gamma^{ij}v\,[b_i,b_j]\right).
$$

At fixed $b,\xi$ its coefficients are real scalars. It is linear in slow Clifford generators, so

$$
C_s^2=\tau I,\quad \tau\ge0,
\qquad \{F_\xi,C_s\}=0.
$$

Therefore the complete frozen charge $D_\xi=F_\xi+C_s$ satisfies

$$
D_\xi^2=F_\xi^2+\tau I. \tag{19}
$$

Keep the original even fast line $P_0=|\phi_0\rangle\langle\phi_0|$. For $\tau>0$, parity gives

$$
P_0D_\xi^{-1}P_0=C_s g_\tau,
\qquad
P_0D_\xi^{-2}P_0=g_\tau I,
\quad
g_\tau=\langle\phi_0,(F_\xi^2+\tau)^{-1}\phi_0\rangle. \tag{20}
$$

The complementary charge block is invertible here, rather than merely having a closed range. Indeed $P_0$ has finite rank in the frozen fast-plus-slow-fermion Hilbert space and lies in the domain of $D_\xi$. Subtracting its bounded finite-rank off-diagonal blocks makes the diagonal compression self-adjoint with compact resolvent. If its complementary block annihilates $w$, then $D_\xi w=P_0f$; applying $P_0D_\xi^{-1}$ gives $0=C_sg_\tau f$, whence $f=w=0$. Compact resolvent now gives invertibility.

Consequently both exact frozen Schur operators are determined by (20):

$$
\boxed{
S_{\rm fr}=\mu C_s,
\qquad H_{{\rm eff},{\rm fr}}=\mu\tau I,
\qquad \mu=(\tau g_\tau)^{-1}\ge1.
} \tag{21}
$$

The charge square is $S_{\rm fr}^2=\mu^2\tau$, whereas the full Hamiltonian Schur symbol is $\mu\tau$. They are not interchangeable. The exact metric in (14) relates them:

$$
1+T_{\rm fr}T_{\rm fr}^*=\mu I. \tag{22}
$$

To see (22) directly, the full inverse has column $D_\xi^{-1}P_0=(P_0-Q_0C_{\rm fr}^{-1}B_{\rm fr})S_{\rm fr}^{-1}$. Squaring its norm and using (20) gives $g_\tau I=S_{\rm fr}^{-1}(1+T_{\rm fr}T_{\rm fr}^*)S_{\rm fr}^{-1}$. Multiplication on both sides by $S_{\rm fr}$ proves (22).

If $c=|\langle\phi_0,\phi_\xi\rangle|^2$, the full spectral measure yields

$$
c\le\tau g_\tau\le1,
\qquad 1\le\mu\le c^{-1}\quad(c>0). \tag{23}
$$

The lower comparison in (21) does not require a near-one overlap. When $\tau=0$ and $c>0$, the full kernel is $P_\xi$ tensored with the slow fermion space. A vector in the kernel of the complementary block would solve $D_\xi w=P_0f$. Pairing with the full kernel gives $f=0$ because the overlap is nonzero, and then $w\in\ker D_\xi\cap\operatorname{Ran}Q_0=0$. The same compact-resolvent argument proves complementary invertibility there. The continuous extension of (21) has $S_{\rm fr}=0$, $H_{{\rm eff},{\rm fr}}=0$, and $\mu=1/c$. No assertion about the $\tau=0,c=0$ case is needed.

These are complete-fast-space identities, and they exhibit an all-orders principal cancellation: the negative response cannot lower the canonical frozen energy. The kinetic-potential cross term in $C_s^2$ has not been discarded. Equations (19)–(23) do not identify an ordinary gradient norm with the physical canonical slow form.

## Exact anisotropic weight

Use the complex off-block space $V=\operatorname{Hom}(\mathbb C^\ell,\mathbb C^k)$. For a total-traceless slow color $q$, split its two traceless block parts and normalized relative center, and put

$$
|q|_{\rm an}^2=\ell|q_k^0|^2+k|q_\ell^0|^2+N|q_c|^2.
$$

The exact rectangular identity is

$$
\|\operatorname{ad}(q)|_{\mathfrak n}\|_{\rm HS(real)}^2=2|q|_{\rm an}^2.
\tag{23a}
$$

For a spatial tuple, sum this norm over its components. On each fixed region $\max_r\|\xi_r\|_{\rm op}/s\le R$, the condition numbers in (19e) are uniformly bounded. The covariance and fermion polar matrix are the finite matrix functions of $L_\xi$ used in the preceding note. Their first derivatives are Hilbert–Schmidt Lipschitz, with constants depending only on $g,B,R$. The normalized Gaussian and fermion vacuum derivative formulas consequently give

$$
\|d_\xi P_\xi[\delta\xi]\|^2
\le C_{g,B,R}s^{-2}|\delta\xi|_{\rm an}^2.
\tag{23b}
$$

The coefficient perturbation is exactly $K_e^{-1}\operatorname{ad}(\delta\xi_r)/s$. Its Hilbert–Schmidt norm controls the Hilbert-space derivative of the rank-one vacuum; there is no additional count of slow colors. Integrate along $t\xi$ and use the rank-one projection-distance identity to obtain

$$
1-c=\|P_\xi-P_0\|^2
\le\min\left(1,C|\xi|_{\rm an}^2/s^2\right).
\tag{23c}
$$

Therefore, for sufficiently small fixed $\delta>0$,

$$
|\xi|_{\rm an}^2\le\delta s^2
\quad\Longrightarrow\quad
1\le\mu\le1+C|\xi|_{\rm an}^2/s^2.
\tag{23d}
$$

The small-block, bulk and center coefficients are respectively $\ell/s^2$, $k/s^2$ and $N/s^2$. Replacing them by a single unweighted bound loses the bulk gain.

## First subprincipal coefficient

Extend the accepted phase at $\xi=0$ by projection transport along $t\xi$. Let $A_b,A_\xi$ be its Berry covectors. The finite Gaussian and fermion curvature formulas of the preceding note have the trace bound

$$
|F(\delta_1,\delta_2)|
\le C\|dL_\xi[\delta_1]\|_{\rm HS}\|dL_\xi[\delta_2]\|_{\rm HS}.
\tag{23e}
$$

Differentiation of the actual coefficient matrix, including $K_e^{-1}$, gives on the stated $\xi/s$ region

$$
\|d_bL_\xi[\delta b]\|_{\rm HS}\le C|\delta b|_{\rm an},
\qquad
\|d_\xi L_\xi[\delta\xi]\|_{\rm HS}\le Cs^{-1}|\delta\xi|_{\rm an}.
\tag{23f}
$$

Radial homotopy in $\xi$ and duality in (23a) then yield

$$
\begin{aligned}
|A_b(b,\xi)-A_b(b,0)|&\le C\frac{\sqrt N}{s}|\xi|_{\rm an},\\
|A_\xi(b,\xi)|&\le C\frac{\sqrt N}{s^2}|\xi|_{\rm an}.
\end{aligned}
\tag{23g}
$$

This phase extension need not have flat Berry curvature even on scalar-color tuples. Already the one-oscillator shear $p\mapsto p+\alpha z$ produces a Gaussian phase with nonzero mixed position/parameter curvature. The commuting zero-symbol argument of the preceding note therefore cannot be repeated over the whole enlarged phase space.

Let $V(b,\xi)$ denote the expectation in the moving fast vacuum of the unit-scale quadratic curvature and cubic-spin coefficient. Its slow-color coefficients are traces against position-covariance blocks and $K_e^{-1}\Omega_\xi$. Their Hilbert–Schmidt Lipschitz dependence, followed by the same rectangular trace duality, gives

$$
\|V(b,\xi)-V(b,0)\|\le C\frac{\sqrt N}{s}|\xi|_{\rm an}.
\tag{23h}
$$

This bound uses the compressed coefficient, not a norm estimate on the full cubic multiplier.

There is an exact check of the first Weyl coefficient. Write $j(b,\xi)$ for the normalized even fast section, and formally normalize its Weyl quantization to an isometry through order $h$. Every term in $j^*\#E_\xi\#j$ vanishes by fast parity. Expanding the three factors of $j^*\#C_s\#j$ and using $d(j^*j)=0$ gives the normalized first-order term

$$
h\left(A_\xi\cdot\partial_b C_s-A_b\cdot\partial_\xi C_s\right),
\tag{23i}
$$

up to the common Poisson-sign convention. The Gram normalization cancels the term $(ih/2)\{j^*,j\}C_s$. Since $\partial_\xi C_s$ is the fixed kinetic Clifford map and $\|\partial_b C_s[y]\|\le CsB|y|$, equations (23g)–(23h) bound the change of the complete first subprincipal symbol from its $\xi=0$ value by

$$
C h\frac{\sqrt N}{s}|\xi|_{\rm an}.
\tag{23j}
$$

The $\xi=0$ value is the accepted diagonal $W_v$. If an operator realization preserves this weighted coefficient estimate, its squared norm is bounded by

$$
C\frac{h^2N}{s^2}\mathcal K_{\rm an}[\eta]
\le Ch^2Nq_{\rm slow}[\eta]+Ch^2\|\eta\|^2,
\tag{23k}
$$

using the accepted physical estimate $\mathcal K_{\rm an}\le CNq_{\rm slow}+C\|\eta\|^2$ and $N/s^2=O(1)$. Equation (23k) is a sufficient consequence of a weighted quantization bound, not a claim that this bound has already been proved. Formula (23i) is an explicitly computed formal first coefficient; (23a)–(23h) are finite-parameter matrix and oscillator statements.

## Color contraction in phase quantization

For an orthonormal basis $q_a$ of the total-traceless slow block algebra, set $T_a=i\operatorname{ad}(q_a)|_V$. Its exact Casimir is

$$
\sum_a T_a^2=NI_V.
\tag{23l}
$$

The two traceless blocks contribute $k-1/k$ and $\ell-1/\ell$; the normalized relative center contributes $1/k+1/\ell$. These add to $N$. An overall scalar color, if included, acts trivially.

Define the color-matrix multiplication and differential operators

$$
\mathbf D_i=\sum_a b_i^aT_a,
\qquad
\mathbf\Xi_j=\frac1s\sum_aT_a(-ih\partial_{b_j^a}).
$$

Their exact commutator is

$$
[\mathbf\Xi_j,\mathbf D_i]
=\frac1s\sum_{a,c}b_i^c[T_a,T_c](-ih\partial_{b_j^a})
-i\frac{hN}{s}\delta_{ij}I_V.
\tag{23m}
$$

The first term is the frozen color-symbol commutator with the displayed ordering. The second is the complete canonical reordering term. Thus an elementary $b$–$\xi$ contraction costs $hN/s\asymp\lambda$, rather than $hN^2/s$. Both blocks and the center are needed for this exact identity.

There is also an exact tensor contraction. With $d_c=k\ell$,

$$
\left\|\sum_aT_a\otimes T_a\right\|_{\rm HS}^2
=\ell^2(k^2-1)+k^2(\ell^2-1)+N^2
=O_K(N^2).
\tag{23n}
$$

Indeed $\operatorname{Tr}_V(T_aT_b)$ is $\ell\delta_{ab}$ on the traceless $k$ block, $k\delta_{ab}$ on the traceless $\ell$ block, and $N$ on the normalized center; the cross-block traces vanish. Expanding the tensor Hilbert–Schmidt square proves (23n).

These identities distinguish the terms from one phase contraction after normal ordering: a pure scalar trace can be as large as $(h/s)Nd_c=O(s^{-1})$, a quadratic excitation coefficient has Hilbert–Schmidt bound $(h/s)N\sqrt{d_c}=O(\sqrt h)$, and a four-creation tensor has bound $(h/s)O_K(N)=O(\lambda)$. The last two sizes, multiplied by the fast-charge factor $\sqrt\lambda$, are compatible with squared error $O(h\lambda)=O(h^{7/4})$, below the mass scale. This is a single-contraction estimate. It neither removes the scalar trace nor controls every higher product. In particular one-particle matrix differential coefficients on the common slow Hilbert space cannot be second-quantized as if they were scalar parameters.

## Quantization limit

One compressed-charge parity statement is exact beyond the symbol expansion. If a realized operator $J_\#$ has a fast-even kernel (as does a Weyl quantization of the even moving section), then $\Gamma_fJ_\#=J_\#$ and

$$
J_\#^*(E+R_{\rm der})J_\#=0
$$

as a quadratic-form identity on its inherited domain. Any slow Gram normalization $J_\#(J_\#^*J_\#)^{-1/2}$ preserves this identity. Thus no higher quantization remainder from the fast-odd term survives in the compressed charge. This does not control the off-diagonal response or prove that the realized lift is an isometry with a uniform domain.

The actual corrected charge is

$$
S=D_s^{\rm phys}+W_R-K,
\qquad K=RC^\dagger B. \tag{24}
$$

The accepted diagonal estimate already gives on physical coefficients

$$
\|W_R\eta\|^2\le Ch^2Nq_{\rm slow}[\eta]+Ch^2\|\eta\|^2
$$

up to exponentially small section changes. Thus the missing canonical mass comparison is precisely a uniform bound on the nonlocal response $K$, or an equivalent quantization of the positive frozen multiplier in (21). For example a bound

$$
\|K\eta\|\le a\|D_s^{\rm phys}\eta\|+Ch\|\eta\|,
\qquad a<1\text{ uniformly}, \tag{25}
$$

would combine with (11) and the diagonal estimate to close $q_{\rm slow}[\eta]\le C(q[u]+h^2\|u\|^2)$. More general form comparisons could also suffice; (25) is only a concrete sufficient target.

The row and singular gap alone yield merely

$$
\|K\eta\|^2\le\frac{\theta_N}{1-\theta_N}\|B\eta\|^2. \tag{26}
$$

The normal part of the source has generic squared size $h\|\eta\|^2$, so (26) leaves the known $h/s$ energy floor. This is not an issue that a sharper triangle inequality resolves. At the purely abstract block level, take a two-dimensional self-adjoint charge with

$$
D=\begin{pmatrix}a&b\\b&c\end{pmatrix},
\qquad b=\sqrt h,\quad c=\sqrt\lambda,
\quad a=b^2/c.
$$

The complementary form gap is $b^2+c^2\ge\lambda$, the row ratio is $b^2/(b^2+c^2)=1/(1+s)$, and $S=a-b^2/c=0$, while the uncorrected slow square is $a^2=h/s$. The vector $(1,-b/c)$ has exactly zero full charge. This example only diagnoses the insufficiency of the abstract estimates; it is not a BFSS counterexample and does not encode its parity and Clifford structure.

The frozen BFSS parity and anticommutation remove this abstract obstruction at principal level, as (19)-(23) show. Equations (23g)–(23j) further bound each explicitly computed first subprincipal coefficient by $Ch\sqrt N\,|\xi|_{\rm an}/s$, compatible with the desired $h^2$ remainder after the accepted anisotropic canonical form estimate. What remains unproved is a uniform operator estimate for the higher quantization remainder and its comparison to the exact $C^\dagger$ response. The number of slow coordinates is $O(N^2)$, so a fixed-dimensional pseudodifferential estimate without tracked constants does not supply it. No canonical mass-order claim follows from this note without that last step.

## Buffered Dirichlet range defect

The exact range-defect column must remain in the domain formulation. For the actual interior source it can nevertheless be suppressed below every polynomial scale by a buffered choice of the same force-width tube. This refinement uses the full original complementary charge, not a replacement oscillator.

### Buffered choice

Choose the same force-scale geometry with two fixed radii. The cut Gaussian section $J$ is supported in $|t|<R_0$, while the full Dirichlet tube has fast radius $R_1>R_0$, with

$$
R_0\asymp R_1-R_0\asymp s^{-3/2}.
$$

The actual slow support is contained in a compact, invariant subdomain of the enlarged true-gap slow domain, with a fixed positive distance from its boundary. This is allowed by the accepted fixed-factor tube enlargement: its width remains $O(s^{-3/2})$, and the complete complementary gap and relative-row absorption continue to hold for sufficiently large $N$.

Write $P=JJ^*$, $Q=1-P$, $C=QDQ$ on the inherited Dirichlet domain, and $\Pi=\operatorname{Proj}\operatorname{Ran}C$. As in the companion note,

$$
\|Cw\|\ge c\sqrt\lambda\|w\|,
\qquad \lambda=hs. \tag{27a}
$$

The defect is $d\eta=(1-\Pi)B\eta$, $B=QDJ$. Its target is $\ker C^*$.

### Why a direct local-domain assertion is insufficient

For $f\in\ker C^*$ one initially knows only $QDf=0$ distributionally. It is not legitimate to infer $Df\in L^2$: its projected part $PDf$ can contain slow derivatives. Consequently one cannot apply the complementary gap to a central cutoff $\chi f$ merely by citing ordinary local regularity of $D$.

The remedy is a self-adjoint completion of the block-diagonal operator. Its domain argument is only for each fixed $N$; no uniform lower-order regularity constants will enter the eventual exponential estimate.

### First-order part of the off-diagonal block

Work in the accepted exact density representation. The full charge has the uniformly positive slice principal metric; its density correction is retained as a zeroth-order term. The off-diagonal block

$$
V_{\rm off}=PDQ+QDP
$$

has a slow first-order part only through $R_{\rm der}$. The fast derivative part can be integrated against the smooth, compactly supported fast section and is bounded on $L^2$ for each fixed $N$. The canonical slow Clifford symbol preserves $P$; derivatives of $P$, curvature and spin are also zeroth order.

At a slow covector $\xi$, fast parity makes the diagonal of $R_{\rm der}(\xi)$ vanish. The exact Gaussian second moment, with the radial cutoff included, gives

$$
\|R_{\rm der}(\xi)J\|^2
\le C\frac hs |\xi|_{\rm an}^2
\le C\frac{hN}s |\xi|^2.
$$

Thus the off-diagonal slow principal symbol satisfies

$$
\|\sigma_1(V_{\rm off})(\xi)\|
\le\epsilon_N|\xi|,
\qquad \epsilon_N=C\sqrt{hN/s}\longrightarrow0. \tag{27b}
$$

Here $\xi$ is the symbol of the semiclassical slow momentum. The estimate is an operator norm on the entire fast Hilbert space: an off-diagonal matrix with column $B_\xi$ and row $B_\xi^*$ has norm $\|B_\xi\|$. No occupation restriction is involved.

### Global completion and its domain

Fix a compact slow neighborhood of the cutoffs to be used. Extend the full first-order charge to a symmetric operator $D_{\rm ext}$ on all slow and fast coordinates, agreeing with $D$ near that neighborhood and the entire fast support relevant to the cutoffs. Its coefficients and all needed derivatives are bounded for fixed $N$, and its principal metric remains uniformly positive.

One concrete extension uses a bounded, invariant, convex, slightly enlarged true-gap slow set. Its Euclidean metric projection is equivariant. Convolving that projection with a small radial mollifier gives a smooth equivariant map taking values in the same convex set and equal to the identity on a smaller compact interior set. Evaluate the original coefficient matrices at that map, and use a radial fast clipping map which is the identity on the enlarged tube. Symmetrize the derivative terms. The exact density and other zeroth-order terms are extended smoothly and boundedly. Evaluating the original principal frame at admissible points preserves its ellipticity. Extend the normalized cut section by the same slow map; it remains compactly supported in $|t|<R_0$. Denote its fibre projection by $P_{\rm ext}$.

The ordinary symmetric differential operator $D_{\rm ext}$ has a self-adjoint realization with domain $H^1$. To recall the argument, freezing its smooth uniformly elliptic principal coefficients and using a quadratic partition of unity gives

$$
\|h\nabla v\|\le C_0\|D_{\rm ext}v\|+b_N\|v\|,
$$

with $C_0$ depending only on the principal ellipticity bounds. Ordinary differential elliptic regularity first gives $H^1$ locally for the maximal domain. Large spatial cutoffs and this estimate then give global $H^1$; compactly supported mollification gives the reverse inclusion and the minimal domain. The derivative coefficients are bounded, so the large-cutoff commutators tend to zero. This proves self-adjointness on $H^1$ without a boundary condition at infinity.

Form the global off-diagonal operator from $D_{\rm ext},P_{\rm ext}$. Its first-order coefficient still satisfies (27b); all other pieces are bounded zeroth-order operator-valued kernels for fixed $N$. Fourier freezing in the slow coordinates, followed by a quadratic slow partition of unity, gives

$$
\|V_{{\rm off},{\rm ext}}v\|
\le C\epsilon_N\|h\nabla_b v\|+b_N'\|v\|
\le C'\epsilon_N\|D_{\rm ext}v\|+b_N''\|v\|. \tag{27c}
$$

For clarity, the frozen slow Fourier estimate uses the complete fast operator norm (27b). Slow cutoffs commute with the fibre projection. Coefficient-freezing and cutoff errors are zeroth order; their constants can depend on $N$. A quadratic partition keeps the leading constant independent of the number of patches. Finer patches absorb coefficient variation into the leading coefficient, rather than introducing a dimension factor there.

For large $N$, the relative bound in (27c) is less than one. Therefore

$$
D_{\rm diag}=D_{\rm ext}-V_{{\rm off},{\rm ext}}
=Q_{\rm ext}D_{\rm ext}Q_{\rm ext}
 +P_{\rm ext}D_{\rm ext}P_{\rm ext} \tag{27d}
$$

is self-adjoint with the same $H^1$ domain. This last step can be checked directly: for sufficiently large $|y|$, (27c) gives $\|V_{{\rm off},{\rm ext}}(D_{\rm ext}\mp iy)^{-1}\|<1$. A Neumann inverse makes both $D_{\rm diag}\mp iy$ onto; symmetry gives self-adjointness. All constructions can be made invariant under the residual compact gauge group, and their restrictions to the physical invariant Hilbert space have the corresponding physical $H^1$ domain.

### Localizing an adjoint-null vector

Let $f\in\ker C^*$. Take a smooth invariant product cutoff $\chi(b,t)=\chi_s(b)\chi_f(t)$ compactly supported in the physical tube, where $\chi_f=1$ on the full support of $J$. Then

$$
\chi J=\chi_sJ,\qquad [\chi,P]=[\chi,Q]=0. \tag{27e}
$$

Put $v=\chi f$ and extend it by zero to the global completion. It lies in $Q_{\rm ext}\mathcal H$. For any smooth global test vector, multiply by $\chi$, use (27e), and test the defining equation $C^*f=0$ on the resulting compactly supported complementary vector. This gives the exact distributional identity

$$
D_{\rm diag}v=Q[D,\chi]f. \tag{27f}
$$

The right side is in $L^2$. This argument never applies $PD$ to $f$ as an $L^2$ operator; it uses only dual testing. By self-adjointness and the $H^1$ domain in (27d), the distributional identity (27f) places $v$ in $H^1$. Its compact support and complementary constraint then give

$$
\chi f\in\mathcal F_Q,
\qquad C(\chi f)=Q[D,\chi]f. \tag{27g}
$$

The exact physical principal metric has a uniform upper bound on this force-scale tube. Hence

$$
\|[D,\chi]f\|\le Ch\,\||\nabla\chi|f\|. \tag{27h}
$$

All nonuniform constants from the domain argument have disappeared from (27g)-(27h).

### Iterated interior bound

Let $U_0$ contain the support of $B\eta$. It includes the complete support of the cut section in fast coordinates and the actual slow support. It has a fast buffer of order $s^{-3/2}$ and a fixed slow buffer inside the Dirichlet boundary.

Choose nested invariant product neighborhoods $U_j$ and cutoffs $\chi_j$ equal to one on $U_j$, supported in $U_{j+1}$, whose transition thickness is

$$
\delta=A\frac h{\sqrt\lambda},
$$

with fixed sufficiently large $A$. Their fast plateau always contains the support of $J$, so (27e)-(27h) apply. Equations (27a), (27g), and (27h) imply

$$
\|f\|_{L^2(U_j)}
\le \frac{C h}{\sqrt\lambda\,\delta}
       \|f\|_{L^2(U_{j+1})}
\le\tfrac12\|f\|_{L^2(U_{j+1})}. \tag{27i}
$$

The available number of layers is bounded below by a fixed multiple of

$$
\frac{R_1-R_0}{\delta}
\asymp \frac{s^{-3/2}\sqrt{hs}}h
=\frac1{s\sqrt h}\asymp\sqrt N\asymp s.
$$

Iterating (27i) yields

$$
\boxed{\ \|f\|_{L^2(U_0)}\le Ce^{-cs}\|f\|.\ } \tag{27j}
$$

The exponential here is $e^{-c\sqrt N}$, not the stronger Gaussian section-tail exponent $e^{-cN}$. It is nevertheless below every fixed polynomial scale.

Duality in the closed space $\ker C^*$ now gives the exact source estimate

$$
\boxed{
\|d\eta\|=\|(1-\Pi)B\eta\|
\le Ce^{-cs}\|B\eta\|.
} \tag{27k}
$$

For actual coefficients, the accepted canonical graph bound and smooth Gaussian source estimates bound $\|B\eta\|$ by a fixed polynomial in $N$ times $(q[u]+\|u\|^2)^{1/2}$. Such a polynomial is absorbed by reducing $c$ in (27k). Thus the actual range-defect energy is exponentially small for this buffered Dirichlet realization.

This result does not remove $d$ from the exact domain formulation, nor does it prove a global surjectivity statement for $C$. It shows that the Dirichlet cokernel has exponentially little overlap with an interior physical Gaussian source. The nonlocal response $K=RC^\dagger B$ still requires its own uniform canonical comparison.

## Source and scope record

The proofs above use this unit's accepted batch-49 material and the new batch-50 relative-row, principal-symbol, color-contraction and buffered-domain derivations. Two external primary sources were consulted for comparison of possible supersymmetric cancellation mechanisms; neither is used as a premise. Paban, Sethi and Stern prove a flatness constraint for an abelian Spin(9) model with nine bosons and sixteen fermions under their deformation assumptions. Their stated nonabelian extension is not proved there, so that result does not supply the present nonabelian, uniform-$N$ quantization estimate. See [Constraints From Extended Supersymmetry in Quantum Mechanics](https://arxiv.org/pdf/hep-th/9805018), abstract and §2. Hasler and Hoppe derive asymptotic free supercharges after Cartan projection and complementary elimination in a fixed-$N$, large-separation regime. Their asymptotic remainder and parameter regime do not imply the present force-width, uniform-$N$ mass comparison. See [Asymptotic Factorisation of the Ground-State for SU(N)-Invariant Supersymmetric Matrix-Models](https://arxiv.org/pdf/hep-th/0206043), pp. 3–4.

No partner-local research result was used. During a context reload, the command `cat research/*/ENTRY.md` mistakenly displayed the ENTRY files of `research/bfss-higher-rank-excited-states/` (partner #69) and `research/bfss-low-temperature-energy/` in addition to this unit's ENTRY. These were research-entry Markdown files; no other-unit input/work/output research file was read or information from those entries used in the mathematics. The incident was reported to the parent and root. All subsequent reads were explicitly scoped to this unit or temporary batch-50 files.

## Fifty-first-batch continuation

The [complete normal-response theorem](core-gap-normal-response.md) incorporates the late coherent fast-column estimate and gives a finite exact slow commutator. Its actual complete even return separates into a bounded positive metric and the response commutator $(D_s+Z)_QU-UD_s$, with the true range defect and original odd/mixed branch retained. Centered Hamiltonian transport, an exact frozen Sylvester correction and a positive frozen Clifford metric sharpen the candidate comparison. A constant-coefficient calculation shows that directly quantizing the full inverse at the present coherent width leaves an order-one residual. The actual response estimate and canonical mass transfer remain open.
