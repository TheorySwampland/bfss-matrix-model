# Fixed-rank charge regularity reduction

Date: 2026-10-20. Batch: 065. Status: the actual Hamiltonian relative-current condition reduces to relative regularity of the filtered charge remainder. The actual separated model-energy insertion is also proved with complete terminal children and unrestricted spectator factors. These statements do not supply the remaining physical generator transport on primitive current images. The unit [ENTRY](../ENTRY.md) was read in full. The new deductions await independent review.

The inputs are the [homogeneous first current](fixed-rank-homogeneous-first-current.md), its [self-adjoint generator](fixed-rank-recursive-homogeneous-generator.md), and the actual ordinary source and known-section comparison in [signed cutoff transport](fixed-rank-signed-cutoff-transport.md). The separated functional-calculus argument extends [homogeneous model-energy insertion](homogeneous-model-energy-insertion.md); the charge-pair conversion in that older note is not needed for the reduction here.

## Charge remainder

Fix a finite rank, suppress its index, and work on the actual ground complement

$$
P\mathcal H,\qquad
P=1-\Pi_0(H),\qquad H=Q^2,\qquad \Sigma=H^{1/2}.
\tag{1}
$$

No positive spectral subspace is removed. Let \(C=P\mathcal A_{\rm raw}P\) denote the raw symmetric generator on its proved weighted domain, and let

$$
A=\overline{F(H)CF(H)},\qquad
\mathfrak r=i[Q,C]-Q=QRQ,\qquad R=R^*\in\mathcal B.
\tag{2}
$$

The commutator defining \(\mathfrak r\) is first a charge form. Its last expression is its bounded homogeneous representation, not an assertion that the unfiltered operator \(QRQ\) is bounded on the physical Hilbert space. The established filtered identities are

$$
i[Q,A]=F(H)(Q+QRQ)F(H),
\qquad
B=i[H,A]=F(H)(2H+Q\mathfrak r+\mathfrak r Q)F(H).
\tag{3}
$$

The group \(U_t=e^{itA}\) is locally bounded on the homogeneous energy space \(\mathcal E\), whose norm is \(\|\Sigma u\|\), and on its dual. For an energy form write

$$
\|T\|_{\rm rel}=\|\Sigma^{-1}T\Sigma^{-1}\|.
\tag{4}
$$

All inverses below refer to the bounded extensions established by their displayed estimates.

## Spectral multiplier orbit

Every smooth compact charge multiplier \(m(Q)\) has a Lipschitz orbit on both homogeneous spaces:

$$
\boxed{
\|\Sigma^{\pm1}(U_tm(Q)U_{-t}-m(Q))\Sigma^{\mp1}\|
\le C_m|t|,\qquad |t|\le1.
}
\tag{5}
$$

This is stronger than its ordinary bounded commutator. Here is the homogeneous verification from the actual first current. Put \(R_z=(Q-z)^{-1}\) and \(J=\operatorname{sgn}(Q)\) on \(P\mathcal H\). The resolvent commutator follows from \(Q\in C^1(A)\). Up to its fixed factor \(i\), its two weighted representatives are sums of

$$
\begin{aligned}
\Sigma R_zFQFR_z\Sigma^{-1}
&=R_zFQFR_z,\\
\Sigma R_zFQRQFR_z\Sigma^{-1}
&=(\Sigma QFR_z)R(JFR_z),\\
\Sigma^{-1}R_zFQRQFR_z\Sigma
&=(JFR_z)R(Q\Sigma FR_z).
\end{aligned}
\tag{6}
$$

The linear term has the same expression in the other weighting. Every displayed factor is bounded, with a bound polynomial in \(|\operatorname{Im}z|^{-1}\), because \(F(Q^2)\) has fixed compact charge support. No inverse charge remains in (6). Testing first with lower spectral regularization and then taking its bounded extension makes this calculation legitimate at zero.

Integrating (6) against an almost-analytic extension of \(m\) proves
\(\Sigma^{\pm1}[A,m(Q)]\Sigma^{\mp1}\in\mathcal B\).
The weak commutator identity on the existing physical core, followed by the homogeneous group bound, gives Duhamel's formula on \(\mathcal E\) and \(\mathcal E^*\). This proves (5). It uses only the first current; a second current is not assumed.

The principal filtered energy form also has a relative Lipschitz orbit. For a real smooth compact energy function \(g\),

$$
\|U_t(2Hg(H)^2)U_{-t}-2Hg(H)^2\|_{\rm rel}
\le C_g|t|.
\tag{7}
$$

Indeed the form commutator is the sum of \(2[ A,H]g^2\) and \(2H[A,g^2]\). The first is relatively bounded by the established global energy bound for \(B\). The second has relative representative \(2\Sigma[A,g^2]\Sigma^{-1}\), bounded by (5).

## Hamiltonian reduction

Choose \(\chi\) in the positive-current interval, set \(g=\chi F\), and define

$$
\mathfrak r_g=g(H)\mathfrak r g(H),\qquad
N=\chi(H)B\chi(H).
\tag{8}
$$

The operator \(\mathfrak r_g=(Qg)R(Qg)\) is bounded on the physical Hilbert space and is an energy form. Choose a smooth compact function \(\vartheta\) equal to one on \(\operatorname{supp}g\), and put \(q_1=Q\vartheta(H)\). There is the exact identity

$$
\boxed{
N=2Hg(H)^2+q_1\mathfrak r_g+\mathfrak r_gq_1.
}
\tag{9}
$$

Only the commutation of \(Q\) with its spectral factors is used. In particular, no model extraction is commuted with a spectral function.

Suppose

$$
\|U_t\mathfrak r_gU_{-t}-\mathfrak r_g\|_{\rm rel}
\le\omega_g(|t|).
\tag{10}
$$

The operator \(q_1\) is bounded on \(\mathcal E\) and \(\mathcal E^*\), and (5) supplies its Lipschitz orbit on both spaces. Expand the orbit of the two products in (9), respecting their form endpoints. Equations (5), (7), and the local group bounds give

$$
\boxed{
\|U_tNU_{-t}-N\|_{\rm rel}
\le C\bigl(|t|+\omega_g(|t|)\bigr).
}
\tag{11}
$$

Thus a relative Dini or positive Hölder modulus for the filtered charge remainder suffices for the Hamiltonian condition. There is no need to replace each extracted charge pair by a child Hamiltonian current. In particular, the angular terms created by that separate charge-pair conversion do not enter this proof.

This observation does not remove the actual generator-transport problem. It changes the object that must be transported to the charge primitive, which already has an exact finite recursion before any model-energy insertion.

## Separated model-energy insertion

Let \(L=J^*\tau\) be any actual padded extraction at the chosen rank. Its complete model charge and Hamiltonian are

$$
S=\sum_{G\in\mathcal P}Q_G+q_C,\qquad K=S^2,
\qquad \mathcal G=D(S),\quad
\|w\|_{\mathcal G}^2=\|w\|^2+\|Sw\|^2.
\tag{12}
$$

All child Hilbert spaces and charges are complete. Write \(r=|C|\), whose positive onset is fixed. Let \(g_0\) be smooth with nonnegative spectral support in \([0,a]\), and let \(f_0\in C_c^\infty(\mathbb R)\) equal one on \([0,b]\), where \(b>a\). For an exterior cutoff \(\chi_R(r)\), equal to zero below \(R\) and one above \(2R\), the actual bounded extensions satisfy

$$
\boxed{
\begin{aligned}
\|(1-f_0(K))Lg_0(H)P\Sigma^{-1}\|_{\mathcal H\to\mathcal G}
&\le C,\\
\|\chi_R(1-f_0(K))Lg_0(H)P\Sigma^{-1}\|_{\mathcal H\to\mathcal G}
&\le CR^{-1}.
\end{aligned}
}
\tag{13}
$$

The constants depend on the fixed separation \(b-a\). They are not claimed uniform as that separation closes.

The same statement holds after tensoring the entire node with any complete nonnegative spectator Hamiltonian \(H_{\rm sp}\), replacing \(H,K\) by \(H+H_{\rm sp},K+H_{\rm sp}\), and keeping the node ground projection \(P\). The inverse energy root and the input energy norm then use the total energy. No spectator coordinate, angular, or energy cutoff is imposed.

## Actual Hamiltonian defect

On the compact physical core set

$$
D=SL-LQ,\qquad
\mathcal D=KL-LH=SD+DQ.
\tag{14}
$$

The useful extension, including its exterior rate, is

$$
\|\mathcal Dv\|_{\mathcal G^*}
+\sup_{R\ge R_0}R\|\chi_R\mathcal Dv\|_{\mathcal G^*}
\le C\bigl(\|Qv\|+\|Hv\|\bigr),
\qquad v\in P D(H).
\tag{15}
$$

The source is supported on the actual extraction cone. Its differential expression does not create support outside that cone.

The bulk and symbol-error pieces of \(D\) have the homogeneous \(r^{-3/2}\) gain. Move \(S\) to the \(\mathcal G\) test vector in \(SD\), retaining the \(O(R^{-1})\) cutoff commutator; apply the same estimate to \(Qv\) in \(DQ\). These pieces satisfy (15) with the stronger rate \(R^{-3/2}\).

For an ordinary retained shape source, the signed-transport calculation gives

$$
D_{\rm ord}v=M L_+v+e v,\qquad
M=[S,\theta],\qquad
\|e v\|_{r\asymp R}\le CR^{-3/2}\mathfrak a_R(v).
\tag{16}
$$

Here \(\sum_R\mathfrak a_R(v)^2\le C\|Qv\|^2\); the enlarged extraction \(L_+\) remains the actual one. The exact anticommutator identity gives

$$
SM L_+v+M L_+Qv
=[K,\theta]L_+v-M(SL_+-L_+Q)v.
\tag{17}
$$

The last term has the required rate because \(M=O(R^{-1})\) and the unweighted homogeneous extraction defect is bounded by \(C\|Qv\|\).

For the first term, use the finite common-fine cover on the annulus. On each patch the actual row comparison is

$$
L_+v=T f_F+d_R,\qquad
\|d_R\|\le CR^{-1/2}\mathfrak a_R(v),
\qquad
\|S_Ff_F\|+R^{-1}\|f_F\|\le C\mathfrak a_R(v).
\tag{18}
$$

The exact common-base derivative of \(\theta\) contains only fine-center directions. The known-section Hamiltonian-symbol estimate, proved with complete terminal children in signed cutoff transport, therefore yields

$$
\|[K,\theta]T f_F\|\le CR^{-1}\mathfrak a_R(v).
\tag{19}
$$

For the mismatch, transfer the first-order operator
\([K,\theta]=-\nabla\theta\cdot\nabla-\frac12\Delta\theta\)
to the test vector. Its coefficients have sizes \(R^{-1}\) and \(R^{-2}\). On the actual support all active node coordinates are bounded by \(CR\). Nonnegativity of the quartic potential and the \(O(R)\) Yukawa bound give the localized kinetic estimate

$$
\|\nabla(\zeta_Rw)\|
\le C\bigl(\|\widetilde\zeta_RSw\|
+R^{1/2}\|\widetilde\zeta_Rw\|\bigr).
\tag{20}
$$

Hence

$$
|\langle w,[K,\theta]d_R\rangle|
\le CR^{-1}\mathfrak a_R(v)
\bigl(\|\widetilde\zeta_RSw\|+\|\widetilde\zeta_Rw\|\bigr).
\tag{21}
$$

No derivative of \(d_R\) is estimated. Bounded annular overlap and Cauchy--Schwarz sum (19)--(21). Fixed radial collars are compact and are controlled by Hardy and local charge regularity. Outer-only angular subdivisions satisfy the simpler free-center estimate directly. This proves (15).

For complete spectator factors, localize only the displayed node coordinates. The spectator energy is nonnegative and commutes with the localization, so it can be retained on the left of the kinetic estimate rather than estimated by an ordinary spectator gradient. The actual node charge norm is bounded by the total product energy norm. Thus (15) remains valid on the tensor core, with constants independent of the spectator spectral parameter. Closure gives its stated unrestricted realization.

## Separated series

Put

$$
b_j(k)=(1-f_0(k))k^{-j-1},\qquad j\ge0.
\tag{22}
$$

The gap below the support of \(1-f_0\) makes these smooth multipliers. On initially regularized sources the finite geometric sum telescopes. Its limit is the absolutely convergent series

$$
(1-f_0(K))Lg_0(H)P\Sigma^{-1}
=\sum_{j=0}^{\infty}
b_j(K)\mathcal D H^jg_0(H)P\Sigma^{-1}.
\tag{23}
$$

Indeed
\(\|b_j(K)\|_{\mathcal G^*\to\mathcal G}\le Cb^{-j}\),
whereas (15) on the displayed source has bound \(Ca^j(1+\sqrt a)\).
The ratio \(a/b<1\) proves norm convergence in \(\mathcal H\to\mathcal G\). The telescoping remainder contains \(LH^{j+1}g_0(H)P\Sigma^{-1}\), whose inverse power is canceled by the positive power of \(H\). This also identifies the bounded extension in (23), without assigning a global norm to \(g_0(H)P\Sigma^{-1}\).

For separated supports at distance \(d\), the first-order charge propagation argument gives

$$
\|\eta_Eb_j(K)\eta_G\|_{\mathcal G^*\to\mathcal G}
\le C_N(1+j)^{N'}b^{-j}(1+d)^{-N}.
\tag{24}
$$

One obtains the two graph derivatives by applying the Fourier representation to \(b_j(S^2)\) and its first two charge powers. The constant high-frequency part in the endpoint \(j=0\) is supported at propagation time zero and vanishes between the separated supports. The remaining Fourier tails have the displayed bounds.

Split the source \(\mathcal D\) at radius \(R/2\). Its exterior part contributes \(R^{-1}\) by (15). Its interior part is separated from the exterior output and is controlled by (24). Summing
\((1+j)^{N'}(a/b)^j\)
proves (13), including the graph cutoff commutator.

In the spectator spectral representation the functions are shifted by the nonnegative parameter \(\lambda\). Their only nonzero input range has \(\lambda\le a\); the same separation and estimates are uniform there. Any fixed finite number of \(\lambda\)-derivatives changes only polynomial factors in \(j\) and the fixed constants. This is a tensor statement with spectator identities retained, not a compactness statement about the full product.

## Current image criterion

The required physical transport can be stated on current images without a global intertwiner theorem. Let \(T\) be a bounded physical identification from an exact complete model, let \(\sigma=K^{1/2}\), and assume

$$
\|\Sigma^{-1}T\sigma\|
=\|\sigma T^*\Sigma^{-1}\|\le C_T.
\tag{25}
$$

Let \(a\) be the model's self-adjoint filtered generator, with its filter equal to one on the support of the current filter. Let \(C_L=C_L^*\) be a model current approximant, and suppose its product theorem gives
\(\|\sigma^{-1}[a,C_L]\sigma^{-1}\|\le CL^M\).
The sufficient physical comparison is only

$$
\boxed{
\|\Sigma^{-1}(AT-Ta)C_L\sigma^{-1}\|\le CL^M .
}
\tag{26}
$$

Equation (26) is a bounded extension of the difference on the joint weighted core. It need not imply that either unbounded summand separately has a globally defined bounded composition on every model source. Likewise it does not imply a bound for \(\Sigma^{-1}(AT-Ta)\sigma\) on arbitrary complete model vectors.

On that joint core, write \(D=AT-Ta\). The exact commutator identity is

$$
[A,TC_LT^*]
=DC_LT^*+T[a,C_L]T^*-TC_LD^*.
\tag{27}
$$

Equations (25)--(26) and the model bound control all three terms in the relative norm. The first is the product of
\(\Sigma^{-1}DC_L\sigma^{-1}\)
and
\(\sigma T^*\Sigma^{-1}\);
the last is its adjoint, and the middle uses (25) twice. Thus the actual lift has a polynomial relative commutator bound.

For the application \(T\) has fixed physical spectral factors on its endpoints. The lift and its commutator form consequently have a common fixed upper physical energy band: \(A=F(H)CF(H)\) annihilates the complementary upper spectral subspace. On that band a relative form bound is also an ordinary bounded form bound. The weak commutator criterion on the established physical core therefore supplies the ordinary \(C^1(A)\) realization; the homogeneous group bounds then justify integrating (27) in the relative form norm. This argument does not assume global domain inclusion for the unbounded summands in (26).

If, in addition, \(V\) has approximants \(TC_LT^*\) with
\(\|V-TC_LT^*\|_{\rm rel}\le CL^{-\alpha}\),
then

$$
\|U_tVU_{-t}-V\|_{\rm rel}
\le C\bigl(L^{-\alpha}+|t|L^M\bigr)
\le C|t|^{\alpha/(M+\alpha)}.
\tag{28}
$$

This criterion isolates exactly the operator estimate needed from the physical stopped-tree geometry. Complete spectator identities are compatible with every step; no compactness of \(T\), \(C_L\), or the parent lift is required.

## Application boundary

Equations (5)--(11) remove the need for Hamiltonian charge-pair conversion. Equations (13)--(24) justify separated model-energy insertions in that charge-only route. Their tail is in the internal node radius; after lifting to ancestors it must remain a node-local error tensored with the corresponding spectator factors.

A relative power-tail approximation by primitive internal charge kernels and the actual image bound (26) imply a positive relative Hölder modulus for \(\mathfrak r_g\). The [relative zero criterion](relative-mourre-zero-criterion.md), together with the already proved mixed source and compact zero Green bounds, then gives the critical zero-uniform weighted resolvent estimate. Neither an ordinary bounded transport estimate nor exact product regularity alone supplies (26). No zero-uniform LAP or positive inherited-threshold theorem is concluded from this note by itself.
