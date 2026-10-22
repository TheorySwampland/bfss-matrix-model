# SU(3) homogeneous generator weighted power

Date: 2026-10-22. Batch: 075. Status: the actual filtered homogeneous generator has three ordinary conjugate derivatives paid by three physical position powers. Its weighted first-order map also gives a fractional source graph beyond one derivative when an actual zero-inverse column has a positive weighted charge moment. These are domain and norm statements for the unchanged generator. They do not prove higher commutator regularity, a higher homogeneous inverse-charge estimate, or a positive-boundary resolvent estimate. The unit [entry](../ENTRY.md) was reread in full. These deductions await independent review.

## Fixed generator

Keep the original physical child and its actual homogeneous current generator:

$$
H=H_3=Q_3^2,\qquad
\rho=\langle X_3\rangle,\qquad
P_0=1-\Pi_0(H),\qquad
A=\overline{F(H)P_0\mathcal A_{\mathrm{raw}}P_0F(H)}.
\tag{1}
$$

Here \(F\) is the fixed real compact smooth filter from the original construction. It is not a shrinking spectral filter. The self-adjoint operator \(A\) and its core are those in [recursive homogeneous generator](fixed-rank-recursive-homogeneous-generator.md), equation (23), or the rank-three realization in [low-current domain](su3-low-current-domain.md). In particular \(D(\rho)\subset D(A)\).

The recursive note supplies the actual weighted raw estimate

$$
\|\rho^s\mathcal A_{\mathrm{raw}}v\|
\le C_s\bigl(\|\rho^{s+1}Q_3v\|+\|\rho^sv\|\bigr),
\qquad s\ge0,
\tag{2}
$$

on its displayed weighted charge domain. All child ground corrections already inside the raw recursive sum, all original physical cutoffs, and every retained section are included in (2).

Separate only the original parent ground correction:

$$
\begin{aligned}
D_0&=-\Pi_0\mathcal A_{\mathrm{raw}}
-\mathcal A_{\mathrm{raw}}\Pi_0
+\Pi_0\mathcal A_{\mathrm{raw}}\Pi_0,\\
A&=F(H)(\mathcal A_{\mathrm{raw}}+D_0)F(H).
\end{aligned}
\tag{3}
$$

The first term of \(D_0\) has its bounded adjoint meaning. The same recursive note proves

$$
\|\rho^sD_0\|+\|D_0\rho^s\|<\infty,
\qquad 0\le s<\frac52.
\tag{4}
$$

Thus (3) is an equality of the established closed realization and its bounded parent ground correction. No replacement of the generator or Hamiltonian is made.

## Weighted first-order map

Write \(\mathcal H_s=\{u:\rho^su\in L^2\}\). The fixed-filter spatial calculus gives
\[
F(H),\ Q_3F(H):\mathcal H_t\longrightarrow\mathcal H_t
\]
for every prescribed finite \(t\). Apply (2) to \(F(H)v\), then apply the outer filter. The raw part of (3) obeys
\[
\|\rho^sF(H)\mathcal A_{\mathrm{raw}}F(H)v\|
\le C_s\|\rho^{s+1}v\|.
\]
For its ground part, (4) gives
\[
\|\rho^sF(H)D_0F(H)v\|
\le C_s\|v\|.
\]
Consequently

$$
\boxed{
A:\mathcal H_{s+1}\longrightarrow\mathcal H_s,
\qquad
\|\rho^sAv\|\le C_s\|\rho^{s+1}v\|,
\qquad 0\le s<\frac52.
}
\tag{5}
$$

The upper limit in (5) comes from the known output moments of \(D_0\). Expanding (3) first is useful: estimating the inner \(P_0F(H)v\) in \(\mathcal H_{s+1}\) separately would impose the unnecessary parent ground moment \(s+1<5/2\).

Equation (5) includes the domain assertion. The input belongs to \(D(\rho)\), hence to the known domain of \(A\). Compact physical core approximation in \(\mathcal H_{s+1}\), the bound just proved, and closedness of multiplication by \(\rho^s\) identify the weighted output with that closed operator. No unfiltered sum is asserted self-adjoint.

## Ordinary power

Let \(j\ge1\) be an integer and suppose
\[
s\ge0,\qquad s+j-1<5/2.
\]
Apply (5) successively to an input in \(\mathcal H_{s+j}\). Each intermediate vector before the last application lies in at least \(\mathcal H_1\subset D(A)\). Thus the composition is the actual power of the self-adjoint operator, and

$$
\boxed{
\rho^sA^j\rho^{-(s+j)}\in\mathcal B,
\qquad s\ge0,\quad s+j-1<\frac52.
}
\tag{6}
$$

Equivalently its bounded realization is the ordered product

$$
\rho^sA^j\rho^{-(s+j)}
=\prod_{k=0}^{j-1}
\bigl(\rho^{s+k}A\rho^{-(s+k+1)}\bigr),
\tag{7}
$$

with increasing \(k\) from left to right. The preceding domain argument justifies the cancellations in (7); it is not an algebraic composition of unproved unbounded extensions.

In particular

$$
\boxed{
A^j\rho^{-j}\in\mathcal B,\qquad j=1,2,3,
\qquad
\langle A\rangle^\sigma\rho^{-\sigma}\in\mathcal B,
\quad 0\le\sigma\le3.
}
\tag{8}
$$

The integer estimates control the ordinary \(A^j\) graph. Complex interpolation between the weighted Hilbert scale and the self-adjoint \(A\)-graph scale gives the second assertion. The finite constants depend on the one fixed filter and cover.

For example the second power requires only
\[
A^2\rho^{-2}
=(A\rho^{-1})(\rho A\rho^{-2}).
\]
It does not require commuting \(Q_3^{-1}\) through a first-current remainder. The third power follows by the same argument at weights zero, one and two, all strictly within (4).

## Actual source graph

There is a separate consequence useful for zero-inverse columns. Suppose a bounded family \(Z\) from a Hilbert source space satisfies

$$
\rho^qZ\in\mathcal B,\qquad
\rho^{q+1}Q_3Z\in\mathcal B,
\qquad 0<q<\frac12.
\tag{9}
$$

For the literal finite dressed probe of [penalty radial weight defect](su3-penalty-radial-weight-defect.md), equations (16)–(17), these are actual established estimates. The family there is \(Z=h^{-1}Q_hS\), where \(h=H_3+C_3C_3^*\), and its actual ground tail is retained. The generator in the present argument is still the original \(A\) of (1).

Since \([\rho,F(H)]\) is bounded on each fixed weighted scale, one has
\[
\rho^{q+1}Q_3F(H)Z
=\rho^{q+1}F(H)Q_3Z\in\mathcal B.
\]
Using (2), the outer weighted filter and (4) therefore gives

$$
\boxed{\rho^qAZ\in\mathcal B.}
\tag{10}
$$

The actual domain follows by compact radial approximation: the extra term from \(Q_3\) on a cutoff is controlled by the \(\rho^qZ\) tail in (9). The bounded filtered ground correction is already included in (10).

Apply the \(\sigma=q\) case of (8) to \(\rho^qAZ\). Since \(A\) is self-adjoint, this is the spectral graph of one additional fractional power. Thus

$$
\boxed{
\langle A\rangle^{1+q}Z\in\mathcal B,
\qquad 0<q<\frac12.
}
\tag{11}
$$

Indeed \((1+|a|^2)^{(1+q)/2}\) is bounded by a fixed multiple of \(1+|a|(1+|a|^2)^{q/2}\), so the norm of \(Z\) and that of \(\langle A\rangle^qAZ\) give (11). The same proof applies to any bounded infinite column satisfying (9), and to its parameter derivatives when their bounds in (9) are uniform.

## Scope

Equations (8) and (11) are ordinary generator domain estimates. They do not establish a bound for the literal higher mixed expression
\[
\rho^{-1}F(H)Q_3\mathcal R F(H)Q_3^{-1}P_0
\]
when \(\mathcal R\) is merely the bounded homogeneous first-current representative. They also give no \(C^3(A)\) regularity for \(H_3\), for the actual penalty reference \(h\), or for their first currents.

The original finite probe, all proper source rows, the full source Gram and every point-spectrum principal coordinate are unaffected. A positive-boundary theorem using (11) must still verify the required current and quantitative regularity for that same Hamiltonian and conjugate. In particular the graph exponent \(1+q\) is not, by itself, a positive-boundary Hölder exponent.
