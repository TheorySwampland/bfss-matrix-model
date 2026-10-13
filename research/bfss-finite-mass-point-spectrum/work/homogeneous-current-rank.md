# Rank costs in the actual homogeneous current

## Result and scope

The twenty-sixth-batch [actual squeeze factorization](squeeze-discard-current.md) refines the structure of the critical coefficient term in this note after insertion through the physical frame: the squeeze splits exactly into a partition commutator remainder, an original-gate tail and a pairing with the actual discard. The twenty-seventh-batch [scalar-jet proof](squeeze-scalar-jet.md) completes its faster decay and rank bounds, including the weighted sum. These are coefficient-current estimates; the matching physical source and Gram terms must be retained when using them. A useful complete massive-band rank bound remains open.

The [physical current construction](physical-squeeze-current.md) now supplies self-adjoint physical observables, their exact signed source identities, and cancellation of a consistently changed auxiliary connection. The [physical scalar patch](squeeze-kato-patch.md) deploys the completed jets in one actual observable. Its local chart current, interacting stopped cores and final virial estimate remain the unresolved terms.

The common fast-band diagonal has exact degree minus one under the actual slow dilation and therefore has zero Euler defect before its auxiliary extension. The complete compressed scalar connection has a different behavior: its defect contains an explicit normal Gaussian squeeze row, the fixed fast-gate row, and the derivative of the actual moving radius floor. The squeeze row has a critical inverse-radius estimate with polynomial rank cost. The gate has an inverse-square estimate, while the floor contributes an inverse-square constant proportional to the chosen floor radius.

The actual child ground projection creates another explicit row. Its commutator with physical dilation has internal rank two, and its insertion into a homogeneous center Coulomb block has the sharp canonical-product two-charge constant $2\sqrt{M_{n,2}}/(d_z-2)$. A bounded finite-rank correction makes dilation preserve the true child ground state, but leaves the excited-child quadratic charge multiplier.

These are twenty-fifth-batch calculations for the actual frame, gates, and stipulated BFSS ground states. They do not establish cancellation of the complete recursive forest current, a physical massive-band conjugate observable, or exclusion of a positive eigenvalue. The [massive-band current criterion](mass-window-hardy-weight.md#euler-current-criterion) remains conditional on those physical steps. The calculations are recorded pending independent review.

The inputs are [Smooth common fast band](common-fast-band.md), [Common frame connection](common-frame-connection.md), [Ancestor-adapted child frame](ancestor-adapted-frame.md), [Forced child fast source](forced-child-fast-source.md), the [homogeneous selected phase](block-line-connection.md#equivariant-phase), and the accepted [ground moments](ground-measure.md). No partner point-gap assertion is used.

## Conventions and the actual maps

For a self-adjoint charge $Q$ and a dilation observable $A$, write

$$
\mathfrak d_A(B)=i[B,A]-B.
\tag{1}
$$

Commutators below are first computed on physical smooth cores with compact slow support inside the relevant charts. The bounded rows displayed below extend by the established frame-domain estimates. No self-adjoint boundary condition on an ordered cone is introduced.

Select a child of rank $n$ and include every spectator bosonic coordinate in $z$. Use the actual moving floor and weights

$$
R_c(z)=\sqrt{R_0^2+\delta^2|z|^2},\qquad
\Omega=\sqrt{R_0^2+r^2+|z|^2},\qquad
\omega_j=\sqrt{R_0^2+B_j^2+|z|^2},
\quad 0<\delta\le1.
\tag{2}
$$

On the core set $\omega_0=\Omega$. Let

$$
a_0=\rho_0(r/R_c),\qquad
a_j=\rho_1(r/R_c)\chi_j(X),\qquad
Vu=(a_ju)_j,\qquad V^*V=I.
\tag{3}
$$

The $\chi_j$ are the actual homogeneous ordered root partition. Write $\mathcal Q_\alpha$ for the diagonal physical product charge and put

$$
L_\alpha=\mathcal Q_\alpha V-VQ_\alpha,
\qquad
\mathcal C_\alpha=L_\alpha V^*+VL_\alpha^*,
\qquad
V^*L_\alpha=0=L_\alpha^*V.
\tag{4}
$$

The component extraction and full frame are

$$
\Gamma=\operatorname{diag}\bigl(I,\vartheta_j\sigma_jJ_j^*U_j\zeta_j\bigr),
\qquad F=\Gamma V,\qquad S=F^*,\qquad
K_\alpha=\Gamma\mathcal C_\alpha\Gamma^*,\qquad G=FF^*.
\tag{5}
$$

Here $\zeta_j=\zeta(|t_j|)$ is the original gate, equal to one below one and zero above two. The auxiliary collar $\vartheta_j$ is on its plateau on every gated support of $a_j$ and $da_j$. The common section $J_j\eta=\chi_j^{\rm f}\eta$ and common band cutoff $\sigma_j$ depend only on the child slow coordinate. The notation $\chi_j^{\rm f}$ distinguishes the fast section from the scalar root factor $\chi_j$.

The actual derivative budget and symbol give

$$
\sum_j|\nabla a_j|^2\le\frac{C(n^4+\delta^2)}{(R_c+r)^2},
\qquad
\|\Omega\mathcal C_\alpha\|\le C(n^2+\delta)\delta^{-1}.
\tag{6}
$$

The second inequality uses $\delta\Omega\le R_c+r$. There is no root-label count or spectator-dimension factor.

## Exact common-band homogeneity

Fix one ordered binary chart and write $m=8\dim\mathfrak n$ for its real fast dimension. Define the unitary fast scaling

$$
(\mathscr D_sf)(t)=s^{m/4}f(\sqrt{s}\,t),\qquad
A_t=-i(t\cdot\partial_t+m/2).
\tag{7}
$$

The exact sliced charge degrees in [Common fast band, equation (20)](common-fast-band.md#curvature-of-the-frozen-ground-energy) imply

$$
H_f(sb)=s\mathscr D_sH_f(b)\mathscr D_s^*,\qquad
P(sb)=\mathscr D_sP(b)\mathscr D_s^*,
\qquad e_0(sb)=se_0(b).
\tag{8}
$$

Both $\delta_0=cB/n^{9/2}$ and $e_0$ have degree one. Thus the simple region, its zero collar, and $\sigma=f(e_0/\delta_0)$ are invariant under this scaling. The selected reference phase respects $\mathscr D_s$; its positive normalized overlap with the common projection therefore gives

$$
\chi^{\rm f}(sb)=\mathscr D_s\chi^{\rm f}(b),\qquad
b\cdot\partial_b\chi^{\rm f}=\frac i2A_t\chi^{\rm f},\qquad
b\cdot\partial_bP=\frac i2[A_t,P].
\tag{9}
$$

In particular, with $A_s=A_b+A_z$,

$$
(A_b+A_z-\tfrac12A_t)J=JA_s.
\tag{10}
$$

The exact common diagonal is

$$
J^*D_\alpha J=D^s_\alpha+W_\alpha,
\qquad
W_\alpha=c_\alpha(\mathcal B)
+J^*(\mathcal B_{2,\alpha}+\mathcal C_{3,\alpha})J,
\qquad
\mathcal B=-i\langle\chi^{\rm f},d\chi^{\rm f}\rangle_f.
\tag{11}
$$

The frozen fast charge and the entire derivative remainder have zero diagonal by fast fermion parity. Equation (9) shows that the Berry covector coefficients have degree minus one. The exact static remainder $\mathcal B_2+\mathcal C_3$ has anisotropic degree minus one, so its compression has the same degree. Hence

$$
\boxed{
W_\alpha(sb)=s^{-1}W_\alpha(b),\qquad
\mathfrak d_{A_s}(W_\alpha)=0.
}
\tag{12}
$$

This does not assert $W_\alpha=0$. Its established bound remains $\|W_\alpha\|\le Cn^{14}/B$. The cancellation concerns its Euler defect, not its value or the canonical slow quadratic multiplier.

## The moving floor in the diagonal and scalar connection

Take the prescribed auxiliary extension using a radial factor $h(B/R_c)$ and scale-free band and cone factors $g_{\rm hom}$. Put

$$
q=B/R_c,\qquad \kappa=R_0^2/R_c^2,\qquad
E_s=b\cdot\partial_b+z\cdot\partial_z.
\tag{13}
$$

Since $E_sR_c=R_c-R_0^2/R_c$, one has $E_sq=\kappa q$. Therefore

$$
\boxed{
\widetilde W_\alpha=h(q)g_{\rm hom}W_\alpha,
\qquad
\mathfrak d_{A_s}(\widetilde W_\alpha)
=-\kappa qh'(q)g_{\rm hom}W_\alpha
=R_0\partial_{R_0}\widetilde W_\alpha.
}
\tag{14}
$$

The defect is zero on the actual extracted coefficient because $h'=0$ there. On arbitrary coefficient tests, $q\asymp1$ on its support and $\omega\le C\delta^{-1}R_c$, so

$$
\|\omega^2\mathfrak d_{A_s}(\widetilde W_\alpha)\|
\le Cn^{14}\delta^{-2}R_0.
\tag{15}
$$

For the scalar partition use the common isotropic physical dilation $A_0$, including spectators, and $E_0=X\cdot\partial_X+z\cdot\partial_z$. With $u=r/R_c$, write $e=E_0V$. Homogeneity of the actual root partition gives

$$
e_0=\kappa u\rho_0'(u),\qquad
e_j=\kappa u\rho_1'(u)\chi_j.
\tag{16}
$$

Set $L_{e,\alpha}=([Q_\alpha,e_j])_j$ and

$$
\Phi_\alpha=L_{e,\alpha}V^*+VL_{e,\alpha}^*
+L_\alpha e^*+eL_\alpha^*.
\tag{17}
$$

The physical principal symbol is constant, and the multiplication potential commutes with every scalar partition factor. Thus $E_0L_\alpha+L_\alpha=L_{e,\alpha}$, proving the exact identities

$$
\boxed{
i[\mathcal C_\alpha,A_0^{\oplus}]-\mathcal C_\alpha
=-\Phi_\alpha
=R_0\partial_{R_0}\mathcal C_\alpha.
}
\tag{18}
$$

Only the original first-derivative partition budget is needed: homogeneity differentiates its angular part exactly. Differentiating (16) and using (6) gives

$$
\|\Phi_\alpha(X,z)\|
\le C(n^2+\delta)\frac{R_0^2}{R_c^3}
\mathbf1_{\{R_c\le r\le2R_c\}}.
\tag{19}
$$

The gated analysis and synthesis preserve the common physical weight up to their established fixed-gate factors. Consequently

$$
\|\omega\Gamma\Phi_\alpha\Gamma^*\omega\|
\le C(n^2+\delta)\delta^{-2}R_0.
\tag{20}
$$

The factor $R_0$ in these inverse-square estimates is explicit. Neither taking the floor large nor removing a child ground state makes it a rank-independent constant.

## Complete extraction defect and Gram current

Use $A_s$ on each exterior coefficient, and $A_0$ on the retained physical core. Define

$$
\Xi=A_s\Gamma-\Gamma A_0^{\oplus}.
\tag{21}
$$

Equations (9)--(10), the exact slice half-density, and the product rule give

$$
\Xi=-\tfrac32\mathscr R-i\mathscr G-i\mathscr H,
\tag{22}
$$

where the core components vanish and the exterior rows are

$$
\begin{aligned}
\mathscr R_j&=\vartheta_j\sigma_j(A_{t_j}\chi_j^{\rm f})^*U_j\zeta_j,\\
\mathscr G_j&=\vartheta_j\sigma_jJ_j^*U_j(t_j\cdot\partial_{t_j}\zeta_j),\\
\mathscr H_j&=(E_s\vartheta_j)\sigma_jJ_j^*U_j\zeta_j.
\end{aligned}
\tag{23}
$$

For example, $[A_b+A_z-\tfrac12A_t,\zeta]=\tfrac i2t\cdot\partial_t\zeta$; moving the remaining $A_t$ onto the section produces the coefficient $-i$ in the second row of (22). The auxiliary collar plateau covers both the gated supports of $a_j$ and $da_j$. Hence

$$
\mathscr HV=0,\qquad \mathscr HL_\alpha=0,
\qquad \mathscr H\mathcal C_\alpha=0.
\tag{24}
$$

It is not necessary to claim that the collar derivative vanishes on arbitrary physical inputs.

Applying (21) to $K_\alpha=\Gamma\mathcal C_\alpha\Gamma^*$ gives the complete identity

$$
\boxed{
\begin{aligned}
\mathfrak d_{A_s}(K_\alpha)
={}&-\Gamma\Phi_\alpha\Gamma^*\\
&-\frac{3i}{2}
\bigl(\Gamma\mathcal C_\alpha\mathscr R^*
-\mathscr R\mathcal C_\alpha\Gamma^*\bigr)\\
&-\bigl(\Gamma\mathcal C_\alpha\mathscr G^*
+\mathscr G\mathcal C_\alpha\Gamma^*\bigr).
\end{aligned}
}
\tag{25}
$$

In particular, it is not legitimate to replace this nonlocal commutator by the scalar Euler derivative of a multiplication potential. Formula (25) retains the cross-chart effects without derivatives of coefficient test vectors.

The Gram operator also has a complete formula. Define

$$
\Xi_F=A_sF-FA_0=\Xi V-i\Gamma e.
\tag{26}
$$

Then

$$
\boxed{
i[G,A_s]=i(F\Xi_F^*-\Xi_FF^*).
}
\tag{27}
$$

The collar row vanishes here by (24), while the squeeze, original gate, and moving-floor rows remain. No lower bound for $G$ or identification of its range with an independent free channel is assumed.

## Gaussian normal row and the original fast gate

The common averaged frozen Hamiltonian has no bosonic $p_t$--$t$ cross term. The coefficient of such a term contains the spinor average $\operatorname{tr}(\gamma^i\gamma^{kl})=0$. Its bosonic ground state is therefore a normalized real Gaussian times a fast fermion vector. For a positive Gaussian matrix $M$, write its scalar factor as $c_M\exp(-t^tMt/2)$. Under its squared density, $t^tMt$ has mean $m/2$ and variance $m/2$. It follows exactly that

$$
\boxed{
\langle\chi^{\rm f},A_t\chi^{\rm f}\rangle=0,
\qquad
\|A_t\chi^{\rm f}\|^2=m/2.
}
\tag{28}
$$

Thus the squeeze column is normal to the fast ground line, and the Berry form also obeys $b\cdot\mathcal B=0$. Since $m\le8n^2$, the row $\tfrac32\mathscr R$ has norm at most $3n$. The common physical weight and (6) then give the critical estimate for the middle line of (25), denoted by $\mathcal E_{\rm sq}$:

$$
\boxed{
\|\omega\mathcal E_{\rm sq}\|
\le Cn(n^2+\delta)\delta^{-1}.
}
\tag{29}
$$

Its adjoint satisfies the corresponding right-weight estimate. This proves a critical row bound; it does not give an inverse-square bound. Orthogonality in (28) concerns a single chart's ungated ground line. It does not set the mixed-chart expression in (25) to zero.

On the original gate derivative support $1\le|t|\le2$, the common Gaussian moment estimate gives, for every fixed positive integer $k$,

$$
\|\mathbf1_{\{|t|\ge1\}}\chi_j^{\rm f}\|
\le C_kn^{5k/2}B_j^{-k/2}.
\tag{30}
$$

The direct Euler multiplier $t\cdot\partial_t\zeta$ is bounded independently of rank; the physical-gradient loss in $\nabla_Xt$ is absent. On the auxiliary collar, $B_j\ge c\delta\omega_j$, so

$$
\|\omega\mathscr G\|
\le C_kn^{5k/2}\delta^{-k/2}R_0^{1-k/2}.
\tag{31}
$$

Factoring each last-line term of (25) through the common physical weight, using (6), proves

$$
\boxed{
\|\omega\mathcal E_{\rm gate}\omega\|
\le C_k(n^2+\delta)n^{5k/2}
\delta^{-1-k/2}R_0^{1-k/2}.
}
\tag{32}
$$

At $k=2$ this is $Cn^7\delta^{-2}$, independent of $R_0$. Larger fixed $k$ improves the floor dependence. All row sums retain their matching root labels, so these estimates do not pay for the number of charts.

## Actual incompatibility of chart dilations

In chart $j$, the physical lift of anisotropic dilation is

$$
\widetilde A_j=A_0-\tfrac32\mathfrak F_j,
\qquad
\mathfrak F_j=U_j^*A_{t_j}U_j
=-i(T_j\cdot\nabla+m_j/2),
\tag{33}
$$

where $T_j$ is the actual off-block vector field. There is no additional fast half-density term: $T_{j,e}=0$, the slice density depends only on $b_e$, and $\operatorname{div}T_j=m_j$. For separate chart lifts the connection commutator contains

$$
i[\mathcal C_\alpha,\mathfrak F]_{jk}
=-T_j\cdot\nabla(\mathcal C_\alpha)_{jk}
+i(\mathcal C_\alpha)_{jk}(\mathfrak F_k-\mathfrak F_j).
\tag{34}
$$

The second term includes the scalar contribution from $(m_k-m_j)/2$. After compression, the combined expression is bounded through the rows in (23); estimating its displayed pieces separately is unnecessary.

The mismatch occurs on actual simultaneous supports. At rank three, choose the same slicing axis and let the first ordered gap lie in the overlap of its collision and noncollision factors, with the second gap well above the cutoff. Two actual root labels then have lowest retained cuts $1|23$ and $12|3$. Add a sufficiently small off-axis Hermitian $12$ entry. That entry is fast for $1|23$ and slow for $12|3$, so the two anisotropic vector fields assign it weights $-1/2$ and $+1$. Both original fast gates equal one. Starting at the commuting diagonal background, the simple common-band plateaus persist for the small perturbation. Thus a common physical anisotropic lift is not available merely by declaring every local fast ground line homogeneous. The common isotropic formulation (25) retains precisely this issue.

## Actual source equation

With the exact diagonal retained, the single-child corrected charge and discard are

$$
\widehat D_\alpha=T_\alpha^{\rm new}+\widetilde W_\alpha-K_\alpha,
\qquad
\eta=Fu,\qquad d=(I-\Gamma^*\Gamma)Vu.
\tag{35}
$$

For the actual forced equation $Q_\alpha u=\sqrt\varepsilon\,u\Gamma_\alpha+g_\alpha$, the established identity is

$$
\begin{aligned}
\widehat D_\alpha\eta
&=\sqrt\varepsilon\,\eta\Gamma_\alpha+Fg_\alpha+E_\alpha u,\\
E_\alpha u
&=\widetilde{\mathcal R}_\alpha Vu+\Gamma\mathcal C_\alpha d.
\end{aligned}
\tag{36}
$$

The local row contains no $-W\eta$. The complete discard has weight $\Omega^{3/2}$ and the intrinsic new source has weight $\omega^{5/2}$; the already present forcing only retains its original one-weight bound $\|\omega Fg\|\le\|\Omega g\|$. The scalar connection includes every spectator derivative of $R_c$. Auxiliary collar derivatives vanish after the actual branch factors, and the fixed fast gate remains in the source.

Equations (25)--(32) do not identify the normal squeeze row with this discard. Establishing such a cancellation or factorization on actual recursively extracted states is a remaining step.

## The true ground projection under dilation

For a physical child of rank $n\ge2$, let $D_n=9(n^2-1)$, let $\Omega_n$ be its normalized stipulated ground state, and set

$$
P_n=|\Omega_n\rangle\langle\Omega_n|,\qquad
\Pi_n=1-P_n,\qquad
A_n=-i(X\cdot\partial_X+D_n/2),\qquad
M_{n,2}=\|r\Omega_n\|^2.
\tag{37}
$$

Write the physical charge as $Q_{n,\alpha}=T_{n,\alpha}+B_{n,\alpha}$, with $B_{n,\alpha}$ its quadratic multiplication term, and let $c_{n,\alpha}(X)$ be its principal Clifford symbol evaluated on the radial covector. The physical Clifford and Gauss identities give

$$
\{Q_{n,\alpha},c_{n,\alpha}(X)\}=A_n,
\qquad c_{n,\alpha}(X)^2=r^2/2,
\qquad i[Q_{n,\alpha},A_n]-Q_{n,\alpha}=-3B_{n,\alpha}.
\tag{38}
$$

The first identity follows by differentiating the linear Clifford multiplier: the kinetic anticommutator is $-i(X\cdot\partial_X+D_n/2)$, while the cubic contraction of the quadratic term vanishes by the physical BFSS Clifford and trace identities. The last identity records the degrees minus one and two of the two charge terms.

Put $a_n=A_n\Omega_n$ and $v_{n,\alpha}=c_{n,\alpha}(X)\Omega_n$. The accepted moments of every order below five, local charge regularity, and radial cutoff approximation justify these charge domains; in particular the fourth moment controls $B_{n,\alpha}\Omega_n$. Equations (38) give

$$
\begin{gathered}
a_n=Q_{n,\alpha}v_{n,\alpha},\qquad
Q_{n,\alpha}a_n=3iB_{n,\alpha}\Omega_n,\\
\langle\Omega_n,a_n\rangle=0,
\qquad v_{n,\alpha}\perp\Omega_n,
\qquad \|v_{n,\alpha}\|^2=M_{n,2}/2.
\end{gathered}
\tag{39}
$$

The orthogonality of $v$ follows also from fermion parity. The identities can be passed from truncated vectors by the ground charge equation and weighted kinetic estimate, without assuming a Schwartz ground state.

The actual projection commutator is therefore

$$
\boxed{
[A_n,P_n]
=|a_n\rangle\langle\Omega_n|-|\Omega_n\rangle\langle a_n|
=Q_{n,\alpha}|v_{n,\alpha}\rangle\langle\Omega_n|
-|\Omega_n\rangle\langle v_{n,\alpha}|Q_{n,\alpha}.
}
\tag{40}
$$

It has internal rank two and norm $\|a_n\|$. Indeed a nonzero square-integrable function cannot be annihilated by full dilation, so $a_n\ne0$. Its integral kernel is

$$
-i(X\cdot\partial_X+Y\cdot\partial_Y+D_n)
\bigl[\Omega_n(X)\Omega_n(Y)^*\bigr].
\tag{41}
$$

Thus the true ground projection is not homogeneous. Moreover the row factor in (40) is quantitatively sharp:

$$
\boxed{
\sup_{u\perp\Omega_n}
\frac{|\langle a_n,u\rangle|}{\|Q_{n,\alpha}u\|}
=\sqrt{M_{n,2}/2}.
}
\tag{42}
$$

The upper bound is (39). For equality, $\overline{\operatorname{ran}Q_{n,\alpha}}=\Omega_n^\perp$ and $v_{n,\alpha}$ lies in that space; spectral truncations approximate $v_{n,\alpha}$ by $Q_{n,\alpha}u$. No child Hardy constant is used.

## Sharp canonical-product Coulomb cost

Compression by the actual ground projection adds a term even when a center multiplier is exactly homogeneous. For a parent dilation $A$ containing $A_n$ with coefficient one,

$$
\mathfrak d_A(P_nKP_n)
=P_n\mathfrak d_A(K)P_n
-i\bigl(P_nK[A_n,P_n]+[A_n,P_n]KP_n\bigr).
\tag{43}
$$

For $K(z)=|z|^{-1}M(\widehat z)$ acting only on the center factor, this becomes

$$
\boxed{
\mathfrak d_A(P_nKP_n)
=-i|z|^{-1}[A_n,P_n]M(\widehat z).
}
\tag{44}
$$

The coefficient is exactly $-i$; there is no child-to-parent rank fraction.

On the full canonical product let

$$
\mathsf T_\alpha=Q_{n,\alpha}+\Gamma_nD_{z,\alpha},\qquad
\mathsf T_\alpha^2=H_n-\tfrac12\Delta_z,
\qquad d_z>2.
\tag{45}
$$

The sharp constant in the bilinear inequality

$$
\left|\left\langle x,\frac{i[A_n,P_n]}{|z|}y\right\rangle\right|
\le C\|\mathsf T_\alpha x\|\|\mathsf T_\alpha y\|
\tag{46}
$$

is

$$
\boxed{C=\frac{2\sqrt{M_{n,2}}}{d_z-2}.}
\tag{47}
$$

For the upper bound, split each argument into its $P_n$ and $\Pi_n$ components. One off-diagonal term is bounded by (42) and the Hilbert-valued center Hardy inequality

$$
\||z|^{-1}f\|\le\frac{2\sqrt2}{d_z-2}\|D_{z,\alpha}f\|.
\tag{48}
$$

The other term has the reversed components. Their sum costs no additional factor two: apply Cauchy--Schwarz to the two orthogonal component energy norms. This yields precisely (47).

For sharpness, take $x=\Omega_n\otimes f_L$ and $y=u\otimes g_L$, where $u\perp\Omega_n$, $f_L(z)=L^{-d_z/2}f(z/L)$, and $g_L$ is the dilation of $|z|^{-1}f/\||z|^{-1}f\|$. First let $L\to\infty$; the center energy in the excited argument becomes negligible against its fixed child energy. The quotient tends to

$$
\frac{|\langle a_n,u\rangle|}{\|Q_{n,\alpha}u\|}
\frac{\||z|^{-1}f\|}{\|D_{z,\alpha}f\|}.
\tag{49}
$$

Then approximate equality in (42) and in sharp center Hardy. Smooth compact annular approximants justify every test. The same constant holds with an isometric center Clifford multiplier: absorb it into the excited argument before the large-center-scale limit. On an imposed angular collar the relevant Hardy constant is instead the collar constant, which must be retained.

For terminal child ranks $n_1,\ldots,n_p$, take the product ground state and total internal dilation. Its Clifford radial multiplier has squared norm $\tfrac12\sum_aM_{n_a,2}$, while the free-center dimension is $9(p-1)$. Thus the same isolated product insertion has sharp constant

$$
\boxed{
C_{\rm ground}
=\frac{2\sqrt{\sum_aM_{n_a,2}}}{9(p-1)-2}.
}
\tag{50}
$$

Rank-one leaves contribute zero. The accepted ground-radius lower bound implies $\sqrt{M_{n,2}}\gtrsim n^{5/6}$. With a fixed number of centers, a persistent rank-$n$ child therefore incurs an $n^{5/6}$ cost in this isolated Coulomb insertion, not $o(\sqrt n)$. This is a statement about the specified product row. It does not prove that this term survives the full forest current after all other contributions are combined.

## Ground-preserving dilation and the remaining excited multiplier

There is an exact finite-rank repair of the ground leakage:

$$
\boxed{
\widetilde A_n=\Pi_nA_n\Pi_n
=A_n-|a_n\rangle\langle\Omega_n|-|\Omega_n\rangle\langle a_n|.
}
\tag{51}
$$

It is self-adjoint on $D(A_n)$, annihilates the true ground vector, and is the same observable for all sixteen charges. Using (39) and $P_nB_{n,\alpha}P_n=0$ by parity gives

$$
\boxed{
i[Q_{n,\alpha},\widetilde A_n]-Q_{n,\alpha}
=-3\Pi_nB_{n,\alpha}\Pi_n.
}
\tag{52}
$$

For example, the charge commutator of the subtracted rank-two self-adjoint operator is $3i(B_{n,\alpha}P_n+P_nB_{n,\alpha})$, which cancels exactly the ground-to-excited blocks of $-3B_{n,\alpha}$.

For a canonical product charge $\mathsf T_\alpha=\sum_a\Gamma_{<a}Q_{n_a,\alpha}+D_{c,\alpha}$, ordinary product dilation gives

$$
i[\mathsf T_\alpha,A_{\rm prod}]-\mathsf T_\alpha
=-3\sum_a\Gamma_{<a}B_{n_a,\alpha}.
\tag{53}
$$

Every physical child enters with coefficient one. Replacing each child dilation by (51) replaces its summand by $\Gamma_{<a}\Pi_{n_a}B_{n_a,\alpha}\Pi_{n_a}$. The resulting excited-child quadratic multiplier remains; neither the ground projection nor the fast-band homogeneity controls it.

## Relation to the massive band and the remaining step

Let $P_N^{\rm band}=\mathbf1_{[a/(2N),b/(2N)]}(H_N)$ with fixed $0<a<b$. The [actual band calculation](mass-window-hardy-weight.md#euler-current-criterion) proves that a legitimate physical charge-current remainder satisfying

$$
|\mathfrak r_N[x,y]|
\le K_N\|r^{-p/2}x\|\|r^{-p/2}y\|,
\qquad x,y\in\operatorname{Ran}P_N^{\rm band},
\tag{54}
$$

has relative Hamiltonian-current cost $O(K_NN^{1/2-5p/6})$. In particular the sufficient condition for a critical remainder, $p=1$, is

$$
\boxed{K_N=o(N^{1/3}).}
\tag{55}
$$

An actual one-sided physical row with $\|r^pR_NP_N^{\rm band}\|\le K_N$ gives the same criterion through the corresponding inverse moment. This does not identify the coefficient-space weight $\omega$, the row (29), or a canonical-product ground insertion with the physical remainder in (54). Such an identification must preserve the full frame and Gram current, source equation, stopped cores, physical band, and virial domains.

The new completed facts are the exact cancellation (12), the explicit floor defects, the complete connection and Gram formulas (25), (27), the normal Gaussian coefficient (28), the gate estimate (32), and the true ground-row identities and sharp product cost. The missing physical calculation is a cancellation or sharper factorization of the normal squeeze and excited-child rows through the complete recursive frame. The present critical rank bound and floor-dependent inverse-square bounds do not by themselves satisfy (55).
