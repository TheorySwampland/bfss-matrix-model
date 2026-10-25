# Ambient protected core transfer

A bounded core with a small arbitrary buffer admits a physical-to-ordinary transfer using one fixed core projection and one fixed peeled subspace. Orbit averaging supplies the normalization, and compact ambient convolution supplies its kinetic bound. The localized vector retains the joint residual core Gauss constraint. No gauge slice, moving range projection, orientation net, or coordinate density is needed.

The operator comparison is a separate input. For the fixed-width class, the ordinary core heat estimate is already sufficient, so the remaining residual constraint may be dropped after this isometry. For future core estimates that depend on the gauge representation, the same construction preserves the exact joint constraint and gives the weighted multiplicity criterion below.

The [entry](../ENTRY.md) was read in full, and the Markdown style skill was applied. This is a new deduction. It specializes the orbit-normalized convolution in [convolved gauge chart partition](convolved-gauge-chart-partition.md) to full ambient coordinates. The fixed peel is motivated by [protected core buffer peeling](protected-core-buffer-peeling.md), but no differentiable frame from that pointwise construction is used.

## Physical class

Let \(G=SU(N)\), let \(q\ge1\), and put

\[
n=N-q,
\qquad r=9q<n,
\qquad m=n-r=N-10q.
\tag{1}
\]

Fix orthogonal color projections \(P_0,Q\) of ranks \(n,q\), and fix \(L\le P_0\) of rank \(r\). Set \(P_1=P_0-L\), and embed \(K=SU(P_1\mathbb C^N)\cong SU(m)\) in \(G\) by the identity on the complement. The case \(m=1\) has trivial \(K\). The case \(q=0\) is the direct bounded full-core case and needs no peel.

For any rank-\(n\) projection \(P\), define the centered compression

\[
B_{P,I}(X)=PX_IP-\frac{\operatorname{Tr}(PX_IP)}nP,
\qquad
b_P(X)=\max_I\|B_{P,I}(X)\|_{\rm op}.
\tag{2}
\]

There is no bound on the scalar center in (2), apart from the common Hilbert–Schmidt radius. Fix \(R,\varepsilon>0\) and \(D>0\). Let the invariant target be

\[
\mathcal T=
\left\{X: |X|_{\rm HS}\le\sqrt N D,
\quad b_P(X)\le R\text{ for some rank-}n\text{ projection }P\right\}.
\tag{3}
\]

No size or singular-value lower bound is imposed on \(PX(1-P)\) or on the buffer compression. Work on any invariant open Dirichlet region \(\Omega\subset\mathcal T\). Its physical Hilbert space retains the complete original fermion module and the full \(G\)-constraint.

With the fixed projections, write

\[
Z(X)=(P_0X_1Q,\ldots,P_0X_9Q),
\qquad
z(X)=\|P_1Z(X)\|_{\rm op}.
\tag{4}
\]

The operator in (4) maps the orthogonal sum of nine copies of the buffer to \(P_1\mathbb C^N\). For every \(X\in\mathcal T\), a group element first takes its witnessing \(P\) to \(P_0\). The range of \(Z\) then has dimension at most \(9q=r\), and a unitary inside \(P_0\) takes this range into the fixed \(L\). Its determinant can be corrected by a scalar phase without changing conjugation. Thus some \(g\in G\) satisfies

\[
b_{P_0}(gX)\le R,
\qquad z(gX)=0,
\qquad |gX|_{\rm HS}\le\sqrt N D.
\tag{5}
\]

This is only an existence statement for each point. The construction below never differentiates \(g\), and all coordinates of its target remain the original flat ambient coordinates.

## Seed margin

Use the open ordinary seed and outer domain

\[
\begin{aligned}
U&=\{X: b_{P_0}(X)<2R, z(X)<\varepsilon,
\ |X|_{\rm HS}<\tfrac32\sqrt N D\},\\
V&=\{X: b_{P_0}(X)<3R, z(X)<2\varepsilon,
\ |X|_{\rm HS}<2\sqrt N D\}.
\end{aligned}
\tag{6}
\]

Both are \(K\)-invariant. They are ordinary ambient sets, not gauge-chart images. Let

\[
B_k=\{E:\max_I\|E_I\|_{\rm op}\le k\},
\qquad
\boxed{k=\frac1{24}\min\{R,\varepsilon,D\}.}
\tag{7}
\]

For \(E\in B_k\), centering a compression, stacking nine rectangular blocks, and summing their Hilbert–Schmidt norms give respectively

\[
\begin{aligned}
|b_{P_0}(X+E)-b_{P_0}(X)|&\le2k,\\
|z(X+E)-z(X)|&\le3k,\\
|E|_{\rm HS}&\le3\sqrt N k.
\end{aligned}
\tag{8}
\]

Invariance of \(B_k\), (5), and (8) prove the two strict margins

\[
\boxed{
\mathcal T+B_k\subset O:=GU,
\qquad
\overline U+B_k\Subset V.
}
\tag{9}
\]

For the first inclusion, after the alignment in (5), the perturbed widths are at most \(R+2k<2R\), \(3k<\varepsilon\), and the radius is below \(\tfrac32\sqrt N D\). For the second they are at most \(2R+2k<3R\), \(\varepsilon+3k<2\varepsilon\), and the radius is below \(2\sqrt N D\). The compact inclusion follows because the left side is compact in this finite-dimensional ambient space and all three margins are strict.

## Equivariant orbit normalization

Take Haar measure of total mass one and set

\[
A(X)=\int_G1_U(gX)\,dg,
\qquad
p(X)=
\begin{cases}
1_U(X)/A(X),&X\in O,\\
0,&X\notin O,
\end{cases}
\qquad p_0=1_{O^c}.
\tag{10}
\]

The function \(A\) is \(G\)-invariant and positive on \(O\), since \(U\) is open. Therefore \(p\) is \(K\)-invariant, despite its generally nonconstant normalization. The exact identity is

\[
\int_G[p(gX)+p_0(gX)]\,dg=1.
\tag{11}
\]

No lower bound on \(A\) is required. In fact \(p\) is integrable: \(O\) lies in the invariant ball of radius \(\tfrac32\sqrt N D\), and Haar invariance and Tonelli give

\[
\int p(X)\,dX=|O|<\infty.
\tag{12}
\]

Choose an even \(G\)-invariant compact probability kernel \(\gamma\), supported in \(B_k\), whose Fisher information satisfies

\[
F_\gamma=\int\frac{|\nabla\gamma|^2}{\gamma}
\le C\frac{N^3}{k^2}.
\tag{13}
\]

The compact Gaussian operator-norm construction in [operator tube IMS partition](operator-tube-ims-partition.md) supplies this kernel. It may be chosen with bounded \(\gamma\) and bounded compact Fisher density \( |\nabla\gamma|^2/\gamma\). Define

\[
\chi=(\gamma*p)^{1/2},
\qquad \chi_0=(\gamma*p_0)^{1/2}.
\tag{14}
\]

Convolution preserves the orbit identity and the \(K\)-invariance of \(p\). Equations (9)–(14) consequently imply

\[
\boxed{
\begin{gathered}
\chi(k_0X)=\chi(X)\quad(k_0\in K),\\
\int_G[\chi(gX)^2+\chi_0(gX)^2]\,dg=1,\\
\chi_0=0\text{ on }\mathcal T,
\qquad \operatorname{supp}\chi\Subset V.
\end{gathered}}
\tag{15}
\]

Convolution differentiation and Cauchy–Schwarz, followed by Haar averaging and (11), give

\[
\boxed{
\int_G\left(
|\nabla[\chi\circ g](X)|^2+
|\nabla[\chi_0\circ g](X)|^2
\right)dg
\le\frac14F_\gamma.
}
\tag{16}
\]

This is the same Fisher calculation as in the convolved gauge partition. Here (12), bounded compact kernel densities, and the convolution Cauchy–Schwarz bound also show that \(\chi\) and its first weak derivatives are bounded. The square root extends across its zero set by regularization. Thus the ordinary multiplier and its Dirichlet support have no additional domain problem.

## Isometry and retained Gauss constraint

Extend a physical \(\Psi\in\mathcal H_{\Omega}^{G}\) by zero outside \(\Omega\), and define

\[
J\Psi=\chi\Psi.
\tag{17}
\]

The norm density of a physical vector is \(G\)-invariant. Since the orbit average of \(\chi^2\) equals one on \(\Omega\),

\[
\boxed{\|J\Psi\|_{L^2(V)}=\|\Psi\|_{L^2(\Omega)}.}
\tag{18}
\]

Moreover \(\chi\) is \(K\)-invariant. If the physical covariance is written
\(\Psi(gX)=\rho(g)\Psi(X)\), then

\[
(J\Psi)(k_0X)=\rho(k_0)(J\Psi)(X),
\qquad k_0\in K.
\tag{19}
\]

Thus \(J\) maps into the **joint** \(K\)-singlet space of all ambient bosons and the complete fermion module. It does not impose independent neutrality on the core or the buffer.

Let \(H_N\) be the original flat BFSS Hamiltonian, with kinetic coefficient \(1/(2N)\), and allow its unchanged nonnegative scalar infrared mass. Its multiplication potential and Yukawa form are covariant. On compact physical smooth functions, orbit averaging the IMS identity and then using (16) gives

\[
\boxed{
q_{H_N,\Omega}[\Psi]
\ge q_{H_N,V}[J\Psi]
-E_{\rm loc}\|\Psi\|^2,
\qquad
E_{\rm loc}=\frac{F_\gamma}{8N}
\le C\frac{N^2}{k^2}.
}
\tag{20}
\]

The cutoff cross term vanishes after averaging because the averaged partition equals one on the open source region. The gradient norm density and every covariant multiplication-form density of a physical vector are invariant, so no estimate of \(A^{-1}\) enters (20). The bounded multiplier and its compact support in \(V\) extend (18)–(20) to the physical Dirichlet form closure. The source boundary need not be smooth.

Consequently, with the usual Dirichlet realizations,

\[
\boxed{
\operatorname{Tr}_{\Omega,G}e^{-\beta H_N}
\le e^{\beta E_{\rm loc}}
\operatorname{Tr}_{V,K}e^{-\beta H_N}
\le e^{\beta E_{\rm loc}}
\operatorname{Tr}_{V}e^{-\beta H_N}.
}
\tag{21}
\]

This is an isometric form comparison and min–max statement. There is one ordinary ambient target copy. There is no integration variable in the target Hilbert space carrying an extra group-state multiplicity, and no finite orientation or tube-label entropy.

For fixed positive \(R,\varepsilon\) and \(D\ge1\), the localization debt is \(C_{R,\varepsilon}N^2\). The first-label normalization from [low rank buffer tube atlas](low-rank-buffer-tube-atlas.md) is not needed for this gauge-saturated class. Its finite rectangular cover remains useful when an already fixed ordinary chart must be kept and arbitrary core rotations are unavailable.

## Conditional product transfer

Use the fixed orthogonal color decomposition

\[
\mathfrak{su}(N)=\mathfrak k\oplus\mathfrak e,
\qquad
\mathfrak k=\mathfrak{su}(P_1\mathbb C^N),
\qquad
d_e=N^2-m^2.
\tag{22}
\]

All nine coordinates for each color are retained, so this is an orthogonal linear coordinate split with inherited mass \(N\). The scalar trace of the \(P_1\) compression belongs to the external coordinates. On \(V\), the intrinsic traceless core tuple satisfies

\[
\max_I\|\operatorname{tf}_{P_1}(P_1X_IP_1)\|_{\rm op}<6R.
\tag{23}
\]

Indeed, the \(P_0\)-centered compression has width \(3R\), and subtracting its further \(P_1\) trace costs at most another \(3R\). The new \(P_1\)-to-\(L\) blocks have width at most \(3R\); the stacked old-buffer incidence is below \(2\varepsilon\). These are the exact outer parameters for a fixed-projection operator comparison.

Suppose on \(V\), with all original fermions retained, an established lower form is

\[
H_N\succeq H_c\otimes1+1\otimes H_e-E_{\rm op},
\tag{24}
\]

where the two factors are \(K\)-equivariant, and \(V\subset D_c\times D_e\) for \(K\)-invariant factor domains. Zero extension into the larger product Dirichlet domain and (20) give

\[
\boxed{
Z_{\Omega,G}(\beta)
\le e^{\beta(E_{\rm loc}+E_{\rm op})}
\operatorname{Tr}_{(\mathcal H_c\otimes\mathcal H_e)^K}
e^{-\beta(H_c\otimes1+1\otimes H_e)}.
}
\tag{25}
\]

The Clifford split uses the orthogonal fixed color spaces; its complete module is their graded tensor product. Both Hamiltonians in (24) are even, so the heat factorization is the ordinary one. No core or external Clifford modes are removed by (25).

The fixed-projection identity in [projected external supercharge](projected-external-supercharge.md) is applicable to this target because no spatial momentum has been eliminated. For the fixed-width class, one may bound the core Yukawa norm by \(C N^2R\), discard the positive shifted core scalar potential, and keep the core flat kinetic form. The positive external projected operator can be reduced to a small positive free coefficient using its rank-sensitive Yukawa floor. The resulting ordinary heat composition is recorded in [low rank buffer heat](low-rank-buffer-heat.md). Equation (25) supplies its physical transfer; it does not require a charged core heat theorem.

## Exact representation criterion

For a future nontrivial core heat bound, decompose the two \(K\)-representations as

\[
\mathcal H_c=\bigoplus_\lambda V_\lambda\otimes M_{c,\lambda},
\qquad
\mathcal H_e=\bigoplus_\mu V_\mu\otimes M_{e,\mu},
\tag{26}
\]

and write \(H_c=\bigoplus_\lambda 1\otimes h_{c,\lambda}\), with the analogous external decomposition. Set

\[
a_\lambda=\operatorname{Tr}_{M_{c,\lambda}}e^{-\beta h_{c,\lambda}},
\qquad
b_\mu=\operatorname{Tr}_{M_{e,\mu}}e^{-\beta h_{e,\mu}},
\qquad d_\lambda=\dim V_\lambda.
\tag{27}
\]

Schur's lemma gives the exact joint-singlet trace

\[
\boxed{
Z_{c,e}^{K}(\beta)=\sum_\lambda a_\lambda b_{\bar\lambda}.
}
\tag{28}
\]

The singlet in \(V_\lambda\otimes V_{\bar\lambda}\) has dimension one; no \(d_\lambda\) factor belongs in (28). The representation-uniform condition needed to bound this trace by the full external heat is

\[
\boxed{
a_\lambda\le F_\beta d_\lambda\quad\text{for every }\lambda.
}
\tag{29}
\]

Indeed,

\[
Z_{c,e}^{K}(\beta)
\le F_\beta\sum_\lambda d_\lambda b_{\bar\lambda}
=F_\beta\operatorname{Tr}_{\mathcal H_e}e^{-\beta H_e}.
\tag{30}
\]

Equivalently, the core trace on its full \(\lambda\)-isotypic subspace is at most \(F_\beta d_\lambda^2\). A further equivalent formulation is that for every finite auxiliary \(K\)-module \(W\),

\[
\operatorname{Tr}_{(\mathcal H_c\otimes W)^K}
e^{-\beta(H_c\otimes1)}
\le F_\beta\dim W.
\tag{31}
\]

Necessity follows by taking \(W=V_{\bar\lambda}\), and sufficiency follows by decomposing \(W\). A core singlet heat bound alone controls only \(a_{\rm trivial}\) and does not imply (29). Conversely, the stronger uniform multiplicity bound \(a_\lambda\le F_\beta\) is unnecessary.

## Scope

The one-seed construction covers the specified bounded core plus arbitrary small buffer class, at fixed \(q\). It does not show that every configuration has such a bounded core. A finite union over admissible ranks can be treated by the same orbit-normalized convolution with one seed per rank; each seed retains its own residual stabilizer, the Fisher bound has no label factor, and the final heat bound sums those targets.

The construction uses the full ambient kinetic operator. It does not repair a moving Coulomb slice whose core momentum already contains a buffer-dependent connection. Its practical gain is that this slice is unnecessary for the present class. Beyond fixed core width, (25) remains valid, but the heat estimate in (29) or another valid core estimate is still a separate analytic requirement.
