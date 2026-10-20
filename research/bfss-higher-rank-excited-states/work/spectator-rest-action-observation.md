# Spectator rest action observation

Date: 2026-10-20. Batch: 067. Status: a new separated-action feeding estimate on the full aligned rest annulus, with a concrete obstruction to removing its alignment observation; new deductions await independent review. The unit [ENTRY](../ENTRY.md) was read fully. Inputs are the accepted [rest action bottleneck](spectator-rest-action-bottleneck.md), [full thin return](spectator-thin-section-quantum-return.md), [weighted section balance](spectator-return-flux-balance.md), and [complete incoming-flux row](spectator-incoming-flux-gain.md). No earlier coefficient certificate is rerun.

## Result

The full aligned rest annulus admits a one-return action separator whose commutator is small. Combining this with the complete flux row gives

$$
\boxed{
\|\Pi_{\mathrm{in}}\mathscr R N_{\mathrm{act}}\|
\le C L^{3/2}\left(r^2+\frac{h}{r^4}\right)
+O(\kappa^N L^2)=o(1),
\qquad
\kappa=\frac{h}{r^4},\quad r=\epsilon h^{1/6}.
}
\tag{1}
$$

Here \(N_{\mathrm{act}}\) is the complete aligned outer-action incoming column, \(\Pi_{\mathrm{in}}\) selects a separated inner-action output, and \(\mathscr R=(I-M)^{-1}\) is the retained return inverse. No lower bound on the selected perpendicular amplitude is imposed. All six complementary spin-three and all thirty perpendicular coordinates are retained.

Equation (1) leaves an explicit observation of every other incoming column. In particular, the \(O(r^2)\) occupied alignment boundary has an order-one possible flow derivative. The physical constraint \(J=0\) does not eliminate this boundary: an explicit family below has cancelling, nonzero occupied angular momenta and stays a fixed distance from every rotated aligned subspace.

## Full aligned flight

Use the actual canonical tetrahedral projection

$$
a=\sqrt{\frac{3\mu}{2}}\,w e_3+a_\perp,\qquad
c=\sqrt\mu\,v e+c_\perp,\qquad
e=C^\star/\sqrt6,\qquad p_v=-\dot v.
$$

Let \(z\) denote the sixteen occupied phase variables, \(y\) all seventy-four normal phase variables, and

$$
\mathcal A=\{S,p_S\text{ diagonal};\ a,p_a\in\mathbb R e_3\},
\qquad d(z)=\operatorname{dist}(z,\mathcal A).
$$

On a fixed compact positive radial-energy annulus, put

$$
x=(w,p_w),\quad q=(v,\dot v),\quad
I=q^{\mathsf T}G(x)q,\quad mI_2\le G\le MI_2.
$$

The accepted actual coefficients are

$$
k=\frac{12\mu^2}{25},\qquad g=\frac{12\mu^2}{35},
\qquad
\dot x=(-p_w,kw^3)+O(d+r^2),
\quad
\dot q=
\begin{pmatrix}0&1\\-gw^2&0\end{pmatrix}q
+O(dr+r^3).
\tag{2}
$$

They imply

$$
|\dot I|\le C(dr^2+r^4).
\tag{3}
$$

Consider the full annulus

$$
A_0r^2\le I\le A_1r^2,\qquad
|y|\le Rr,\qquad d(z)\le Dr^2,
\qquad 0<A_0<A_1.
\tag{4}
$$

There is a uniformly finite first return to

$$
\Sigma=\{v=0,\ p=0,\ p_v<0\}
\tag{5}
$$

on slightly enlarged compact patches, with

$$
0<T_-\le T_{\mathrm{return}}\le T_+<\infty,
\qquad c r\le |p_v|\le C r.
\tag{6}
$$

To see the uniformity, first set the error terms in (2) to zero and normalize \(q\) by \(r\). The positive-action oscillator has only transverse zero crossings; its radial parameter and normalized initial action range over compact sets. The positive periodic coefficient \(gw^2\), which is not identically zero, gives successive zero crossings in bounded time. Compactness bounds the first positive crossing time and its crossing speed. On a bounded interval, the occupied distance satisfies \(d(t)\le C_T(d(0)+r^2)\), because the occupied subspace is invariant when \(y=0\) and the normal feedback is quadratic. Thus all errors in the normalized \(q\) equation are \(O(r^2)\) on an enlarged collar \(d\le D'r^2\). Continuous dependence and transversality prove (6) for the actual full flow.

The enlargement is for one flight. No confinement to \(d\le Dr^2\) for \(r^{-2}\) flights is asserted. Compactness supplies a finite cover of the entire normalized annulus (4), with compatible flux-unitary overlap maps. Each trace contains the full forty-four tangential variables, full Clifford and intertwiner fiber, and the actual physical-sector trace image.

## One-return separator

Choose a scalar smooth separator

$$
\beta_0=\beta(I/r^2),\qquad
\beta_0=0\ \text{near the desired inner action set},\qquad
\beta_0=1\ \text{near the separated outer input}.
\tag{7}
$$

The two plateaus have a fixed gap in \(I/r^2\). On every enlarged aligned flight above, (3) gives

$$
|H_p\beta_0|\le Cr^2.
\tag{8}
$$

The quantization must account for the additional occupied alignment scale. Normal canonical coordinates have width \(r\), while canonical coordinates transverse to \(\mathcal A\) have width \(r^2\) in both position and momentum. On these rescaled compact charts the largest semiclassical parameter is

$$
\kappa=h/r^4,
\qquad \theta=h/r^2\le C\kappa.
\tag{9}
$$

Using \(\theta\) alone would omit the cost of this new alignment localization. The normalized finite-time vector field has bounded derivatives on the enlarged charts: the terms forcing the occupied transverse variables are \(O(r^2)\), and the normal equation has bounded linear coefficients. The actual Hermitian Clifford transport also has bounded derivatives there. The same finite-time symbol transport construction as for the accepted thin return consequently applies with remainder \(O(\kappa)\); higher construction order gives \(O(\kappa^N)\) separated-support and plateau errors.

Let \(U\) be the complete flux-normalized flight, and let \(E,F\) be an exact retained/discarded partition,

$$
E^2+F^2=I,\qquad M=EUE,\qquad N=EUF.
\tag{10}
$$

The retained cutoff is now supported in (4), with its enlarged flight as above. It retains the complete selected normal logarithmic observable. Adding the alignment restriction does not change the accepted strict drift on retained paths. Its commutator with that bounded observable is \(o(L^{-1})\): the occupied derivative of the regularized logarithm costs \(O(L^{-1})\), the new cutoff costs at most the calculus parameter \(\kappa\), and the accepted section-normalization error is \(o(L^{-1})\). The exact smooth-partition argument therefore still gives

$$
\|\mathscr R\|\le CL,\qquad
\|\mathscr RN\|\le C\sqrt L,\qquad
L=\log(K_0^2r^2/h).
\tag{11}
$$

The alignment contribution to the *loss* is retained. Its flow derivative is not estimated by (8).

Resolve the complete discarded input by an exact finite frame

$$
\sum_\alpha J_\alpha^*J_\alpha=I,\qquad
N_\alpha=NJ_\alpha^*,\qquad
y_\alpha=J_\alpha Fb_-.
\tag{12}
$$

Choose \(J_{\mathrm{act}}^*\) with range in the aligned outer-action plateau of (7). Quantize \(\beta_0\) as a bounded self-adjoint scalar separator \(\beta\), using compatible section charts. Then

$$
\Pi_{\mathrm{in}}\beta=O(\kappa^N),\qquad
\beta J_{\mathrm{act}}^*=J_{\mathrm{act}}^*+O(\kappa^N).
\tag{13}
$$

Finite-time Egorov, (8), and the smooth cutoff calculus imply the localized bounds

$$
\boxed{
\max\!\left\{
\|[M,\beta]\|,\,
\|[N,\beta]J_{\mathrm{act}}^*\|
\right\}
\le C(r^2+\kappa).
}
\tag{14}
$$

The second bound is localized to the indicated incoming column. It makes no assertion about \([N,\beta]\) on nonaligned input. Its proof uses the aligned support of \(J_{\mathrm{act}}^*\), the enlarged one-flight collar, and the \(O(\kappa)\) commutators of \(\beta\) with \(E,F\). This support qualification is essential.

## Observation estimate

The complete flux row gives

$$
MM^*+NN^*\le I,\qquad
\mathscr R(I-MM^*)\mathscr R^*
=\mathscr R+\mathscr R^*-I.
\tag{15}
$$

Thus every subcolumn, and the direct sum of all columns, has the \(C\sqrt L\) gain in (11). Also

$$
[\mathscr R,\beta]=\mathscr R[M,\beta]\mathscr R.
$$

Using (13) before estimating norms gives the exact relevant identity, up to its displayed plateau remainder,

$$
\Pi_{\mathrm{in}}\mathscr RN_{\mathrm{act}}
=
\Pi_{\mathrm{in}}\mathscr R[M,\beta]\mathscr RN_{\mathrm{act}}
+
\Pi_{\mathrm{in}}\mathscr R[N,\beta]J_{\mathrm{act}}^*
+O(\kappa^N L^2).
\tag{16}
$$

This writes the incoming localization explicitly; it does not silently identify different input-column spaces in a commutator. Equations (11), (14), and (16) prove (1).

For an actual stationary localized trace,

$$
x=Mx+\sum_\alpha N_\alpha y_\alpha+Eg,
$$

the resulting full observation statement is

$$
\boxed{
\begin{aligned}
\|\Pi_{\mathrm{in}}x\|
&\le
C L^{3/2}(r^2+\kappa)\,\|y_{\mathrm{act}}\|\\
&\quad+
C\sqrt L
\left(\sum_{\alpha\ne\mathrm{act}}\|y_\alpha\|^2\right)^{1/2}
+CL\|g\|
+O(\kappa^N L^2)\mathcal T .
\end{aligned}
}
\tag{17}
$$

Here \(\mathcal T\) denotes the controlled local trace and graph norm entering the finite parametrix. The complementary columns include alignment entry, complementary normal entry, occupied transition, crossing-velocity transition, and every uncovered branch or physical side interface. They form a complete frame; a residual complement is included if the named pieces do not exhaust the input.

For the actual minimal-domain vector, proper phase localization and the transported wider-flight construction give

$$
\|g\|
\le \frac C h\|\Gamma_{\mathrm{fl}}P_{\min}u\|
+O(\kappa^N)\bigl(\|u\|+h^{-1}\|P_{\min}u\|\bigr).
\tag{18}
$$

Any independent nontransported cutoff adds its explicit \(h^{-1}\|[P,B]u\|\) term, or its interface is included among the columns in (17). These are compact microlocal traces extended by graph approximation from the physical core, not raw traces assigned to arbitrary unlocalized minimal-domain vectors. No global self-adjoint extension is selected.

At fixed \(\epsilon>0\),

$$
r^2+\kappa=(\epsilon^2+\epsilon^{-4})h^{1/3},
$$

so the first coefficient in (17) tends to zero. This remains an operator feeding estimate multiplied by the corresponding input flux norm. It does not bound that norm by itself.

## Alignment obstruction on \(J=0\)

The alignment observation cannot be removed by the total angular-momentum condition or by a compact rotation cover. Here is an actual occupied construction.

Use the shear metric \(\langle A,B\rangle=2\operatorname{tr}(AB)\), so the physical shear moment is

$$
J_s(\omega)=2\operatorname{tr}\bigl(P_S[\Omega(\omega),S]\bigr),
\qquad \Omega(\omega)x=\omega\times x.
$$

Choose \(S=\operatorname{diag}(s_1,s_2,s_3)\), \(s_2\ne s_3\), and diagonal \(P_0\). Put

$$
O_{23}=\frac{E_{23}+E_{32}}{\sqrt2},\qquad
P_S=P_0+\delta O_{23},\qquad
a=a_0e_3,\quad a_0\ne0,
$$

$$
p_a=p_0e_3+
\frac{2\sqrt2\,\delta(s_2-s_3)}{a_0}\,e_2.
\tag{19}
$$

Direct substitution gives

$$
J_s=2\sqrt2\,\delta(s_2-s_3)e_1,\qquad
J_a=a\times p_a=-J_s.
\tag{20}
$$

Start at a balanced occupied point with a nonzero derivative of one diagonal shear kinetic coordinate. An \(O(\delta^2)\) adjustment of that diagonal momentum restores \(H_s-H_a=0\), by the implicit function theorem, without changing (20). Thus the exact occupied zero-energy point satisfies total \(J=0\) but has

$$
|J_s|=|J_a|\asymp|\delta|,\qquad d(z,\mathcal A)\asymp|\delta|.
\tag{21}
$$

It can be arbitrarily close to the accepted aligned occupied set while remaining at distance much larger than \(r^2\), by fixing a sufficiently small nonzero \(\delta\) and then taking \(r\to0\).

Tetrahedral \(c,p_c\) of size \(r\) and collinear in their representation have zero moment. A generic full-rank perpendicular \(b=O(r)\), with \(p_b=\lambda b\), likewise has zero moment for both compact group actions. Adding these coordinates and adjusting the same diagonal occupied momentum by \(O(r^2)\) produces actual full points with \(p=J=0\), nonzero tetrahedral action of order \(r^2\), and the same nonalignment (21). The generic perpendicular coordinate may be used to avoid the enhanced isotropy of the exact tetrahedral ray; the construction is a classical geometry statement.

On the occupied subsystem the separate vectors \(J_s,J_a\) are conserved, and their norms are invariant under physical rotations. Every rotated aligned subspace has \(J_s=J_a=0\). On a compact occupied region, continuity therefore gives a lower bound \(c|\delta|\) for the distance of (19) from the union of all such rotated aligned subspaces. A finite or compact physical rotation cover cannot convert these points into \(O(r^2)\)-aligned points. Zero *total* moment permits cancellation between the two occupied factors.

This does not construct a stationary quantum counterexample or prove a nonaligned rest-return mechanism. It establishes the precise failure of the proposed alignment-cover implication.

## Passage and multiplicity

The accepted bound \(T\ge cr^{-2}\) concerns a last-outer to first-inner action passage that remains in the controlled region. The fast \(c\)-section can be crossed \(O(r^{-2})\) times during that passage. A current integrated over those crossings counts this multiplicity. Bounded-flow-time flux conservation does not supply an \(r^2\) factor for the complete section flux.

Equation (17) avoids this counting problem by using only one-flight commutators and the actual complete flux row. An exponential long-passage bound would additionally require a factorization of the true first-passage operator with every intermediate exit and re-entry accounted for; it does not follow from multiplying a chosen smooth cutoff \(cr^{-2}\) times.

The new estimate controls the entire aligned outer-action input, including arbitrarily small selected perpendicular amplitude. The remaining complete-rest problem is the sum of the explicitly observed nonaligned, normal, and branch columns in (17). Neither the action delay, the constraint \(J=0\), nor minimal-domain current conservation presently bounds that sum at the scale needed for global closure.
