# Potential-sensitive pair neighborhood heat

The original nine-matrix physical BFSS heat has an extensive bound on every fixed operator-width neighborhood of a two-active-matrix center class with bounded normalized commutator potential. The radius cost is only rank linear. This is a theorem on an open region in the full configuration space, with all nine matrices dynamic.

The [entry](../ENTRY.md) was read in full, and the Markdown style skill was applied. The geometric input [potential-sensitive pair cover](potential-sensitive-pair-cover.md) was read in full. The analytic input is [uniform local core heat](uniform-local-core-heat.md). These new deductions have not undergone independent review.

## Pair center class

For \(n\ge2\), \(D\ge1\), and \(v\ge0\), let

\[
\mathcal P_n(D,v)
=\left\{B=(A_1,A_2,0,\ldots,0)\in\mathfrak{su}(n)^9:
\begin{array}{l}
\|A_1\|_{\rm HS}^2+\|A_2\|_{\rm HS}^2\le nD^2,\\
\displaystyle\frac1{2n}\|[A_1,A_2]\|_{\rm HS}^2\le v
\end{array}
\right\}.
\tag{1}
\]

For a fixed \(w>0\), define its full operator-width neighborhood

\[
\mathcal U_{w}(D,v)
=\left\{X\in\mathfrak{su}(n)^9:
\inf_{B\in\mathcal P_n(D,v)}
\max_{1\le I\le9}\|X_I-B_I\|_{\rm op}<w\right\}.
\tag{2}
\]

This is an open \(SU(n)\)-invariant set. In particular, the seven zero center entries acquire arbitrary fluctuations of operator width \(w\) in (2). The pair subspace itself has empty interior in the nine-matrix configuration space and is not the Dirichlet source in this theorem.

## Original physical heat

Let \(\Omega\subset\mathcal U_w(D,v)\) be any invariant open Dirichlet region. Let \(H_{n,s}\) be the original rank-\(n\) Hamiltonian, with kinetic coefficient \(1/(2n)\), complete fermion module \(\mathscr F_n\), and unchanged nonnegative scalar mass potential \(V_s\). Let \(M_\Omega\ge0\) be a lower bound for \(V_s\) on the original source.

Let \(\mathscr V\) be any unitary \(SU(n)\)-module, and let \(A\ge0\) have spectral projections commuting with that representation and finite thermal trace. For every fixed \(\beta_0>0\),

\[
\boxed{
\begin{aligned}
&\operatorname{Tr}_{(L^2(\Omega)\otimes\mathscr F_n\otimes\mathscr V)^{SU(n)}}
e^{-\beta(H_{n,s}^{\Omega,\mathrm{Dir}}\otimes I+I\otimes A)}\\
&\quad\le
\exp\!\left[
C_{\beta_0,w}n^2
+216n^2\log(1+32v^{1/3})
+9n\log(\mathrm e+D)-\beta M_\Omega
\right]
\operatorname{Tr}_{\mathscr V}e^{-\beta A},
\qquad \beta\ge\beta_0.
\end{aligned}
}
\tag{3}
\]

After changing only the constant \(C_{\beta_0,w}\), this implies the simpler bound

\[
\boxed{
\begin{aligned}
\log Z_{{\rm phys},\Omega}(\beta;A)
\le{}&C_{\beta_0,w}n^2
+72n^2\log(1+v)+9n\log(\mathrm e+D)\\
&-\beta M_\Omega
+\log\operatorname{Tr}_{\mathscr V}e^{-\beta A}.
\end{aligned}
}
\tag{4}
\]

Thus fixed \(v,w\) give an extensive \(n^2\) term uniformly in the center radius, together with \(9n\log(\mathrm e+D)\). The source mass floor and auxiliary factor remain at the original inverse temperature \(\beta\).

## Cover and transfer

Apply the pair covering theorem at the fixed operator mesh \(K=1\). Its centers may be chosen as actual members \(B_j\in\mathcal P_n(D,v)\), and

\[
\begin{aligned}
\mathcal P_n(D,v)
&\subset\bigcup_{j=1}^{J}
\left\{B:\inf_{U\in SU(n)}\|B-UB_jU^*\|_{\max}\le1\right\},\\
\log J
&\le216n^2\log(1+32v^{1/3})
+9n\log[40(1+D)].
\end{aligned}
\tag{5}
\]

The factor \(32\) uses exactly the normalization \(\|[A_1,A_2]\|_{\rm HS}^2/n\le2v\). Tracelessness and the original pair constraints survive the occupied-cell reference selection.

The triangle inequality enlarges (5) to an orbit cover of (2) of width \(a=1+w\), with the same number of centers. The arbitrary-center orbit transfer uses seeds of width \(2a\), ordinary outer tubes of width \(3a\), and invariant convolution scale \(a/4\). Its physical IMS loss is \(C_w n^2\). Every local comparison is for the original complete nine-matrix Hamiltonian; its uniform heat bound applies to the arbitrary pair center without removing any fluctuation coordinate.

Retain the source mass floor, warm the original nonnegative massless Hamiltonian to \(\beta_0\), and keep the auxiliary weight at \(\beta\). The actual physical comparison is

\[
Z_{{\rm phys},\Omega}(\beta;A)
\le e^{C_{\beta_0,w}n^2+\log J-\beta M_\Omega}
\operatorname{Tr}_{\mathscr V}e^{-\beta A}.
\tag{6}
\]

Equation (5) proves (3), after absorbing the rank-linear constant. Finally,

\[
1+32v^{1/3}\le33(1+v)^{1/3}
\tag{7}
\]

gives (4). All constants are independent of the actual pair amplitudes, their spectra, and the auxiliary representation.

## Scope

The commutator bound is imposed on the two-active-matrix centers. The original nine-matrix operator, all momenta, all fermions, and the full \(SU(n)\) physical constraint are retained on their neighborhood. A nearby configuration need not satisfy the same potential bound; the local complete-supercharge comparison treats its actual nonlinear Hamiltonian.

This establishes the potential-sensitive geometric-to-heat implication for the stated pair center class. It does not extend the pair pinching argument to arbitrary nine-tuples or estimate a full-space heat trace with an inserted spatial cutoff. The two active spatial directions are fixed in the definition (1).
