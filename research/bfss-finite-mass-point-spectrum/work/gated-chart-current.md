# Gated physical chart current

## Result and scope

The local current of the actual physical squeeze observable can be reduced to the quadratic currents of the retained interacting children and a remainder with explicit form bounds. The normal Euler column has no slow curvature multiplier and no derivative of the discarded vector. The normal-normal block, the removed common band, and the original fast tail are also controlled. At the first physical rank-$N$ refinement, these errors are perturbative on the actual massive band at the existing floor $R_0=C_0N^{27/2}$, with a sufficiently large fixed $C_0$.

The surviving term contains the retained physical core and the slow quadratic supercharge multipliers of the lower-rank children. Its sign is not controlled. The identity is proved first on compact physical cores; the estimated remainder extends to the physical energy form domain. The later [weak-curvature and virial theorem](physical-virial-domain.md) supplies the fixed-rank domain and actual virial limit, and the [complete forest current](forest-physical-current.md) carries this identity through every stage at a larger controlled floor. A recursively extracted coefficient is still not assumed to remain in a canonical massive spectral band.

These are twenty-eighth-batch calculations, pending independent review. The entry was reread in full. The inputs are [Physical completion of the squeeze current](physical-squeeze-current.md), the exact charge and common-band bounds in [Smooth common fast band](common-fast-band.md), the all-form budgets in [Common frame connection](common-frame-connection.md#all-form-analysis-estimate) and [Ancestor-adapted child frame](ancestor-adapted-frame.md), and the newly completed [physical cutoff current](gated-squeeze-error.md). No external spectral theorem or partner-local claim is used.

## Convention and actual chart

The child rank is $n$; the root physical rank in the massive-band conclusion is $N$. Write $B=\|b\|$ for the slow child radius, $m=8\dim\mathfrak n\le8n^2$, and $g\ge cB/n^{3/2}$ for the ordered cross-block gap. Include every spectator in the actual moving floor

$$
R_c(z)=\sqrt{R_0^2+\delta^2|z|^2},\qquad
\delta=(8\sqrt N)^{-1}
\tag{1}
$$

when applying the forest geometry. No change to its cutoff or stopping rule is made.

Suppress the exact slice unitary in local formulas. Let $J\eta=\chi\eta$ be the homogeneous common Gaussian section, $P=JJ^*$, $Z=I-P$, and $s=A_tJ$. The Gaussian is real in its bosonic variable and $J^*s=0$. Put

$$
B_0=-\frac32(Js^*+sJ^*),\qquad
A_*=A_0+B_0,\qquad
\phi=\vartheta\sigma\zeta,\qquad
A_\phi=A_0+\phi B_0\phi.
\tag{2}
$$

Here $B_0$ is the bounded squeeze correction, not a radius. The actual physical observable is $A_{\rm K}=\sum_j a_jA_{\phi,j}a_j$, with its retained core included. Thus it is exactly the observable already constructed in the preceding batch.

The selected-child charge, in the exact slice, is

$$
Q=M_s+E_f+K_s+\mathcal B_2+\mathcal C_3+L_f,
\qquad L_f=\sum_{\mu\perp e}C_\mu p_{b_\mu}.
\tag{3}
$$

The symbol $M_s$ denotes the quadratic multiplication part of the canonical slow child charge. It contains the interacting children, not their Hamiltonian energies. The physical quadratic multiplier before compression is

$$
B_{\rm quad}=M_s+E_t+\mathcal B_2,
\tag{4}
$$

where $E_t$ is the position-dependent part of the fast linear charge. The frozen fast Hamiltonian is $H_f=16^{-1}\sum_\alpha E_{f,\alpha}^2$. Bounds involving the charges use this fixed sixteen-charge average; an individual charge is then bounded with only the fixed factor four.

For passive spectators the following local estimates use only the selected-child slow form. Spectator Hamiltonians are nonnegative and can therefore be retained in the input energy budget. The unchanged spectator quadratic current is kept exactly, rather than estimated by the child fast complement. This avoids replacing the child Yukawa bound $Cn^{3/2}B$ by a bound involving a remote spectator radius.

## Exact normal Euler column

Let $A_s$ be ordinary slow child dilation and introduce the anisotropic generator

$$
G=A_s-\frac12A_t.
\tag{5}
$$

Homogeneity gives $GJ=JA_s$ and $[G,P]=0$. The exact chart completion is

$$
A_*=J A_sJ^*+ZA_0Z
=G+\frac32ZA_tZ.
\tag{6}
$$

The degrees of the six terms in (3), under $b\mapsto\lambda b$, $t\mapsto\lambda^{-1/2}t$, are respectively $2,1/2,-1,-1,-1,-5/2$. Consequently

$$
i[Q,G]-Q=-3M_s-\frac32E_f+\frac32L_f.
\tag{7}
$$

Define the actual normal charge column and Euler column by

$$
\mathcal C=ZQJ,\qquad
U=Z\bigl(i[Q,A_*]-Q\bigr)J.
\tag{8}
$$

Since $M_s$ commutes with the fast projection, equations (6)--(7) give the exact identity

$$
\boxed{
U=\frac32\left[Z(L_f-E_f)J-iZA_t\mathcal C\right].
}
\tag{9}
$$

This removes the slow curvature multiplier from the normal current. It does not set the normal charge column to zero. In particular the surviving coefficient of $p_{b_\mu}\eta$ in (9) is $-3iC_\mu A_t\chi/2$, whose summed norm is at most $Cn^{11/2}B^{-3/2}$. No derivative of a normal test vector is required when pairing $U\eta$ with that vector.

The column $\mathcal C\eta$ has bosonic Gaussian polynomial degree at most three: a parameter derivative of the Gaussian has degree at most two, the static remainder has degree at most two, and $C_\mu$ is linear in $t$. In covariance coordinates the real Gaussian satisfies

$$
A_t=\frac i2\sum_{k=1}^{m}(a_k^{\dagger2}-a_k^2),\qquad
\|A_tv\|\le C\sqrt m\,\|v\|\quad(\deg v\le3).
\tag{10}
$$

The bound follows from the pair-creation and pair-annihilation number estimates on each occupation sector. It has no condition-number loss because a real linear covariance change preserves $t\cdot\partial_t$. Thus $\|A_t\mathcal C\eta\|\le Cn\|\mathcal C\eta\|$, even if different contributions to $\mathcal C\eta$ cancel.

Fast parity also gives $\mathcal C_{\rm odd}=(E_f+L_f)J$. Therefore the accepted normal-column graph bound, together with its frozen fast-column bound, proves

$$
\boxed{
\|U\eta\|_{\rm rms}
\le C\left[
n^{69/4}R^{-3/2}q_s[\eta]^{1/2}
+n^{18}R^{-1}\|\eta\|\right]
}
\tag{11}
$$

on $B\ge R$, with $R\ge Cn^{19/2}$. Here $q_s$ is the canonical slow child form. It may be replaced by the larger full canonical product form when spectators are present.

## Actual normal budget

For an actual tube vector $v$, supported in the original fixed fast tube, set

$$
\eta=\sigma J^*v,\qquad w=\sigma Zv,\qquad
M_v=\|v\|^2,
\qquad
\mathcal F=C_h\left[q[v]+\left(n^{24}R^{-2}+n^{11/2}R^{-1}\right)M_v\right].
\tag{12}
$$

The accepted all-form estimates imply

$$
\begin{gathered}
W:=\int B\|w\|_f^2\le Cn^{9/2}\mathcal F,
\qquad q_f[w]\le q_f[v]\le\mathcal F,\\
K+V:=\|\nabla_bw\|^2+\int\delta_b^2\|w\|_f^2
\le C_h\left(n^6\mathcal F+M_v\right),\\
q_s[\eta]^{1/2}
\le C_h\left[\sqrt{\mathcal F}
+(1+n^{14}/R)\sqrt{M_v}\right].
\end{gathered}
\tag{13}
$$

The term $q_f[w]\le q_f[v]$ uses commutation of $\sigma$ and $P$ with $H_f$; it does not require simultaneous annihilation by the sixteen fast charges. The $K+V$ estimate applies to the actual normal vector, rather than to an arbitrary retained coefficient.

Combining $\|w\|\le R^{-1/2}\sqrt W$ with (11) gives

$$
\boxed{
|\langle w,U\eta\rangle|_{\rm rms}
\le C\left[
n^{39/2}R^{-2}\sqrt{\mathcal Fq_s[\eta]}
+n^{81/4}R^{-3/2}\sqrt{\mathcal F}\,\|\eta\|\right].
}
\tag{14}
$$

This is the retained-normal current estimate. It contains the actual normal vector and the actual extracted coefficient, with no derivative of a newly introduced discard.

## Normal-normal block

Let $r_*=i[Q,A_*]-Q$. The complementary block can be computed using the bounded correction in (2), without commuting a differential generator through $w$:

$$
\boxed{
Zr_*Z=-3ZB_{\rm quad}Z
-\frac{3i}{2}(\mathcal Cs^*-s\mathcal C^*).
}
\tag{15}
$$

The second term has signed quadratic form $3\operatorname{Im}\langle\mathcal C^*w,s^*w\rangle$. Its feedback row is exactly

$$
\mathcal C^*w=J^*Q(\sigma v)-(J^*QJ)\eta.
\tag{16}
$$

For its estimate, use the simple-band energy $e_0\le cB/n^{9/2}$ on the support of $w$. The fast column costs $Cn^{-9/4}B^{1/2}$ there; the normal-section/static row costs $Cn^{29/4}/B$, and the slow derivative row costs $Cn^{9/2}/B^{3/2}$. Since $\|s\|\le Cn$, the finite-rank contribution in (15) is bounded by

$$
C\left[
n^{-5/4}R^{-1/2}W
+n^{33/4}R^{-2}W
+n^{11/2}R^{-2}\sqrt{KW}\right].
\tag{17}
$$

The three multiplication terms in (4) are also controlled. The slow one costs $CR^{-1/2}\sqrt{VW}$. For the fast ones, the common bosonic covariance satisfies $\Sigma_t\le C\rho/g$, with $\rho=1+B/g\le Cn^{3/2}$, and $H_f-e_0\ge g\mathcal N_b$. Therefore

$$
\|Bt w\|^2
\le C\left(n^{9/2}q_f[w]+n^5W\right).
\tag{18}
$$

Indeed $\|tw\|^2\le C\rho g^{-1}\langle w,(\mathcal N_b+m)w\rangle$ fiberwise. Multiplying by $B^2$ and using $e_0\ge0$ proves (18). No bound on an unweighted radius moment of $\eta$ is used.

Since $\|E_t(b,t)\|\le CB|t|$ and $\|\mathcal B_2(t)\|\le C|t|^2$,

$$
\begin{aligned}
|\langle w,E_tw\rangle|
&\le CR^{-1/2}\left[n^{9/4}\sqrt{Wq_f[w]}+n^{5/2}W\right],\\
|\langle w,\mathcal B_2w\rangle|
&\le CR^{-2}\left[n^{9/2}q_f[w]+n^5W\right].
\end{aligned}
\tag{19}
$$

Insert (13) into (17)--(19). The resulting complete normal-normal estimate is

$$
\boxed{
|\langle w,r_*w\rangle|_{\rm rms}
\le C_h\left[
\left(n^7R^{-1/2}+n^{51/4}R^{-2}\right)\mathcal F
+\left(n^{9/4}R^{-1/2}+n^{31/4}R^{-2}\right)
\sqrt{\mathcal F M_v}\right].
}
\tag{20}
$$

In particular, the current in this block is estimated using its actual energy and fast-gap moment. A bare norm estimate on $w$ would not control its quadratic multiplier.

## Removed common band

Set $\tau=\sqrt{1-\sigma^2}$ and $y=\tau v$. This is the actual band complement, including the region where $\sigma=0$. Whenever $\tau\ne0$, $e_0\ge\delta_0/32$, so

$$
\int B\|y\|_f^2\le Cn^{9/2}q_f[v],\qquad
q_f[y]\le q_f[v].
\tag{21}
$$

The derivative of $\tau$ is controlled without dividing the input by a cutoff. For the fixed smooth profile $f$ defining $\sigma=f(e_0/\delta_0)$, the nonnegative function $1-f^2$ satisfies the elementary inequality $|(1-f^2)'|^2\le C(1-f^2)$. Hence its square root is Lipschitz and

$$
|d\tau|\le Cn^{25/4}/B,
\tag{22}
$$

with derivative supported in the same transition. Scalar charge multiplication, followed by the child slow Yukawa estimate, gives $K_y+V_y\le C_h(n^6\mathcal F+M_v)$ exactly as for (13). The oscillator argument (18) does not require a simple fermionic ground state and also applies outside the band. Consequently

$$
|\langle y,B_{\rm quad}y\rangle|
\le C_h\left[
\left(n^7R^{-1/2}+n^{19/2}R^{-2}\right)\mathcal F
+n^{9/4}R^{-1/2}\sqrt{\mathcal F M_v}\right].
\tag{23}
$$

Thus the actual unretained-band quadratic current is controlled; it is not silently replaced by a retained projection. There is no finite-rank feedback term in (23).

## Original fast tail

The original gate was chosen as the cosine of a fixed smooth transition angle. Its complementary sine $\tau_f=\sqrt{1-\zeta^2}$ has bounded derivative. For an exterior scalar branch $f_j=a_ju$, put $y_{f,j}=\tau_{f,j}f_j$ before slice extraction.

On this support $|t_j|\ge1$. The actual root gap implies

$$
V_n(X)\ge c n^{-3}r^2|t_j|^2\ge c n^{-3}r^2.
\tag{24}
$$

At $r\ge R_0\ge Cn^{19/2}$ this absorbs the child Yukawa lower bound. Therefore the child charge form controls its kinetic and quartic forms, and

$$
\|B_{{\rm quad},n}y_{f,j}\|\le Cq_n[y_{f,j}]^{1/2},
\qquad
\|y_{f,j}\|\le Cn^{3/2}R_0^{-1}q_n[y_{f,j}]^{1/2}.
\tag{25}
$$

With spectators, their nonnegative Hamiltonian only increases the available form bound. The spectator quadratic current itself remains exact and is not estimated in (25). Thus

$$
\sum_j|\langle y_{f,j},B_{{\rm quad},n}y_{f,j}\rangle|
\le Cn^{3/2}R_0^{-1}\sum_jq_{\rm prod}[y_{f,j}].
\tag{26}
$$

The measured fast-gate IMS estimate gives

$$
\sum_jq_{\rm prod}[y_{f,j}]
\le C\left[q_{\rm prod}[u]+n^{15/2}R_0^{-1}\|u\|^2\right].
\tag{27}
$$

This is the same bound as for the retained tube pieces: apply the sine/cosine IMS pair before dropping either nonnegative term. Its gate derivative loss uses the matching branch's measured $t_j^2$ moment. Hence (26) treats the entire original removed fast tail on the actual all-form input, with no tail hypothesis or eigenvector equation.

## Complete one-refinement identity

For clarity first take a rank-$n$ physical input with no spectator. Let $f_j=a_ju$, $v_j=U_j\zeta_jf_j$, $\eta_j=\sigma_jJ_j^*v_j$, $w_j=\sigma_jZ_jv_j$, and $y_j=\tau_jv_j$. The core is $a_0u$. The auxiliary collar is on its plateau wherever these actual branch factors act.

The local product rule is

$$
r_\phi=(1-\phi^2)r_0+\phi r_*\phi+\mathcal M_{\rm cut},
\qquad r_0=-3B_{\rm quad}.
\tag{28}
$$

Use $1-\sigma^2\zeta^2=(1-\zeta^2)+\zeta^2(1-\sigma^2)$, and decompose $\sigma v=J\eta+w$. The exact retained block is $J^*r_*J=-3M_s$, because the compressed diagonal $W$ has degree minus one. Together with the physical scalar patch formula, this proves

$$
\boxed{
\begin{aligned}
\langle u,(i[Q,A_{\rm K}]-Q)u\rangle
={}&-3\langle a_0u,B_{\rm quad}a_0u\rangle
-3\sum_j\langle\eta_j,M_{s,j}\eta_j\rangle
+\mathcal E[u],\\
\mathcal E[u]
={}&\sum_j\left[
2\operatorname{Re}\langle w_j,U_j^{\rm Eul}\eta_j\rangle
+\langle w_j,r_{*,j}w_j\rangle
-3\langle y_j,B_{{\rm quad},j}y_j\rangle
-3\langle y_{f,j},B_{\rm quad}y_{f,j}\rangle\right]\\
&+\langle u,(\mathcal R_{\rm patch}+V^*\mathcal M_{\rm cut}V)u\rangle.
\end{aligned}}
\tag{29}
$$

The notation $U_j^{\rm Eul}$ distinguishes the column (9) from the exact slice unitary. Every term in the second and third lines has been bounded above. The cutoff-current calculation gives $\|V^*\mathcal M_{\rm cut}V\|\le Cn^{29/4}/R_0$; the scalar patch costs $Cn(n^2+\delta)/R_0$. Both also have the stronger exact factorization through the actual complete discard proved in their respective notes.

For a canonical product input, append the unchanged spectator current $-3\langle u,\Pi_nB_{\rm sp}u\rangle$ to the first line of (29), and interpret $M_{s,j}$ there as the selected child's two slow children and free relative center. Spectator differentiation of the actual scalar factors is already included in the physical patch. The differentiated auxiliary collar vanishes after the actual branch supports. The moving floor is therefore retained exactly.

Equation (29) is initially a compact-core form identity. The error $\mathcal E$ extends continuously with the energy-form bounds (14), (20), (23), (26)--(27). The two retained quadratic expressions in its first line are not assumed absolutely integrable for every arbitrary energy-form vector. A suitable cutoff limit of those expressions remains part of the interacting virial problem.

## Summed budget and actual massive band

Label-summed Cauchy--Schwarz aggregates all local estimates without counting roots. The accepted adapted all-form budget is

$$
\mathfrak F_0(u)=C\left[
q_{\rm prod}[u]
+\left(n^{24}R_0^{-2}+n^{15/2}R_0^{-1}\right)\|u\|^2
\right],
\tag{30}
$$

and $\sum_j\mathcal F_j\le\mathfrak F_0(u)$. Also

$$
\left(\sum_jq_{s,j}[\eta_j]\right)^{1/2}
\le C\left[\mathfrak F_0(u)^{1/2}
+(1+n^{14}/R_0)\|u\|\right].
\tag{31}
$$

The same estimates hold with every spectator parameter integrated, since only the selected-child slow potential and derivatives enter (11)--(23). The constants do not acquire a spectator count.

At the first physical refinement set $n=N$ and

$$
P_N=\mathbf1_{[a/(2N),b/(2N)]}(H_N),\qquad
R_0=C_0N^{27/2},\qquad 0<a<b.
\tag{32}
$$

For every $u\in\operatorname{Ran}P_N$, (30) gives $\mathfrak F_0(u)\le C_bN^{-1}\|u\|^2$. The largest term from (14) is $CC_0^{-3/2}N^{-1/2}\|u\|^2$. The dominant normal-normal/offband term is $CC_0^{-1/2}N^{-3/4}\|u\|^2$; all other displayed terms are smaller. Thus the estimated error in (29) has a bounded compression to the actual physical band satisfying

$$
\boxed{
\|P_N\mathcal E P_N\|
\le C_b\left(C_0^{-3/2}+C_0^{-1/2}N^{-1/4}+o(1)\right)N^{-1/2}.
}
\tag{33}
$$

Here $\mathcal E$ denotes the self-adjoint error form represented by (29), including the patch and cutoff terms, rather than the whole Euler defect. Polarization of the uniform quadratic estimate gives the bounded compressed operator in (33). No coefficient spectral projector is substituted for $P_N$.

Whenever the physical Hamiltonian current is legitimately obtained by the charge product identity, (33) contributes at most

$$
C_{a,b}\left(C_0^{-3/2}+C_0^{-1/2}N^{-1/4}+o(1)\right)q_H[u]
\tag{34}
$$

to its error. Choose the fixed $C_0$ large enough, then $N$ large. This makes the fast, normal, band-removal, gate, and scalar-patch contribution perturbative at one refinement. Equation (34) does not assert that the retained interacting contribution has either sign or a valid uncut virial limit.

## Retained interacting step

The first line of (29) is the remaining current. The core retains the full rank-$n$ physical quadratic multiplier. An exterior branch retains the quadratic multipliers of both physical children, with coefficient one; the free relative center has no such term. Neither the common fast homogeneity nor the normal estimates remove them.

A true-child ground-preserving generator replaces a child's $-3B_{n,\alpha}$ by $-3\Pi_nB_{n,\alpha}\Pi_n$ together with the other actual generator commutators. That identity remains available, but does not control the excited-child form. Applying a child virial identity recursively also requires the actual child source: the coefficient is a forced state, and its inherited source retains only its proved weight. It is not a child eigenvector merely because the parent lies in (32).

The completed result is therefore a one-refinement reduction with a quantitative physical-band error. A full forest argument must propagate (30)--(31) for the actual forced coefficients and preserve the complete generator/source identities under composition. Finally it must resolve the stopped interacting current and justify the physical virial limit. These are the remaining steps toward point-spectrum exclusion; no exclusion or positive eigenstate construction is claimed here.
