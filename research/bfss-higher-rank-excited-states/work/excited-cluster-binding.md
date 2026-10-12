# Excited cluster binding

Date: 2026-10-12. The unit [ENTRY.md](../ENTRY.md) and current [STATUS.md](../STATUS.md) were read in full before this exploration. The supplied exact SU(2) positive eigenstates are accepted. The question here is whether adding a singleton can bind to one of them, producing exact higher-rank eigenstates rather than molecular resonances.

Batch-008 update: [channel-orbit-energy.md](channel-orbit-energy.md) now proves that every asymptotically minimum-threshold channel with $\Lambda_3>0$ has $\ell/k\to\Lambda_1$, including the three-row rectangle. It also derives its sharp internal-energy cost at low relative degree. The [full exterior comparison](high-spin-exterior-barrier.md) supplies an actual annular inequality and identifies the missing threshold-relative complement estimate; the tail assumptions below remain conditional. A separate [growing-radius escape theorem](growing-radius-eigenstate-escape.md) proves a quantitative necessary spatial scale for hypothetical rectangular subthreshold eigenstates.

## Result

Long-range attraction is present for classical bosonic SU(2) backgrounds: the finite-rank one-loop monopole coefficient is nonnegative and obeys an explicit upper bound proportional to the square of the bosonic energy. However, that is a statement about a classical one-loop symbol, not positivity of the corresponding full quantum operator with fermions.

Even under favorable quantum assumptions, the separated high-spin molecular construction has a sharp centrifugal obstruction. In a four-row SU(3) rotation family with fourth label $J$, an SU(2)+1 channel needs relative orbital degree at least $J-O(1)$. With the natural semiclassical scales $E_J\asymp J^{4/3}$ and cluster radius $a_J\asymp J^{1/3}$, an attractive coefficient $C_J=O(E_J^2)$ cannot bind an exterior wavefunction supported at $r\geq\kappa a_J$: its dimensionless strength is $O(J/\kappa^5)$, while the critical coupling grows as $J^2$.

Low orbital degree behaves differently. A growing attractive coefficient can produce many levels below the selected excited-cluster threshold. But increasing the internal radial excitation in one fixed symmetry type leaves lower same-type cluster thresholds open. The small long-range binding shifts do not place those levels below the bottom of all channels. This supplies a plausible resonance mechanism, not the requested exact point spectrum.

No new BFSS eigenvalue is established. A core-supported trial mixing several exact channel components remains a possible route for SU(3), provided its energy can be compared with the lowest allowed essential threshold. At $N\geq5$, the already established zero thresholds in every known joint symmetry sector prevent this below-threshold mechanism from proving the all-rank assertion.

## Channel formulation

Let $\Phi_j$ be an exact normalized SU(2) eigenvector of energy $E_j>0$, including its full rotation representation and fermionic polarization. Write $r$ for the separation between the center of mass of this block and the singleton. In the problem's normalization the two block masses are $2$ and $1$, so the relative reduced mass is

$$
\mu=\frac23.
$$

In a separated channel, the intended trial has the schematic form

$$
\Phi_j(Y)\,f(r)\,\Omega_{\rm fast}(Y,r;z),
$$

with gauge and total-rotation projection understood. A diagonal effective Hamiltonian might have the form

$$
E_j-\frac{1}{2\mu}\Delta_{\mathbb R^9}
-\frac{C_j}{r^7}
+\text{multipole, derivative, and channel-mixing terms}.
$$

Three separate questions are required:

1. Is $C_j$ positive for the exact fermionic quantum state, and what uniform estimates control its growth?
2. Does the relative operator have a level below $E_j$?
3. Is the resulting total energy below the minimum threshold over **all** channels allowed by the exact total symmetry?

The second question does not answer the third. Moreover, a scalar diagonal effective potential omits transitions to other internal states. An exact spectral argument must control these transitions as well.

## Long-range source

[Kabat and Taylor, hep-th/9711078, §3 and Eq. (13)–(14)](https://arxiv.org/html/hep-th/9711078) derive the leading one-loop interaction between finite matrix blocks. With a stationary singleton probe and $R=1$ in their conventions,

$$
V_{\rm 1\,loop}(r)=-\frac{5}{128r^7}W,
$$

where $W$ is a fourth-order expression in $F_{0i}=P_i$ and $F_{ij}=i[X_i,X_j]$.

The often used replacement of this coefficient by a universal constant times $E^2$ is not an exact finite-rank statement. [Taylor and Van Raamsdonk, hep-th/9712159v2, §2.5 and §6](https://arxiv.org/html/hep-th/9712159v2) derive that simplification in a large-rank classical membrane regime and explicitly retain finite-rank corrections to the static and spin-orbit terms. Their expansion assumes separation much larger than the source size and suitably slow relative motion.

Full fermionic background currents are addressed in [Taylor and Van Raamsdonk, hep-th/9812239](https://arxiv.org/abs/hep-th/9812239). These formulas are a starting point for the required quantum calculation; they do not by themselves identify the coefficient with the square of an exact SU(2) eigenvalue or establish its positivity on every excited state.

### Classical SU(2) sign

There is a useful finite-rank result stronger than a mere dimensional estimate. It applies to a bosonic classical SU(2) background and follows directly from the fourth-order expression just cited.

Choose $t_a=\sigma_a/\sqrt2$, so $\operatorname{Tr}(t_at_b)=\delta_{ab}$. The expression for $W$ can be rewritten as

$$
W=24\,\operatorname{STr}
\left[
\operatorname{tr}_{L}(F^4)
-\frac14(F_{\mu\nu}F^{\mu\nu})^2
\right],
$$

where $\operatorname{STr}$ symmetrizes the four color factors and $\operatorname{tr}_{L}$ contracts Lorentz indices. Expanding this symmetrized expression recovers the two orderings in the quartic Lorentz contraction and the two orderings in the squared quadratic contraction of the original formula.

The Pauli identity gives

$$
\operatorname{STr}(t_at_bt_ct_d)
=\frac16
\left(
\delta_{ab}\delta_{cd}
+\delta_{ac}\delta_{bd}
+\delta_{ad}\delta_{bc}
\right)
=\frac52\int_{S^2}u_au_bu_cu_d\,d\omega(u),
$$

with normalized area measure $d\omega$.

Write $X_i=x_i^at_a$ and $P_i=p_i^at_a$. Projecting the field strength onto a color unit vector $u$ gives an ordinary electromagnetic field with electric vector

$$
e_i(u)=p_i\cdot u
$$

and spatial magnetic two-form

$$
B_{ij}(u)=-\sqrt2\,u\cdot(x_i\times x_j).
$$

For each $u$, choose two orthonormal color vectors perpendicular to $u$. Then $B(u)$ is the wedge of the corresponding two spatial coordinate vectors, times $-\sqrt2$. It is therefore decomposable and has spatial rank at most two.

Let $b(u)^2=\sum_{i<j}B_{ij}(u)^2$, and let $e_\perp(u)$ denote the electric component perpendicular to the magnetic two-plane. In an orthonormal frame adapted to that plane, direct Lorentz contraction gives

$$
\operatorname{tr}_{L}(F(u)^4)
-\frac14(F_{\mu\nu}(u)F^{\mu\nu}(u))^2
=\left(|e(u)|^2-b(u)^2\right)^2
+4b(u)^2|e_\perp(u)|^2.
$$

Consequently,

$$
W=60\int_{S^2}
\left[
\left(|e|^2-b^2\right)^2+4b^2|e_\perp|^2
\right]\,d\omega
\geq0.
$$

This sign uses the special decomposability of a color-projected SU(2) commutator. A general higher-rank magnetic field can have more than one magnetic plane, so this argument does not automatically extend to an arbitrary matrix block.

There is also a simple upper bound. Let $\mathsf X$ and $\mathsf P$ be the $9\times3$ real coefficient matrices and set

$$
S=\mathsf X^T\mathsf X,\qquad
T=\mathsf P^T\mathsf P,\qquad
Q=T+2\,\operatorname{cof}S.
$$

Then $|e(u)|^2+b(u)^2=u^TQu$, $Q\geq0$, and

$$
\operatorname{Tr}Q=2H_b,
\qquad
H_b=\frac12\operatorname{Tr}T+\operatorname{Tr}(\operatorname{cof}S).
$$

Using $|e_\perp|^2\leq|e|^2$ and the spherical fourth moment,

$$
\begin{aligned}
W
&\leq60\int_{S^2}(u^TQu)^2\,d\omega\\
&=4\left[(\operatorname{Tr}Q)^2+2\operatorname{Tr}(Q^2)\right]\\
&\leq12(\operatorname{Tr}Q)^2
=48H_b^2.
\end{aligned}
$$

Thus the finite-SU(2) bosonic one-loop coefficient satisfies

$$
\boxed{\qquad
0\leq C_b:=\frac5{128}W\leq\frac{15}{8}H_b^2.
\qquad}
$$

This is a classical algebraic result. Quantization introduces momentum ordering and the missing fermionic terms. A nonnegative classical symbol need not quantize to a nonnegative operator, and an exact eigenstate of $h_2$ is not an eigenstate of $H_b$. To apply this estimate to $\Phi_j$, one still needs a controlled quantum effective Hamiltonian and estimates on the necessary moments, rather than simply setting $H_b=E_j$.

## Exterior binding criterion

The scalar tail problem can be solved at zero energy without approximation. It provides a clean comparison result once a scalar tail bound is available.

In a spherical harmonic of degree $\ell$ on $\mathbb R^9$, consider

$$
H_\ell^D
=-\frac1{2\mu}
\left(
\partial_r^2+\frac8r\partial_r
-\frac{\ell(\ell+7)}{r^2}
\right)
-\frac C{r^7},
\qquad r>R,
$$

with Dirichlet boundary at $R$ and $C>0$. Energies here are measured relative to the selected internal threshold.

Set $u=r^4f$, $x=r/R$, and

$$
\nu=\ell+\frac72,\qquad
g=\nu^2-\frac14=(\ell+3)(\ell+4),\qquad
A=\frac{2\mu C}{R^5}.
$$

The unitarily transformed operator is

$$
H_\ell^D
=\frac1{2\mu R^2}
\left(
-\partial_x^2+\frac g{x^2}-\frac A{x^7}
\right),
\qquad x>1,\quad u(1)=0.
$$

Extending a Dirichlet test function by zero to $(0,1)$, the one-dimensional Hardy inequality yields

$$
\int_1^\infty\left(|u'|^2+\frac g{x^2}|u|^2\right)\,dx
\geq\nu^2\int_1^\infty\frac{|u|^2}{x^2}\,dx
\geq\nu^2\int_1^\infty\frac{|u|^2}{x^7}\,dx.
$$

Therefore

$$
\boxed{A\leq\nu^2\ \Longrightarrow\ H_\ell^D\geq0.}
$$

The exact first-binding constant is also explicit. Substitution in the zero-energy equation gives the solution square-integrable at infinity,

$$
u_0(x)=\sqrt{x}\,
J_{2\nu/5}\left(\frac{2\sqrt A}{5}x^{-5/2}\right).
$$

Indeed its large-$x$ behavior is $x^{1/2-\nu}=x^{-\ell-3}$; the independent solution grows like $x^{1/2+\nu}$. If $j_{\alpha,n}$ denotes the $n$th positive zero of the Bessel function $J_\alpha$, the Dirichlet condition and half-line Sturm oscillation give

$$
N_-(H_\ell^D)
=\#\left\{n\geq1:
\frac{25}{4}j_{2\nu/5,n}^2<A
\right\}.
$$

In particular,

$$
\boxed{
A_{\rm crit}(\ell)
=\frac{25}{4}j_{(2\ell+7)/5,1}^2.
}
$$

A negative level exists exactly for $A>A_{\rm crit}$. At equality, the zero-energy solution is itself square-integrable in the nine-dimensional problem.

For completeness, the zero-energy Green kernel of the unperturbed reduced radial operator is

$$
G_0(x,y)=\frac1{2\nu}
\left(x_<^{1/2+\nu}-x_<^{1/2-\nu}\right)x_>^{1/2-\nu}.
$$

The zero-energy Birman–Schwinger trace is

$$
\operatorname{Tr}K_0
=A\int_1^\infty x^{-7}G_0(x,x)\,dx
=\frac{A}{5(2\nu+5)}
=\frac{A}{10(\ell+6)}.
$$

Thus $N_-<A/[10(\ell+6)]$ for $A>0$. The tail at a fixed coupling has only finitely many radial levels.

The standard Bessel-zero asymptotics imply $A_{\rm crit}=\nu^2+\Theta(\nu^{4/3})$ as $\ell\to\infty$, and $N_-=2\sqrt A/(5\pi)-\nu/5+O(1)$ for fixed $\ell$ and $A\to\infty$; see [NIST DLMF §10.21](https://dlmf.nist.gov/10.21). The elementary Hardy estimate already suffices for the BFSS scaling obstruction below.

An exterior Dirichlet bound state supplies an exterior-supported trial vector and can be useful for variational binding. Exterior nonbinding excludes only that family of trials. It says nothing about a level generated by the omitted core. For example, with $C=0$ the Robin condition $u'(R)=b\,u(R)/R$ has a threshold state at $b=-(\ell+3)$ and a negative level for more attractive $b$.

## High-spin obstruction

Consider a semiclassical SU(2) family with comparable large angular labels of size $J$. The natural quartic-Hamiltonian scaling is

$$
E_J\asymp J^{4/3},\qquad
a_J\asymp J^{1/3},\qquad
P_J\asymp J^{2/3},\qquad
\omega_J\asymp J^{1/3}.
$$

These are the rotating and semiclassical scales, not a claim that every sequence supplied by the SU(2) theorem has these size and moment asymptotics. That theorem also supplies high radial excitations, for which separate estimates would be needed.

Suppose a quantum channel construction justifies a favorable scalar lower comparison with

$$
0<C_J\leq cE_J^2
$$

and a controlled exterior starting at $R_J=\kappa_J a_J$, with $\kappa_J$ large. This separation also dominates the internal frequency and the square root of the typical field-strength scale, as required for the classical expansion.

For total SU(3) fourth rotation label $J$, the relative orbital degree obeys

$$
\ell_J\geq J-M
$$

with a rank-dependent constant $M$. The internal SU(2) bosonic variables comprise only three spatial vectors, so their tensor representations have at most three long rows; the finite Clifford factors can shift the fourth label only by a bounded amount. A fourth long row must be supplied by the relative vector. Equivalently, orthogonal Pieri branching requires at least $J-M$ powers of that vector. The representation structure is consistent with the unit's [channel analysis](channel-analysis.md) and [sector extension](sector-extension.md). Refining by superspin changes only the bounded Clifford contribution.

It follows that

$$
A_J=\frac{2\mu C_J}{R_J^5}
=O\left(\frac{J}{\kappa_J^5}\right),
\qquad
\nu_J^2\asymp J^2,
$$

and therefore

$$
\boxed{
\frac{A_J}{\nu_J^2}
=O\left(\frac1{J\kappa_J^5}\right)\longrightarrow0.
}
$$

Even the attractive scalar comparison has no negative exterior level at sufficiently large $J$. This is a mismatch of powers, not a marginal numerical coefficient.

The formal crossing radius of the centrifugal term and attractive tail is

$$
r_{\rm cross}
=\left(\frac{2\mu C_J}{g_J}\right)^{1/5}
=O(J^{2/15}),
\qquad
\frac{r_{\rm cross}}{a_J}=O(J^{-1/5}).
$$

It lies increasingly far inside the source-size scale. The scalar function $g/(2\mu r^2)-C/r^7$ has a positive centrifugal maximum, not a stable exterior minimum; a negative region occurs only inward of this crossing.

Multipole terms have additional powers of $a_J/r$. The usual velocity-dependent monopole correction has relative kinetic coefficient of order $E_J/r^7=O(J^{-1}\kappa_J^{-7})$. A spin-orbit term with the schematic size $E_JJ\ell_J/r^9$ is also smaller than the centrifugal energy by $O(J^{-1})$ at $r\sim\kappa_Ja_J$. These estimates concern the same conditional semiclassical expansion. They do not supply a uniform error theorem for exact eigenvectors, but they show that the familiar subleading terms do not repair the missing power of $J$.

## Low orbital degree

The scalar model does not rule out all long-range binding. If $\ell_J\asymp J^\beta$ and $\kappa_J\asymp J^\delta$, then

$$
\frac{A_J}{\nu_J^2}\asymp J^{1-5\delta-2\beta}
$$

when the favorable coefficient has a matching lower bound. For fixed $\ell$ one may take $\kappa_J\to\infty$ with $\kappa_J=o(J^{1/5})$, obtaining both improved separation and a growing number of scalar tail levels. In contrast, $\ell_J\asymp J^{1/2}$ is already marginal at fixed separation factor, and any increasing factor removes binding at that scale.

However, the maximal energy lowering of an exterior-supported scalar state obeys

$$
0<E_J-E_{\rm molecule}
\leq\frac{C_J}{R_J^7}
=O\left(J^{1/3}\kappa_J^{-7}\right)
=o(E_J).
$$

This follows simply because the relative kinetic quadratic form is nonnegative and $-C_J/r^7\geq-C_J/R_J^7$ on the exterior.

Now increase the internal radial quantum number while keeping its rotation type fixed. The lowest allowed internal eigenvalue in that same type does not increase. Tensoring that lower internal state with the same relative orbital harmonic and neutral-fermion type gives a lower channel in the same total representation. Consequently, any sequence with $E_j\to\infty$ and exterior binding shift $o(E_j)$ remains above that fixed lower threshold. The mechanism cannot convert the accepted unbounded SU(2) radial sequence directly into eigenvalues isolated below the SU(3) sector continuum.

Changing total symmetry to raise the minimum threshold is possible in principle. But the four-row family described above then forces large relative orbital degree and encounters the centrifugal obstruction. Other anisotropic families would require their own exact channel minimization; none has been proved favorable here.

At $N\geq5$, the unit's [singleton threshold result](singleton-threshold.md) and [superspin result](superspin-route.md) show that every known joint symmetry sector already has essential threshold zero. A positive molecular level below a selected excited-block threshold would still be embedded in other channels.

## Quantum sign and mixing

It is tempting to infer attraction from ordinary second-order polarizability. For a nondegenerate isolated internal level, formal perturbation theory gives

$$
\Delta E_j^{(2)}
=-\sum_{k\ne j}
\frac{|\langle\Phi_k,W(r)\Phi_j\rangle|^2}{E_k-E_j}.
$$

The denominators have a definite favorable sign only if all coupled intermediate states lie above the selected level. For an excited cluster there are lower internal states and continuum channels. The corresponding Feshbach resolvent is then energy dependent and can have an on-shell imaginary part. No positivity theorem for ground-state polarizability automatically transfers to this situation.

Likewise, the large-separation fast oscillator gap is of order $r$, but the projection onto one highly excited internal level is not separated from all other block states by that gap. A lower internal energy plus a fast excitation can produce a small denominator. Slow classical variation can suppress such transitions semiclassically; it does not prove exact decoupling.

An exact embedded eigenstate requires the on-shell channel-width operator to annihilate its closed component,

$$
\Gamma(E)=2\pi PHQ\,\delta(QHQ-E)\,QHP,
\qquad
\Gamma(E)\psi_P=0,
$$

together with the real effective eigenvalue equation. The tail estimates do not establish this kernel.

## Core trial alternative

The remaining constructive option at SU(3) is to seek a strict variational gap using the exact quadratic form in the region where the excited cluster and singleton overlap. The long-range series should not be extrapolated into that region.

A concrete next calculation would use a small symmetry-projected trial space containing:

* A low-energy SU(2) state in an allowed internal rotation type, multiplied by a relative radial function and an interblock oscillator ground state.
* One or more interblock oscillator excitations with the same exact total symmetry.
* A second internal SU(2) state with the same total channel symmetry after coupling to the relative harmonic.

All components can be given compact radial support and smooth cutoffs, gauge averaged, and projected onto the chosen Spin(9) type. They are legitimate full-Hamiltonian form-domain vectors even when the oscillator functions cease to be accurate eigenfunctions. Their matrix elements must then be evaluated with the actual BFSS form, including the fermionic coupling and projection, rather than with the truncated tail potential.

In an orthonormal pair of such vectors, let the exact form matrix be

$$
\begin{pmatrix}
a&b\\
\overline b&d
\end{pmatrix}.
$$

If $\tau$ is a proved lower bound for the bottom of every allowed essential channel, and $a,d\geq\tau$, the strict inequality

$$
|b|^2>(a-\tau)(d-\tau)
$$

puts the lower variational eigenvalue below $\tau$. This tests whether quantum channel mixing produces a gap even when individual diagonal trials do not. It requires an actual matrix-element margin; it is not a theorem that such a margin exists. A sequence of sectors with $\tau\to\infty$, together with suitable lower energy bounds, would then be needed for unbounded positive eigenvalues.

The [SU(3) exterior argument](su3-exterior-threshold.md), completed in the same exploration batch, now supplies the full-operator threshold for ordinary types with $\lambda_3>4$, subject to review of that research derivation. The outstanding constructive step is an actual strict form-matrix margin. At $N\geq5$, even successful core localization cannot replace the additional exact radiation-cancellation requirement. The original all-rank assertion remains unresolved.
