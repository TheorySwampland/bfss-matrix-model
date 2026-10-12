# Fixed-tail channel current

Date: 2026-10-12. Status: a uniform bounded-window Feshbach deduction and an actual localized current at the centrifugal scale. The global center-dilation estimate identified below remains unproved. These deductions have not been independently reviewed.

The separate [high-row resolvent construction](fixed-tail-high-row-resolvent.md) now uses the uniform form below with an all-angular free inverse and a compact barrier. It establishes a uniform actual inverse at fixed energy ceiling without the unproved differentiated-Feshbach estimate. The current route's distinct limitations below are retained.

## Result

Fix an ordinary SU(3) tail $(b,m,r_4)$ with $m>4$, either weight lattice, and an energy ceiling $E_{\max}$. Write $\lambda_n=(n,b,m,r_4)$. A single bounded internal spectral window and a single sufficiently distant exterior can be used for the exact energy Feshbach forms of this entire angular tower. Their interaction estimate has constants independent of $n$ when every center derivative remains in the full center $H^1$ graph.

For each of the two stable sign patterns, the retained channels are eventually a fixed finite list

$$
(e_a,\ell_a(n))=(e_a,n+d_a),
\tag{1}
$$

including closed channels, with fixed offsets and multiplicities. At $r=ns$, $h=1/n$, the exact radial form is

$$
\boxed{\begin{aligned}
F_{E,h}={}&\operatorname{diag}_a\left[
-\frac{h^2}{2}\partial_s^2+e_a-E
+\frac1{2s^2}
+h\frac{2d_a+7}{2s^2}
+h^2\frac{(d_a+3)(d_a+4)}{2s^2}
\right]+\mathcal V_{E,h},\\
\mathcal V_{E,h}:H_h^1\longrightarrow H_h^{-1},
&\qquad\|\mathcal V_{E,h}\|\le C_{a_0,a_1,E_{\max}}h^{5/2}
\quad(a_0<s<a_1).
\end{aligned}}
\tag{2}
$$

The displayed matrix coefficients through order $h^2$ are exact. The remainder includes the actual BFSS polynomial interaction, projection geometry, and the full complementary inverse; it is not a bare-channel approximation.

For a bounded current $A_h$ with compact radial and momentum support, the actual interaction contributes only

$$
\left|\frac1h\langle u,[\mathcal V_{E,h},iA_h]u\rangle\right|
\le C h^{3/2}\|u\|_{H_h^1}^2.
\tag{3}
$$

This estimate does not require differentiability of $\mathcal V_{E,h}$ under dilation. In a region where the current symbol is $s\xi$, the leading diagonal current is $\xi^2+s^{-2}>0$. Thus the actual channel system has a repulsive principal current at $r\asymp n$.

This local current does not give an evaluated bound $n\le N(E)$ for point eigenstates. Extending it over the entire exterior, particularly into a threshold component at $r/n\to\infty$, needs the uniform differentiated Feshbach estimate specified below. The already established finite total point count below every ceiling gives qualitative angular finiteness; it is not being reproved here.

## One window for the tower

The raw ordinary channel selection gives $\mu_2\ge m-2>2$. Hence every retained internal state belongs to the physical SU(2) reducing sum $\Pi_{>2}$, whose entire form inclusion is compact. Choose once

$$
\Pi_\Lambda=\mathbf1_{[0,\Lambda]}(H_2|_{\Pi_{>2}}),
\qquad
H_2(1-\Pi_\Lambda)>E_{\max}+4\delta
\tag{4}
$$

for one fixed $\delta>0$. Its rank is finite and independent of the first row. All its eigenfunctions have the established internal decay and finite graph derivatives.

Use exactly the cut, Gram-normalized physical embedding of [global exterior Feshbach reduction](global-exterior-feshbach.md). The extension from one finite ordinary sum to the present tower changes none of its constants for the following reasons.

* The internal Schwartz constants and every coefficient derivative used in the embedding concern the fixed finite window (4).
* The actual local retained and complementary charge estimates in [threshold local Schur comparison](threshold-local-schur-comparison.md) bound all center derivatives in $q_K$, rather than replacing an angular derivative by an angular eigenvalue in the constant.
* The regular singleton vacuum is absent uniformly for every ordinary type with third row greater than four. Its complementary gap, the noncommuting-region gap, and the invariant localization costs have no first-row dependence.
* The exact internal orthogonality to (4), the complementary resolvent coercivity, and the radial exponential separation estimate are unchanged. Their proofs use radial weights commuting with the same projection.

Therefore the same fixed interface gives the actual complementary gap above $E_{\max}$ and, on every tower member,

$$
F_{n,E}=K_{n,\Lambda}-E+V_{n,E},
$$

$$
|V_{n,E}(v,u)|
\le C_{E_{\max},q,\Lambda}
\|r^qu\|_{H_y^1}\,
\|r^{-q-5/2}v\|_{H_y^1},
\tag{5}
$$

with a common constant for each prescribed finite weight interval. Exponentially small separated radial blocks are included. This is a uniformity statement for the form reduction, not for the free outgoing inverse: the latter has large centrifugal turning radii and cannot use the fixed-label Hankel constants uniformly in $n$.

No uniform finite count of the magnetic states in $V_{\lambda_n}$ is needed. Rotation invariance factors out that representation, and (5) is an operator/form norm statement on its multiplicity space. Clebsch–Gordan identifications are unitary and introduce no dimension factor.

## Exact angular shift and its scale

The fixed-window version of [first-row threshold stability](first-row-threshold-stability.md) applies to every member of (4), rather than only to threshold minimizers. The harmonic multiplicity polynomial acquires exactly one factor of its degree variable when the first row increases by one. The finite relative fermion module is handled by its stable finite tensor-product decomposition. Consequently the full channel list at $(n+1,-\chi)$ is obtained from that at $(n,\chi)$ by replacing $\ell$ with $\ell+1$; along a fixed sign, use the step $n\mapsto n+2$. This proves (1), including angular multiplicities and closed retained levels.

There is a quantitative bound on the possible offsets. The actual internal coercivity used in [low-third-row separated gluing](low-third-row-separated-gluing.md) gives

$$
H_2|_\mu\ge c\mu_1^{2/3}-C\qquad(\mu_2>2).
$$

Hence any internal state in (4) has $\mu_1\le C_0(1+\Lambda)^{3/2}$. The tensor-product first-row inequalities with the relative Clifford module give

$$
n-\mu_1-2\le\ell\le n+\mu_1+2.
$$

Thus

$$
\boxed{|d_a|\le L_\Lambda,
\qquad L_\Lambda=C_0(1+\Lambda)^{3/2}+2.}
\tag{6}
$$

This bounds the angular offset using actual internal energy control; it does not bound $n$ itself. A stable representation onset can be selected from the fixed finite internal list and lower tail. No internal eigenvalue needs to be approximated for the exact shift statement.

After the nine-dimensional radial unitary $u_a(r)=r^4f_a(r)$, the free center operator is

$$
-\frac12\partial_r^2+
\frac{(\ell_a+3)(\ell_a+4)}{2r^2}.
\tag{7}
$$

Substitution of $\ell_a=n+d_a$ and $r=ns$ gives every displayed coefficient in (2). On a compact positive $s$ interval, the physical center graph becomes the semiclassical graph

$$
\|u\|_{H_h^1}^2=\|u\|^2+\|h\partial_su\|^2,
\tag{8}
$$

with equivalent norms uniformly for large $n$: the angular graph term is $(1+O(h))/s^2$ and the internal window is fixed. Equation (5), or its annular version, therefore gives the $h^{5/2}$ remainder in (2). The finite internal channel energies and all degeneracies remain explicit in that matrix.

## Bounded center current

Choose a real scalar symbol $a(s,\xi)$ supported in a compact subset of $(0,\infty)\times\mathbb R$ and let $A_h$ be its symmetric quantization, acting identically on the finite channel fiber. Equivalently one may use compact radial cutoffs around a symmetrized product of $s$ and a smooth compactly supported multiplier of $hD_s$. Both constructions are bounded on $H_h^1$ with an $h$-independent norm.

The commutator of the Hermitian form $\mathcal V_{E,h}$ is defined by its two pairings with $A_hu$. Equation (2) gives

$$
\begin{aligned}
\left|\frac1h\langle u,[\mathcal V_{E,h},iA_h]u\rangle\right|
&\le\frac2h\|\mathcal V_{E,h}\|_{H_h^1\to H_h^{-1}}
\|u\|_{H_h^1}\|A_hu\|_{H_h^1}\\
&\le C h^{3/2}\|u\|_{H_h^1}^2.
\end{aligned}
\tag{9}
$$

For cutoff currents acting on a full exterior vector, the near radial blocks obey the same estimate and the distant blocks are controlled by the exponential estimate in (5). The current is taken away from the artificial inner boundary. This argument never differentiates an unknown complementary eigenfunction or assumes that a small form has a small derivative.

The principal channel symbols are

$$
p_a(s,\xi)=e_a+\frac{\xi^2}{2}+\frac1{2s^2}.
\tag{10}
$$

Where $a=s\xi$ and the cutoffs are constant, direct commutation of (7) gives

$$
\frac{i}{h}[P_{a,h},A_h]
\quad\text{with symbol}\quad
\xi^2+
\frac{1+h(2d_a+7)+h^2(d_a+3)(d_a+4)}{s^2}.
\tag{11}
$$

Here $P_{a,h}$ is the displayed free diagonal operator in (2). With general smooth cutoffs, the leading symbol is $\{p_a,a\}$, and the usual cutoff commutators are retained. Formula (11) also follows directly from $i[-\partial_r^2/2,A_r]=-\partial_r^2$ and $i[c/r^2,A_r]=2c/r^2$, with $A_r=(rp_r+p_rr)/2$ and $A_h=hA_r$ before inserting the cutoffs.

The principal energy surface has no stationary point at finite $s$: its radial momentum derivative is $s^{-3}>0$. A closed channel $e_a>E$ has no such energy surface, and a threshold channel $e_a=E$ reaches it only at $s=\infty$. An open channel has the ordinary centrifugal turning point. These are statements about the actual leading channel system, with its interaction-current error bounded by (9); they do not evaluate the first nonzero off-diagonal scattering coefficient hidden in $\mathcal V_{E,h}$.

## Exact dilation derivative to be controlled

An unbounded center dilation would remove the compact radial cutoff, but (9) alone does not justify that step. The exact block formula identifies the missing estimate without replacing the BFSS interaction by a scalar potential.

Transport the physical projection and its complement with a differentiable unitary frame that preserves their domains, so that the projection is fixed in that frame. At fixed $E$, write the actual Hamiltonian form blocks as $A,B,L$ and let

$$
R_E=(L-E)^{-1},\qquad
F_E=A-E-B^*R_EB,\qquad
\mathcal T_E=\binom{I}{-R_EB}.
$$

For a valid infinitesimal transport, differentiation gives the exact identity

$$
\boxed{\quad
\dot F_E
=\dot A-\dot B^*R_EB-B^*R_E\dot B
+B^*R_E\dot L R_EB
=\mathcal T_E^*\dot H\mathcal T_E.
\quad}
\tag{12}
$$

The dot includes the connection of the moving physical projection and all gauge-slice and density terms. For a block-compatible current it is the corresponding form commutator. This is a fixed-energy derivative; the separate energy derivative $\partial_EF_E=-\mathcal T_E^*\mathcal T_E$ cannot replace it.

The leading physical center transport rescales the center by $y\mapsto e^ty$ and the scalar fast coordinate by $z\mapsto e^{-t/2}z$, keeping the internal block fixed. The latter scaling is necessary because the actual scalar fast frequency is $\sqrt{3/2}|y|$. Its derivative acts on the fast kinetic, quadratic potential, and Yukawa terms together. It is not just $y\cdot\partial_y$ applied to a multiplication remainder. Restoring the exact projection and the intrinsic gauge slice is precisely what produces the four terms in (12).

A sufficient next estimate is the uniform physical form bound

$$
\left|[V_{n,E},iA_y](u,u)\right|
\le C\left(
\|r^{-3/2}\nabla_yu\|^2
+\|r^{-5/4}u\|^2
\right)
\tag{13}
$$

on the full distant exterior, with the appropriate nonlocal interpretation and a cutoff version stable under removal of the cutoff. Equivalent weighted graph formulations are possible. It would retain the expected $r^{-3}$ kinetic correction and $r^{-5/2}$ scalar correction under the center current. The existing undifferentiated estimates prove neither (13) nor a sign for the term $B^*R_E\dot L R_EB$ separately.

To obtain (13) from the actual charge Schur proof, one must control the differentiated complementary inverse and projection while preserving the cancellation of the raw fast coupling. In the notation of that proof, the required issue is the derivative of

$$
CR_EC^*=I-\Pi_{\ker C^*}+O_E(r^{-1})
$$

paired with the actual source $Bf$, including the differentiated boundary-cokernel suppression. A bound on the displayed undifferentiated error is not a bound on its derivative. Finite parameter derivatives of the known fast section control some of these terms, but do not by themselves supply the global complementary-resolvent current estimate.

## Quantitative boundary of the result

The current error (9) is small at every fixed centrifugal annulus. It is not uniform after sending $s=r/n$ to infinity. A direct first-order weak-current estimate from a residual of size $r^{-5/2}$ paired with an unbounded dilation of size $r$ gives a scalar loss of order $r^{-3/2}$. In a threshold fiber the available center-angular current is of order $n^2r^{-2}$; the ratio of those two bounds grows like $r^{1/2}/n^2$. No choice of large but fixed $n$ absorbs that loss at all radii.

This pinpoints an actual remaining analytic issue, rather than a missing representation label or a generic radiation counterexample. The proven output is the uniform matrix expansion (2), the energy-dependent offset bound (6), and the actual bounded-current error (9). A global estimate such as (13), together with the physical core and interface current, is needed to turn the repulsive leading symbol into an evaluated angular exclusion bound or a nonzero actual radiation margin. No such bound or margin is claimed here.
