# Local mass-window exclusion

## Statement

The sixth-batch estimates close the local Hamiltonian argument under an explicit physical source condition. This is a conditional localization theorem for the exact BFSS operator, not a replacement of the original question by a separated-channel problem.

Fix $0<b_-<b_+<\infty$, $k\ge1$, and

$$
\kappa_N\le C_\kappa N^k,\qquad
\rho_N=N^p,\qquad
\boxed{p>2k+7.}
\tag{1}
$$

Suppose a sequence of exact global physical eigenvectors has energies

$$
H_N\Psi_N=\varepsilon_N\Psi_N,\qquad
\|\Psi_N\|=1,\qquad
\frac{b_-}{2N}\le\varepsilon_N\le\frac{b_+}{2N}.
\tag{2}
$$

For each rank let $\Omega_N$ be a bounded separated scalar slow chart, retaining the entire neutral fast fiber, with

$$
\min_{a<b}|e\cdot(c_a-c_b)|\ge\rho_N,
\qquad
\max_{a<b}|c_a-c_b|\le\kappa_N\rho_N.
\tag{3}
$$

Use its exact Dirichlet form realization and the vacuum projection $P=J_0J_0^*$. Assume the chart satisfies the full-form and complement-gap hypotheses of [projected-regularity.md](projected-regularity.md), as used in [covariant-regularity.md](covariant-regularity.md). In particular $C=QH_\Omega Q\ge\Delta Q$ with $\Delta\asymp\rho_N$. These hypotheses are conditions on the actual coefficients, not a finite fast-occupation truncation.

Let $\eta_N$ be physical cutoffs with $|\eta_N|\le1$, and suppose

$$
\psi_N=\eta_N\Psi_N\in D(H_{\Omega_N}),\qquad
f_N=(H_{\Omega_N}-\varepsilon_N)\psi_N\in L^2.
\tag{4}
$$

Their slow supports lie in the interior of $\Omega_N$. Write $R_{c,N}=\sup_{\Omega_N}|c|$. Assume:

* There is a fixed $c_*>0$ with $\|\psi_N\|\ge c_*$.
* There is a fixed positive slow collar between the support and the boundary. The intermediate cutoff derivatives in the boundary estimate grow at most polynomially in $N$ and $\rho_N$.
* The **entire** source, including every angular or chart-localization term, obeys

$$
\boxed{
\|f_N\|=o\!\left((\sqrt N R_{c,N}+N^2)^{-1}\right).
}
\tag{5}
$$

Then such a sequence cannot exist. For the usual shape bound $\kappa=O(N)$, one sufficient separation is $\rho=N^{9+\delta}$, $\delta>0$. This is a conservative sufficient power, not a predicted physical transition scale.

The conclusion is that positive mass-window eigenstates cannot have a nonzero component satisfying all these localization properties. No argument here proves that arbitrary BFSS eigenstates admit them.

## Actual derivative estimate

Suppress the rank subscript. Equation (4) and $\|\psi\|\le1$ give

$$
q_\Omega[\psi]
=\varepsilon\|\psi\|^2+\operatorname{Re}\langle\psi,f\rangle
=O(N^{-1}),
\tag{6}
$$

because (5) is in particular $o(N^{-2})$. The full-form estimate and vacuum derivative bound therefore give $\|\nabla_ca\|=O(N^{-1/2})$ for $a=J_0^*\psi$.

The vacuum-preserving covariant estimate of [covariant-regularity.md](covariant-regularity.md) has the form

$$
\|\nabla_c^2a\|
\le C\left[\|H_\Omega\psi\|
+(\sqrt\delta+A\sqrt{n_s})
\sqrt{q_\Omega[\psi]+\delta\|\psi\|^2}\right],
\tag{7}
$$

where $n_s=9(N-1)$,

$$
A=C\kappa^2N^6\rho^{-1},\qquad
\delta=C\bigl(\mathcal L+\kappa^2N^8+1\bigr)\rho^{-2},
$$

and $\mathcal L=O(\kappa^2N^6+\kappa^3N^4+\kappa^2N^4\log(2+\rho))$. The hypotheses include the interior support needed in that note. This estimate comes from the actual forced equation and a covariant form identity; it is not inferred from (6) alone.

Under (1), $\delta=o(N^{-1})$ and $A\sqrt{n_s}=o(N^{-1/2})$. Also $\|H_\Omega\psi\|\le\varepsilon+\|f\|=O(N^{-1})$. Consequently

$$
\boxed{
\|a\|\le1,\qquad
\|\nabla_ca\|=O(N^{-1/2}),\qquad
\|\nabla_c^2a\|=O(N^{-1}).
}
\tag{8}
$$

This supplies the energy-scale derivative premise which was only an assumption for test amplitudes in the fourth batch.

## Exact Schur defect

Use the actual lift $Z_\varepsilon=J-R_\varepsilon r_\varepsilon$, not the first correction $J$ by itself. Equations (27) of [schur-column.md](schur-column.md) and (8) give

$$
\begin{aligned}
\mathcal R(a)\le C\bigl[&
N^{k+4-3p/2}
+N^{3k/2+11/2-p}
+N^{5k/2+17/2-5p/2}\\
&+N^{3k+9-2p}
+N^{4k+12-7p/2}
+N^{k+3-3p/2}\bigr],
\qquad \|r_\varepsilon a\|\le\mathcal R(a).
\end{aligned}
\tag{9}
$$

The exact defect estimate in [schur-dilation.md](schur-dilation.md) is

$$
|\mathfrak d_\varepsilon[a]|
\le CN E_g(a)
+\left(\frac{CN}{\gamma}+\frac{M_C\Delta}{\gamma^2}\right)\mathcal R(a)^2
+2\varepsilon\left(w\|a\|+\gamma^{-1}\mathcal R(a)\right)^2,
\tag{10}
$$

with $\gamma=\Delta-\varepsilon\asymp\rho$, $M_C\le C\kappa N^2$, and the finite-column graph budget $E_g$ defined there.

For transparency, the inverse-residual term in (10) is $o(N^{-1})$ if each of the following six inequalities holds:

$$
p>\max\left\{
\frac{3k+11}{4},\frac{4k+14}{3},
k+\frac{10}{3},\frac{7k+21}{5},
\frac{9k+27}{8},\frac{3k+9}{4}
\right\}.
\tag{11}
$$

For $k\ge1$, this maximum is $\max\{(4k+14)/3,(7k+21)/5\}$. The graph term is also small: its leading linear terms are $C\kappa N^5\rho^{-3/2}$ and $C\kappa^{5/2}N^{17/2}\rho^{-5/2}$, with the remaining terms smaller under (1). Every requirement is strictly weaker than $p>2k+7$. Thus

$$
\mathfrak d_\varepsilon[a]=o(N^{-1}).
\tag{12}
$$

The sufficient power in (1) now comes from the actual covariant regularity estimate, rather than the Schur coefficient power count.

## Boundary and forcing

The boundary analysis in [boundary-flux.md](boundary-flux.md) proves, for an interior collar cutoff $\xi$,

$$
|\mathcal B_\Omega[a]|
\le C\mathcal T^{12}e^{-\alpha\ell}\|r_\varepsilon a\|^2,
\qquad \alpha\asymp\sqrt\rho,
\tag{13}
$$

where $\ell>0$ is the specified slow source-to-collar distance and $\mathcal T$ is polynomial in $N,\kappa,\rho,R_c$ and the cutoff derivative bounds. The weighted proof works in the restricted domain of $C$; it does not assume $R_\varepsilon r_\varepsilon a\in D(H_\Omega)$. Equation (9) and the collar hypothesis imply $\mathcal B_\Omega[a]=o(N^{-1})$.

The exact lift extends continuously from slow $H^1_0$ to the Hamiltonian form domain, with

$$
\|DZ_\varepsilon b\|\le\|DJ_0b\|,\qquad
\|Z_\varepsilon b\|^2
\le\|b\|^2+\frac{\Delta}{\gamma^2}\|DJ_0b\|^2
\tag{14}
$$

for $0\le\varepsilon\le\Delta/2$. The proof and the $H^2$ dilation-test extension are in [dilation-localization.md](dilation-localization.md). For $A_s=-i(c\cdot\nabla_c+n_s/2)$, (8) gives

$$
\|A_sa\|\le C(R_cN^{-1/2}+N),\qquad
\|\nabla_c A_sa\|\le C(R_cN^{-1}+N^{1/2}).
$$

The finite vacuum column in (14), together with (1), therefore gives

$$
\|Z_\varepsilon A_sa\|\le C(R_cN^{-1/2}+N).
\tag{15}
$$

The actual reduced source is $g[b]=\langle Z_\varepsilon b,f\rangle$. Equations (5) and (15) imply $g[A_sa]=o(N^{-1})$, and $g[a]=o(N^{-1})$ as well. No substitution of a source for $A_d\psi$ for this Schur source is made.

Finally the exact reconstruction gives

$$
\|\psi-Z_\varepsilon a\|
=\|R_\varepsilon Qf\|
\le\gamma^{-1}\|f\|=o(1).
\tag{16}
$$

Thus $\|Z_\varepsilon a\|\ge c_*/2$ eventually. In the justified mass identity

$$
2\varepsilon\|Z_\varepsilon a\|^2+\mathfrak d_\varepsilon[a]
=\mathcal B_\Omega[a]
+2\operatorname{Im}g[A_sa]-2\operatorname{Re}g[a],
\tag{17}
$$

the right side and the defect are $o(N^{-1})$, while the first term is at least $b_-c_*^2/(4N)$. This contradiction proves the statement.

## Physical meaning of the source condition

For a purely longitudinal radial transition with radius $R\asymp R_c$, the exact missing gauge momentum commutes with the cutoff. Its source therefore has the first-order estimate

$$
\|[H,\eta]\Psi\|
\le C\left(R^{-1}\sqrt{j_{\rm shell}}
+NR^{-2}\sqrt{m_{\rm shell}}\right),
\tag{18}
$$

where $m_{\rm shell}$ is the transition-shell norm and $j_{\rm shell}$ its longitudinal gradient energy. Hence $j_{\rm shell}=o(N^{-1})$, $m_{\rm shell}=o(1)$, and $R/N^{3/2}\to\infty$ suffice for (5) for this source. The localized form estimate supplies a sufficient bound for $j_{\rm shell}$ in terms of the outer shell norm, its physical IMS cost, and the local form defect; see the full source note.

A longitudinal radial cutoff alone does not produce a bounded scalar chart or enforce its pair gaps and shape bound. Angular, collision, and chart transitions create further sources, all of which remain in (5). Nor has it been proved that a sequence in (2) puts nonzero norm at the very large scalar separations in (1). The noncommuting natural-scale core and proper-block internal channels remain admissible possibilities. These are the unresolved global steps in applying the local theorem to #70.
