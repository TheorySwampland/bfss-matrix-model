# Spectator incoming flux gain

Date: 2026-10-20. Batch: 066. Status: a square-root-logarithmic incoming-flux gain for the actual common-section return, its wider outgoing-flux version, and suppression of feeding from a separated occupied transition; new results await independent review. The unit [ENTRY](../ENTRY.md) was reread fully. Accepted inputs are the [actual full thin return](spectator-thin-section-quantum-return.md), the [weighted section balance](spectator-return-flux-balance.md), and its bounded-observable many-return escape estimate. No previous proof or coefficient certificate is rechecked.

## Result

Let \(M\) be the retained actual first positive \(c\)-section return, and let

$$
\mathscr R=(I-M)^{-1},
\qquad
\|\mathscr R\|\le C L,
\qquad
L=\log(K_0^2r^2/h),
\qquad
\theta=h/r^2.
\tag{1}
$$

The estimate in (1) is the accepted consequence of the weighted one-return drift. A physical incoming flux is a special forcing term. If \(U\) denotes the complete local flux transfer and \(E,F\) are its exact smooth retained/discarded partition, then

$$
M=EUE,\qquad
N=EUF,\qquad E^2+F^2=I.
$$

The new estimate is

$$
\boxed{
\|\mathscr R N\|
\le \sqrt{2\|\mathscr R\|+1}
\le C\sqrt L.
}
\tag{2}
$$

Consequently, for the actual retained section trace \(x\), discarded incoming trace \(y_-\), and physical propagation source \(g\),

$$
\boxed{
\|x\|\le C\sqrt L\,\|y_-\|+CL\,\|g\|.
}
\tag{3}
$$

The same bound holds with the complete wider **outgoing** discarded trace \(y_+\):

$$
\boxed{
\|x\|\le C\sqrt L\,\|y_+\|+CL\,\|g\|.
}
\tag{4}
$$

No recurrence of the discarded channels is assumed in (4). All actual outgoing channels must be included. The bound is not a statement that incoming flux or rest-boundary flux is small.

## Actual wider section

The common section is

$$
\Sigma=\{v=0,\ p=0,\ p_v<0\},
\qquad c=\sqrt\mu\,v e+c_\perp,
$$

with tangential variables

$$
(s,c_\perp,a,b)\in
\mathbb R^5\oplus\mathbb R^6\oplus\mathbb R^3
\oplus\mathbb R^{30}.
\tag{5}
$$

Every trace retains these 44 variables, the full Clifford and intertwiner fiber, and the inherited physical-sector identifications. Its norm is the positive flux norm, not an unweighted Dirichlet norm. In particular, the configuration-section normalization includes \(|p_v|^{1/2}\).

Let \(K\) be a compact retained section patch lying in the interior of the actual finite first-return branch. Restrict further, if necessary, so both the branch and its backward continuation are defined on a neighborhood of \(K\). The actual canonical return map \(\kappa\) is a local diffeomorphism. Therefore

$$
K\cup\kappa^{-1}(K)
\tag{6}
$$

has a compact neighborhood \(W_-\) within the branch domain. Put \(W_+=\kappa(W_-)\), using slightly nested neighborhoods for quantization. Both contain \(K\). The complete flight from \(W_-\) to \(W_+\) has uniformly bounded duration and stays in a fixed larger full-normal tube of radius \(C'r\). This follows from the accepted uniformly finite return construction and smooth dependence on its full rescaled section variables.

The wider flight need not lie in the region of strict logarithmic positivity. Positivity is used for the retained compression \(M\). The wider transfer uses only real principal propagation and full Hermitian flux conservation.

Choose a proper input cutoff equal to one near (6), and transport it along the actual flow. In the exact first-order model

$$
Q=hD_t+H(t),\qquad H(t)=H(t)^*,
$$

the transported cutoff is

$$
\Gamma(t)=U(t,0)\Gamma(0)U(t,0)^*,
\qquad
[Q,\Gamma(t)]=0.
\tag{7}
$$

Its output plateau contains \(K\). Thus the artificial lateral boundary of this covered flow tube introduces no source in the model. After proper microlocal pullback, nested cutoffs give the prescribed \(O(\theta^N)\) remainder. Endpoint cutoffs are placed outside the propagation interval.

This construction is different from imposing independent spatial cutoffs at each time. If an additional actual interface cuts the covered tube, its incoming and outgoing flux is retained as an additional section channel. If an incoming preimage has not been covered, its flux is not declared negligible.

For a localized minimal-domain vector, let \(b_-\) and \(b_+\) be its flux traces on these wider input and output sections. They satisfy

$$
b_+=Ub_-+g.
\tag{8}
$$

The same physical section and compatible normalization are used on \(K\), so

$$
Eb_-=Eb_+=x
\tag{9}
$$

up to the stated microlocal remainder. Equation (9) is equality of two restrictions of the same stationary coefficient function. It is not an assumption that \(b_-=b_+\) on the discarded part of the wider section.

For the properly microlocalized equation, the source has the bound

$$
\|g\|
\le \frac C h\|\Gamma_{\rm fl}P_{\min}u\|
+O(\theta^N)
\left(\|u\|+h^{-1}\|P_{\min}u\|\right),
\tag{10}
$$

when the transported construction (7) covers the complete relevant preimage. If a nontransported cutoff \(B_{\rm fl}\) is used, append

$$
\frac C h\|[P,B_{\rm fl}]u\|
\tag{11}
$$

unless its support is disjoint from the covered propagation and the separated-support estimate has been applied. Any additional incoming side trace is instead included among the flux columns below.

These statements are first obtained on the compact smooth physical core. Compact phase localization gives a graph-continuous local trace, so core approximation extends (8)–(11) to the actual minimal domain. No raw trace or boundary condition is assigned to every unlocalized \(D(P_{\min})\) vector. The finite-time auxiliary unitary completion used in (7) is not a global self-adjoint extension of \(P_{\min}\).

## Complete flux row

Take the exact functional-calculus partition

$$
E=\cos\Theta,\qquad F=\sin\Theta,
\qquad E^2+F^2=I,
\tag{12}
$$

with the compatible retained section cutoff from the one-return estimate. Set

$$
x=Eb_-,\qquad y_-=Fb_-,
\qquad M=EUE,\qquad N=EUF.
$$

Using (8)–(9) and the exact partition,

$$
x=Mx+Ny_-+Eg,
\qquad
Ny_-=EUF^2b_-.
\tag{13}
$$

Thus the forcing operator is the actual discarded-input feeding operator. It is not replaced by an arbitrary source of the same norm.

Complete full-fiber flux conservation gives the exact row identity

$$
MM^*+NN^*
=EU(E^2+F^2)U^*E
=E^2\le I.
\tag{14}
$$

One may work in the exact compact first-order model, or keep the \(O(\theta^N)\) microlocal unitarity defect of the actual transfer. The latter contributes at most \(O(\theta^N L^2)\) after the resolvents below, which is negligible after choosing the parametrix order. No scalar polarization or preferred Clifford seed is used.

The resolvent identity is

$$
\begin{aligned}
\mathscr R(I-MM^*)\mathscr R^*
&=\mathscr R+\mathscr R^*-I.
\end{aligned}
\tag{15}
$$

It follows by writing

$$
I-MM^*
=(I-M)+(I-M^*)-(I-M)(I-M^*).
$$

Since \(NN^*\le I-MM^*\), equations (14)–(15) give

$$
(\mathscr RN)(\mathscr RN)^*
\le\mathscr R+\mathscr R^*-I,
\tag{16}
$$

and hence (2). Applying \(\mathscr R\) to (13) proves (3). The genuine incoming flux gains only \(\sqrt L\); an independent residual source still gains \(L\), and through (10) has the expected factor \(L/h\).

## Wider outgoing flux

Equation (8) also gives

$$
b_-=U^*b_+-U^*g.
$$

Let \(y_+=Fb_+\). Using the same retained trace \(x\) from (9),

$$
x=M^*x+N_{\rm rev}y_+-EU^*g,
\qquad N_{\rm rev}=EU^*F.
\tag{17}
$$

The reverse row is complete:

$$
M^*M+N_{\rm rev}N_{\rm rev}^*
=E^2\le I.
\tag{18}
$$

The adjoint version of (15), together with
\(\|(I-M^*)^{-1}\|=\|\mathscr R\|\), proves (4) directly. It avoids estimating a total flux defect by a large unknown trace norm.

When \(g=0\), ordinary full positive-flux conservation gives the additional exact identity

$$
\|y_-\|^2=\|y_+\|^2,
\tag{19}
$$

because the retained norms in (9) agree. In that case the incoming feed itself obeys

$$
\|EUF^2b_-\|^2\le\|y_-\|^2=\|y_+\|^2.
\tag{20}
$$

The right side is the **complete** discarded outgoing flux of the wider flight. Rest-only flux cannot replace it unless all other outgoing contributions have been separately controlled.

## Channel resolution

The discarded flux can be resolved into actual geometric channels without sacrificing (16). Let \(J_\alpha\) be a finite exact operator frame on the discarded trace space,

$$
\sum_\alpha J_\alpha^*J_\alpha=I.
$$

It can be formed by successive smooth sine/cosine partitions. Define

$$
y_\alpha=J_\alpha Fb_-,
\qquad
N_\alpha=EUFJ_\alpha^*.
\tag{21}
$$

Then

$$
\sum_\alpha N_\alpha y_\alpha=EUF^2b_-,
\qquad
\sum_\alpha\|y_\alpha\|^2=\|Fb_-\|^2,
\qquad
\sum_\alpha N_\alpha N_\alpha^*=NN^*.
\tag{22}
$$

Consequently

$$
\left\|
\mathscr R\sum_\alpha N_\alpha y_\alpha
\right\|
\le C\sqrt L
\left(\sum_\alpha\|y_\alpha\|^2\right)^{1/2}.
\tag{23}
$$

The labels may be selected stable entry, complementary normal entry, occupied transition, crossing-velocity window, or a specific branch interface. An omitted part is supplied with its own complementary frame element. Actual additional incoming sections are treated in the same way after their flux-normalized Poisson maps are included in the complete row. Their absence cannot be inferred from the name of the retained cutoff.

The analogous resolution applies to \(y_+\) in (4). This is the precise wider positive form furnished by flux conservation.

## Separated occupied feeding

There is an additional small bound for an occupied-shape transition separated from the desired inner output. Choose a fixed smooth occupied separator \(\beta\), invariant for the occupied principal Hamiltonian, and section cutoffs \(\Pi_0,J_{\rm occ}\) with

$$
\Pi_0\beta=0,\qquad
\beta J_{\rm occ}=J_{\rm occ}
\tag{24}
$$

microlocally. Here \(\Pi_0\) is supported in the inner occupied region, while \(J_{\rm occ}\) selects the separated occupied discarded input. The plateau errors are \(O(\theta^\infty)\).

The actual normal coupling gives \(H_p\beta=O(r^2)\) throughout the finite wider flow tube. Uniform finite-time Egorov and the smooth cutoff calculus therefore give

$$
\delta_{\rm occ}:=
\|[\beta,U]\|+\|[\beta,E]\|+\|[\beta,F]\|
\le C(r^2+\theta).
\tag{25}
$$

The full Hermitian subprincipal transport is included in this estimate. Its scalar commutator with the smooth occupied separator has the smaller semiclassical cost. The constants are uniform on the compact normalized occupied patch and its enlarged finite flow tube.

Thus

$$
\|[M,\beta]\|+\|[N,\beta]\|\le C\delta_{\rm occ}.
$$

Use the exact inverse identity

$$
[\mathscr R,\beta]
=\mathscr R[M,\beta]\mathscr R.
\tag{26}
$$

From (24),

$$
\Pi_0\mathscr RNJ_{\rm occ}
=
\Pi_0\mathscr R[M,\beta]\mathscr RNJ_{\rm occ}
+\Pi_0\mathscr R[N,\beta]J_{\rm occ}
+O(\theta^N L^2).
\tag{27}
$$

Combining the \(O(L)\) inverse norm with the new \(O(\sqrt L)\) flux gain yields

$$
\boxed{
\|\Pi_0\mathscr RNJ_{\rm occ}\|
\le C L^{3/2}(r^2+\theta)+O(\theta^N L^2)
=o(1)
}
\tag{28}
$$

at \(r=\epsilon h^{1/6}\). This uses only one-step operator commutators and the inverse identity. It does not invoke Egorov over a time of order \(L\).

A smooth invariant cutoff by itself would not make its feeding vanish: even if \(G\) commuted exactly with \(U\), the product \(GU(1-G^2)\) could remain nonzero on its transition spectrum. The separated inner-output estimate (28) is the additional statement which removes that transition contribution from the inner response, subject to its displayed input flux norm.

The accepted all-energy volume construction removes an artificial finite upper-energy edge by its spectral frame. It does not, by itself, supply an infinite Bessel bound for these flux-normalized section traces. The present result is uniform on a normalized occupied band; summing a section family requires that trace bound and the already explicit spectral-boundary source. No global section-frame summation or low-energy removal is asserted here.

## Genuine normal entry

The remaining normal incoming operator need not be small. In the selected hyperbolic factor, the actual finite-time linearization has

$$
X(t)=L(t)X(0),\qquad
\Xi(t)=L(t)^{-\mathsf T}\Xi(0),
\qquad
\|L(t)^{-\mathsf T}\|\le e^{-\lambda_0t}.
\tag{29}
$$

A point with \(X(0)=0\) and stable momentum just outside a retained normal boundary can therefore enter its interior over a fixed flight. For the full nonlinear flow, the rescaled quartic correction is \(O(r^2)\) on such a bounded interval. Whenever the chosen cutoff levels leave a strict margin in (29), this entry persists on an open full section patch. It is entry through a selected stable boundary, not a Clifford loss or an occupied transition.

A full microlocal packet centered on such an actual patch is transported with asymptotically preserved flux. If its input and output lie respectively in the discarded and retained plateaus, \(\|EUF^2b\|=1-o(1)\) for a normalized input packet. The physical-sector version uses a nonzero allowed principal-stratum trace block; it does not prescribe an arbitrary fiber at the high-isotropy tetrahedral ray. This is a finite-flight packet statement, not a stationary eigenstate construction.

Thus widening a compact normal cutoff moves a genuine stable-entry boundary; it does not eliminate it. Without the stationary retained-trace relation (9), an incoming packet can have order-one feed and negligible discarded outgoing flux. With (9), equations (4), (19), and (20) give the actual wider outgoing control. Closing the global argument still requires a bound on the remaining complete selected/rest outgoing form at the \(L^{-1}\) scale appropriate to the squared estimate.
