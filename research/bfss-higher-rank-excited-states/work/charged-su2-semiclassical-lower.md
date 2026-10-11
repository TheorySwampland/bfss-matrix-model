# Charged SU(2) semiclassical lower bound

Date: 2026-10-12. The unit [ENTRY.md](../ENTRY.md), current [STATUS.md](../STATUS.md), [su2-semiclassical-lower.md](su2-semiclassical-lower.md), [su3-exterior-threshold.md](su3-exterior-threshold.md), and [positive-energy-projection.md](positive-energy-projection.md) were read in full. This note derives the internal charged-sector estimate needed when a high-weight exterior argument retains a growing number of fast oscillator levels. It does not by itself prove a uniform SU(3) exterior comparison. The deduction uses the authorized SU(2) confinement argument and is pending independent review.

## Result

Let $H_2^{\rm ung}$ be the specified SU(2) Schrödinger expression

$$
H_2^{\rm ung}=-\frac12\Delta+V_4+V_F
$$

on the full space $L^2(\mathbb R^{27};F_2)$, before imposing the color Gauss constraint. Restrict to an ordinary Spin(9) type $\mu$ and a total color SU(2) type $\tau$, where the total color generator includes the finite fermionic generator. On sufficiently large second angular coordinate the form has the coercive Friedrichs realization described below. Let $e_2(\mu,\tau)$ denote its bottom.

Suppose

$$
\frac{\mu^{(k)}}k\longrightarrow u=(u_1,u_2,u_3,0),
\qquad u_2>0,
\qquad
\frac{C_{\rm col}(\tau^{(k)})}{k^2}\longrightarrow0,
$$

where $C_{\rm col}$ is the color quadratic Casimir in the chosen fixed generator normalization. Then

$$
\boxed{
\liminf_{k\to\infty}\frac{e_2(\mu^{(k)},\tau^{(k)})}{k^{4/3}}
\ge F(u_1,u_2,u_3).
}
\tag{1}
$$

If $\mu^{(k)}/k$ has bounded limit with a positive fourth coordinate and $u_2>0$, bounded scaled energy is impossible. The statement includes the physical color singlet as the special case $\tau=0$. It also allows growing nonsinglet color representations whose highest weights are $o(k)$.

## Coercivity before the Gauss restriction

The proof of Proposition `prop:confinement` in the authorized [SU(2) manuscript](../input/openai/positive-eigenvalues/positive-eigenvalues-relative-su2-bfss.tex) uses the following ingredients:

* Spin(9)-to-Spin(8) branching on a slice with one fixed color vector.
* The polynomial degree of transverse oscillator levels.
* The fixed finite-dimensional fermionic rotation module.
* The pointwise quartic potential and fermionic norm bounds.

None of these ingredients uses color invariance. The same core argument therefore gives, for arbitrary color type and $m<\mu_2-M_F$,

$$
q_2^{\rm ung}(\psi)
\ge\frac14\|\nabla\psi\|^2
+\left(\frac{m+9}{3}-C_F\right)
\int|B|\,\|\psi(B)\|^2\,dB.
\tag{2}
$$

The constants depend only on the fixed internal fermionic module, not on $\tau$. This is an extension of the displayed confinement inequality, not an assumption that the source's physical-sector kernel theorem applies to nonsinglet states. For large $\mu_2$, (2) makes the form on that rotation sector semibounded and closable, and its Friedrichs form inclusion is compact by local elliptic compactness and the first-moment tail bound. Compact-group projection gives the same conclusion on each color isotype. No assertion about a zero kernel in those nonsinglet sectors is required.

The rotation-Casimir estimate in [channel-analysis.md](channel-analysis.md) likewise does not use Gauss law. With the fixed fermionic rotation bound $s_F$ it gives

$$
\|\nabla\psi\|^2
\ge(\sqrt{C_2(\mu)}-s_F)_+^2
\int |B|^{-2}\|\psi(B)\|^2\,dB.
$$

Combining this with (2) yields, uniformly in the color representation,

$$
e_2(\mu,\tau)\ge c\,\mu_1^{2/3}k^{2/3}
\quad\text{if }\mu_2\ge c_0k\text{ and }k\text{ is sufficiently large}.
\tag{3}
$$

Thus bounded scaled energy and a second angular coordinate of order $k$ force $\mu_1/k$ to stay bounded, even when the color type varies.

## Semiclassical proof

Assume the lower limit in (1) is finite and take a subsequence realizing it. Compactness in the specified high rotation sector permits a normalized lowest-energy eigenvector. The internal Hamiltonian, Spin(9), and total color SU(2) commute. Choose the vector in a Spin(9) highest-weight line while retaining its color isotype.

Scale

$$
B=k^{1/3}Y,\qquad \hbar=k^{-1},
$$

and denote the normalized scaled vector by $u_k$. Taking $m/k\to u_2$ in (2) gives

$$
\frac{e_2(\mu^{(k)},\tau^{(k)})}{k^{4/3}}
\ge\frac14\|\hbar\nabla u_k\|^2
+(u_2/3+o(1))\int|Y|\,\|u_k(Y)\|^2\,dY.
$$

Consequently the scaled first position moment and second momentum moment are uniformly bounded. The scaled Yukawa expectation is $O(\hbar)$, and the bosonic potential expectation is bounded. The positive semiclassical measure construction in [su2-semiclassical-lower.md](su2-semiclassical-lower.md) therefore gives a probability measure $\nu$ with

$$
\int H_{\rm cl}^{(2)}(Y,\Pi)\,d\nu
\le\liminf_k\frac{e_2(\mu^{(k)},\tau^{(k)})}{k^{4/3}}.
\tag{4}
$$

The highest-weight equations impose the exact limiting canonical spatial moment map, just as in that note. What changes is the gauge equation. Write

$$
G_a=G_a^{\rm orb}+G_a^F.
$$

The fermionic $G_a^F$ are fixed finite matrices. On the color type $\tau^{(k)}$,

$$
\sum_a\|G_a u_k\|^2=C_{\rm col}(\tau^{(k)}).
$$

Hence

$$
\sum_a\|\hbar G_a^{\rm orb}u_k\|^2
\le\frac{2C_{\rm col}(\tau^{(k)})}{k^2}+O(k^{-2})
\longrightarrow0.
\tag{5}
$$

Testing (5) with compactly supported phase-space operators forces each classical color moment component to vanish on the support of $\nu$. Thus the limiting measure satisfies the same exact classical Gauss constraint as the physical singlet sequence:

$$
Y^T\Pi=\Pi^TY.
$$

Together with the spatial highest-weight constraint, the sharp classical SU(2) inequality gives $H_{\rm cl}^{(2)}\ge F(u_1,u_2,u_3)$ on the measure's support. Its total mass is one, so (4) proves (1). A positive fourth limiting spatial skew singular value is incompatible with three coordinate color columns, since their spatial moment map has rank at most six.

The proof uses no bound on the dimension of the color isotype: all wavefunctions still take values in the same fixed internal fermionic space. A growing spectator representation can be handled by decomposing its coupled internal color isotypes and applying the resulting uniform spectral bound.

## Occupied fast channel

Consider the scalar-center SU(3) $2+1$ fast oscillator, retaining bosonic occupation at most $M$. Its creation operators transform as spatial transverse vectors and color doublets. Tensoring at most $M$ such factors, together with the fixed fast and center fermionic modules, gives uniform linear weight bounds

$$
|\beta_i|\le C(M+1),\qquad
C_{\rm col}(\tau)^{1/2}\le C(M+1).
\tag{6}
$$

Here $\beta$ is any Spin(8) fiber weight and $\tau$ any retained fast color SU(2) type. The constants allow the fixed normalization of color weights and all finite fermionic shifts.

Residual block equivariance couples the internal total color type to the dual of a retained fast type. Thus the internal coefficient is generally color charged; projecting only the bosonic occupation does not turn it into a physical SU(2) singlet. Nevertheless (6) gives exactly the Casimir bound needed for (1) when $M=o(k)$.

The same induced-bundle branching argument as for the scalar vacuum gives a necessary internal angular condition

$$
\boxed{\mu_i\ge\lambda_{i+1}-C(M+1),\qquad i=1,2,3.}
\tag{7}
$$

Indeed a common Spin(8) type $\nu$ satisfies $\nu_i\ge\lambda_{i+1}$ by interlacing, while an internal restricted type $\kappa$ has $\kappa_i\le\mu_i$. Tensoring with the retained fast fiber shifts each dominant coordinate by at most $C(M+1)$; fixed Weyl-vector shifts are included in the constant. This argument concerns the full oscillator bundle over the relative direction and requires no noninvariant angular cutoff.

Let $\lambda^{(k)}/k\to\Lambda$ with $\Lambda_3>0$. Define $\mathcal E_k(M)$ as the infimum of $e_2(\mu,\tau)$ over all internal types satisfying (6) and (7). This enlarged set may include types not realized by the actual channel, so it is appropriate for a lower bound. Then

$$
\boxed{
\lim_{\varepsilon\downarrow0}\ \liminf_{k\to\infty}
\frac{\mathcal E_k(\lfloor\varepsilon k\rfloor)}{k^{4/3}}
\ge F(\Lambda_2,\Lambda_3,\Lambda_4).
}
\tag{8}
$$

To prove (8), suppose otherwise and choose a diagonal sequence $\varepsilon_j\to0$, $k_j\to\infty$ with near-minimizing internal types and bounded scaled energy. Equation (7) keeps $\mu_2/k_j$ uniformly positive. Equation (3) bounds $\mu_1/k_j$. After taking a subsequence the angular ratios converge, while (6) makes the scaled color Casimir tend to zero. Equation (1) and coordinatewise monotonicity of $F$ give (8), a contradiction. This also proves the corresponding statement for any sequence $M_k/k\to0$.

## Averaging the slow charge square

A single slow supercharge cannot be identified with $H_2^{\rm ung}+H_{\rm center}$ on the charged coefficient: its square includes the color Gauss term. This term vanishes on a physical internal singlet, but not on the retained excited fast channel.

Let $Q_\alpha^s$, $\alpha=1,\ldots,16$, be the canonical slow charges in an orthonormal real spinor basis, normalized so that each physical charge square is the Hamiltonian. The nonphysical square identity contains the gauge term with coefficients $(\gamma^I)_{\alpha\alpha}$. Since every $\gamma^I$ has zero spinor trace, averaging yields the operator/form identity

$$
\boxed{
\frac1{16}\sum_{\alpha=1}^{16}(Q_\alpha^s)^2
=H_2^{\rm ung}+H_{\rm center}.
}
\tag{9}
$$

This identity holds before imposing the internal Gauss constraint. It provides the correct slow form for an exterior estimate obtained by averaging the sixteen full charge estimates. The full input is physical, so its corresponding average is $H_3$. The scalar-center fast oscillator square remains the common nonnegative supersymmetric oscillator on the exactly residual-U(1)-neutral fast space, as in equation `fast:neutral-square` of the authorized [fast-analysis section](../input/openai/threshold-bound-state/sections/04-fast-analysis.tex). A color-invariant occupation cutoff preserves this neutrality.

## Exterior scale

On a physical annulus of radius $L=rk^{1/3}$ and normalized energy $E\le C_0k^{4/3}$, the raw estimate in [positive-energy-projection.md](positive-energy-projection.md) implies

$$
\langle\mathcal N_b\rangle\le C(1+E/L).
$$

Choose an occupation cutoff at scale

$$
M=A(1+E/L),\qquad A\gg1.
$$

Markov's inequality gives discarded norm squared $O(A^{-1})$. Moreover

$$
\frac Mk\le\frac Ak+\frac{C_0A}{r}.
\tag{10}
$$

Thus the retained color and angular defects become negligible by taking $r\to\infty$ after fixing $A$, followed by the desired diagonal choice of parameters. The condition relevant to the charged internal estimate is $A/r\to0$. It is stronger than a condition controlling only a remainder of size $A/r^2$.

This occupation cutoff addresses the specific failure of vacuum extraction at this scale: the vacuum loss estimate is proportional to $E/L\asymp k/r$, whereas the occupation cutoff loses only $O(A^{-1})$ norm while allowing an $o(k)$ representation shift. To obtain a uniform lower bound for the actual SU(3) exterior, one must additionally establish the occupation-uniform slice comparison, control the cutoff commutator and fast-tube recutoff, treat the regular singleton region, and combine the annuli. Equations (1), (8), and (9) supply the charged internal part of that program; they do not replace those remaining operator estimates.
