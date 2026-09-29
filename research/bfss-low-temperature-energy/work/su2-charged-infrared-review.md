# SU(2) charged infrared review

This independent review read the complete [twenty-equation charged source](su2-charged-infrared.md), the complete [global singlet upper construction](su2-global-heat-upper.md), its [durable review](su2-global-heat-review.md), and the complete [matching lower construction](su2-infrared-count.md), against the [entry](../ENTRY.md) and [problem](../input/problem.md). The charged theorem passes. The sole correction requested was a prose normalization after equation (16): the normalized ratio is bounded by \(K_\beta/(1-e^{-2s})\), whereas the unnormalized sum has the additional factor \(Z_0(\beta,m)\).

## Representation normalization

The invariant realization \((\mathscr H_{\rm amb}\otimes V_\ell^*)^{SU(2)}\) is the multiplicity space, with no factor \(2\ell+1\) in its heat trace. The actual boson and complete fermion representations are center-even, so half-integer external types contribute zero. Every integer-spin type has exactly one zero circle weight; hence \(\dim\mathcal R^T=\sum_\ell a_\ell\) for a finite reducible external representation. The trace-metric Casimir \(2\ell(\ell+1)\) agrees with the prescribed orthonormal Hermitian basis.

Tensoring the principal-coordinate construction with \(\mathcal R^*\) replaces the transverse color generators by their sum with the external generators. It changes neither the scalar metric, Jacobian, fast oscillator, nor Yukawa potential. The omitted vertical term remains a nonnegative square. Its removal therefore costs no Casimir-dependent scalar.

## Residual connection and heat trace

The residual circle projection is genuinely preserved by the full mechanical connection. Its coefficient \((r^2I+AA^{\mathsf T})^{-1}A\) and the two transverse generators transform in the dual two-dimensional color actions, so their contraction commutes with the combined residual action. The spatial frame connection commutes with that circle as well. This remains true with the external generator included; imposing the fiber projection introduces no missing derivative.

The fast ground space has residual charge zero and dimension \(256\). The eight positive and eight negative bosonic modes, together with the corresponding fermionic modes, give precisely the character in equation (7). For a single integer spin, its circle weights each have multiplicity one. Therefore its projected fiber heat is bounded by the unrestricted physical fast heat, independently of \(\ell\), and converges to \(256\) as the slow radius tends to infinity. For a general external representation the corresponding limit is \(256\dim\mathcal R^T\).

Fixed-frequency total Hermite projections commute with the residual circle and Weyl actions. The exact compressed kinetic form retains its positive off-projection square. Discarding that square gives a lower comparison form on the constrained space; min–max then has the stated heat-trace direction. The remaining connection is unitary. Schatten Hölder applies with the projected fiber heat bound even though this connection does not commute with the fast Hamiltonian.

At each fixed external representation, the mechanical connection is bounded on the slow exterior and the same Hermite form-core argument applies. Uniformity of its derivative norm in \(\ell\) is unnecessary: the finite-rank trace estimates use only unitarity and the representation-uniform fiber heat bound. The infinite-fiber limit uses lower semicontinuity of a positive constrained trace, not convergence or monotonicity of a signed twisted trace.

## Weyl factor and global passage

The Weyl operator squares to one on the center-even sector and normalizes the residual circle. Its eigenvalue on the external zero-weight line is \((-1)^\ell\). That sign does not remove half of the local Cartan ground space: it relates the fiber over \(z\) to the fiber over \(-z\). The antipodal scalar heat kernel has uniformly bounded integral \(2^{-9}\), so its twisted contribution is lower order than the \(m^{-9}\) ordinary trace. This proves the factor \(1/2\) in the upper coefficient.

The gauge-invariant IMS cover preserves every external sector. The compact and noncone pieces have the same mass-independent scalar heat bounds as before; discarding their invariant constraint costs at most \(2^{24}\dim\mathcal R_+\). Their constants and the localization error are otherwise independent of the external representation. Fixing the radius gives the uniform coarse bound. Taking mass to zero first and radius to infinity second gives the sharp fixed-representation upper coefficient.

For the lower coefficient, tensoring all \(256\) Cartan components with \((\mathcal R^*)^T\) preserves exact residual equivariance and the full isometry. The additional color derivatives contribute only inverse-radius errors at fixed \(\mathcal R\). The half-space packet construction avoids the Weyl boundary and retains every component. Its phase volume is \(128\dim\mathcal R^T\,u^9/9!\), so the matching heat coefficient is \(128\dim\mathcal R^T\,\beta^{-9}\). No fast-vacuum assumption enters the separate upper proof.

## Charge sum and reference pairing

The coarse bound and the singlet lower asymptotic give a uniform bound for \(Z_\ell/(d_\ell Z_0)\) on \(0<m\le1\). Thus the summability hypothesis \(\sum_\ell d_\ell a_\ell<\infty\) is sufficient for the exact dominated-convergence statement. In particular,

\[
\sum_{\ell\ge0}\frac{e^{-2s\ell}}{2\ell+1}
=e^s\operatorname{arctanh}(e^{-s})
\]

has the correct coefficient and converges for every \(s>0\). The fixed ambient dilation \(a=(2/N)^{1/3}\) sends inverse temperature to \(a\beta\) and mass to \(m/a\); the factors cancel in the leading \(m^{-9}\) coefficient. Its constants are not uniform as the ambient rank grows.

In the \((2,1)\) reference coupling, internal types have trivial relative central action. Each such spin-\(\ell\) representation contributes one maximal-torus invariant vector, while a relatively charged type contributes none. The two weights of \(W\) are linearly independent characters of the residual torus. Their image can have a finite kernel, which does not alter Haar integration or the condition that both total exponents vanish. Thus the limiting coupled factor is exactly \(A(q)^2\). Since \(c_0=1\) and \(c_1=16\), it starts \(1+512q^2\); the fast singlet factor starts \(1+256q^2\). Positivity of the multiplicity series gives the stated difference at least \(256q^2\) for every \(q>0\).

This is an actual full-coordinate charged BFSS theorem at rank two and an exact consequence for its reference-coupled Gauss sum. It establishes neither a rank-uniform charged comparison nor a matching physical rank-three tube asymptotic. The distinction between those conclusions and the prescribed rank-first thermal limits is maintained throughout the source.
