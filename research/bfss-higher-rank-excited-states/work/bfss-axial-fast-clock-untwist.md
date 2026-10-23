# BFSS axial fast clock untwist

Date: 2026-10-23. Batch: 091. Status: an exact classical untwist of the fast phase in the augmented homogeneous model, and an exact product-model quantum identity. The unit [ENTRY](../ENTRY.md) was reread fully. Inputs are the accepted [smooth remaining clock](spectator-planar-nonlinear-attracting-tube.md#smooth-remaining-clock), [full normalized contraction](spectator-planar-nonlinear-attracting-tube.md), and [finite BFSS comparison](spectator-finite-bfss-normal-scale.md). No trajectory, coefficient, or previous check is rerun.

The fast phase causes an actual loss of uniform derivatives in the full return map, even when the normalized slow shape contracts. An exact clock change removes that winding for the augmented quartic product Hamiltonian. Its singular dependence on normal radius and the actual BFSS remainder still require control. The identity below therefore leaves the previously proved BFSS comparison window unchanged.

## Clock and convention

Let \(H_4(Q,P)\) be the full scalar quartic normal Hamiltonian on the accepted attracting tube, including all normal variables. Its remaining clock satisfies

$$
\{\tau,H_4\}=-1,\qquad
\tau(\mathcal D_\delta(Q,P))
=\delta^{-1}\tau(Q,P),
\qquad
\mathcal D_\delta(Q,P)=(\delta Q,\delta^2P).
\tag{1}
$$

At a port,

$$
\tau(R,\zeta)=\frac{\mathfrak t(\zeta)}R,
\qquad \mathfrak t>0,
\tag{2}
$$

and the accepted clock extends smoothly across the complete finite flight pieces. It is defined on the full nonlinear homogeneous tube, rather than only on its axial center.

Use canonical fast variables \((\theta,I)\), independent of the slow variables, with Poisson convention \(\dot f=\{f,H\}\). Put

$$
H_{\rm aug}=h_0(I)+H_4(Q,P),\qquad
E_f(I)=h_0(I)-h_0(I_0),\qquad
\omega(I)=h_0'(I).
\tag{3}
$$

The subscript “aug” denotes the product model in (3), not the complete BFSS Hamiltonian with its higher terms.

## Exact canonical identity

Define the scalar generator

$$
\boxed{G=\tau(Q,P)E_f(I).}
\tag{4}
$$

Let \(\Phi_G^s\) be its Hamiltonian flow. Direct Poisson identities give

$$
\begin{aligned}
\frac{dI}{ds}&=0,&
\frac{d\tau}{ds}&=0,\\
\frac{d\theta}{ds}&=\omega(I)\tau,&
\frac{dH_4}{ds}&=E_f(I).
\end{aligned}
\tag{5}
$$

In the last line, \(\{H_4,\tau\}=1\) fixes the sign. Consequently, wherever the time-one map stays in the clock chart,

$$
\boxed{
I_{\rm new}=I_{\rm old},\qquad
\Theta=\theta+\omega(I)\tau,\qquad
H_4(Q_{\rm new},P_{\rm new})
=H_4(Q_{\rm old},P_{\rm old})+E_f(I).
}
\tag{6}
$$

The transformed Hamiltonian is exactly

$$
\boxed{
H_{\rm aug}\circ\Phi_G^{-1}
=h_0(I_0)+H_4(Q_{\rm new},P_{\rm new}).
}
\tag{7}
$$

Thus \(\Theta\) is constant along the augmented product flow. On the hypersurface \(I=I_0\), the slow coordinates are unchanged by \(\Phi_G\), while the fast angle still shifts by \(\omega(I_0)\tau\). This is a canonical statement: shifting the angle alone and retaining all slow coordinates away from \(I=I_0\) would omit the compensating slow transformation.

## Singular scale

On a compact normalized annulus, (1) gives

$$
\tau=O(\delta^{-1}),\qquad
\partial_Q\tau=O(\delta^{-2}),\qquad
\partial_P\tau=O(\delta^{-3}).
\tag{8}
$$

The slow generating equations are

$$
\frac{dQ}{ds}=E_f\partial_P\tau,\qquad
\frac{dP}{ds}=-E_f\partial_Q\tau.
$$

If \(|E_f|/\delta^4\) is sufficiently small to keep the generating path in a fixed enlarged normalized tube, they imply

$$
|\Delta Q|\le C|E_f|\delta^{-3},\qquad
|\Delta P|\le C|E_f|\delta^{-2}.
\tag{9}
$$

Both relative changes in the normalized slow variables are therefore of size \(O(|E_f|/\delta^4)\). A uniformly near-identity slow change requires

$$
|E_f|\ll\delta^4.
\tag{10}
$$

It is exact on \(E_f=0\). On a generic full energy neighborhood with \(|E_f|\asymp\delta^4\), it can instead change the normalized slow datum by order one. Moreover, the fast-angle change in (6) has derivatives singular as \(\delta\to0\). This untwist is not a uniformly smooth replacement of the original finite chart on shrinking annuli.

## Full-map derivative obstruction

Consider an initial physical normal scale \(R=\delta\Lambda\), with \(\Lambda\) in a fixed positive compact interval. One homogeneous four-port cycle has duration

$$
T_4=\frac{S_4(\zeta)}{\delta\Lambda},
$$

so its augmented fast-angle component contains

$$
\theta_{\rm out}
=\theta_{\rm in}
+\frac{\omega(I)S_4(\zeta)}{\delta\Lambda}.
\tag{11}
$$

At fixed \(I,\zeta\),

$$
\boxed{
\partial_\Lambda\theta_{\rm out}
=-\frac{\omega(I)S_4(\zeta)}{\delta\Lambda^2}.
}
\tag{12}
$$

This diverges like \(\delta^{-1}\). Taking the angle modulo its period does not remove the derivative. The same issue appears in a long finite chain from \(\delta_h\) to a fixed small scale: the exact elapsed time is the difference of the two remaining clocks, whose initial contribution is \(\mathfrak t(\zeta)/(\delta_h\Lambda)\).

The strict contraction of the eighty-four normalized slow shape directions does not contradict (12). It concerns a different block of the map. In particular, a compact normalized slow-flow argument does not by itself give a uniform \(C^1\), much less \(C^k\), bound for the full map with its fast angle retained.

Conversely, (12) is not a proof of scalar instability or quantum norm loss. The old source retains its fast circle and its fast-kernel coefficient. A large phase winding can be unitary, as the following exact model identity makes explicit.

## Exact first-order product model

Because \(\{\tau,-H_4\}=1\), a local canonical clock chart may take \(p_\tau=-H_4\). In the associated first-order flux model, write

$$
\mathcal L_4=-\hbar D_\tau-B_\hbar(\tau),\qquad
\mathcal L_{\rm prod}=\widehat E_f+\mathcal L_4,
\qquad D_\tau=-i\partial_\tau.
\tag{13}
$$

After the accepted fast carrier is factored out, take
\(\widehat E_f=h_0(I_0+\hbar D_\theta)-h_0(I_0)\). It is selfadjoint on the fast factor and annihilates the leading kernel \(D_\theta a=0\). The complete Hermitian matrix/tangential operator \(B_\hbar\) acts on the slow trace and full Clifford factors, contains no \(D_\tau\), and is independent of the fast variables in this ideal averaged model. Thus it commutes with \(\widehat E_f\) and with the unitary

$$
U_\hbar(\tau)
=\exp\left(\frac{i\tau\widehat E_f}{\hbar}\right).
\tag{14}
$$

The sign in (14) gives

$$
-\hbar D_\tau(U_\hbar v)
=-\widehat E_f U_\hbar v-\hbar U_\hbar D_\tau v.
$$

Hence, on the common smooth core,

$$
\boxed{
U_\hbar^{-1}\mathcal L_{\rm prod}U_\hbar
=\mathcal L_4.
}
\tag{15}
$$

Every Clifford component in \(B_\hbar\) remains. No commutativity between its values at different times is assumed; its commutation with \(U_\hbar\) comes only from their separate fast and slow/fiber factors.

For any leading datum \(a\) with \(\widehat E_fa=0\),

$$
U_\hbar a=a.
\tag{16}
$$

Thus this product-model untwist does not reprepare that datum. For general data it is still unitary, preserves the positive current norm on the complete fiber, and must be applied to both the field and its source. Scalar clock cutoffs and tangential cutoffs commuting with (14) preserve the exact conjugated source identity. A fast-dependent cutoff is not covered by that commuting statement. This identity is used in the accepted flux-normalized first-order model; it is not an uncontrolled global Weyl quantization of the singular generator (4).

## Actual BFSS target

Equation (15) is an exact identity for the stated first-order product model. It is not an exact conjugation of the complete BFSS operator. The latter has a finite-normal-form remainder, fast dependence, action coupling, and quantum ordering terms. Quantizing the singular clock chart and conjugating that complete remainder require estimates uniform from the old shrinking entrance to the proposed fixed physical radius. Those estimates are not supplied by (7), (12), or unitarity of (14).

The preceding finite BFSS result remains the established sufficient window

$$
L_{\max}=o(\hbar^{-2/15}),
\qquad
\delta_h=\hbar^{1/3}L_{\max}=o(\hbar^{1/5}),
\tag{17}
$$

for its actual terminal-current comparison. This note does not enlarge (17), place the old source into a new fixed-turn aperture, or replace a forced germ-matching equation by a newly chosen source.

The new usable input is the exact canonical identity with its scale and sign, together with the fast-kernel-preserving product-model identity. The next required estimate concerns actual full-remainder propagation and source matching after this singular change, retaining the complete matrix and rest output.
