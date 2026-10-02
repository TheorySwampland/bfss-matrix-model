# Gram cell coupling reduction

A finite partition of the spatial Gram matrix gives two constructive comparisons. Applied directly to the actual dilated Gibbs corner, followed by a separately optimized bosonic dilation in each active branch, it extracts an explicit energy-work lower bound from the retained sector relative entropy. An exterior branch is kept and acted on by the identity, so no postselection or replacement of the input is involved. Applied to an actual Dirichlet core, the same partition replaces the bracket-kernel quartic by an anisotropic quadratic potential, with an absolute bounded energy error and logarithmic entropy cost. The exact cell domains are retained.

The complete [entry](../ENTRY.md), [problem](../input/problem.md), [coupling flow](corner-coupling-flow.md), [retained relative entropy](gibbs-corner-relative-entropy.md), [entropy gap](gibbs-corner-entropy-gap.md), and [radial core theorem](radial-core-reduction.md) were read. All comparisons preserve the signed fermion term and the original singlet convention. The [single-dilation comparison](corner-dilation-slack.md) treats the unconditioned optimization separately. The [independent review](gram-cell-coupling-reduction-review.md) checks this note. No assertion below supplies the remaining uniform sign of the full rank defect.

## Gram identity

At a comparison rank \(r\ge3\), let \(T_r,V_r,F_r,M_r\) be the original kinetic, quartic, signed Yukawa, and scalar-mass terms. Define a real symmetric positive semidefinite matrix and two scalar coefficients by

\[
Q_{IJ}(X)=r^{-1}\operatorname{Tr}(X_I X_J),\qquad
w(Q)=\tfrac12\bigl[(\operatorname{tr}Q)^2-\operatorname{tr}(Q^2)\bigr],
\qquad
a_r=\frac{r^2}{r^2-4},\quad b_r=\frac2{r^2-4}.
\tag{1}
\]

The coupling-flow quartic is exactly

\[
W_r=a_r r^2 w(Q)-b_rV_r.
\tag{2}
\]

The geometric partition and adaptive map below also apply at \(r=2\); only the formulas involving \(a_r,b_r,W_r\) require \(r\ge3\).

For a positive semidefinite center \(Z\), put \(B_Z=(\operatorname{tr}Z)I_9-Z\ge0\). No convexity of \(w\) is assumed: its Hessian has both signs. The identities used instead are

\[
\begin{aligned}
w(Q)&=\operatorname{tr}(B_ZQ)-w(Z)+w(Q-Z),\\
-\tfrac12\|D\|_{\mathrm F}^2
&\le w(D)\le4\|D\|_{\mathrm F}^2
\quad(D=D^{\mathsf T}),\\
\|D_XQ\|_{\mathrm{op}}^2
&\le\frac{4}{r^2}\sum_I\operatorname{Tr}X_I^2
=\frac{4}{r}\operatorname{tr}Q .
\end{aligned}
\tag{3}
\]

For the last inequality, the adjoint differential in a symmetric direction \(E\) is the tuple \(2r^{-1}\sum_JE_{IJ}X_J\); its squared norm is \(4r^{-2}\operatorname{tr}(E^2R)\), where \(R=rQ\). Bounding this by \(4r^{-2}\operatorname{tr}R\,\|E\|_{\mathrm F}^2\) proves the claim. These polynomial formulas remain valid on singular Gram matrices.

## Finite partition

Fix \(K\ge1\) and \(0<\epsilon\le1\). The compact set of positive semidefinite \(9\)-by-\(9\) matrices with trace at most \(2K\) has a finite smooth squared partition, with centers in that set, support radii \(3\epsilon/2\), and

\[
J\le C_{45}(1+K/\epsilon)^{45},\qquad
\sum_{j=1}^J|\nabla_Q\psi_j|^2\le C_{45}\epsilon^{-2}.
\tag{4}
\]

One construction takes a maximal separated net, smooth bumps equal to one on its covering balls, and divides each bump by the square root of the sum of their squares. Euclidean packing bounds the overlap independently of \(K,\epsilon\). The partition is defined on a neighborhood of the compact set. It requires neither a smooth boundary of the positive cone nor a choice of its eigenvectors.

Choose a smooth angle \(\vartheta(s)\) equal to zero for \(s\le K\), equal to \(\pi/2\) for \(s\ge2K\), and with \(|\vartheta'|\le C/K\). The following multipliers define a finite partition on the entire physical coordinate space:

\[
\chi_j(X)=\cos\vartheta(\operatorname{tr}Q(X))\,\psi_j(Q(X)),
\qquad
\chi_\infty(X)=\sin\vartheta(\operatorname{tr}Q(X)),
\qquad
\sum_{j=1}^J\chi_j^2+\chi_\infty^2=1.
\tag{5}
\]

The active products extend smoothly by zero beyond the neighborhood where their Gram partition is defined. All multipliers are real, gauge invariant, and independent of the fermions. The cross derivatives cancel because \(\sum_j\psi_j\nabla\psi_j=0\). Equation (3) therefore gives the pointwise IMS allowance

\[
0\le {\cal I}_{r,K,\epsilon}(X)
:=\frac1{2r}\left(\sum_{j=1}^J|\nabla_X\chi_j|^2+
|\nabla_X\chi_\infty|^2\right)
\le C_{45}\left(\frac{K}{r^2\epsilon^2}+\frac1{Kr^2}\right).
\tag{6}
\]

In particular, \(\epsilon=r^{-1}\) makes this an absolute \(O_K(1)\) allowance and gives \(\log(J+1)\le45\log r+C_K\). The exterior probability is not assumed small.

## Actual corner map

Now take \(r=n\ge2\), and let \(\sigma=\Phi_{N,n}(\rho_N)\) be the actual dilated corner of the rank-\(N\) physical Gibbs state at fixed \(m,\beta>0\). The established corner estimates give finite entropy and separate expectations of \(T_n,V_n,M_n,|F_n|\). For every nonzero partition outcome define

\[
p_j=\operatorname{Tr}(\chi_j\sigma\chi_j),\qquad
\sigma_j=p_j^{-1}\chi_j\sigma\chi_j,\qquad
(T_j,V_j,M_j,F_j)=
\operatorname{Tr}\sigma_j(T_n,V_n,M_n,F_n).
\tag{7}
\]

The index includes \(\infty\). Multiplication by the cutoffs preserves finite form energy; the summed kinetic increase is exactly
\(e_{\rm IMS}=\operatorname{Tr}\sigma{\cal I}_{n,K,\epsilon}\).
The signed \(F_j\) is never replaced by its absolute value.

Let \(U_s\), \(s>0\), be the bosonic unitary that dilates all nine corner matrices by \(s\), leaving every fermion unchanged. For each active branch its exact energy is

\[
\begin{aligned}
q_j(s)&=s^{-2}T_j+s^2M_j+s^4V_j+sF_j,\\
q_j''(s)&=6T_js^{-4}+2M_j+12V_js^2>0,\\
s_j&=\operatorname*{arg\,min}_{s>0}q_j(s),\qquad
I_j=q_j(1)-q_j(s_j)\ge0 .
\end{aligned}
\tag{8}
\]

Positive mass and normalizability give \(T_j,M_j>0\); thus \(q_j\) diverges at both endpoints and the minimizer is unique. This is a coherent unitary path: its kinetic, quartic, and Yukawa coefficients satisfy \(s^{-2}s^4=s^2\). It never introduces a negative quartic coefficient. No Gibbs virial identity is imposed on a conditional state.

For a completely explicit certificate, put \(g_j=-2T_j+2M_j+4V_j+F_j\) and \(L_j=96T_j+2M_j+27V_j\). Taylor's theorem on \([1/2,3/2]\), tested at \(s=1-g_j/\max\{L_j,2|g_j|\}\), proves

\[
I_j\ge
\frac{g_j^2}{2\max\{L_j,2|g_j|\}}.
\tag{9}
\]

The exterior branch uses \(s_\infty=1\) and \(I_\infty=0\). Define the remixed state and the work extracted by this particular partition by

\[
\sigma'=\sum_jp_jU_{s_j}\sigma_jU_{s_j}^*,\qquad
{\cal W}_{K,\epsilon}(\sigma)=\sum_{j=1}^Jp_j I_j,\qquad
E(\sigma)-E(\sigma')={\cal W}_{K,\epsilon}(\sigma)-e_{\rm IMS}.
\tag{10}
\]

Each multiplier and dilation commutes with the full corner gauge action. Consequently the total probability of every charge sector is exactly preserved. This is a state-dependent variational construction: once the minimizing numbers \(s_j\) have been selected, the displayed operation is a trace-preserving channel. It is not asserted that a single input-independent channel chooses the optimum for every state.

The two entropy terms that must be retained are

\[
\begin{aligned}
c&=H(p)+\sum_jp_jS(\sigma_j)-S(\sigma),\\
\chi_{\rm out}&=S(\sigma')-\sum_jp_jS(\sigma_j),\\
0\le c,\chi_{\rm out}&\le H(p),\qquad
S(\sigma')-S(\sigma)=c+\chi_{\rm out}-H(p).
\end{aligned}
\tag{11}
\]

To prove the assertion about \(c\), the isometry \(\psi\mapsto(\chi_j\psi)_j\) preserves entropy, and deleting its off-diagonal outcome blocks increases entropy by \(c\). Copying the finite outcome to an environment bounds that increase by \(H(p)\). The bounds for \(\chi_{\rm out}\) are the usual entropy inequalities for a finite mixture. All branch entropies are finite: their finite kinetic expectations and a confining oscillator comparison give an entropy upper bound. The same holds for the output. Indeed, the ambient estimate \(H_{n,m}\ge T_n+V_n+M_n/2-C_m(n^2-1)\) controls its separate positive form terms by its finite mean energy.

For any invariant state with charge probabilities \(p_\lambda\), the retained quantity is
\(R_{\rm sec}=\sum_\lambda p_\lambda D(\sigma_\lambda\Vert\Gamma_\lambda)\),
where \(\Gamma_\lambda\) is the original rank-\(n\) Gibbs state on its multiplicity space. Equal charge probabilities cancel every carrier and partition-function term in the difference. Their absolute integrability is already known for the input and is unchanged for the output, so the finite energy and entropy just proved also give \(R_{\rm sec}(\sigma')<\infty\). Equations (10)–(11) give the exact identity

\[
\boxed{\quad
R_{\rm sec}(\sigma)
=R_{\rm sec}(\sigma')
+\beta{\cal W}_{K,\epsilon}(\sigma)-\beta e_{\rm IMS}
+c+\chi_{\rm out}-H(p).
\quad}
\tag{12}
\]

In particular, at \(\epsilon=n^{-1}\),

\[
R_{\rm sec}(\sigma)\ge
\beta{\cal W}_{K,n^{-1}}(\sigma)-\beta C_K-45\log n-C_K.
\tag{13}
\]

This is an actual-input lower bound, not a statement about a reference Gaussian or a charge tail. It remains valid when the unconditioned virial residual vanishes but the conditional residuals in (9) do not.

### Retained rank defect

Let \({\cal K}_{N,n}\) be exactly the combined defect in equation (27) of the entropy-gap source, and let \(d_n=n^2-1\). Define \({\cal K}^{\rm adapt}_{N,n}\) by replacing its single term \(R_{\rm sec}(\sigma)\) with
\(R_{\rm sec}(\sigma')+\beta{\cal W}_{K,n^{-1}}(\sigma)\), leaving every other quantity evaluated at the original actual Gibbs input and corner. Then

\[
\begin{aligned}
{\cal K}_{N,n}
&={\cal K}^{\rm adapt}_{N,n}
+\frac{\beta e_{\rm IMS}+H(p)-c-\chi_{\rm out}}{d_n},\\
\sup_{N\ge n}\left|{\cal K}_{N,n}-{\cal K}^{\rm adapt}_{N,n}\right|
&\le\frac{\beta C_K+45\log n+C_K}{d_n}.
\end{aligned}
\tag{14}
\]

The equality prevents double counting: the work is extracted from the old relative entropy, and the new residual relative entropy must still be retained or bounded below by zero. The original interaction expectation is not simultaneously replaced by the output expectation. What remains to be proved is a uniform upper bound on the resulting combined expression, including the actual work and the new residual. Equations (9) and (13) provide a computable new certificate, but do not assert that it compensates the full leading defect.

The [boundary-preserving extension](overlap-carrier-compensation.md#boundary-preserving-corner-map) applies this same channel to the actual corner together with its correlated complement. It preserves the conditional boundary reference and extracts the full work with coefficient one from the weighted sector and joint relative entropies. That output has embedded corner-singlet support; it is not used as a full rank-\(N\) physical Gibbs trial state.

## Dirichlet coupling cell

A separate consequence of the same partition controls a genuine Gibbs variational minimizer. Fix the exact radial core
\[
{\cal B}_{r,K}=\{X:\operatorname{tr}Q(X)<K\}
\]
and, on its full-singlet Dirichlet form domain, consider

\[
H^{\rm c}_{r}(v,\xi,u)
=T_r+M_r+vV_r+\xi F_r+uW_r,\qquad
f^{\rm c}_r(v,\xi,u)=
\log\operatorname{Tr}_{s,{\cal B}_{r,K}}
e^{-\beta H^{\rm c}_r(v,\xi,u)} .
\tag{15}
\]

For this bounded domain the real coefficients may have either sign: the multiplication potentials are bounded at each fixed rank, so the lower-bounded Friedrichs form and its finite heat trace exist. Choose the Gram partition on \(\operatorname{tr}Q\le K\), without an exterior branch, and retain the open cells
\({\cal O}_j={\cal B}_{r,K}\cap\{\|Q-Z_j\|_{\mathrm F}<2\epsilon\}\).
The cutoff support has radius at most \(3\epsilon/2\), strictly inside its cell. Empty cells are discarded.

Define the comparison form on this same cell by

\[
\begin{aligned}
\widetilde H_j
&=T_r+(v-b_ru)V_r+\xi F_r
+\frac r2\sum_{I,J}({\mathsf M}_j)_{IJ}
  \operatorname{Tr}(X_I X_J)-u a_r r^2w(Z_j),\\
{\mathsf M}_j&=m^2I_9+2u a_r B_{Z_j},\\
H^{\rm c}_r(v,\xi,u)-\widetilde H_j
&=u a_r r^2w(Q-Z_j),\qquad
|H^{\rm c}_r-\widetilde H_j|\le {\cal E}_{\rm fr}
:=16|u|a_r r^2\epsilon^2 .
\end{aligned}
\tag{16}
\]

The last estimate is a bounded multiplication-form comparison on \({\cal O}_j\). The scalar term is part of the exact expansion, not a subtraction from the physical Hamiltonian. A nonnegative quartic coefficient is obtained precisely when \(v-b_ru\ge0\); no such sign is silently assumed for an arbitrary forward-flow parameter. In the inverse region \(u\le0,v\ge0\) this coefficient is automatically nonnegative. Moreover, because \(\|B_{Z_j}\|\le K\),

\[
u\ge0\Longrightarrow{\mathsf M}_j\ge m^2I,\qquad
u<0,\quad 2|u|a_rK\le m^2/2
\Longrightarrow{\mathsf M}_j\ge(m^2/2)I .
\tag{17}
\]

When this sufficient mass condition fails, the bounded cell still defines a legitimate comparison. If the shifted mass has a negative eigenvalue, one cannot discard the cell and invoke a confining oscillator comparison: a negative quadratic direction admits a commuting escape with zero quartic potential. The cell theorem never needs that enlargement.

Write \(\widetilde Z_j=\operatorname{Tr}_{s,{\cal O}_j}e^{-\beta\widetilde H_j}\) and let
\({\cal I}_{\rm c}\le C_{45}K/(r^2\epsilon^2)\)
be the core IMS bound. Domain monotonicity, the isometry into the direct sum of cells, and the min–max principle give

\[
\boxed{\quad
\max_j\log\widetilde Z_j-\beta{\cal E}_{\rm fr}
\le f^{\rm c}_r
\le \max_j\log\widetilde Z_j+\log J
+\beta({\cal I}_{\rm c}+{\cal E}_{\rm fr}) .
\quad}
\tag{18}
\]

Indeed, each cell embeds in the core, while the IMS isometry compares the core operator with the direct sum of its cell restrictions minus \({\cal I}_{\rm c}\). Replacing each restricted potential by (16) costs at most \({\cal E}_{\rm fr}\). This argument uses arbitrary open Dirichlet form domains; no regular level-set or Gram-rank assumption is present.

At \(\epsilon=r^{-1}\), the normalized error in this finite-parameter maximum is
\(O_{\beta,K,u}((1+\log r)/r^2)\).
The mass matrices, signed \(\xi F_r\), and the cells themselves remain in every trace. A formal unconstrained saddle over \(Z\) is not substituted.

## Entropic cell identity

Let \(\rho\) be any finite-energy density matrix on the core, and use the core partition to define \(p_j,\rho_j\). Put
\[
\widetilde\gamma_j=\widetilde Z_j^{-1}e^{-\beta\widetilde H_j},
\qquad
\widetilde q_j=\frac{\widetilde Z_j}{\sum_i\widetilde Z_i},
\qquad
{\cal F}_\beta(\rho)=S(\rho)-\beta\operatorname{Tr}\rho H^{\rm c}_r .
\]
Let \(c\) be its outcome coherence as in (11), and let
\(\overline{\cal R}=\sum_jp_j\operatorname{Tr}\rho_j
(H^{\rm c}_r-\widetilde H_j)\).
Expanding every finite Gibbs relative entropy and using the exact IMS identity yields

\[
\boxed{\quad
D(p\Vert\widetilde q)
+\sum_jp_jD(\rho_j\Vert\widetilde\gamma_j)+c
=\log\sum_j\widetilde Z_j-{\cal F}_\beta(\rho)
+\beta e_{\rm IMS}-\beta\overline{\cal R}.
\quad}
\tag{19}
\]

For the actual core Gibbs state \(\gamma^{\rm c}\), the variational value is \(f^{\rm c}_r\). The lower half of (18) therefore gives

\[
0\le D(p\Vert\widetilde q)
+\sum_jp_jD(\rho_j\Vert\widetilde\gamma_j)+c
\le \log J+\beta({\cal I}_{\rm c}+2{\cal E}_{\rm fr})
\quad(\rho=\gamma^{\rm c}).
\tag{20}
\]

For a different core input, the right side increases by exactly its variational deficit
\(D(\rho\Vert\gamma^{\rm c})=f^{\rm c}_r-{\cal F}_\beta(\rho)\).
Thus one may insert a radially preprocessed original Gibbs state only while retaining that deficit. It is not silently identified with the core Gibbs state. The actual corner construction (7)–(14) needs no such preprocessing.

Equation (20) proves averaged relative-entropy closeness to the explicit cell Gibbs minimizers at \(O(\log r)\) cost. It does not assert that the Gram matrix concentrates at one center, that the cell boundaries disappear, or that two different ranks have the same dominant cell.

## Backward comparison on the core

The distinction from the earlier [unstable reverse interpolation](gibbs-corner-interpolation.md) is explicit. Fix \(0<x<1\) and, only on the same bounded radial core, put

\[
\begin{aligned}
K_x&=(1-x)(W_r-V_r)+(\sqrt x-1)F_r,\\
H_t^{\rm c}&=H_{r,m}^{\rm c}+tK_x,\qquad
f_{\rm c}(t)=\log\operatorname{Tr}_{s,{\cal B}_{r,K}}e^{-\beta H_t^{\rm c}},
\qquad
\gamma_t^{\rm c}=e^{-\beta H_t^{\rm c}-f_{\rm c}(t)} .
\end{aligned}
\tag{21}
\]

Here \(K_x\) is bounded at each fixed rank because the coordinate domain is bounded. The negative-parameter heat trace therefore exists. For \(h>0\), the exact Gibbs logarithm identity has the useful sign

\[
\boxed{\quad
\beta\langle K_x\rangle_{\gamma_0^{\rm c}}
=\frac{f_{\rm c}(-h)-f_{\rm c}(0)
-D(\gamma_0^{\rm c}\Vert\gamma_{-h}^{\rm c})}{h}
\le\frac{f_{\rm c}(-h)-f_{\rm c}(0)}h .
\quad}
\tag{22}
\]

At \(t=-h\), its parameters are \(v=1+h(1-x)\), \(\xi=1+h(1-\sqrt x)\), \(u=-h(1-x)\). Thus every frozen cell has positive quartic coefficient. Since \(a_r\le9/5\) for \(r\ge3\), the uniform choice
\[
0<h\le\frac{m^2}{8K}
\]
also ensures a positive shifted mass matrix, by (17). The comparison keeps the full signed Yukawa coefficient and the exact cell domains.

Let \(F_*(-h)=\max_j\log\widetilde Z_j(-h)\). With \(\epsilon=r^{-1}\), (18) makes (22) the concrete upper estimate

\[
\beta\langle K_x\rangle_{\gamma_0^{\rm c}}
\le
\frac{F_*(-h)-f_{\rm c}(0)
-D(\gamma_0^{\rm c}\Vert\gamma_{-h}^{\rm c})}{h}
+O_{m,\beta,K,h}(\log r).
\tag{23}
\]

This does not create a negative-\(W\) Gibbs state on the full unbounded space. It replaces the formerly unavailable secant by preserved-domain, nonnegative-quartic cell traces. The remaining quantity is their actual finite-parameter pressure increment together with the displayed relative entropy; no sign for that increment has been proved.

## Actual Gibbs conditional virial bound

There is an unconditional full-Gibbs consequence of the same map. Apply it directly at rank \(r=N\) to the original, untruncated, full-singlet Gibbs state \(\rho_N\), using the finite partition (5), \(\epsilon=N^{-1}\), and the exterior identity branch. Every output branch is now a full rank-\(N\) singlet. Gibbs variational optimality, (10), and (11) imply

\[
0\le\beta{\cal W}_{K,N^{-1}}(\rho_N)
\le\beta e_{\rm IMS}+H(p)-c-\chi_{\rm out}
\le\beta C_K+45\log N+C_K .
\tag{24}
\]

This statement is about the actual full Gibbs input. No core Gibbs replacement or local equilibrium assumption is used. In particular, the optimized work of its active conditional branches is subplanar, although an individual conditional branch need not obey a virial identity.

For active branches put \(D_j=\max\{L_j,2|g_j|\}\), with \(L_j,g_j\) from (9). At fixed \(m>0\), uniformly for \(\beta\) in a compact positive interval, the established actual Gibbs bounds give

\[
\begin{aligned}
\sum_{j=1}^Jp_jD_j
&\le100(\langle T_N\rangle+e_{\rm IMS})
+35\langle V_N\rangle+6\langle M_N\rangle
+2\langle|F_N|\rangle\\
&\le C_{m,I,K}N^2.
\end{aligned}
\tag{25}
\]

Indeed \(D_j\le L_j+2|g_j|\), and
\(|g_j|\le2T_j+2M_j+4V_j+\langle|F_N|\rangle_j\).
The multiplication expectations sum exactly, while the kinetic expectations sum to \(\langle T_N\rangle+e_{\rm IMS}\). Omitting the exterior branch only lowers the sums of these positive terms.

Cauchy–Schwarz, (9), and (24) now prove the weighted interior estimate

\[
\boxed{\quad
\sum_{j=1}^Jp_j|g_j|
\le
\left(2{\cal W}_{K,N^{-1}}(\rho_N)
\sum_{j=1}^Jp_jD_j\right)^{1/2}
\le C_{m,I,K}N\sqrt{1+\log N}.
\quad}
\tag{26}
\]

Thus the averaged absolute conditional virial defect, divided by \(N^2\), tends to zero at Gram mesh \(N^{-1}\). The bound is not conditional on a Gram outcome of tiny probability, and it does not assert a bound for the excluded exterior branch. It holds for every fixed \(K\) without a concentration hypothesis. Applying a corner-local operation to a larger-rank state would not in general preserve its full Gauss constraint, so this Gibbs-passivity argument does not automatically extend (26) to the actual lower-rank corner.

## Remaining estimate

There are now two precise actual-state questions. In the corner comparison one needs the conditional work from (8)–(10), together with the new residual relative entropy and the original overlap/interaction terms, to control \({\cal K}^{\rm adapt}_{N,n}\) uniformly in all \(N\ge n\). In the core comparison one needs the retained cell pressure increments in (23), or a direct comparison of their variational minimizers across ranks. The logarithmic localization and entropy allowances are already subplanar.

The full-Gibbs estimate (26) is a positive equilibrium result for the original system. Transferring comparable conditional control to its rank corners, with the required entropy and gauge cost, remains open. The radial-core theorem identifies the physical full pressure and energy sequences with those of a sufficiently large fixed core at each fixed positive mass and compact temperature interval. Its core size depends on that mass and interval. Neither the present cell theorem nor the adaptive corner map supplies full pressure uniqueness, differentiability at every required temperature, thermal mass removal, or the target low-temperature coefficient.
