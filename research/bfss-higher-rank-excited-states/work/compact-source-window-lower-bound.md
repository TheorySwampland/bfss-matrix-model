# Compact source window lower bound

Date: 2026-10-16. Batch: 048. Status: the actual old odd-column background source has a positive, order-one amount of spectral mass in an explicitly prescribed fixed physical-energy window. A new compact comparison source evaluates a Gaussian average and a finite-height absorptive response from four normal integrals, without requiring convergence of the old column's fourth centered moment. The same Gaussian packet has an order-one contribution outside the completed high-child observation. These are spectral-window statements; they do not locate a conservative center, exclude an atom, or establish an outgoing width.

The unit [ENTRY](../ENTRY.md) was read in full. Inputs are the actual [compact Clifford frame](compact-clifford-core-frame.md), the fixed-profile transfer in [compact core resolvent certificate](compact-core-resolvent-certificate.md), the positive [completed core leakage floor](completed-core-leakage-floor.md), and the positive [compact source spectral window certificate](compact-source-spectral-window-certificate.md). The complementary observation uses the actual [high-child boundary spectral average](high-child-boundary-spectral-average.md). Every background in this note retains all physical channels in the selected exact superspin and canonical-conjugation sector.

## Old source and new comparison

Put $E=h^{-4/3}$, $\epsilon=h^{1/3}=E^{-1/4}$, and $H_E=EP_h$. The unitary physical scaling identifies $H_E$ with the original BFSS Hamiltonian. Let $J_h$ be the complete compact frame, $\Pi_h=J_hJ_h^*$, and $Q_h=I-\Pi_h$. Its positive constrained background and full coupling are

$$
B_E=Q_hH_EQ_h\big|_{Q_h\mathscr H},\qquad
\mathbf F_E=Q_hH_EJ_h .
\tag{1}
$$

The operator in (1) is the closed physical form restriction. Fix one normalized odd coefficient vector corresponding to a raw occupation and carrier slot, and let $f_h=J_hv$. Write

$$
m_h=Ea_h^2,\qquad
F_h=\mathbf F_Ev=(H_E-m_h)f_h .
\tag{2}
$$

The last equality is exact for removal of the **whole** frame: $J_h^*H_EJ_h=Ea_h^2I+E\Delta_h\mathsf E$, so $\Pi_hH_Ef_h=m_hf_h$. In particular $F_h$ belongs to the actual full complement in (1), and $\|F_h\|\asymp1$. It is the old source, not a source chosen after inspecting a background eigenfunction.

For a fixed finite choice of selection indices, write the same old column as

$$
f_h=\frac{A_hU_h\phi}{n_h},\qquad
n_h=\|A_hU_h\phi\|,\qquad n=\|A_0\phi\|>0 .
\tag{3}
$$

Here $\phi$ is the fixed compact normal profile, $K$ is its full 45-mode normal differential expression, and $A_h,A_0$ are the actual cleared selection and its leading operator. Put

$$
\begin{gathered}
D=K-\mu,\qquad
\mu=\frac{\langle A_0\phi,A_0K\phi\rangle}{n^2},\qquad
m_j=\frac{\langle A_0\phi,A_0D^j\phi\rangle}{n^2},\\
m_0=1,\qquad m_1=0,\qquad m_2=\sigma^2>0,\qquad
\beta=\frac{m_3}{\sigma^2},\qquad
\tau^2=\frac{m_4}{\sigma^2}-\sigma^2-\frac{m_3^2}{\sigma^4} .
\end{gathered}
\tag{4}
$$

These are finite compact integrals of the full selected normal operator. Quotient symmetry makes them real, with $m_4=\|A_0D^2\phi\|^2/n^2$. No normal self-adjoint extension or moment determinacy is used. The leakage floor already gives $\sigma>0$. The strict positivity of $\tau$ is proved below.

Define two **new** compact trial vectors and the comparison source by

$$
s_{j,h}=\frac{A_hU_hD^j\phi}{n_h}\quad(j=1,2),\qquad
g_h=Q_hs_{1,h} .
\tag{5}
$$

They use the same raw odd occupation and carrier slot as (3). Exact occupation orthogonality and the superspin matrix-unit identities imply

$$
\Pi_hs_{j,h}=f_h\langle f_h,s_{j,h}\rangle .
\tag{6}
$$

All other slots of the same parity are orthogonal by those identities; the other parity is orthogonal by fermion parity. More explicitly, the cleared odd operator still equals $P_h^{15/2}c_I E^\kappa_{ab}\pi_\varepsilon$ on each new input $U_hD^j\phi$, so cross-profile orthogonality follows from the same exact matrix units. Thus (6) concerns the full frame, not an unjustified replacement of its removal by a one-dimensional compression. Changing the normal profile in (5) does not change the output slot.

The accepted one-step transfer, applied separately to the three fixed profiles $\phi,D\phi,D^2\phi$, gives

$$
\begin{gathered}
E(a_h^2-1)=\mu+O(\epsilon),\qquad
\langle s_{i,h},s_{j,h}\rangle=m_{i+j}+O(\epsilon),\quad s_{0,h}=f_h,\\
(H_E-m_h)s_{j,h}=s_{j+1,h}+O(\epsilon)\qquad(j=0,1).
\end{gathered}
\tag{7}
$$

Only the indicated fixed finite set is used. In particular the second line does not follow by applying $H_E-m_h$ to an old transfer error.

Equations (2), (6), and (7) now prove

$$
\boxed{
\|F_h-g_h\|=O(\epsilon),\qquad
\|g_h\|^2=\sigma^2+O(\epsilon).
}
\tag{8}
$$

Indeed $\langle f_h,s_{1,h}\rangle=O(\epsilon)$, while $F_h=s_{1,h}+O(\epsilon)$. All vectors in (5) are smooth compact vectors in the actual operator domain. Consequently $g_h\in D(B_E)$ and $B_Eg_h=Q_hH_Eg_h$. If $c_h=\langle f_h,s_{1,h}\rangle$, then

$$
\begin{aligned}
(B_E-m_h)g_h
&=Q_h(H_E-m_h)s_{1,h}-c_hF_h\\
&=s_{2,h}-\sigma^2f_h+O(\epsilon).
\end{aligned}
\tag{9}
$$

Hence, with the explicit physical center $x_h=m_h+\beta=E+\mu+\beta+O(\epsilon)$,

$$
\boxed{
\|(B_E-x_h)g_h\|^2=\sigma^2\tau^2+O(\epsilon),\qquad
\langle g_h,(B_E-x_h)g_h\rangle=O(\epsilon).
}
\tag{10}
$$

The first identity follows by expanding the norm of $s_{2,h}-\beta s_{1,h}-\sigma^2f_h$ with (7). This is a controlled first residual of the new $g_h$. No bound on $\|(B_E-x_h)F_h\|$, or on the fourth centered moment of the old $f_h$, has been assumed.

## Strict second normal variance

In the selected quotient let $u=A_0\phi/n$. Its centered symmetric operator is induced by $D$. The vector

$$
r=\frac{A_0(D^2-\beta D-\sigma^2)\phi}{n}
\tag{11}
$$

is orthogonal to both $u$ and $A_0D\phi/n$. Its squared norm is $\sigma^2\tau^2$, proving $\tau^2\ge0$.

Strict positivity follows from the compact-domain result already established for the leakage floor. The bounded operator $W=A_0^*A_0$ preserves the inherited smooth compact domain, commutes there with $K$, and satisfies $W\phi\ne0$. If $\tau=0$, applying $A_0^*$ to (11) gives

$$
(D^2-\beta D-\sigma^2)W\phi=0 .
\tag{12}
$$

The polynomial has two distinct real roots $r_\pm=(\beta\pm\sqrt{\beta^2+4\sigma^2})/2$. The compact smooth vector $(D-r_-)W\phi$ solves $(D-r_+)v=0$. Analytic noncharacteristic uniqueness for the full normal expression forces this vector to vanish. Applying the same uniqueness to $(D-r_-)W\phi=0$ forces $W\phi=0$, a contradiction. Therefore

$$
\boxed{\tau>0 .}
\tag{13}
$$

This argument excludes a compact polynomial annihilator in the actual selected quotient. It does not assert essential self-adjointness or determinacy of its moment sequence. Only finitely many selection indices occur; all estimates can be made uniform over the indices actually selected for sufficiently small $h$, retaining their corresponding constants from (4).

## Evaluated old-source window

Let

$$
\mu_h(\Omega)=\langle F_h,\mathbf1_\Omega(B_E)F_h\rangle,\qquad
\Sigma_h(z)=\langle F_h,(B_E-z)^{-1}F_h\rangle .
\tag{14}
$$

This is the positive old background-source measure and its actual scalar self-energy. It is different from the full physical spectral measure of $f_h$.

For every bounded spectral multiplier $0\le b\le1$,

$$
\left|\langle F_h,b(B_E)F_h\rangle
-\langle g_h,b(B_E)g_h\rangle\right|
\le(\|F_h\|+\|g_h\|)\|F_h-g_h\|=O(\epsilon).
\tag{15}
$$

Chebyshev's inequality for $g_h$ and (10) therefore imply, for each fixed $L>1$,

$$
\boxed{
\mu_h([x_h-L\tau,x_h+L\tau])
\ge\sigma^2(1-L^{-2})-O(\epsilon).
}
\tag{16}
$$

In particular the prescribed window $[x_h-2\tau,x_h+2\tau]$ contains at least $3\sigma^2/4-O(E^{-1/4})$ of the actual old source mass. Its original-energy width is fixed, and its normalized width for $P_h$ is $O(E^{-1})=O(h^{4/3})$.

Two smooth evaluations follow from the same new first residual. Apply Jensen's inequality to the probability measure of $g_h/\|g_h\|$, using the convex functions $y\mapsto e^{-y/2}$ and $y\mapsto(1+y)^{-1}$ for $y\ge0$. Equations (8), (10), and (15) give

$$
\boxed{
\begin{aligned}
\int e^{-(\lambda-x_h)^2/(2\tau^2)}\,d\mu_h(\lambda)
&\ge\sigma^2e^{-1/2}-O(\epsilon),\\
\operatorname{Im}\Sigma_h(x_h+i\tau)
&\ge\frac{\sigma^2}{2\tau}-O(\epsilon).
\end{aligned}
}
\tag{17}
$$

For the second line use $\operatorname{Im}(\lambda-x_h-i\tau)^{-1}=\tau/((\lambda-x_h)^2+\tau^2)$ and transfer the bounded multiplier of norm $1/\tau$. The constants in (17) depend only on the fixed selected profile. Both lower bounds concern the actual interacting background and old source.

## Positive compact spectral certificate

To express (17) in exactly the positive window used by the preceding compact certificate, define

$$
\begin{gathered}
M_{x,\Delta}(\omega)
=e^{-(\omega-\sqrt x)^2/(2d^2)}
+e^{-(\omega+\sqrt x)^2/(2d^2)},\qquad
d=\frac{\Delta}{2\sqrt x},\\
G_{x,\Delta}(\lambda)=M_{x,\Delta}(\sqrt\lambda),\qquad
Z_{x,\Delta}=\int_0^\infty G_{x,\Delta}(\lambda)\,d\lambda .
\end{gathered}
\tag{18}
$$

For fixed $\Delta>0$ and $x\asymp E$,

$$
\sup_{\lambda\ge0}
\left|G_{x,\Delta}(\lambda)-e^{-(\lambda-x)^2/(2\Delta^2)}\right|
\le C\frac\Delta x,\qquad
Z_{x,\Delta}=\Delta\sqrt{2\pi}+O(e^{-cE^2}).
\tag{19}
$$

For example, write $\lambda-x=\Delta u$ and use
$\sqrt\lambda-\sqrt x=(\lambda-x)/(\sqrt\lambda+\sqrt x)$ on $|\lambda-x|\le x/2$. The difference is bounded by $C(\Delta/x)|u|^3e^{-cu^2}$ there. Outside that interval both profiles are exponentially small; the negative-frequency Gaussian has the same property on the whole positive spectrum. The stated normalization also follows from the exact formula in the compact certificate.

Thus the actual positive averaged source density there satisfies

$$
\boxed{
\mathcal A_h(x_h,\tau)
:=Z_{x_h,\tau}^{-1}\int G_{x_h,\tau}(\lambda)\,d\mu_h(\lambda)
\ge\frac{\sigma^2}{\tau\sqrt{2\pi e}}-O(E^{-1/4}).
}
\tag{20}
$$

This supplies an evaluated positive lower constraint for the finite compact spectral sum from the preceding batch. Let $\mathcal A_{h,R,L}$ denote that sum after restricting the actual background form to its supported exact-sector domain and keeping $|\sqrt\lambda-\sqrt{x_h}|\le L\tau/(2\sqrt{x_h})$. Its certified errors give

$$
\begin{aligned}
\mathcal A_{h,R,L}(x_h,\tau)
\ge{}&\frac{\sigma^2}{\tau\sqrt{2\pi e}}-C\epsilon\\
&-\frac{4\|F_h\|^2}{Z_{x_h,\tau}}
\operatorname{erfc}\!\left(\frac{\tau(R-r_E)}{2\sqrt{x_h}}\right)
-\frac{2e^{-L^2/2}\|F_h\|^2}{Z_{x_h,\tau}},
\end{aligned}
\tag{21}
$$

where $r_E=O(E^{1/4})$ is the original compact source radius. Taking $R-r_E=A\sqrt{E\log E}$ and $L=B\sqrt{\log E}$ makes the last two errors any prescribed inverse power after fixing sufficiently large $A,B$. No individual compact eigenvalue or eigenvector has been numerically evaluated; (21) is an analytic lower bound for their actual positive sum, stronger than its previous enclosure without a positive value.

A narrower-window existence statement also follows without identifying a preferred center. Partition the interval in (16), with $L=2$, into at most $4\tau/\delta+1$ intervals of length at most $\delta$. One has old source mass at least $\delta\sigma^2/(10\tau)$ for all sufficiently large $E$ and $0<\delta\le\tau$. Its midpoint $y_h$ then obeys

$$
\mathcal A_h(y_h,\delta)
\ge\frac{e^{-1/8}\sigma^2}{10\tau\sqrt{2\pi}}-O(E^{-1}),
\qquad |y_h-x_h|\le2\tau .
\tag{22}
$$

The uniform square-root Gaussian comparison, divided by its normalization, costs $O(E^{-1})$ also for shrinking $\delta$. In particular (22) applies at $\delta=E^{-1/2}$, the normalized threshold scale $h^2$. Its center is existential and may vary with the chosen partition; an atom can account for the bound. Equation (22) does not select a conservative center or provide a density lower bound there.

## Complementary spectral packet

Let $\mathcal C_E$ be the contraction from the actual high-child boundary estimate: physical covariant extraction, the completed mesh child projection, and the exact channel superspin/sign projection. It retains the full interacting $B_E$ before observation. Define the actual old-source packet

$$
Y_h=M_{x_h,\sqrt2\tau}(\sqrt{B_E})F_h .
\tag{23}
$$

The squared multiplier in (23) differs uniformly by $O(E^{-1})$ from $e^{-(\lambda-x_h)^2/(2\tau^2)}$. The cross term between its positive- and negative-frequency Gaussians is exponentially small. Consequently (17) yields

$$
\|Y_h\|^2\ge\sigma^2e^{-1/2}-O(E^{-1/4}).
\tag{24}
$$

At this fixed physical width the established actual wave observation gives

$$
\|\mathcal C_EY_h\|
\le C\left[e^{-cE^{3/2}}+e^{-c\tau^2E}\right]\|F_h\| .
\tag{25}
$$

No commutation between $B_E$ and $\mathcal C_E^*\mathcal C_E$ is needed. Positivity and contractivity alone give the exact packet identity

$$
\boxed{
\|(I-\mathcal C_E^*\mathcal C_E)^{1/2}Y_h\|^2
=\|Y_h\|^2-\|\mathcal C_EY_h\|^2
\ge\sigma^2e^{-1/2}-O(E^{-1/4}).
}
\tag{26}
$$

Thus an order-one part of this actual spectral packet remains in the complete complement of the high-child observation. That complement includes lower child sectors, fast excitations, and components not captured by the finite-radius extraction. It has not been identified with a single lower asymptotic channel. The packet already includes every indirect feed through the true $B_E$; no decoupled channel resolvent was substituted.

The positive single-source measure in (14) and the two-observation packet identity (26) have different meanings. Since the observation need not commute with $B_E$, (26) is not a decomposition of a single-energy spectral measure or of outgoing flux. Likewise the finite-height lower bound in (17) does not give positivity at an actual conservative center. The new conclusions are the evaluated old-source window bounds (16), (20), and (22), their finite compact certificate (21), and the complementary packet lower bound (26). Atoms and all other background components remain present.
