# Global angular heat

The extensive Cartesian heat theorem supplies a global angular heat bound, including every collision stratum. Its radius exponent is linear in rank. The same bound holds for each reflected positive angular square. At fixed positive mass it also confines near-maximizers of the exact radial pressure variational problem to radius of order the inverse mass, once rank is sufficiently large.

The [entry](../ENTRY.md) was read in full, and the Markdown style skill was applied. This is a direct composition of [extensive global heat](extensive-global-heat.md), the accepted [angular shell heat transfer](angular-shell-heat-transfer.md), and the accepted [radial pressure variational principle](radial-angular-pressure.md). It is not an independent review of those inputs. The new consequences have not undergone independent review.

## Angular heat theorem

Use matrix rank \(N\ge2\), normalized radius
\[
y=\frac{|X|}{\sqrt{2N}},
\qquad q_N=9(N-1),
\]
and the original angular Hamiltonian \(B_N(y)\), including its centrifugal term. For an invariant open angular region \(\Omega\), let \(B_N^{\Omega,D}(y)\) be its physical Dirichlet realization. Fix a compact temperature interval \(I=[b,B]\subset(0,\infty)\). Then

\[
\boxed{
\operatorname{Tr}_{\Omega,\mathrm{phys}}
e^{-\beta B_N^{\Omega,D}(y)}
\le e^{C_I N^2}(\mathrm e+y)^{q_N},
\qquad \beta\in I,\quad y\ge1.
}
\tag{1}
\]

The whole sphere is permitted. No regularity of the joint eigenvalue configuration, spectral gap, or collision partition is imposed.

Indeed, the angular shell transfer gives
\[
Z_{B_N^{\Omega,D}}(\beta,y)
\le e^{10\beta N^2}
Z_{H_N^{\mathcal A,\mathrm{Dir}}}(\beta/2),
\tag{2}
\]
where the actual Cartesian shell obeys
\[
\mathcal A\subset
\left\{X:|X|<\sqrt{2N}(y+1/8)\right\}.
\]
Apply the extensive ball theorem with normalized ball radius
\(D=\sqrt2(y+1/8)\) and warm lower inverse temperature \(b/2\). The elementary inequality \(\mathrm e+D\le C(\mathrm e+y)\), together with \(q_N\le9N\), absorbs its numerical factor into \(e^{C_I N^2}\). Equation (2) proves (1). This uses an actual Dirichlet shell trace; it does not identify a full-space trace with an inserted spatial cutoff.

For the fixed-spinor positive square \(P_v^{\Omega,D}(y)\), the accepted reflected identity and trace convexity give
\[
Z_{P_v^{\Omega,D}}(\beta,y)
\le Z_{B_N^{\Omega,D}}(\beta,y).
\tag{3}
\]
The same is true for the average of the sixteen angular squares. Thus (1) holds for these ordinary heat traces as well, with the original physical constraint.

For the whole sphere, define
\[
f_N(\beta,y)=N^{-2}\log Z_{B_N}(\beta,y).
\]
Equation (1) implies
\[
\boxed{
f_N(\beta,y)
\le C_I+\frac{9(N-1)}{N^2}\log(\mathrm e+y).
}
\tag{4}
\]
In particular, the upper bound remains finite in the rank limit for any sequence \(y_N\ge1\) satisfying \(\log y_N=o(N)\). It does not assert convergence of the angular pressure.

## Radial variational localization

Write \(s=m^2\), and retain the exact variational quantity
\[
\mathfrak m_N(\beta,s)
=\sup_{y>0}\{f_N(\beta,y)-\beta s y^2\}.
\tag{5}
\]
The accepted radial theorem compares this supremum with the original normalized pressure up to \(O_{I,s}(N^{-4/3})\), for fixed \(s>0\). The invariant Gaussian lower trial in the extensive heat note gives
\[
N^{-2}\log Z_{N,\sqrt s}(\beta)\ge-27\beta/2,
\qquad 0<s\le1.
\tag{6}
\]
Consequently, for each fixed \(s\in(0,1]\), every sufficiently large rank admits near-maximizers with value at least \(-27\beta/2-2\). Any radius with at least this value and \(y\ge1\) satisfies, by (4),
\[
\beta s y^2
\le K_I+\frac{q_N}{N^2}\log(\mathrm e+y),
\qquad K_I=C_I+27B/2+2.
\tag{7}
\]
For \(y\ge1\), \(\log(\mathrm e+y)\le2y^2\). Once \(q_N/N^2\le bs/4\), equation (7) gives
\[
\boxed{
y\le\sqrt{\frac{2K_I}{bs}}.
}
\tag{8}
\]
Radii below one also satisfy a bound \(C_I s^{-1/2}\). Thus all such near-maximizers lie in \(0<y\le C_I/m\), uniformly in \(\beta\in I\), once rank is large enough for that fixed mass. This statement does not move the mass limit inside the rank limit.

The conclusion concerns the exact angular-pressure variational supremum. It is not a probability estimate for a spatial cutoff in the full interacting Gibbs state, nor a proof that its angular pressure has a unique large-rank limit. It makes the remaining positive-mass variational convergence question compact in the outer radial direction, with the improved inverse-mass scale.
