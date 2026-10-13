# Forest conjugate form

## Result

A bounded-energy center escape observable can be lifted through the actual forest contraction to the ordinary physical charge form. For the actual eigenmultiplet, the resulting comparison uses the extraction error only on that multiplet. It does not require applying the error to the growing observable, differentiating the source, or inverting a Gram operator. The five-halves source gives a uniform small error for observables growing quadratically in the total radius.

There is also a useful energy reduction: the part of the actual coefficient outside a fixed bounded canonical-energy interval has one full radius weight in both norm and canonical charge form. Removing that part therefore preserves the desired first-moment and radius-weighted center-kinetic questions, up to a quantitatively controlled finite error.

The comparison is with the **corrected** coefficient form. Splitting it into its canonical part and its retained correction leaves an explicit symmetric correction form. The critical bound on the correction does not by itself control this form as the observable truncation is removed. Exact scalar-frame covariance cancels the geometric connection when the observables match under that covariance; an arbitrary terminal-diagonal center observable is not automatically covariant across distinct physical products. This note identifies the remaining term rather than assuming its cancellation.

Use the complete map and actual equation from [Recursive eigenstate source](recursive-eigenstate-source.md):

$$
F=\mathfrak F,\qquad S=F^*,\qquad
D_\alpha=T_\alpha+B_\alpha,
\qquad
E_\alpha=D_\alpha F-FQ_\alpha,
\tag{1}
$$

where $T_\alpha$ are canonical product charges, $T_\alpha^2=H_{\rm can}$, and $D_\alpha$ are self-adjoint on their ordinary common form domain. The physical and coefficient weights are $\Omega$ and $\omega$, both bounded below by $R_0\ge1$. For a parent multiplet with $0<\varepsilon\le E_*$, put $q=\sqrt\varepsilon$ and

$$
\begin{aligned}
Q_\alpha\Psi&=q\Psi\Gamma_\alpha,
&\eta&=F\Psi,
&D_\alpha\eta&=q\eta\Gamma_\alpha+s_\alpha,\\
S_*&=\|\omega^{5/2}s_\alpha\|_{\rm rms},
&\Delta&=I-F^*F,
&\|\Omega^{3/2}\Delta\Psi\|&<\infty.
\end{aligned}
\tag{2}
$$

All right matrices are constant Hermitian involutions and all maps act identically on multiplet components. At the established frame scale, $S_*\le C_N(1+\sqrt{E_*})\|\Psi\|$. For each fixed $p\ge0$, retain the actual operator bound

$$
\max_\alpha\|\omega^{p+1}B_\alpha\omega^{-p}\|
\le L_{N,p}.
\tag{3}
$$

All canonical spectator blocks, stopped physical cores, and physical Gram defects remain present. Written 2026-10-12, eighteenth batch.

## Exact physical lift

Let $A=A^*$ be a bounded coefficient operator such that $A$ maps the coefficient Hilbert space into the ordinary canonical form domain and each $D_\alpha A$ is bounded. Define the physical observable

$$
Z=F^*AF.
\tag{4}
$$

It is bounded and self-adjoint. All-form synthesis places $Z\mathcal H_{\rm phys}$ in the physical charge domain, with every $Q_\alpha Z$ bounded. Thus the physical Hamiltonian commutator is well defined as a quadratic form on the ordinary physical form domain, even though $Z\Psi$ is not asserted to belong to $D(H_N)$.

For a common charge family $L_\alpha$, define its real commutator form by

$$
\mathfrak m_L(v;A)
=i\left(q_L(v,Av)-q_L(Av,v)\right),
\qquad
q_L(v,w)=\frac1{16}\sum_\alpha
\langle L_\alpha v,L_\alpha w\rangle.
\tag{5}
$$

The inner product is linear in its second entry. Introduce the strong synthesis error $\mathcal S_\alpha=Q_\alpha F^*-F^*D_\alpha$. Its pairing with physical and coefficient form vectors obeys

$$
\langle u,\mathcal S_\alpha v\rangle
=-\langle E_\alpha u,v\rangle.
\tag{6}
$$

This is the adjoint relation on the actual form domains, not an assertion that $E_\alpha^*$ is an everywhere defined Hilbert-space operator. For physical form vectors $u,v$, direct substitution gives the bilinear identity

$$
\begin{aligned}
q_N(u,Zv)
=q_D(Fu,AFv)
&-\frac1{16}\sum_\alpha
\langle E_\alpha u,D_\alpha AFv\rangle\\
&+\frac1{16}\sum_\alpha
\langle Q_\alpha u,\mathcal S_\alpha AFv\rangle.
\end{aligned}
\tag{7}
$$

Every term is defined without requiring $Q_\alpha u$ to be a form vector. For the actual multiplet, however, $Q_\alpha\Psi=q\Psi\Gamma_\alpha$ is a form vector, so (6) applies to the last term and places the error on $\Psi$ itself. Since $Z$ is self-adjoint, the physical eigenstate equation gives $\mathfrak m_Q(\Psi;Z)=0$. Therefore

$$
\boxed{
\mathfrak m_D(\eta;A)
=2\operatorname{Im}\frac1{16}\sum_\alpha
\left[
\langle D_\alpha A\eta,s_\alpha\rangle
+q\langle A\eta,s_\alpha\Gamma_\alpha\rangle
\right].}
\tag{8}
$$

Consequently,

$$
|\mathfrak m_D(\eta;A)|
\le2S_*\left(
\|\omega^{-5/2}D_\alpha A\eta\|_{\rm rms}
+q\|\omega^{-5/2}A\eta\|\right).
\tag{9}
$$

No $E_\alpha(A\eta)$, $D_\alpha s_\alpha$, or second derivative of $\Psi$ occurs. In particular, it is unnecessary to expand $D_\alpha A\eta$ into a term $As_\alpha$ that may have an unjustified unbounded-observable domain. The energy regularization below controls $D_\alpha A$ directly.

At first charge order there is a corresponding simpler exact identity,

$$
\begin{aligned}
i\bigl(\langle Q_\alpha u,Zu\rangle
-\langle Zu,Q_\alpha u\rangle\bigr)
={}&i\bigl(\langle D_\alpha Fu,AFu\rangle
-\langle AFu,D_\alpha Fu\rangle\bigr)\\
&-i\bigl(\langle E_\alpha u,AFu\rangle
-\langle AFu,E_\alpha u\rangle\bigr).
\end{aligned}
\tag{10}
$$

It does not require $A$ to preserve the form domain if it is interpreted solely as the displayed pairings. The stronger hypothesis preceding (4) is what permits the Hamiltonian form identity (8).

## Weighted canonical calculus

The canonical charges have finite propagation in their physical product coordinates, with speed bounded by their Clifford symbol. The radius $\omega$ is a scalar Lipschitz function with $\omega\ge R_0$. Finite propagation, followed by a dyadic partition in $\omega$, gives for every fixed real $p$

$$
\|\omega^p e^{itT_\alpha}\omega^{-p}\|
\le C_p(1+|t|/R_0)^{|p|}.
\tag{11}
$$

For example, outside $\omega\le2|t|$, a propagated radius changes by at most a fixed multiplicative factor and only adjacent dyadic pieces interact. The remaining region has output radius $O(R_0+|t|)$, which gives the displayed power. Adjoints give negative $p$. This argument is uniform over the direct-sum product labels and uses no spectator kinetic estimate separately.

It follows that a smooth compact spectral function $f(H_{\rm can})=\varphi(T_\alpha)$, with $\varphi(t)=f(t^2)$, is bounded on every fixed polynomially weighted space. The same holds for $T_\alpha f(H_{\rm can})$. Here one integrates (11) against the rapidly decreasing Fourier transform of $\varphi$ or $t\varphi(t)$.

The off-shell symbols used below also have this property. If $f=1$ on $[0,E_*+1]$ and $0\le q\le\sqrt{E_*}$, then

$$
r_{q,\pm}(t)=\frac{1-f(t^2)}{t\mp q}
\tag{12}
$$

is smooth, with the quotient filled by zero near its apparent singularity. Subtracting $t/(1+t^2)$ leaves an integrable smooth function whose derivatives are integrable and decay at every required order. Its Fourier transform is bounded near zero and rapidly decreasing at infinity; the Fourier transform of the subtracted rational function is integrable with every polynomial weight. Thus (11) proves weighted boundedness of $r_{q,\pm}(T_\alpha)$, uniformly in the stated parent-energy interval. No child threshold is divided by.

## Bounded canonical energy

Fix a real $f\in C_c^\infty(\mathbb R)$, equal to one on $[0,E_*+1]$, and set

$$
\eta_{\rm lo}=f(H_{\rm can})\eta,
\qquad \eta_{\rm hi}=(1-f(H_{\rm can}))\eta,
\qquad g_\alpha=s_\alpha-B_\alpha\eta.
\tag{13}
$$

The actual equation becomes $T_\alpha\eta=q\eta\Gamma_\alpha+g_\alpha$, and (2)--(3) give

$$
\|\omega g_\alpha\|_{\rm rms}
\le R_0^{-3/2}S_*+L_{N,0}\|\eta\|
=:\mathcal G_*.
\tag{14}
$$

Diagonalize one constant right involution $\Gamma_\alpha$. On its two eigenspaces equation (12) gives $\eta_{\rm hi}=r_{q,\pm}(T_\alpha)g_\alpha$. Weighted calculus therefore bounds $\|\omega\eta_{\rm hi}\|$. To bound the canonical form, use all charge equations directly:

$$
T_\alpha\eta_{\rm hi}
=q\eta_{\rm hi}\Gamma_\alpha
+(1-f(H_{\rm can}))g_\alpha.
\tag{15}
$$

The commutator $[T_\alpha,\omega]$ is bounded. Bounded radial truncations and closedness now prove the actual graph conclusion

$$
\boxed{
\|\omega\eta_{\rm hi}\|
+q_{\rm can}[\omega\eta_{\rm hi}]^{1/2}
\le C_{E_*}\mathcal G_*.
}
\tag{16}
$$

One may use the root-mean-square source in (16): apply the first estimate to each charge direction and average. No derivative of $B_\alpha\eta$ is needed.

The canonical form is a nonnegative sum of physical child Hamiltonians and free-center kinetic energies. Denote all free-center derivatives on a component by $p_c$. Then (16) also gives

$$
\boxed{
\|\omega^{1/2}\eta_{\rm hi}\|^2
+\|\omega^{1/2}p_c\eta_{\rm hi}\|^2
\le C_{E_*}R_0^{-1}\mathcal G_*^2.
}
\tag{17}
$$

For the derivative use $\|p_c(\omega\eta_{\rm hi})\|\le\sqrt2\,q_{\rm can}[\omega\eta_{\rm hi}]^{1/2}$ and subtract the bounded derivative of $\omega$. Thus the desired first moment and weighted free-center kinetic norm are finite for $\eta$ exactly when they are finite for $\eta_{\rm lo}$. This is an actual-state conclusion from the sourced equation, rather than a support assertion about the spectral filter.

## Compressed bounded-energy correction

The entire corrected equation can also be restricted to bounded canonical energy while retaining its correction. Write $P_f=f(H_{\rm can})$, $v=P_f\eta$, and $B_{f,\alpha}=P_fB_\alpha P_f$. This is a bounded self-adjoint correction on the ordinary canonical domain. Exact substitution gives

$$
\boxed{
(T_\alpha+B_{f,\alpha})v
=qv\Gamma_\alpha+t_\alpha,
\qquad
t_\alpha=P_fs_\alpha-P_fB_\alpha(1-P_f^2)\eta.
}
\tag{17a}
$$

The second term is the contraction-defect feedback of the smooth energy cutoff. It is not omitted. The off-shell proof of (16) applies with $f^2$ in place of $f$, so $\|\omega(1-P_f^2)\eta\|\le C_f\mathcal G_*$. Weighted calculus for $P_f$, followed by (3) with $p=1$, consequently proves

$$
\boxed{
\|\omega^2t_\alpha\|_{\rm rms}
\le C_f\left(R_0^{-1/2}S_*+L_{N,1}\mathcal G_*\right).
}
\tag{17b}
$$

Both $v$ and the range of $B_f$ have bounded canonical spectral support. Equation (17b) supplies two source powers, not the original five halves. It is sufficient for a quadratically growing test whose charge image is controlled on that bounded-energy range. The retained $B_f$ commutator still requires its actual geometry; spectral compression does not make it vanish.

## Center escape regularization

On each terminal product choose a real smooth center vector field $a_R(c)$, with a common truncation parameter $R$, satisfying

$$
|a_R(c)|\le C\omega^2,
\qquad |\operatorname{div}_c a_R(c)|\le C\omega,
\tag{18}
$$

uniformly in $R$. For each fixed $R$, require $a_R$ and its first two derivatives to be bounded. The second derivative is needed only for the fixed-truncation bare form domain below, not for the uniform source bound. The usual truncation of a smooth degree-two Graf vector field, $a_R=a/(1+\langle c\rangle/R)^2$, with a harmless smoothing near the origin, has these properties. Put the observable equal to zero on components with no free center. No choice of a Graf field or positivity across different terminal products is asserted here.

Define the symmetric center expression and its bounded energy regularization by

$$
A_R^0=\tfrac12(a_R\cdot p_c+p_c\cdot a_R),
\qquad
A_R=f(H_{\rm can})A_R^0f(H_{\rm can}).
\tag{19}
$$

Since $p_cf(H_{\rm can})$ is bounded by the canonical tensor-sum energy, $A_R$ is bounded and self-adjoint for each fixed $R$. Its left filter puts its range in every canonical charge domain. Every $D_\alpha A_R$ is bounded at fixed $R$, since $B_\alpha$ is bounded. Thus (4)--(9) apply on the ordinary physical form domain.

There are bounds independent of the observable truncation:

$$
\begin{aligned}
\|\omega^{-5/2}A_R\|
+\|\omega^{-5/2}T_\alpha A_R\|
&\le C_{f,a}R_0^{-1/2},\\
\|\omega^{-5/2}D_\alpha A_R\|
&\le C_{f,a}(1+L_{N,5/2}/R_0)R_0^{-1/2}.
\end{aligned}
\tag{20}
$$

To prove the first line, commute the negative weight through the left smooth spectral filter using (11). The middle expression obeys

$$
\|\omega^{-5/2}A_R^0f(H_{\rm can})\|
\le C\left(R_0^{-1/2}\|p_cf(H_{\rm can})\|
+R_0^{-3/2}\|f(H_{\rm can})\|\right).
\tag{21}
$$

For the charge term replace the left filter by $T_\alpha f(H_{\rm can})$ and use the same weighted calculus. Finally, self-adjointness and (3) imply $\|\omega^{-5/2}B_\alpha\omega^{5/2}\|\le L_{N,5/2}/R_0$, proving the second line.

The lifted physical observable $Z_R=F^*A_RF$ therefore satisfies the exact identity (8) with the uniform estimate

$$
\boxed{
|\mathfrak m_D(\eta;A_R)|
\le C_{f,a}(1+\sqrt{E_*}+L_{N,5/2}/R_0)
R_0^{-1/2}S_*\|\Psi\|.
}
\tag{22}
$$

The physical eigenstate commutator is zero, and (22) is the error in transferring that zero to the corrected coefficient form. It tends to zero with the frame radius at fixed rank and parent-energy interval when the established uniform source constant is used. It is uniform in the separate observable truncation $R$.

Energy filtering preserves the canonical commutator exactly:

$$
\mathfrak m_T(\eta;A_R)
=\mathfrak m_T(\eta_{\rm lo};A_R^0).
\tag{23}
$$

This follows from commutation of $f(H_{\rm can})$ with every canonical charge. Thus a proved canonical Graf identity applies to the filtered coefficient without a spectral-filter commutator error. Equation (17) controls the omitted high-energy moment and center kinetic norm. Spatially localized child escape operators can be treated by the same lift when they satisfy the weighted middle-operator estimate in (21); their neck currents remain those of the chosen canonical observable.

## Retained correction form

The exact difference between the corrected and canonical forms is

$$
\begin{aligned}
\mathfrak b_R[\eta]
:={}&\mathfrak m_D(\eta;A_R)-\mathfrak m_T(\eta;A_R)\\
={}&-2\operatorname{Im}\frac1{16}\sum_\alpha
\bigl[
\langle T_\alpha\eta,B_\alpha A_R\eta\rangle
+\langle B_\alpha\eta,T_\alpha A_R\eta\rangle
+\langle B_\alpha\eta,B_\alpha A_R\eta\rangle
\bigr].
\end{aligned}
\tag{24}
$$

Every term is defined at fixed $R$ using only the ordinary form domain and boundedness of $B$. Combining (22)--(24) gives the concrete remaining identity

$$
\boxed{
\mathfrak m_T(\eta_{\rm lo};A_R^0)+\mathfrak b_R[\eta]
=\mathcal R_R,
\qquad
|\mathcal R_R|\le\text{the right side of (22)}.
}
\tag{25}
$$

This is the form suitable for a later physical current-matching argument. The term $\mathfrak b_R$ has not been bounded uniformly in $R$ by the critical norm (3). It must not be silently moved into $\mathcal R_R$.

The distinction is already visible for a scalar multiplication $B(x)=\sin x/\langle x\rangle$ on a one-dimensional exterior and a vector field $a(x)\sim x^2$. It obeys every scalar version of (3), yet the first-order commutator contains $a(x)B'(x)\sim x\cos x$. Translated smooth packets of bounded kinetic energy can have an unbounded expectation of this term. This example only demonstrates that a critical weighted norm is not a commutator estimate; it is not a model of the actual BFSS correction.

## Geometric cancellation and Gram

At a single scalar-frame stage let $V=(a_j)_j$ be the exact isometry, let $\mathcal Q=\operatorname{diag}(Q)$, and define

$$
L=\mathcal QV-VQ,
\qquad \mathcal C=LV^*+VL^*,
\qquad V^*V=I,
\qquad V^*L=0.
\tag{26}
$$

Then $(\mathcal Q-\mathcal C)V=VQ$. For a genuinely covariant observable $A^{\rm cov}=VA_{\rm phys}V^*$ on the reducing scalar range, the exact cancellation is

$$
[\mathcal Q-\mathcal C,iA^{\rm cov}]
=V[Q,iA_{\rm phys}]V^*.
\tag{27}
$$

This includes differentiation of the parameter-dependent frame. After the actual fast contraction $\mathcal A$, the accepted exact intertwiner is instead

$$
((T^{\rm new}+W-K)F-FQ)u
=\widetilde{\mathcal R}Vu+\mathcal A\mathcal C d,
\qquad d=(I-\mathcal A^*\mathcal A)Vu.
\tag{28}
$$

Thus the scalar differentiation terms cancel before any observable error estimate is taken. Their residual acts on the actual discarded vector. Its five-halves source bound is precisely the one used in (22), and no new derivative of $\mathcal C$ or of $d$ is introduced by the lifted test. At a recursive step the inherited correction contributes the exact additional error $-G_jB_j(I-G_j^*G_j)\eta_j$, already included in $s$.

Equation (28) does not imply that the separate form $\mathfrak b_R$ vanishes for a terminal-diagonal $A_R$. To use (27) for that claim, the actual observables on different terminal products must first be matched as covariant realizations of one physical observable, with the fast contraction errors retained. This is the geometric input still needed in a coupled near/far escape argument.

The physical Gram remains exact throughout. With $\mathcal G=FF^*$,

$$
FZ_R\Psi=\mathcal G A_R\eta,
\qquad
(I-\mathcal G)\eta=F\Delta\Psi,
\qquad
\|\Psi\|^2-\|\eta\|^2=\langle\Psi,\Delta\Psi\rangle.
\tag{29}
$$

The known three-halves defect controls the latter two expressions by weighted analysis contraction. It does not control $(I-\mathcal G)A_R\eta$: even $F=\operatorname{diag}(1,0)$, $\Psi=e_1$, and $A=\left(\begin{smallmatrix}0&1\\1&0\end{smallmatrix}\right)$ give $\Delta\Psi=0$ but $(I-FF^*)AF\Psi=e_2$. The proof of (8) never makes this replacement and hence requires no such estimate.

The new conclusions are the ordinary-domain physical lift, its explicit small actual-source remainder, and the controlled removal of high canonical energies. A positive coupled Graf form still requires the physical treatment of (24), including its neck matching and terminal-product covariance. No Mourre estimate or point-spectrum exclusion is claimed here.

The subsequent [radius-weighted escape theorem](stopped-weighted-escape.md) reduces the correction form in (25) to twice the original unfiltered actual charge current for $A_L^0=\{L\Omega/(L+\Omega),F_{\rm free}\}/2$, up to a uniform finite error. It proves the weighted canonical coercivity and actual weight-transport inputs, while retaining weighted stopped energy and the remaining full geometric escape requirement. Neither correction derivatives nor a physical first moment are assumed in this reduction.
