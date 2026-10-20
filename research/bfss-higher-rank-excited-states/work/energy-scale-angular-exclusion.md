# Energy-scale angular exclusion

Date: 2026-10-20. Batch: 061. Status: a new high-energy angular exclusion for the actual SU(3) Hamiltonian, using energy-normalized channel graphs, exponential internal-window tails and a microscopic Dirichlet collar. The deductions await independent review. The original assertion about unbounded positive point spectrum remains open.

The root [ENTRY](../ENTRY.md) was read in full. Accepted inputs are the actual charge-block estimates and global Feshbach construction in [local Schur comparison](threshold-local-schur-comparison.md), [global exterior reduction](global-exterior-feshbach.md), and [one-window angular construction](fixed-tail-channel-current.md#one-window-for-the-tower). Their previously tracked energy dependence is recorded in [the earlier high-energy cutoff](high-energy-first-row-cutoff.md). The new auxiliary inputs are [the internal-window tail](su2-high-row-spectral-window-tail.md) and [the normalized free graph inverse](energy-normalized-free-resolvent.md). No unchanged coefficient calculation or proof is independently rechecked here.

## Statement

There are constants \(A,B,D,C>0\), independent of the ordinary Spin(9) label, conjugation sign and energy ceiling, with the following property. Put

$$
L=1+E_*,\qquad R=AL,\qquad n=\lambda_1-D,
\qquad E_*\ge0.
\tag{1}
$$

For every physical ordinary label on either weight lattice with

$$
\lambda_3>4,\qquad n\ge BR^{3/2},
\tag{2}
$$

the actual signed restriction satisfies

$$
\boxed{\sigma_{\mathrm p}(H_{3,\lambda,\chi})\cap[0,E_*]
=\varnothing.}
\tag{3}
$$

In particular, every point eigenpair in these ordinary sectors obeys

$$
\boxed{\lambda_1\le D+C(1+E)^{3/2}.}
\tag{4}
$$

The lower tail need not remain fixed. At a fixed \(1<s<5/4\), after choosing the constants in (1)–(2), the stronger resolvent estimate is

$$
\sup_{\substack{0\le\operatorname{Re}z\le E_*\\
0<|\operatorname{Im}z|\le1}}
\|\rho^{-s}(H_{3,\lambda,\chi}-z)^{-1}\rho^{-s}\|
\le C_s\left(R^{2-2s}+\frac{R^2}{n^2}\right),
\qquad \rho=\langle X\rangle.
\tag{5}
$$

Incoming and outgoing strong weighted boundary inverses exist throughout this interval, including inherited thresholds. A single choice \(s=9/8\) suffices for (3). Larger weights follow by multiplication.

This improves the earlier sufficient condition \(\lambda_1-D\gtrsim(1+E_*)^9\). It does not bound the energy of point states at a fixed label, and it does not address ordinary labels with \(\lambda_3\le4\).

The accepted [exact positive-energy Clifford decomposition](ordinary-superspin-threshold-relation.md) gives the corresponding necessary condition

$$
\kappa_1\le D'+C(1+E)^{3/2},
\qquad \kappa_3>6,
\tag{4a}
$$

for a point state of exact superspin \(\kappa\), in either canonical conjugation sign. Every ordinary constituent of \(F_{256}\otimes V_\kappa\) has \(\lambda_3\ge\kappa_3-2>4\) and \(\lambda_1\ge\kappa_1-2\). Thus (3) excludes the entire ordinary support when (4a) fails. This is a consequence on the actual reducing spectral spaces; no local cutoff is assigned an exact superspin label.

## Complete internal window

Let

$$
A_2=H_2|_{\Pi_{>2}},\qquad
P_L=\mathbf1_{[0,8L]}(A_2),
\tag{6}
$$

where \(\Pi_{>2}\) is the entire physical internal sum with second row greater than two. The raw ordinary vacuum-channel selection gives
\(\mu_2\ge\lambda_3-2>2\), so (6) contains every low internal state needed by any label in the theorem.

The new window-tail estimate controls \(P_L\), its first two coordinate derivatives and every fixed polynomial multiplier outside \(r\ge AL\) by an exponentially small quantity

$$
\operatorname{poly}(L,r)
\exp\!\left[-c\bigl(r-C_0L\bigr)^{3/2}\right].
\tag{7}
$$

The estimate is an operator norm on the full internal window. Its proof first obtains a uniform Agmon estimate for each exact eigenvector and then uses the polynomial rank bound for (6). It does not treat a general spectral-window vector as an eigenvector.

Use the same invariant internal cutoff \(\theta(B/r)\), fast section, and Gram normalization as in the accepted physical embedding. On the discarded internal support, \(|B|\ge c_\theta r\). Increasing \(A\) makes (7) apply there. Consequently the cutoff and Gram errors, with the coordinate derivatives through order two and fixed polynomial factors required below, are exponentially small on \(r\ge R\), uniformly in \(L\). This replaces the earlier fixed-order bound \(L^9r^{-8}\), which could not be made small at \(r\asymp L\) after the weighted inversions.

The exact orthogonality of the extracted complementary coefficient to the cut window is unchanged. The high internal part has energy at least \(8L\). The regular singleton vacuum is absent uniformly for every \(\lambda_3>4\), while its fast complement and the noncommuting part have the accepted growing gaps. Thus the physical complementary form obeys

$$
L_{\mathrm c}-\operatorname{Re}z\ge cL,
\qquad
q_{L_{\mathrm c}-\operatorname{Re}z}\asymp q_{L_{\mathrm c}},
\tag{8}
$$

on the actual exterior with its minimal Dirichlet form domain, provided \(A\) is large enough. The constants do not depend on a magnetic dimension or on an admitted channel count.

There is no need to stabilize a finite list of relative angular degrees as \(\lambda\) varies. All center derivatives will remain in the full center graph, and the free inverse is uniform over those degrees.

## Normalized graph

On a retained local annulus \(r\asymp t\), define

$$
x_L(f)^2=\|f\|^2+L^{-1}\|\nabla_yf\|^2.
\tag{9}
$$

For a vector in (6), with \(K=H_2-\Delta_y/2\),

$$
m(f)=q_K[f]^{1/2}\le C\sqrt L\,x_L(f),
\qquad \|f\|\le x_L(f).
\tag{10}
$$

On the full exterior, put

$$
\begin{aligned}
\|f\|_{X_{-s,L}}^2
&=\|r^{-s}f\|^2+L^{-1}\|r^{-s}\nabla_yf\|^2,\\
Y_{s,L}&=(X_{-s,L})^*.
\end{aligned}
\tag{11}
$$

The domain in \(X_{-s,L}\) has zero inner trace. Differentiating the weight in the equivalent weighted Sobolev norm adds only a factor \(1/(\sqrt L\,r)\). The source dual in (11) is essential: it is not the dual of the oppositely weighted graph.

The complete free Dirichlet inverse on this graph satisfies

$$
\|G_{0,L}(z)\|_{Y_{s,L}\to X_{-s,L}}
\le C_sR^{2-2s},
\qquad |z-e_a|\le C L.
\tag{12}
$$

This includes all internal energies \(e_a\le8L\), all relative harmonics, all multiplicities, and zero or closed free channels. The scalar critical bound and two energy estimates prove (12). The source contact term is \(O(L^{-1}R^{-2s})\), which is smaller than the displayed bound by \(1/(LR^2)\).

## Interior form error

Retain the energy factors in the actual local Schur identity before using (10). The accepted estimate is

$$
\begin{aligned}
|V_{z,t}(f,f)|
\le C\bigl[
&t^{-3}m^2+t^{-5/2}m\|f\|+t^{-3}\|f\|^2\\
&+L t^{-4}m^2+L t^{-3}\|f\|^2
\bigr]
\tag{13}
\end{aligned}
$$

for an interior retained input. It follows from
\(\|Z_z\|\le C(t^{-3}+L/t)\) in the complementary charge near-isometry and the unchanged raw charge blocks. Choosing \(t\ge AL\) fixes its inverse uniformly.

Equations (10) and (13) give

$$
|V_{z,t}(f,f)|
\le C\left(
\sqrt L\,t^{-5/2}+Lt^{-3}+L^2t^{-4}
\right)x_L(f)^2.
\tag{14}
$$

The discarded-window terms from (7) are added separately and are smaller than any of the required bounds. Equation (14) retains the mixed \(m\|f\|\) term at its actual size. Replacing all terms at the outset by an unnormalized \(L^2t^{-5/2}H^1\) bound would lose the improvement.

The second elimination of the high internal slow space also respects this scale. An arbitrary high test \(g\) satisfies
\(\|g\|\le C L^{-1/2}m(g)\). Polarizing the actual mixed Schur identity, with the low input still in the interior, bounds its low-to-high functional by

$$
C t^{-5/2}x_L(f)m(g),\qquad t\ge AL.
\tag{15}
$$

For example, the \(t^{-3}m(f)m(g)\) coefficient is
\(\sqrt L\,t^{-3}\le t^{-5/2}\), and the \(L t^{-4}\) term has the same property. The high inverse is uniformly bounded in its \(m\)-graph by the relative gap. Its additional low form is therefore \(O(t^{-5})x_L(f)^2\), harmless in (14).

## Microscopic Dirichlet collar

The first annulus cannot use interior suppression at a macroscopic distance from its inner boundary. Its different treatment is the second essential change.

Fix a finite integer \(N\) and then a large constant \(b\). At \(t=R\), take the collar width

$$
d=b\,t^{-1/2}.
\tag{16}
$$

The constants \(N,b\) are chosen before \(A\); none depends on \(L\). Write a zero-trace retained vector as \(f=f_{\mathrm n}+f_{\mathrm a}\), where the near part is supported within distance \(2d\) of the boundary and the away part vanishes within distance \(d\). The one-dimensional Dirichlet inequality gives

$$
\|f_{\mathrm n}\|\le C d\|\nabla_yf\|,
\qquad
\|\nabla_yf_{\mathrm n}\|+\|\nabla_yf_{\mathrm a}\|
\le C\|\nabla_yf\|.
\tag{17}
$$

These estimates include the derivatives of the splitting cutoff. The radial measure is uniformly comparable across this thin collar, since \(d/t\) is bounded and small after the fixed choices.

Let \(B_{\mathrm f}\) denote the fast off-diagonal charge block and \(\Pi_{\mathrm{bd}}\) the projection onto the nullspace of the adjoint of the minimal complementary charge. The raw estimate is

$$
\|B_{\mathrm f}v\|
\le C\bigl(t^{-3/2}m(v)+t^{-1}\|v\|\bigr).
\tag{18}
$$

For the near part, (10), (16)–(18), and \(t\ge L\) imply

$$
\|B_{\mathrm f}f_{\mathrm n}\|
\le C(1+b)\sqrt L\,t^{-3/2}x_L(f).
\tag{19}
$$

For the away part, the same exact minimal/maximal-domain argument as in the accepted collar proof gives one suppression factor
\(C_Nt^{-1/2}d^{-1}=C_N/b\) per nested cutoff. The other boundaries retain their macroscopic collars. Therefore, with
\(\eta_{N,b}=C_Nb^{-N}\),

$$
\|\Pi_{\mathrm{bd}}B_{\mathrm f}f_{\mathrm a}\|
\le \eta_{N,b}\,t^{-1}x_L(f).
\tag{20}
$$

One may first fix \(N\), then increase \(b\) to make \(\eta_{N,b}\) as small as required. No limit in a collar whose width is smaller than the charge gap length is used.

The missing near-isometry term in the low Schur form is consequently bounded by

$$
\|\Pi_{\mathrm{bd}}B_{\mathrm f}f\|^2
\le C t^{-2}
\left((1+b)^2\frac Lt+\eta_{N,b}^2\right)x_L(f)^2.
\tag{21}
$$

Although this is only an inverse-square bound, it occurs solely on the first radial block and its coefficient can be made small. First choose \(b\) for (20), then choose \(A\) large compared with \((1+b)^2\).

The high internal elimination does not magnify (21). For an arbitrary high test,

$$
\|B_{\mathrm f}g\|\le C t^{-1}L^{-1/2}m(g).
\tag{22}
$$

Thus the extra mixed boundary functional has norm at most

$$
C t^{-2}L^{-1/2}
\left((1+b)\sqrt{L/t}+\eta_{N,b}\right)x_L(f)
\tag{23}
$$

in the high \(m\)-graph dual. Its Schur square has an extra factor \(t^{-2}/L\) relative to (21). The remaining mixed terms are already covered by (15).

## One exterior inverse

All preceding forms use the same cut, Gram-normalized physical projection. The accepted global complementary resolvent comparison applies with the gap (8). Its radial and transverse distance-weight estimates have a fixed exponential rate, uniformly for \(L\ge1\). The finitely many polynomial factors introduced by the energy-normalized graphs are dominated by that exponential. The internal-window error (7) has the same property.

Polarization of (14), the first-block bound (21), and the exponentially small separated blocks therefore gives one global exact retained perturbation

$$
F_{\lambda,z}=K_{\lambda,L}-z+V_{\lambda,z},
\tag{24}
$$

with

$$
\begin{aligned}
\|V_{\lambda,z}\|_{X_{-s,L}\to Y_{s,L}}
\le C_s\bigl[
&\sqrt L\,R^{2s-5/2}
+LR^{2s-3}+L^2R^{2s-4}\\
&+\left((1+b)^2L/R+\eta_{N,b}^2\right)R^{2s-2}
\bigr]+\epsilon_A R^{2s-2}.
\tag{25}
\end{aligned}
$$

Here \(\epsilon_A\to0\) as \(A\to\infty\), uniformly in \(L\ge1\), accounts for the cutoff and global comparison errors. The restrictions \(1<s<5/4\) ensure summability of the interior dyadic terms. The inverse-square contribution is confined to the first block, so it introduces no nondecaying infinite dyadic sum.

Combining (12) and (25) at \(R=AL\) gives

$$
\|G_{0,L}V_{\lambda,z}\|
\le C_s\left[
A^{-1/2}+A^{-1}+A^{-2}
+(1+b)^2A^{-1}+\eta_{N,b}^2+\epsilon_A
\right].
\tag{26}
$$

Choose \(N,b,A\), in that order, to make the right side less than \(1/2\). The Neumann inverse is then uniform throughout the stated nonreal strip and has the free boundary limits. It retains all open, closed and threshold channels.

The full physical reconstruction costs no additional power of \(L\). In the complementary form norm \(\mathcal D_{\mathrm c}\), (8) gives

$$
\|\mathcal R_{\mathrm c}s\|_{\mathcal D_{\mathrm c}}
\le C L^{-1/2}\|s\|,
\qquad
\|v\|\le C L^{-1/2}\|v\|_{\mathcal D_{\mathrm c}}.
\tag{27}
$$

The retained upper form is \(q_H[\mathcal I f]\le CLx_L(f)^2\). Hence its Hamiltonian coupling has norm \(O(\sqrt L)\) from \(X_L\) to \(\mathcal D_{\mathrm c}^*\). In the source extraction this cancels the first factor in (27); in reconstruction it cancels the second. The weighted estimates have the same constants because the radial weights commute with the projection and their normalized derivative costs are bounded.

Consequently the exact full physical exterior inverse satisfies

$$
\|\mathscr R_{\mathrm{ext},\lambda}^{\pm}(z)\|_{L_s^2\to L_{-s}^2}
\le C_sR^{2-2s}.
\tag{28}
$$

Its direct complementary term is only \(O(L^{-1}R^{-2s})\). This proves that a linear-in-energy exterior onset is sufficient for this complete vacuum/internal-window construction. The separate earlier obstruction shows that an onset \(o(E)\) cannot work for this projection class.

## Angular core and gluing

The enclosing compact core has radius at most \(C_0R\). The finite fermionic angular shift gives \(D\) such that, in every ordinary label under consideration,

$$
\operatorname{Re}q_{H-z}[u]
\ge\frac14\|\nabla u\|^2+
\left(c\frac{n^2}{R^2}-C_FR-E_*\right)\|u\|^2.
\tag{29}
$$

This uses the first-row Casimir lower bound, the nonnegative quartic potential and the actual linear Yukawa bound. It has no lower-tail-dependent coefficient. At \(n\ge BR^{3/2}\), a sufficiently large fixed \(B\) makes the last term at least \(c'n^2/R^2\). The core Dirichlet inverse obeys

$$
\|R_{\mathrm{int},\lambda}f\|
\le C\frac{R^2}{n^2}\|f\|,
\qquad
\|\nabla R_{\mathrm{int},\lambda}f\|
\le C\frac Rn\|f\|.
\tag{30}
$$

Use invariant cutoffs at fixed multiples of \(R\). The interior commutator then has \(L_s^2\)-norm at most \(CR^s/n\). For the exterior commutator, its field is homogeneous in an intervening collar. The exact localized energy identity from (29), applied with two nested scaled cutoffs, gives

$$
\|u\|_{U_{\mathrm{inner}}}\le Cn^{-2}\|u\|_{U_{\mathrm{outer}}},
\qquad
\|\nabla u\|_{U_{\mathrm{inner}}}
\le \frac C{Rn}\|u\|_{U_{\mathrm{outer}}}.
\tag{31}
$$

After the two collar weights, the exterior commutator is bounded by
\(CR^{2s-2}n^{-1}\) times the norm in (28), hence by \(C/n\). The exact gluing error is therefore

$$
\|K_{\lambda,z}\|_{L_s^2\to L_s^2}
\le C_s\frac{R^s+1}{n}.
\tag{32}
$$

Since \(s<5/4<3/2\), condition (2) makes (32) less than \(1/2\) after increasing \(B\). The same source-free collar estimate supplies outgoing and incoming uniqueness, as in the accepted high-row gluing argument. The glued inverse is the physical resolvent in the nonreal strip and has the stated boundary values. Its norm is the sum of (28) and the first estimate in (30), proving (5).

A uniform weighted resolvent bound through a real energy excludes a point eigenvalue there: the nonzero weighted eigenprojection would otherwise give a pole of size \(1/|\operatorname{Im}z|\). This proves (3), and (1)–(2) yield (4).

## Scope

The improvement comes from three specific changes: an exponentially localized growing internal window, normalization of both free graph derivatives by \(\sqrt L\), and a first Dirichlet collar of width \(b/\sqrt R\). Omitting any one of these leaves the old energy loss uncontrolled.

The constants are not numerically evaluated, and no optimal angular coefficient is asserted. The energy exponent \(3/2\) matches the radius \(R\asymp E\) and the core balance \(n^2/R^2\asymp R\) in this proof. This is not a proof that point states occur near that boundary.

The remaining candidate positive states include every fixed ordinary label, labels with \(\lambda_1\lesssim(1+E)^{3/2}\), and the low-third-row sectors. Thus this theorem narrows the simultaneous energy/angular region without deciding the original all-rank unboundedness assertion.
