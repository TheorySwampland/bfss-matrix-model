# Low rank buffer heat

A configuration with a core of fixed operator width and an arbitrary rank-\(q\) buffer has a physical Dirichlet heat bound with radius cost \(O(Nq\log(\mathrm e+D))\). The buffer amplitude and its smallest singular value need no separate bound. A single orbit-averaged ambient cutoff aligns its core range into a fixed space of at most \(9q\) defining colors. The remaining core has bounded ordinary coordinate volume. Positivity of the projected external supercharge permits reducing only the external kinetic coefficient before using its free heat bound.

The proof retains every original fermion and every unreduced momentum. It does not extract the intrinsic core quartic potential: the complete shifted core potential is positive and can be dropped when the core width is fixed. Thus the \(NqR^4\) curvature debt from an intrinsic-potential comparison is unnecessary for this theorem.

The [entry](../ENTRY.md), [input authority](../input/README.md), and [question](../input/21-bfss-low-temperature-energy.md) were read in full. The Markdown style skill was applied. The inputs are [ambient protected core transfer](ambient-protected-core-transfer.md), [projected external supercharge](projected-external-supercharge.md), [low rank buffer Yukawa](low-rank-buffer-yukawa.md), and [fixed core external heat](fixed-core-external-heat.md). The alternative finite-range localization is [low rank buffer tube atlas](low-rank-buffer-tube-atlas.md). The present theorem uses the single ambient seed, so its proof needs neither a finite range net nor a Coulomb density estimate. These deductions have not undergone independent review.

## Physical class

Fix \(R>0\) and \(\beta_0>0\). Let \(N\ge2\), \(0\le q<N\), \(n=N-q\), and \(D\ge1\). A configuration belongs to the raw class if

1. \(|X|_{\rm HS}\le\sqrt N D\);
2. there is a rank-\(n\) orthogonal projection \(P_0\) for which the centered core tuple has width at most \(R\):

\[
B_{0,I}
=P_0X_IP_0-\frac{\operatorname{Tr}(P_0X_IP_0)}nP_0,
\qquad
\max_I\|B_{0,I}\|_{\rm op}\le R.
\tag{1}
\]

All entries meeting \(Q=1-P_0\), including its diagonal block, are arbitrary subject only to the total radius. There is no separation condition between the core and the buffer. The projection and the scalar core center may vary with the configuration.

Let \(\mathcal O\) be a gauge-invariant open Dirichlet region contained in this class. Denote the original unshifted BFSS Hamiltonian by \(H_{N,0}\); a prescribed nonnegative scalar mass term may also be retained. The physical trace satisfies

\[
\boxed{
\log\operatorname{Tr}_{\rm phys}
e^{-\beta H_{N,s,\mathcal O}^D}
\le C_{R,\beta_0}N^2
+C_{\beta_0}Nq\log(\mathrm e+D),
\qquad \beta\ge\beta_0.
}
\tag{2}
\]

The constants are independent of \(N,q,D\), the buffer entries, the core projection, and the positive mass coefficient. In particular,

\[
q\log(\mathrm e+D)\le A N
\quad\Longrightarrow\quad
\log Z_{\mathcal O}(\beta)\le C_{R,\beta_0,A}N^2.
\tag{3}
\]

The theorem concerns this bounded-core class. It does not assert that an arbitrary collision configuration admits such a core.

## Ambient transfer

First assume \(1\le q\le N/20\). Fix a canonical rank-\(n\) core \(P_0\), and fix \(L\subset P_0\) of rank

\[
\ell=9q,
\qquad
P_1=P_0-L,
\qquad
m=\operatorname{rank}P_1=N-10q\ge N/2.
\tag{4}
\]

Every raw configuration can be conjugated to this core, then conjugated within it so that the stacked core–buffer range lies in \(L\). This is a pointwise coverage statement, not a differentiable choice of gauge. The single-seed construction in [ambient protected core transfer](ambient-protected-core-transfer.md) implements it without differentiating the range projection.

For a fixed tolerance \(\varepsilon>0\), that construction uses a seed with core width \(2R\), residual buffer incidence below \(\varepsilon\), and radius below \(3\sqrt N D/2\). Convolution with an invariant compact kernel at scale

\[
k=\frac1{24}\min\{R,\varepsilon,D\}
\tag{5}
\]

produces one physical-to-ordinary isometry. Its target is supported where

\[
\boxed{
\max_I\|B_{0,I}\|_{\rm op}<B:=3R,
\qquad
\|(P_1X_1Q,\ldots,P_1X_9Q)\|_{\rm op}<\delta:=2\varepsilon,
\qquad
|X|_{\rm HS}<\sqrt N D_*,
\quad D_*=2D.
}
\tag{6}
\]

The physical IMS loss is \(E_{\rm IMS}\le CN^2/k^2\). All original ambient coordinates, momenta, and fermions remain in the target. The target may retain the joint \(SU(P_1)\) constraint, but dropping it gives an ordinary heat upper bound. There is no product neutrality assumption and no eliminated Gauss charge.

Take \(\varepsilon=1\) from now on. Then \(k\) has a positive lower bound depending only on \(R\), and \(E_{\rm IMS}\le C_RN^2\).

## Exact ordinary lower form

Use the fixed orthogonal color split

\[
\mathfrak{su}(N)=\mathfrak k\oplus\mathfrak e,
\qquad
\mathfrak k=\mathfrak{su}(P_1\mathbb C^N),
\qquad
d=\dim\mathfrak e=N^2-m^2\le20Nq.
\tag{7}
\]

The projected-supercharge identity gives, in the full flat coordinates,

\[
H_{N,0}=H_{\mathfrak k}+H_{\mathfrak e}
+F_{\mathfrak k\mathfrak e},
\qquad
H_{\mathfrak a}
=T_{\mathfrak a}
+\frac N2\sum_{I<J}
\|P_{\mathfrak a}[X_I,X_J]_R\|_{\rm HS}^2
+F_{\mathfrak a\mathfrak a}(X)
\succeq0.
\tag{8}
\]

This holds for any fixed color projection, without a Lie-closure requirement for its complement. The positivity is an actual averaged supercharge identity on the unreduced ordinary space.

The core Yukawa block is the intrinsic rank-\(m\) Yukawa operator. It depends only on \(P_1XP_1\), and its scalar center has no effect. By (6),

\[
\|F_{\mathfrak k\mathfrak k}(X)\|
\le72m^2B,
\qquad
\boxed{H_{\mathfrak k}\succeq T_{\mathfrak k}-72m^2B.}
\tag{9}
\]

In (9), the entire actual projected core curvature is discarded as a nonnegative scalar potential. It may contain arbitrarily large buffer-curvature shifts before this deletion; no comparison with an intrinsic core commutator is used.

The incidence between \(P_1\) and its defining-space complement is the sum of the new core-to-\(L\) block and the residual core-to-\(Q\) block. If \(W_I\) is its Hermitian offdiagonal matrix, then

\[
\operatorname{Tr}|W_I|
\le2\ell B+2q\delta,
\qquad
\boxed{
\|F_{\mathfrak k\mathfrak e}\|
\le\|F_N(W)\|
\le144N(\ell B+q\delta).
}
\tag{10}
\]

The first inequality uses the rank bounds of the two rectangular blocks. The mixed Yukawa extraction is a Clifford-parity contraction, so it introduces no extra factor.

The full one-particle Yukawa coefficient has Hilbert–Schmidt square \(32N|X|_{\rm HS}^2\). Its external compression has rank at most \(16d\). Hence

\[
\|F_{\mathfrak e\mathfrak e}(X)\|
\le4\sqrt{2Nd}\,|X|_{\rm HS}
\le4\sqrt2\,N\sqrt d\,D_*.
\tag{11}
\]

Choose

\[
\theta=\frac{\sqrt d}{ND_*}\le1.
\tag{12}
\]

Because \(H_{\mathfrak e}\succeq0\), one may first replace it by \(\theta H_{\mathfrak e}\). Only then discard its positive scalar potential and use (11). Equations (8)–(12) prove the actual lower form

\[
\boxed{
H_{N,0}^D
\succeq
\left[T_{\mathfrak k}+\theta T_{\mathfrak e}\right]^D-E,
\qquad
E=72m^2B+144N(\ell B+q\delta)+4\sqrt2\,d
\le C_RN^2.
}
\tag{13}
\]

The Dirichlet support in (13) is the actual outer target. The core kinetic coefficient remains one. The external coefficient alone is reduced, using the positive operator in (8). A positive scalar mass may be dropped from this lower form.

## Product volume comparison

After (13), enlarge the target to a product of coordinate balls. The core color coordinates are the trace-free \(P_1\) compressions. Their real dimension is

\[
d_c=9(m^2-1),
\qquad
|x_{\mathfrak k}|_{\rm HS}\le3B\sqrt m.
\tag{14}
\]

The radius follows because compression and subtraction of the scalar part contract the Hilbert–Schmidt norm of each \(B_{0,I}\). The external coordinate ball has dimension \(d_b=9d\) and radius at most \(\sqrt N D_*\). Both statements use the inherited trace metric.

The ordinary free heat-volume bound for the core, at a fixed positive inverse temperature \(b\), is therefore

\[
Z_{\mathfrak k}^{\rm free}(b)
\le
\left(\frac{C N B^2}{b m}\right)^{9(m^2-1)/2},
\qquad
\log Z_{\mathfrak k}^{\rm free}(b)\le C_{R,b}N^2.
\tag{15}
\]

Here \(m\ge N/2\). A factor smaller than one may be replaced by a larger one. The external bound with coefficient \(\theta/(2N)\) is

\[
Z_{\mathfrak e}^{\rm free}(b)
\le
\left(\frac{C N^2D_*^2}{b\theta d}\right)^{9d/2}
=
\left(\frac{C N^3D_*^3}{b d^{3/2}}\right)^{9d/2}.
\tag{16}
\]

Consequently

\[
\begin{aligned}
\log Z_{\mathfrak e}^{\rm free}(b)
&\le C_bN^2+C\,d\log(\mathrm e+D),\\
d\log(N^2/d)&\le N^2/\mathrm e.
\end{aligned}
\tag{17}
\]

The complete original fermion multiplicity contributes \(2^{8(N^2-1)}\), only once. Dirichlet min–max is applied after the total lower form (13); it does not assert a heat-semigroup Loewner inequality or compress a full-space Gaussian to a Dirichlet wall. Equations (13)–(17) give the ordinary outer-target trace estimate

\[
\boxed{
\log Z_{\rm out}(b)
\le C_{R,b}N^2+C\,d\log(\mathrm e+D)
\le C_{R,b}N^2+CNq\log(\mathrm e+D).
}
\tag{18}
\]

This estimate is for the full interacting ordinary Hamiltonian on the specified Dirichlet target, obtained through a valid total form comparison. It is stronger than a bound for frozen external fibers alone.

## Physical composition

The original unshifted physical Dirichlet Hamiltonian is nonnegative. For \(\beta\ge\beta_0\), first warm that original operator to \(b=\beta_0\). Apply the ambient isometry and its IMS bound only afterward. The resulting comparison is

\[
\boxed{
Z_{\mathcal O}(\beta)
\le Z_{\mathcal O}(\beta_0)
\le e^{\beta_0E_{\rm IMS}}Z_{\rm out}(\beta_0).
}
\tag{19}
\]

Together with (18), this proves (2) for \(1\le q\le N/20\). All warming occurred before a scalar localization loss or lower-form replacement. There is one ordinary target, so no chart-count term or orbit-coverage denominator enters the trace.

At \(q=0\), the full centered tuple has width \(R\), and the ordinary bounded-volume argument gives (2) directly. For \(q>N/20\), use the crude full-ball bound

\[
\log\operatorname{Tr}e^{-\beta H_{N,0,{\rm ball}}^D}
\le C_{\beta_0}N^2
+C_{\beta_0}N^2\log(\mathrm e+D),
\qquad \beta\ge\beta_0.
\tag{20}
\]

To prove (20), use positivity to warm to
\(\tau=\min\{\beta_0,1\}/(1+D)\). On the full radius ball the Yukawa norm is at most \(CN^2D\); after discarding the scalar quartic, its heat cost at \(\tau\) is \(O(N^2)\). The free diagonal kernel times the volume of the \(9(N^2-1)\)-dimensional ball has logarithm \(O(N^2)+O(N^2\log(\mathrm e+D))\), and the original fermion multiplicity costs \(O(N^2)\). Since \(N^2<20Nq\) in this case, (20) implies (2). No bounded-core input is needed for this large-buffer branch.

## Auxiliary weight and mass floor

Let \(\mathscr V\) carry any unitary \(SU(N)\) representation, and let \(A\ge0\) be a self-adjoint auxiliary operator commuting with that representation, with \(\operatorname{Tr}_{\mathscr V}e^{-\beta A}<\infty\). Keep the joint physical constraint on bosons, original fermions, and \(\mathscr V\). The same theorem gives

\[
\boxed{
\operatorname{Tr}_{\rm phys}
e^{-\beta(H_{N,s,\mathcal O}^D\otimes I+I\otimes A)}
\le
\exp\!\left[
C_{R,\beta_0}N^2+CNq\log(\mathrm e+D)
\right]
\operatorname{Tr}_{\mathscr V}e^{-\beta A}.
}
\tag{21}
\]

The ambient cutoff is scalar on the complete module. Its norm and IMS identities use the unitarity of the joint gauge representation and introduce no auxiliary-generator norm. The lower form (13) acts as the identity on \(\mathscr V\). One warms only the commuting BFSS factor; the auxiliary weight remains at its original \(\beta\). After the isometry, discarding the remaining joint constraint bounds the trace by the ordinary spatial and fermion trace times the displayed auxiliary trace. Finite-dimensional auxiliary subspaces and monotone trace limits give the same conclusion for trace-class weights.

If the prescribed positive scalar mass potential has a lower bound \(M_{\mathcal O}\) on the original source region, its contribution may be retained as a source floor before warming. The right side of (21) then has the extra factor \(e^{-\beta M_{\mathcal O}}\). No additive subtraction from the physical Hamiltonian or auxiliary temperature change is used.

## Remaining boundary

The core width is fixed in (2). If it grows with \(D\), the free core bound in (15) has an extensive \(N^2\log R\) cost, and the scalar floor in (9) also grows with \(R\). A different cold core estimate is then needed.

For that possible extension, keeping the intrinsic core rather than dropping its scalar potential gives a concrete threshold. If the original centered core has width \(R\), the new core-to-\(L\) width is at most \(R\), and the residual core-to-\(Q\) width is \(\varepsilon\), the nuclear-norm curvature pairing gives

\[
H_{\mathfrak k}
\succeq H_{\rm intrinsic}
-144N\bigl(\ell R^4+qR^2\varepsilon^2\bigr).
\tag{22}
\]

Together with the mixed Yukawa bound, the explicit scalar cost is
\(O(N[\ell(R^4+R)+q(R^2\varepsilon^2+\varepsilon)])\).
This follows by bounding the commutator norm of the compressed core by \(2R^2\), the curvature-defect trace norm by \(2\ell R^2+2q\varepsilon^2\), and keeping the entire nonnegative defect square. The rank-five commuting example in [low rank buffer curvature](low-rank-buffer-curvature.md) shows why a scalar intrinsic-potential comparison cannot generally replace its quartic width dependence by logarithmic entropy.

The smaller non-Lie core from the projected-supercharge note removes only \(\ell^2\) color directions and cancels exact \(L\times L\) buffer curvature. It has different unresolved terms. Its mixed Yukawa can grow with the buffer amplitude, and a fixed tube with residual \(Z_1=(1-P_L)Z\) restores \(P_1\)-to-\(L\) curvature of the form \(Z_{1,I}Z_{L,J}^*-Z_{1,J}Z_{L,I}^*\). This is \(O(\varepsilon\|Z_L\|)\), rather than uniformly bounded at fixed \(\varepsilon\). By contrast, the intrinsic \(P_1\) core sees only the quadratic residual \(Z_1Z_1^*\). The present fixed-width theorem needs neither non-Lie extraction nor a moving range frame.

Finally, the external color dimension is small because the defining-space complement of \(P_1\) has rank \(10q\). An additional macroscopic halo would make the external dimension \(O(N^2)\) if treated by the same coefficient reduction. The theorem therefore concerns a bounded core plus a small arbitrary buffer; it does not claim to preserve an independently cold macroscopic halo.
