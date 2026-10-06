# Interface fermion representation check

Lacia independently checked the complete “Single species coupling” section of [the interface derivation](interface-fermion-derivation18.md), after reading that derivation in full. The inherited [entry](../ENTRY.md) and [problem](../input/problem.md) fix the scope. The ordered Fourier filter was not reaudited. This review concerns the spin weight bound, both tensor-Casimir eigenvalues, and their extension to the stated multiple-species estimate; it does not independently audit the subsequent contracted-current calculation.

**Verdict:** the section passes, including its normalization and all-state character. The needed part of the minuscule tensor rule has the elementary highest-weight proof below; no external representation-theory source is needed for that step. The bound also includes a block of rank one, where all its \(SU(1)\) currents vanish.

## Spin weight

For \(n\ge2\), identify the real Cartan dual with

\[
\left\{x\in\mathbb R^n:\sum_i x_i=0\right\}
\]

with its ordinary Euclidean inner product. This is the normalization induced by \(\operatorname{Tr}_{\mathbb C^n}(t_at_b)=\delta_{ab}\). The positive roots are \(\epsilon_i-\epsilon_j\), \(i<j\), with squared length two.

Under the Cartan torus, the real adjoint representation splits into a real two-plane for each positive root and an \((n-1)\)-dimensional fixed subspace. On a root two-plane the spin lift has weights \(\pm\alpha/2\): explicitly, the Clifford bilinear generating that plane's rotation has eigenvalues \(\pm1/2\) when the Majoranas satisfy \(\{c_a,c_b\}=\delta_{ab}\). Bilinears from distinct planes commute. The fixed subspace contributes zero weight and only affects multiplicity. Consequently every weight of an adjoint Majorana spin module has the form

\[
w=\frac12\sum_{i<j}s_{ij}(\epsilon_i-\epsilon_j),
\qquad s_{ij}\in\{1,-1\},
\]

possibly with a restriction on the sign choices in an individual half-spin module. Each component receives exactly \(n-1\) contributions of absolute value \(1/2\), so

\[
-\frac{n-1}{2}\le w_i\le\frac{n-1}{2}.
\]

Every highest weight \(\mu\) of every irreducible slow-spin summand is one of these weights. Thus the same component bound applies to it. Restricting a larger slow Clifford representation to this one-species Clifford algebra only adds copies of the relevant spin module; it cannot enlarge the set of weights. This justifies the claimed uniformity over multiplicity and spectator factors.

## Tensor inclusion

Only the following inclusion is needed: every irreducible summand of \(V_\mu\otimes\mathbb C^n\) has highest weight \(\mu+\epsilon_i-\mathbf1/n\) for some \(i\), and every summand with the dual fundamental has highest weight \(\mu-\epsilon_i+\mathbf1/n\) for some \(i\). There is no need to prove occurrence of every dominant candidate or a multiplicity formula.

For a highest-weight vector \(v\) of weight \(\nu\) in \(V_\mu\otimes\mathbb C^n\), write

\[
v=\sum_{j=1}^n v_j\otimes e_j
\]

and choose the largest index \(i\) with \(v_i\ne0\). Let \(E_{ab}\), \(a<b\), be any positive-root raising operator. Its action on the fundamental is \(E_{ab}e_j=\delta_{bj}e_a\). The coefficient of \(e_i\) in \(E_{ab}v=0\) is therefore

\[
E_{ab}v_i+\delta_{ai}v_b=0.
\]

If \(a=i\), then \(b>i\), so \(v_b=0\) by the choice of \(i\). Hence every raising operator annihilates \(v_i\). As \(V_\mu\) is irreducible, its highest-vector space has weight \(\mu\); therefore \(v_i\) has weight \(\mu\). Since \(v\) has weight \(\nu\), its component \(v_i\) has weight \(\nu-(\epsilon_i-\mathbf1/n)\), which proves

\[
\nu=\mu+\epsilon_i-\mathbf1/n.
\]

For the dual fundamental, write \(v=\sum_jv_j\otimes e^j\) and choose the **smallest** nonzero index \(i\). Now \(E_{ab}e^j=-\delta_{aj}e^b\), so the coefficient of \(e^i\) is

\[
E_{ab}v_i-\delta_{bi}v_a=0.
\]

If \(b=i\), then \(a<i\), so the second term vanishes. Thus \(v_i\) again has weight \(\mu\), proving

\[
\nu=\mu-\epsilon_i+\mathbf1/n.
\]

These are exactly the necessary inclusions, proved directly without the full minuscule tensor theorem. Since \(\nu\) is the highest weight of a summand, its dominance is automatic.

## Casimir eigenvalue

With the stated trace normalization,

\[
C(\lambda)=\langle\lambda,\lambda+2\rho\rangle,
\qquad
\rho_i=\frac{n+1-2i}{2},
\qquad
C(\mathrm{fund})=C(\mathrm{dual})=\frac{n^2-1}{n}.
\]

For example, the last equality also follows directly by summing \(\operatorname{Tr}t_a^2=1\) over the \(n^2-1\) orthonormal generators and dividing by the dimension \(n\), since their Casimir is scalar. There is therefore no factor-of-two ambiguity from the often-used convention \(\operatorname{Tr}(t_at_b)=\delta_{ab}/2\).

On \(V_\mu\otimes\mathbb C^n\), expansion of the total quadratic Casimir gives

\[
K:=\sum_aQ_a\otimes t_a
=\frac12\left(C_{\mathrm{total}}-C(\mu)-C(\mathrm{fund})\right).
\]

Put \(\delta_i=\epsilon_i-\mathbf1/n\). Then \(\|\delta_i\|^2=(n-1)/n\), \(\langle\mu,\delta_i\rangle=\mu_i\), and \(\langle\rho,\delta_i\rangle=\rho_i\). On a summand with highest weight \(\mu+\delta_i\), this yields

\[
\begin{aligned}
K
&=\mu_i+\rho_i+\frac12\left(\frac{n-1}{n}-\frac{n^2-1}{n}\right)\\
&=\mu_i+1-i.
\end{aligned}
\]

The dual uses generators \(-t_a^{\mathsf T}\) and highest-weight shift \(-\delta_i\), giving instead

\[
K_{\mathrm{dual}}
=-\mu_i-\rho_i-\frac{n-1}{2}
=-\mu_i+i-n.
\]

Thus both displayed eigenvalue formulas in the derivation are correct. The component bound for \(\mu\) places the spectrum of either coupling in

\[
\left[-\frac32(n-1),\frac12(n-1)\right].
\]

In particular,

\[
\|K\|,\quad\|K_{\mathrm{dual}}\|
\le\frac32(n-1).
\]

This applies to every slow-spin irreducible summand separately and hence to their full direct sum, with arbitrary multiplicity.

## Exterior species

On the sector \(\Lambda^\ell\mathbb C^n\), the current is the restriction of \(\sum_{j=1}^\ell t_a^{(j)}\) from the full tensor product. For \(b=\frac32(n-1)\), the triangle inequality therefore gives

\[
\left\|\sum_aQ_a\otimes d\Gamma(t_a)\right\|\le b\ell.
\]

The invariant volume form supplies an \(SU(n)\) intertwiner

\[
\Lambda^\ell\mathbb C^n\simeq\Lambda^{n-\ell}(\mathbb C^n)^*.
\]

It can be normalized to be unitary, so the dual estimate also gives \(b(n-\ell)\). The combined bound is \(b\min(\ell,n-\ell)\). The same argument applies if the original species is dual rather than fundamental. Empty and filled sectors give zero, as required for \(SU(n)\).

For \(16k\) species, each species number commutes with all these currents. On a fixed tuple of occupation numbers \((\ell_s)\), the shared slow-spin factor causes no problem: tensoring a single-species bound with all other factors preserves its norm, and the triangle inequality gives

\[
\begin{aligned}
\left\|\sum_aQ_aJ_{0,a}\right\|
&\le b\sum_{s=1}^{16k}\min(\ell_s,n-\ell_s)\\
&\le\frac32(n-1)(16k)\frac n2
=12nk(n-1).
\end{aligned}
\]

Taking the direct sum over occupation tuples proves the claimed estimate on the complete Fock space, including arbitrary correlations and external finite factors. No occupation restriction, vacuum projection, or excitation-energy assumption enters.
