# Bulk missed trace and the original observation ledger

## Result

The missed trace of the actual high-quadratic-radius observation can be bounded by a genuine low-quadratic-radius Dirichlet count. The key estimate is a trace form identity on the original native spectral space. Its leading energy is proportional to the missed trace itself, rather than to the entire native dimension. This distinction gives an absorbable error at the original mass scale.

For the actual native projection $\Pi_N=\mathbf1_{[0,Em_N]}(L_{N,N}^D(B_R))$, write $\nu_N=\operatorname{Tr}\Pi_N$. For every fixed $T>E$, $\theta>0$ and $\varepsilon>0$, the construction below gives an actual high analysis with Gram $\widetilde A_a$, including a global spectral refresh, the physical threshold refinement and its potential collar, such that

$$
\boxed{
\operatorname{Tr}\bigl(\Pi_N(I-\widetilde A_a)\Pi_N\bigr)
\le(1+\theta)\frac{T}{T-E}\,
\mathfrak D_N(T;R,3a)+(\varepsilon+o(1))\nu_N.
}
\tag{1}
$$

Here $\mathfrak D_N$ is the actual physical Dirichlet count in the low-quadratic-radius domain defined below. The ideal native scalar partition has the sharper bound without $1+\theta$ and with an error $\zeta_{0,N}\to0$: its low-branch error is $O_a(h^2/m)=O_a(h^{1/3})$, and its inner-core error is $O(h^2)$. Passing to the actual canonical high entry uses a fixed global refresh threshold chosen from $\varepsilon,\theta,E$ before $N\to\infty$. It avoids extending an interior native observation theorem to the native boundary. No high-observation lower bound is assumed.

Combining (1) with the actual finite-peeled canonical analysis closes the previously explicit missed-trace term in its native counting inequality, at the price of retaining $\mathfrak D_N$. The note also supplies the exact positive Gram ledger for the same-batch finite bulk-radius tree and a coupled trace that retains actual bulk and center support. Finally, it distinguishes two legitimate repeated-observation protocols and states their exact costs. Neither protocol supplies a uniform lower bound on a weakly observed bulk direction.

No bound below 256, increasing-rank exact point atom, or global spatial capture follows from these statements. The low-quadratic-radius capacity remains an interacting physical count.

## Actual native input

Use the inherited normalization

$$
d_n=n^2-1,\quad h_n=d_n^{-1},\quad
a_n=\sqrt{d_n}\,n^{-1/6},\quad
c_n=(d_n n^{1/3})^{-1},\quad m_n=c_n/n.
\tag{2}
$$

Initially $h=h_N$, $m=m_N$, and $L_{N,N}$ is the ordinary physical parent Hamiltonian, with scalar kinetic coefficient $-h^2\Delta/2$. All Clifford states and both parities are retained. The closed physical Dirichlet form in $B_R$ is defined by closure of the physical compact core. At each fixed rank its bounded-domain operator has compact resolvent.

The scalar trace identity uses the actual native spectral window. The accepted outer canonical comparison requires its observation support to lie strictly inside the original native domain, or a genuine global spectral input. Its interior-native statement is not extended to the boundary of $B_R$ here. The actual high map below instead acts on a global spectral refresh of the zero-extended native vector. Zero extension itself preserves the physical form but does not make the vector globally spectral.

Write $x=|y|$, and for $y\ne0$ put

$$
\rho(y)=\frac{\|\operatorname{col}(y_1,\ldots,y_9)\|_{\rm op}}{|y|}
=\left\|\sum_i(y_i/x)^2\right\|_{\rm op}^{1/2}.
\tag{3}
$$

Fix an admissible $0<a\le a_0$, and take $N$ large enough that the established observation condition $Na^2>1296$ holds. Use the actual complementary angular profiles from the [original observation cover](core-original-observation-cover.md),

$$
H_a=\sin\theta(\rho/a),\qquad
G_a=\cos\theta(\rho/a),\qquad H_a^2+G_a^2=1,
\tag{4}
$$

where $\theta=0$ on $( -\infty,1]$, $\theta=\pi/2$ on $[2,\infty)$, and the profile is fixed and smooth. Thus $G_a$ is supported in $\rho\le2a$. The accepted weak derivative bound is $|\nabla\rho|\le x^{-1}$; it follows directly from the singular-value Lipschitz bound and involves no choice of eigenvectors.

Choose fixed $0<r_0<r_1$ inside the strict balanced-barrier radius, and smooth radial profiles $I,\chi$ with

$$
I^2+\chi^2=1,\qquad
I=1\ (x\le r_0),\qquad
I=0\ (x\ge r_1),\qquad
\|\nabla I\|_\infty+\|\nabla\chi\|_\infty\le C_r.
\tag{5}
$$

The actual inherited forbidden-core statement in the new [bulk-radius descent](core-bulk-radius-descent.md), equation (17), gives a fixed $g>0$ such that

$$
L_{N,N}^D(B_{r_1})\ge gI
\tag{6}
$$

for all sufficiently large $N$. If $R\le r_1$, the native mass window is already empty for large $N$; below take $R>r_1$. No extra outer cutoff is needed on $B_R$: the native Dirichlet boundary supplies its zero trace, and $\chi$ is one up to that boundary outside the inner transition.

Define the ideal native high scalar multiplier

$$
A_{0,a}=\chi^2H_a^2,
\qquad I-A_{0,a}=I^2+\chi^2G_a^2.
\tag{7}
$$

This is a genuine bounded configuration multiplier and an exact scalar partition on the native space. Calling it ideal distinguishes it from the actual high canonical entry, whose boundary support has not yet been arranged. No canonical capture or potential-collar theorem is invoked for $A_{0,a}$ at the native boundary. The global refresh below constructs the actual high observation to which those theorems apply.

Define

$$
G=\chi G_a,\qquad
\Omega_N(R,3a)=\{y:0<|y|<R,\ \rho(y)<3a\},
$$
$$
\mathfrak D_N(T;R,3a)
=\operatorname{Tr}\mathbf1_{[0,Tm]}
\bigl(L_{N,N}^D(\Omega_N(R,3a))\bigr).
\tag{8}
$$

The actual $Gf$ belongs to this Dirichlet form domain whenever $f\in D(q_{N,N}^D(B_R))$. Its support is away from the cone vertex, the angular support $\rho\le2a$ has a strict margin inside $\rho<3a$, and the original native zero trace persists at $x=R$. Multiplication of a compact-core approximation by the invariant Lipschitz profile proves the domain statement. It does not require a smooth boundary for the entire cone. In particular this is an actual ordinary physical target, with its full Gauss and Clifford domain.

At fixed $a,r_0,r_1$,

$$
\|\nabla G\|_\infty^2\le C_r+C_\theta/(a^2r_0^2)=:\gamma_G,
\qquad \|\nabla I\|_\infty^2\le\gamma_I.
\tag{9}
$$

## A trace form identity

Let $H$ be one of these actual physical native Hamiltonians, and $\Pi=\mathbf1_{[0,Em]}(H)$. Let $f$ be a real invariant Lipschitz multiplier that takes the native form domain into another actual physical Dirichlet form domain, with the same differential expression after zero extension. Choose an orthonormal native eigenbasis $u_j$ of $\operatorname{Ran}\Pi$, with eigenvalues $\lambda_j\le Em$. Scalar IMS gives the individual identity

$$
q[fu_j]=\lambda_j\|fu_j\|^2
+\frac{h^2}{2}\int|\nabla f|^2|u_j|^2.
\tag{10}
$$

All local matrix potentials commute with $f$, including the Yukawa matrix, so (10) is the full physical form identity. It is not an estimate on kinetic energy alone. Summing proves

$$
\boxed{
\sum_jq[fu_j]
\le Em\,\operatorname{Tr}(\Pi f^2\Pi)
+\frac{h^2}{2}\operatorname{Tr}(\Pi|\nabla f|^2\Pi).
}
\tag{11}
$$

The leading term is proportional to the observed trace of this multiplier. The finite-rank trace and the fact that $\Pi$ commutes with $H$ are essential. Equivalently, the energy term is $\operatorname{Tr}(H\Pi f^2\Pi)\le Em\operatorname{Tr}(\Pi f^2\Pi)$.

The same proof applies to any nonnegative trace-class spectral weight commuting with $H$ and supported below $Em$, and to a scalar row after integrating its squared profiles and derivative density. It does not automatically apply with this relative leading term to an arbitrary pushed-forward density $Z\Pi Z^*$: that density need not commute with the target Hamiltonian. The general original-space Gram argument below uses its established whole-row energy instead.

## Actual control of the missed trace

Put

$$
D_I=\operatorname{Tr}(\Pi_NI^2\Pi_N),\qquad
D_G=\operatorname{Tr}(\Pi_NG^2\Pi_N),\qquad
D_{0,a}=\operatorname{Tr}(\Pi_N(I-A_{0,a})\Pi_N).
\tag{12}
$$

The exact scalar partition (7) gives

$$
D_{0,a}=D_I+D_G.
\tag{13}
$$

For the inner branch, (6) and (11) give

$$
gD_I\le\sum_jq[Iu_j]
\le EmD_I+\frac{h^2}{2}\gamma_I\nu_N.
$$
$$
\boxed{D_I\le\frac{h^2\gamma_I}{2(g-Em)}\nu_N.}
\tag{14}
$$

This trace estimate is available directly on the native window. It uses the actual order-one inner Dirichlet gap, and needs no claim that a native spectral vector is a global low-energy eigenvector.

For the low branch, let

$$
P_G(T)=\mathbf1_{[0,Tm]}
\bigl(L_{N,N}^D(\Omega_N(R,3a))\bigr),\qquad T>E.
\tag{15}
$$

The actual domain statement after (8) and the spectral theorem show

$$
\sum_j\|(1-P_G(T))Gu_j\|^2
\le\frac1{Tm}\sum_jq[Gu_j]
\le\frac ET D_G+\frac{h^2\gamma_G}{2Tm}\nu_N.
\tag{16}
$$

Meanwhile $\|G\Pi_N\|\le1$, so

$$
\sum_j\|P_G(T)Gu_j\|^2
=\|P_G(T)G\Pi_N\|_{\rm HS}^2
\le\operatorname{rank}P_G(T)=\mathfrak D_N(T;R,3a).
\tag{17}
$$

Adding (16) and (17) proves the relative trace estimate

$$
\boxed{
(T-E)D_G
\le T\mathfrak D_N(T;R,3a)
+\frac{h^2\gamma_G}{2m}\nu_N.
}
\tag{18}
$$

Consequently the ideal native scalar missed trace obeys

$$
\boxed{
D_{0,a}\le\frac{T}{T-E}\mathfrak D_N(T;R,3a)+\zeta_{0,N}\nu_N,
\qquad
\zeta_{0,N}=
\frac{h^2\gamma_G}{2m(T-E)}
+\frac{h^2\gamma_I}{2(g-Em)}.
}
\tag{19}
$$

The exact normalization is

$$
\frac{h^2}{m}=\frac{N^{4/3}}{N^2-1}\asymp h^{1/3}.
\tag{20}
$$

Thus $\zeta_{0,N}\to0$ for every fixed admissible $a,r_0,r_1,E,T$. Shrinking $a$ with $N$ would require the displayed derivative cost and, for the actual high map, the outer comparison constants and collar error to be controlled simultaneously; no such exchange of limits is used.

The argument also works for a bounded-rank-loss bulk $q=N-d$ with inherited parent parameters, using the uniform inherited gap in the same-batch radius theorem. Its exact own-normalized low-domain count is

$$
\mathfrak D_{q,N}^{\rm inh}(Tm;R,b)
=\mathfrak D_q\!\left(T\frac qN;\frac{a_N}{a_q}R,b\right).
\tag{21}
$$

The angular $\rho$ is homogeneous of degree zero, so its threshold $b$ is unchanged by this dilation. Absolute operator amplitude and normalized angular radius must be distinguished: a bound on $\|\operatorname{col}(B_i)\|$ alone gives no bound on $\rho(B)$ without a lower bound on $|B|$. In (8) the low-domain property comes from the actual multiplier $G_a$, not from that invalid inference.

## Actual high entry without a boundary extension

Let $\iota_R$ be zero extension from the native ball into the global physical Hilbert space. Use the new global smooth refresh in the [radius-descent theorem](core-bulk-radius-descent.md), equations (6)–(9):

$$
F_{T_f}=\varphi(S_{N,N}/\sqrt{T_fm}),\qquad
0\le F_{T_f}\le1,\qquad
\operatorname{Ran}F_{T_f}\subset
\operatorname{Ran}\mathbf1_{[0,2T_fm]}(L_{N,N}).
\tag{21a}
$$

The actual global charge is used, not a putative self-adjoint Dirichlet charge. On the original native window, its form contraction and scalar functional calculus imply

$$
\begin{aligned}
\operatorname{Tr}\bigl(\Pi_N[\iota_R^*\iota_R-
\iota_R^*F_{T_f}^2\iota_R]\Pi_N\bigr)&\le r_f\nu_N,\\
\|(F_{T_f}\iota_R-\iota_R)\Pi_N\|_{\rm HS}^2&\le r_f\nu_N,
\qquad r_f=E/T_f.
\end{aligned}
\tag{21b}
$$

The second inequality uses $(1-F)^2\le1-F^2$. Both use only the native form energy after zero extension; they do not require a global spectral property of the unrefreshed vector.

Choose a fixed $\delta>0$, and a real radial cutoff $\chi_{\rm out}$ equal to one on $B_{R+\delta}$ and supported in $B_{R+2\delta}$. Finite propagation for the global charge gives

$$
\operatorname{Tr}\bigl(\Pi_N\iota_R^*F_{T_f}
(1-\chi_{\rm out}^2)F_{T_f}\iota_R\Pi_N\bigr)
\le\epsilon_{{\rm out},N}\nu_N,
\qquad \epsilon_{{\rm out},N}\to0,
\tag{21c}
$$

with arbitrary polynomial decay at fixed $\delta,T_f$. The actual global high scalar row $R_a^{\rm glob}$ is now formed with annular profile $\chi\chi_{\rm out}$, all normalized refinements and its potential collar. Its input $F_{T_f}\iota_Ru$ is genuinely globally spectral. Therefore the established global collar theorem gives

$$
0\le A_a^{\rm glob}:=(R_a^{\rm glob})^*R_a^{\rm glob}
\le\chi_{\rm out}^2A_{0,a},
\qquad
\Pi_f(\chi_{\rm out}^2A_{0,a}-A_a^{\rm glob})\Pi_f
\le e_{a,T_f}(N)\Pi_f,
\tag{21d}
$$

where $\Pi_f=\mathbf1_{[0,2T_fm]}(L_{N,N})$ and $e_{a,T_f}(N)\to0$ is the accepted exponential loss. Define the actual refreshed high Gram on the original native space by

$$
\widetilde A_a
=\iota_R^*F_{T_f}A_a^{\rm glob}F_{T_f}\iota_R,
\qquad
\widetilde D_a=\operatorname{Tr}\bigl(\Pi_N(I-\widetilde A_a)\Pi_N\bigr).
\tag{21e}
$$

To compare its missed trace with (19), put $B_0=(I-A_{0,a})^{1/2}$, using it only as a bounded multiplier. The scalar identity
$1-\chi_{\rm out}^2A_{0,a}=(1-\chi_{\rm out}^2)+\chi_{\rm out}^2B_0^2$
and (21b)–(21d) give

$$
\begin{aligned}
\widetilde D_a
&\le r_f\nu_N+
\|\chi_{\rm out}B_0F_{T_f}\iota_R\Pi_N\|_{\rm HS}^2
+(\epsilon_{{\rm out},N}+e_{a,T_f}(N))\nu_N\\
&\le r_f\nu_N+
\left(\sqrt{D_{0,a}}+\sqrt{r_f\nu_N}\right)^2
+(\epsilon_{{\rm out},N}+e_{a,T_f}(N))\nu_N.
\end{aligned}
\tag{21f}
$$

In the second line, $\chi_{\rm out}B_0\iota_R\Pi_N=B_0\iota_R\Pi_N$; the difference is bounded by the Hilbert–Schmidt norm in (21b). Young's inequality and (19) therefore prove

$$
\boxed{
\begin{aligned}
\widetilde D_a
&\le(1+\theta)\frac{T}{T-E}\mathfrak D_N(T;R,3a)
+\widetilde\zeta_N\nu_N,\\
\widetilde\zeta_N
&=(1+\theta)\zeta_{0,N}
+(2+\theta^{-1})E/T_f
+\epsilon_{{\rm out},N}+e_{a,T_f}(N).
\end{aligned}}
\tag{21g}
$$

For given fixed $\theta,\varepsilon>0$, choose the finite $T_f$ so that $(2+\theta^{-1})E/T_f\le\varepsilon$, and only then let $N\to\infty$. Thus $\widetilde\zeta_N\le\varepsilon+o(1)$, proving (1). The ideal error $\zeta_{0,N}$ tends to zero; the actual fixed-refresh error is the separately allocated $\varepsilon+o(1)$. These two statements are not identified.

The high packet is now compactly supported below $R+2\delta$, so its restored bulk radius is at most $\gamma(R+2\delta)$, with the fixed $\gamma<1$ from the radius theorem. For $R>r_1$, choose $\delta$ small enough that this is below $R$. This preserves the strict geometric reduction while respecting the original native boundary. The canonical comparison is applied only to the actual global spectral input in (21a).

## Closing the one-step native trace inequality

Use the actual [finite-peeled observation](core-quadratic-recursive-observation.md) on $R_a^{\rm glob}F_{T_f}\iota_R$. Denote its final physical kernel/center/bulk analysis, acting on the original native input, by $Z_H$. For a prescribed fixed $\epsilon_H>0$, its accepted interfaces give

$$
0\le Z_H^*Z_H\le\widetilde A_a,\qquad
0\le\Pi_N(\widetilde A_a-Z_H^*Z_H)\Pi_N
\le(\epsilon_H+o(1))\Pi_N,
$$
$$
q_H[Z_Hu]\le E_Hm\|u\|^2.
\tag{22}
$$

Project each actual output below $T_Hm$, and call the resulting original map $B_H$. The whole-row spectral theorem and the actual bounded-label trace give

$$
0\le\Pi_N(\widetilde A_a-B_H^*B_H)\Pi_N\le\xi_N\Pi_N,
\qquad \xi_N=\epsilon_H+o(1)+E_H/T_H,
$$
$$
\operatorname{Tr}(B_H^*B_H)\le\mathcal C_H(N,T_H).
\tag{23}
$$

The capacity $\mathcal C_H$ is the genuine finite-kernel, center and smaller-bulk target capacity. It may retain the strict bulk radius and the coupled masks described below. Taking the trace of (23) on the original native space gives

$$
\operatorname{Tr}(\Pi_N\widetilde A_a\Pi_N)
\le\mathcal C_H(N,T_H)+\xi_N\nu_N.
\tag{24}
$$

Since $\nu_N=\operatorname{Tr}(\Pi_N\widetilde A_a\Pi_N)+\widetilde D_a$, (21g) and (24) prove the unconditional one-step bound

$$
\boxed{
(1-\xi_N-\widetilde\zeta_N)\nu_N
\le\mathcal C_H(N,T_H)
+(1+\theta)\frac{T}{T-E}\mathfrak D_N(T;R,3a).
}
\tag{25}
$$

Choose $T>E$, $\theta>0$, and the fixed refresh threshold with allocated error $\varepsilon$, then choose the finite high-observation parameters and $T_H$ so that $\varepsilon+\epsilon_H+E_H/T_H<1$, and take $N$ large. No high-observation lower bound has been assumed. Equation (25) replaces the unrestricted missed trace in the preceding native recursion by an actual low-angular-radius capacity and an absorbable error.

The same-batch support transfer gives each high output a strictly smaller bulk ball, with all parameters fixed. Thus the high capacities in (25) can be iterated as native counting problems at their actual smaller radii and exact own-rank normalization (21), performing the boundary-safe refresh (21a) at each such native entry. It does not treat a zero-extended native eigenvector as a global spectral vector. The stronger physical tree for arbitrary form-bounded families is constructed separately in [the radius descent](core-bulk-radius-descent.md). Its proof is not repeated here.

## A coupled trace retaining actual support

The coarse product of a bulk count and a center count can lose useful geometry. There is a direct trace estimate retaining it without changing the physical output or paying a further scalar IMS cost.

Let $Z_\lambda:\mathcal H\to\mathcal K_\lambda$ be an actual bounded output coefficient map. Its target is a tensor product of finite kernels, one ordinary bulk and $J$ free centers. Suppose its output has the actual scalar support property

$$
W_\lambda Z_\lambda=Z_\lambda,
\qquad 0\le W_\lambda\le1,
\tag{26}
$$

where $W_\lambda$ acts on the remaining bulk and center coordinates. It may be the characteristic function of an actual joint support region. In this paragraph it is only a bounded norm multiplier; it is never used as a form cutoff. Let $P_\lambda(E)$ be the genuine native spectral projection of the nonnegative product target at energy $E$. Then

$$
Z_\lambda Z_\lambda^*
=W_\lambda Z_\lambda Z_\lambda^*W_\lambda
\le\|Z_\lambda\|_{\rm op}^2W_\lambda^2,
$$
$$
\boxed{
\operatorname{Tr}(Z_\lambda^*P_\lambda(E)Z_\lambda)
\le\|Z_\lambda\|_{\rm op}^2
\operatorname{Tr}\bigl(P_\lambda(E)W_\lambda^2P_\lambda(E)\bigr).
}
\tag{27}
$$

Integrating (27) over the actual labels gives an original-space Hilbert–Schmidt bound. All squared operator-norm weights are retained, just as in the established bounded-analysis trace theorem. No dimension is assigned to the direct integral.

For clarity, take a product enclosing domain for the bulk and $J$ center cubes. Let $\phi_j(B)$ be normalized physical bulk eigenfunctions, with eigenvalues $\lambda_j$, and $e_n(z)$ normalized scalar center eigenfunctions, with energies $\varepsilon_n$. Let $g_{\rm fin}=\prod_\alpha g_{q_\alpha}$. The coupled trace in (27) is exactly

$$
\boxed{
g_{\rm fin}256^J
\sum_{\lambda_j+\varepsilon_n\le E}
\int W_\lambda(B,z)^2
\|\phi_j(B)\|_{F_{\rm bulk}}^2|e_n(z)|^2\,dB\,dz.
}
\tag{28}
$$

The support may couple bulk radius, absolute bulk operator amplitude and center position. It need not factor into separate sets. If $W_\lambda=W_{B,\lambda}$ depends only on the bulk, (28) becomes

$$
g_{\rm fin}256^J
\sum_n\operatorname{Tr}\!\left(
W_{B,\lambda}^2\,
\mathbf1_{[0,E-\varepsilon_n]}(L_{{\rm bulk},\lambda}^D)
\right).
\tag{29}
$$

This is a local bulk spectral trace, with the exact energy consumed by each center mode. Replacing it by the full bulk count is valid but weaker. The complete $256^J$ center Clifford factor is present. The exact center kinetic coefficient remains $h^2/2$.

There is a concrete joint mask from the actual high output, rather than only an abstract support option. At one outer split let the peeled rank be $k$, the bulk rank be $n=N-k$, and use the trace-metric normalized old relative center $z_0$. The full bulk block is

$$
B_i=B_i^\circ-\sqrt{\frac{k}{nN}}\,z_{0i}I_n.
\tag{29a}
$$

Indeed $k a_i+n b_i=0$ for the two block means and $z_{0i}=\sqrt{kn/N}(a_i-b_i)$, which gives the displayed mean. The new [actual support transfer](core-quadratic-parameter-transfer.md), equation (11), therefore supplies the exact mask

$$
W_{k,t}(B^\circ,z_0)=
\mathbf1_{\{|B^\circ|\le R\sqrt{1-kt/2}\}}
\mathbf1_{\left\{
\sum_i\left(B_i^\circ-\sqrt{k/(nN)}\,z_{0i}I_n\right)^2
\le tR^2I_n\right\}}.
\tag{29b}
$$

The coefficient obeys $W_{k,t}Z_\lambda=Z_\lambda$. The actual finite-peeled kernel and terminal contractions leave both $B^\circ$ and $z_0$ unchanged, so this mask survives them exactly. The second condition is on the full bulk block and couples its traceless part to the center; replacing it by an angular constraint on $B^\circ$ would be unjustified. In a finite bulk tree, the analogous ancestor constraints can all be retained: the earlier block means are fixed rank-weighted linear combinations of the retained center coordinates. Their finite intersection is again a scalar mask in (28). Using these characteristic functions only inside (27) incurs no derivative cost.

Actual support in an enlarged low cone also permits use of its Dirichlet operator directly, as in (8). The corresponding exact center–bulk convolution then contains $\mathfrak D_q$, not the full-ball bulk count. There is no general inequality replacing a full-ball local spectral trace by the smaller-domain count at the same energy without a localization estimate. The trace IMS argument (11)–(18), applied to a smooth buffered bulk multiplier, is precisely such an estimate at an enlarged energy threshold.

An approximate support interface can also be used without silently turning it into exact support. Suppose the actual row satisfies

$$
\sum_\lambda\|(1-W_\lambda)Z_\lambda u\|^2
\le\varepsilon_{\rm supp}\|u\|^2
\tag{30}
$$

on an original subspace, and its already projected analysis $(P_\lambda Z_\lambda u)_\lambda$ has squared norm at least $\eta\|u\|^2$. The triangle inequality in the actual output row yields

$$
\|(P_\lambda W_\lambda Z_\lambda u)_\lambda\|
\ge(\sqrt\eta-\sqrt{\varepsilon_{\rm supp}})\|u\|.
\tag{31}
$$

The trace of this new bounded analysis is at most the right side of (27), summed over labels, whether or not (26) holds. If $\varepsilon_{\rm supp}<\eta$, its original-space dimension bound therefore has denominator $(\sqrt\eta-\sqrt{\varepsilon_{\rm supp}})^2$. The actual support error is charged to the original norm. No new form-domain claim for a characteristic function is made.

## The finite bulk tree on the original Gram

The [same-batch radius theorem](core-bulk-radius-descent.md) supplies actual operations on each live ordinary bulk: a smooth global spectral refresh, radial recut on the still spectral vector, a complementary low/high scalar row, and the actual high canonical map followed by the finite-peeled recursion. Its stopped low branch is in (8), its high bulk radius decreases by a fixed factor, and after a fixed finite depth its remaining high branches lie in the inherited forbidden core. These are used here as the new geometric and dynamical interface, without rederiving them.

The following ledger applies both to a full original native window and to a previously observed original family. Let $Z_0$ be that actual family, with $Z_0^*Z_0=A_0\le I$, and let $T_j$ be one whole tree layer, equal to the identity on all stopped low branches. Every factor is contractive; write $Z_j=T_jZ_{j-1}$. Then

$$
\boxed{
A_0-Z_L^*Z_L
=\sum_{j=1}^L
Z_{j-1}^*(I-T_j^*T_j)Z_{j-1}.
}
\tag{32}
$$

This exact positive identity does not assume orthogonality between different observed images of the original vector. The direct-sum and direct-integral labels belong to the target row, while the inequality is on the original Hilbert space.

For example, at a live node write its refresh as $F_j$, its annular recut as $\chi_j$, and its low and high analyses as $G_a$ and $C_{a,j}$, including the finite-peeled high comparison. Put $B_j=G_a\chi_jF_j$ and $H_j=C_{a,j}\chi_jF_j$. The single-node positive defect decomposes as

$$
\begin{aligned}
I-B_j^*B_j-H_j^*H_j
={}&(I-F_j^*F_j)
+F_j^*(I-\chi_j^2)F_j\\
&+F_j^*\chi_j\bigl(I-G_a^2-C_{a,j}^*C_{a,j}\bigr)\chi_jF_j.
\end{aligned}
\tag{33}
$$

Here $C_{a,j}$ is defined with the high multiplier $H_a$, so $0\le C_{a,j}^*C_{a,j}\le H_a^2$ and the last bracket is positive. Each fixed-radius potential collar, canonical capture and finite-peeled defect can be separated further inside that bracket, preserving positivity.

If the incoming total form is at most $E_{j-1}mU$, choose the fixed refresh threshold $T_j$ so that $E_{j-1}/T_j\le\varepsilon_j$. The refresh defect is then at most $\varepsilon_jU$. The fixed spatial collar and actual finite propagation give an $o(1)U$ recut defect. Choose the finite-peeled parameters after the resulting high-row energy constant is known, so that their whole-layer defect is at most another prescribed $\varepsilon_j'U$. The outer capture and potential-collar errors vanish at these fixed parameters. Each next energy constant $E_j$ is finite; a uniform bound independent of the chosen fixed parameters is not asserted.

After the geometrically prescribed finite depth, the actual live high remainder has norm at most $g^{-1}E_LmU=o(1)U$ by its bulk gap. Dropping it is one more positive defect. Equation (32) consequently gives, for the stopped low analysis $Z_{\rm low}$,

$$
0\le A_0-Z_{\rm low}^*Z_{\rm low}
\le\left(\sum_j(\varepsilon_j+\varepsilon_j')+o(1)\right)I,
\qquad q[Z_{\rm low}u]\le E_Lm\|u\|^2,
\tag{34}
$$

at the stipulated original input scope. If $Z_0$ itself was obtained from an earlier original observation $A$, add the positive defect $A-Z_0^*Z_0$ to the right side. No independent normalization of a small branch occurs.

All thresholds and spatial buffers are chosen in the following order: fix the geometric observation parameter and finite radius depth; determine the current whole-row energy; choose the next finite refresh threshold; choose its finite-peeled parameters; then continue to the next layer. Only after the finite list is complete is $N\to\infty$ taken. This order allows constants to grow between layers without claiming a result for a shrinking parameter depending on $N$.

Let $P_{\rm out}(T_*)$ be the actual native projection of each stopped product target below $T_*m$. Its additional positive defect is at most $E_L/T_*$ times the original norm squared. The pointwise operator-norm bound is preserved by refresh and cutoffs and gains only a fixed integrated factor at each actual canonical layer. Hence the final projected analysis $B_*$ satisfies

$$
\operatorname{Tr}(B_*^*B_*)
\le\int\|Z_{{\rm low},\lambda}\|_{\rm op}^2
\operatorname{Tr}\bigl(P_\lambda(T_*m)W_\lambda^2P_\lambda(T_*m)\bigr)
\,d\mu(\lambda),
\tag{35}
$$

whenever the exact masks (26) are retained. The ordinary target rank can be used if no further mask is kept. Suppose an original closed subspace $V$ satisfies $\langle u,A_0u\rangle\ge\eta\|u\|^2$, and let $\Delta$ be the allocated defect in (34), including any earlier observation defect. Then

$$
\boxed{
\dim V\le
\frac{\displaystyle\int\|Z_{{\rm low},\lambda}\|_{\rm op}^2
\operatorname{Tr}(P_\lambda W_\lambda^2P_\lambda)\,d\mu(\lambda)}
{\eta-\Delta-E_L/T_*}
}
\tag{36}
$$

when the denominator is positive. The argument applies even if the original global low space was not known finite-dimensional: take an orthonormal family in $V$ and use the actual Hilbert–Schmidt bound. For the full native problem take $Z_0=\Pi_N$, $A_0=I$ on its range and $\eta=1$. Formula (36) gives the original-space counting conclusion of the actual finite tree and retains more support information than replacing every trace by a full-ball target rank.

## What same-parameter repetition changes

There is a useful distinction between repeating a scalar physical observation and repeatedly applying a spectral compression of it. Here the scalar row is a legitimate interior observation with its stated canonical interface; it is not the unextended boundary-reaching multiplier $A_{0,a}$. Let its real profiles be $r_\lambda$,

$$
A=R^*R=M_{a(x)},\qquad
a(x)=\int r_\lambda(x)^2\,d\mu(\lambda),\qquad
B=M_{\sqrt{1-a}}.
\tag{37}
$$

If its complement has the required weak derivative, the first-success physical row after $L$ trials is $((RB^j)_{j<L},B^L)$. Its exact Gram and full physical IMS density are

$$
\sum_{j<L}B^jAB^j+B^{2L}=I,
\qquad
\Gamma_L=\Gamma\sum_{j<L}(1-a)^j,
$$
$$
\Gamma=\int|\nabla r_\lambda|^2\,d\mu+|\nabla\sqrt{1-a}|^2,
$$
$$
\sum_{j<L}q[RB^ju]+q[B^Lu]
=q[u]+\frac{h^2}{2}\int\Gamma_L|u|^2.
\tag{38}
$$

All matrix-potential terms are retained. The derivative identity follows by composing complete square partitions; the cross terms vanish at each step. If no bounded derivative for $\sqrt{1-a}$ is known, fix $0<\kappa<1$, replace $R$ by $\sqrt\kappa R$, and use $B_\kappa=\sqrt{1-\kappa a}$. Cauchy–Schwarz gives

$$
\Gamma_\kappa\le\frac{\kappa}{1-\kappa}\int|\nabla r_\lambda|^2\,d\mu.
\tag{39}
$$

The accepted whole-row spectral-input bound $q[Ru]\le C_am\|u\|^2$, together with the incomplete scalar IMS identity, then gives mass-order total energy for every fixed $\kappa,L$. Its constant is at most $E+L\kappa(C_a+E)/(1-\kappa)$. The old spectral-input estimate is used only on the original $u$, not reapplied to $B^ju$.

For a finite native projection $\Pi$, the scalar missed trace is exactly

$$
D_L^{\rm scalar}=\operatorname{Tr}\bigl(\Pi(I-A)^L\Pi\bigr),
\qquad
D_L^{\rm scalar}\downarrow
\operatorname{Tr}\bigl(\Pi\mathbf1_{\{a=0\}}\Pi\bigr).
\tag{40}
$$

Thus same-parameter multiplication does not enlarge the geometric observation region. It only suppresses points where $0<a<1$. For a transition width $w$ with bounded geometric gradient, its coarse repeated IMS cost relative to $m$ is $O(Lh^{1/3}/w^2)$. At fixed width a fixed number of trials is inexpensive; at width $w\asymp h^{1/6}$ it can cost mass order per trial. Infinite repetition generally sharpens the zero-set boundary and cannot be assigned a uniform physical form budget.

If $C$ is the actual canonical readout and $D=A-C^*C\ge0$, then

$$
I-\sum_{j<L}B^jC^*CB^j
=B^{2L}+\sum_{j<L}B^jDB^j.
\tag{41}
$$

The ordered defect sum is positive. It is not $D\sum(1-A)^j$, because $D$ need not commute with the scalar multiplier. A bound $\Pi D\Pi\le\delta_N\Pi$ on spectral inputs does not control these new terms: $B^j\operatorname{Ran}\Pi$ need not lie in the spectral window. The current outer theorem is not silently extended to these arbitrary form-low inputs.

One legitimate return protocol applies $\Pi$ after each scalar failure. Then $K=\Pi B\Pi$ is the retried operator on $\operatorname{Ran}\Pi$, but the exit branch $E_{\rm exit}=(I-\Pi)B\Pi$ must be kept. Its exact identity is

$$
\sum_{j<L}K^j(\Pi A\Pi)K^j
+\sum_{j<L}K^jE_{\rm exit}^*E_{\rm exit}K^j+K^{2L}=I_\Pi.
\tag{42}
$$

The exit trace has no free small bound. Spectral return fixes the applicability of canonical capture but changes the instrument and does not establish coverage.

## A native spectral retry with an explicit parameter bound

There is another actual protocol entirely within the native finite spectral space $\mathcal V=\operatorname{Ran}\Pi$. Define

$$
A_\Pi=\Pi A\Pi|_{\mathcal V},\quad
D_\Pi=\Pi(A-C^*C)\Pi|_{\mathcal V},\quad
F=(I_\mathcal V-A_\Pi)^{1/2},
\quad 0\le D_\Pi\le\delta_N I_\mathcal V.
\tag{43}
$$

Use either the legitimate interior-native pair $(A,C)$ from this section or the actual refreshed pair $(\widetilde A_a,Z_H)$ from (21e)–(22). The latter is no longer a scalar multiplication pair, but the operator argument (43)–(46) needs only its stated positive Gram and spectral-input form bounds. If $Z_H$ is used, its allocated $\epsilon_H$ is chosen sufficiently small relative to the fixed retry threshold $\tau$ before $N\to\infty$. Thus this retry makes no extension of the old boundary scope.

The operator $F$ is generally nonlocal in configuration space. Its range remains in the actual native spectral domain, so the accepted canonical theorem legitimately applies to every $F^ju$. It preserves the native ball as a Dirichlet domain, but no finer angular or old chart support is asserted.

For the actual success row $\mathcal C_Lu=(CF^ju)_{j<L}$, functional calculus of $A_\Pi$ gives the exact original-space identity

$$
\boxed{
I_\mathcal V-\mathcal C_L^*\mathcal C_L
=(I_\mathcal V-A_\Pi)^L
+\sum_{j<L}F^jD_\Pi F^j.
}
\tag{44}
$$

Let $\mathcal V_\tau=\operatorname{Ran}\mathbf1_{[\tau,1]}(A_\Pi)$, for fixed $0<\tau\le1$. Since $F$ commutes with $A_\Pi$,

$$
\boxed{
0\le I_{\mathcal V_\tau}
-\mathcal C_L^*\mathcal C_L|_{\mathcal V_\tau}
\le\left[(1-\tau)^L+\frac{\delta_N}{\tau}\right]I_{\mathcal V_\tau}.
}
\tag{45}
$$

The notation denotes compression of the Gram to $\mathcal V_\tau$, not an assertion that the output lies in that input subspace. The defect estimate uses $\sum_{j<L}F^{2j}\le\tau^{-1}I$ on this subspace; it does not commute $D_\Pi$ through $F$.

If the actual canonical interface on $\mathcal V$ has $q_{\rm out}[Cu]\le E_Cm\|u\|^2$ and $\int\|C_\lambda\|_{\rm op}^2d\mu\le B_C$, then the same geometric series proves

$$
q_{\rm out}[\mathcal C_Lu]\le(E_C/\tau)m\|u\|^2
\quad(u\in\mathcal V_\tau),
\qquad
\sum_{j<L}\int\|C_\lambda F^j\mathbf1_{[\tau,1]}(A_\Pi)\|_{\rm op}^2d\mu
\le B_C/\tau.
\tag{46}
$$

This is a concrete parameter strategy: choose a fixed $\tau$, then a finite $L$ making $(1-\tau)^L$ small, then take $N$ large enough that $\delta_N/\tau$ is small. The energy and bounded-label capacity constants grow at most as $1/\tau$ at this interface. Subsequent native target projection uses the summed energy in (46), with no independent factor $L$.

The unobserved subspace where $A_\Pi$ has eigenvalues below $\tau$ remains explicit. Even injectivity of $A_\Pi$, if separately proved, would not supply a rank-uniform lower bound on those eigenvalues. An $N$-dependent $\tau\to0$ would require both quantitative observation and uniform canonical constants. The present theorem makes neither assertion.

For comparison, convexity on each eigenvector of $A_\Pi$ gives

$$
\operatorname{Tr}_{\mathcal V}(I-A_\Pi)^L
\le\operatorname{Tr}\bigl(\Pi(I-A)^L\Pi\bigr).
\tag{47}
$$

Indeed diagonalize $A_\Pi$, apply the scalar Jensen inequality to the spectral measure of $A$ in each resulting unit vector, and sum. This inequality records that native compression changes the protocol. It does not turn the geometric zero-set trace in (40) into a uniform observability theorem.

## Scope and provenance

Equation (1) controls the missed trace of the actual refreshed high observation by a low-domain native capacity with an arbitrarily allocated fixed refresh loss. Equation (19) retains the sharper vanishing-error statement for the ideal native scalar partition. Equation (25) inserts that control into the native recursion without a coverage assumption. Equations (27)–(36) retain actual support and original independent directions through the finite bulk tree. Equations (38)–(47) specify what repeated same-parameter observation can and cannot add. The remaining quantitative problem is the physical low-quadratic-radius capacity, together with any global spatial observation or exact-point-spectrum requirement of the original question.

The own-unit `ENTRY.md` was read in full at the start of this batch. The unchanged canonical and scalar-cover sources were used only at their specific stated interfaces. The complete new same-batch bulk-radius and parameter-transfer notes were read, including the native gap, actual support, refresh, scaling and finite-tree scope; their proofs were not duplicated. The unique existing helper supplied the new repeated-scalar derivation, which was read in full. The native-boundary scope was handled by the explicit global refresh (21a)–(21g), rather than by extending the old interior-native theorem. The trace-relative localization, boundary-safe missed-trace control, coupled capacity, original Gram ledger and native spectral retry above are new derivations and are pending independent review. No external source, numerical research computation, other unit, partner-local or partner-linked derivation, excluded batch material, old-file or index edit, git operation or forum action was used.

## Sixty-fourth-batch continuation

The sixty-fourth-batch continuation gives a positive native spectral regularizer, simultaneous Casimir and minimal-cone observation, and exact coupled bulk/center capacity with its free-center power. See the [new derivation](core-low-domain-capacity.md).
