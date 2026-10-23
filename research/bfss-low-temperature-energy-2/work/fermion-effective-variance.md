# Fermion effective variance

Status: exact algebraic reduction of the effective fermion variance in the maximally mixed fermion gauge-singlet state to one intermediate gauge-Casimir variance. The reduction uses a single irreducible flavor tensor and includes all normalization factors. The subsequent [global antipodal estimate](fermion-global-antipodal-bound.md) proves the required rank-uniform \(O(N^2)\) bound for this actual trace; the algebraic reduction here does not assert that bound for arbitrary invariant singlet densities.

## Definition

Set \(m=16\), \(d=N^2-1\), and \(c=Nd/4\). Use

\[
\{\psi_\alpha^b,\psi_\beta^e\}
=\delta_{\alpha\beta}\delta_{be},
\qquad
\sum_{b,e}f^{abe}f^{a'be}=2N\delta_{aa'}.
\]

Let \(P_s\) be the fermion gauge-singlet projector, \(M_N=\operatorname{Tr}P_s\), and

\[
\rho_s=P_s/M_N,
\qquad
\langle X\rangle_s=\operatorname{Tr}(\rho_sX).
\]

The state \(\rho_s\) is flavor \(SO(16)\)-invariant. Define the symmetric flavor bilinear

\[
D_{\alpha\beta}^a
=\frac i2 f^{abe}\psi_\alpha^b\psi_\beta^e,
\qquad
D_{\alpha\beta}^a=D_{\beta\alpha}^a,
\qquad
Q^a=\sum_\alpha D_{\alpha\alpha}^a.
\tag{1}
\]

For a real symmetric matrix \(G\), put

\[
B_G^a=\sum_{\alpha,\beta}G_{\alpha\beta}D_{\alpha\beta}^a,
\qquad
\mathcal C(G)=\sum_a(B_G^a)^2.
\tag{2}
\]

The nine real symmetric BFSS Clifford matrices satisfy

\[
\{\Gamma^I,\Gamma^J\}=2\delta_{IJ}\mathbf1,
\qquad
\operatorname{tr}\Gamma^I=0,
\qquad
\operatorname{tr}(\Gamma^I\Gamma^J)=16\delta_{IJ}.
\]

The two observables of interest are

\[
C_{\mathrm{vec}}=\sum_{I=1}^9\mathcal C(\Gamma^I),
\qquad
A_N=9d-\frac{C_{\mathrm{vec}}}{2N}.
\tag{3}
\]

Their already established means are

\[
\langle C_{\mathrm{vec}}\rangle_s=\frac{192}{5}Nd,
\qquad
\langle A_N\rangle_s=-\frac{51}{5}d.
\tag{4}
\]

The [free fermion Casimir note](free-fermion-casimir.md) gives the underlying single-flavor identity and its extension to nonzero total fermion gauge charge.

## Operator tensor

Define the gauge-invariant, operator-valued tensor

\[
K_{\alpha\beta,\gamma\delta}
=\frac12\sum_a
\{D_{\alpha\beta}^a,D_{\gamma\delta}^a\}.
\tag{5}
\]

It is symmetric within each index pair and under exchange of the pairs. Its components preserve the fermion gauge-singlet space. All operator identities below are restricted to that space.

First, the pair trace is zero:

\[
\sum_\alpha K_{\alpha\alpha,\gamma\delta}=0.
\tag{6}
\]

Indeed, this trace is \(\frac12\sum_a\{Q^a,D_{\gamma\delta}^a\}\). The contraction \(\sum_a[Q^a,D_{\gamma\delta}^a]\) is zero because \(D^a\) transforms in the adjoint representation. The remaining product has \(Q^a\) on the right and annihilates singlets.

Second, the completely symmetric part is scalar. For every \(u\in\mathbb R^{16}\), the real fermions \(\chi^b=\sum_\alpha u_\alpha\psi_\alpha^b\) obey \(\{\chi^b,\chi^e\}=|u|^2\delta_{be}\). The single-flavor Clifford and Jacobi calculation therefore gives

\[
\sum_a
\left(\sum_{\alpha,\beta}
u_\alpha u_\beta D_{\alpha\beta}^a\right)^2
=c|u|^4\mathbf1.
\]

Equating coefficients yields

\[
K_{(\alpha\beta,\gamma\delta)}
=\frac c3J_{\alpha\beta\gamma\delta}\mathbf1,
\qquad
J_{\alpha\beta\gamma\delta}
=\delta_{\alpha\beta}\delta_{\gamma\delta}
+\delta_{\alpha\gamma}\delta_{\beta\delta}
+\delta_{\alpha\delta}\delta_{\beta\gamma}.
\tag{7}
\]

Here complete symmetrization, for a tensor with the pair symmetries of (5), is the average over its three pairings.

## Weyl component

Let \(V=\mathbb R^{16}\) and \(E=\operatorname{Sym}^2_0(V)\), with matrix inner product \(\langle G,H\rangle=\operatorname{tr}(GH)\). Its dimension is \(135\), and its identity tensor is

\[
(\mathbb I_E)_{\alpha\beta,\gamma\delta}
=\frac12
(\delta_{\alpha\gamma}\delta_{\beta\delta}
+\delta_{\alpha\delta}\delta_{\beta\gamma})
-\frac1{16}\delta_{\alpha\beta}\delta_{\gamma\delta}.
\tag{8}
\]

As a tensor in \(\operatorname{Sym}^2(E)\),

\[
K=\frac{16c}{15}\mathbb I_E+\mathcal H.
\tag{9}
\]

Equations (6) and (7) imply that \(\mathcal H\) has zero pair trace and zero completely symmetric part. Contracting the latter identity gives zero crossed trace as well. Thus \(\mathcal H\) belongs to the traceless Young \((2,2)\) representation \(W\), the algebraic Weyl-curvature representation, of \(SO(16)\).

For clarity, a tensor \(H\) in this realization of \(W\) obeys

\[
\begin{gathered}
H_{\alpha\beta,\gamma\delta}
=H_{\beta\alpha,\gamma\delta}
=H_{\gamma\delta,\alpha\beta},\\
H_{\alpha\beta,\gamma\delta}
+H_{\alpha\gamma,\beta\delta}
+H_{\alpha\delta,\beta\gamma}=0,\\
\sum_\alpha H_{\alpha\alpha,\gamma\delta}=0,
\qquad
\sum_\alpha H_{\alpha\beta,\alpha\delta}=0.
\end{gathered}
\tag{10}
\]

The usual antisymmetric-pair realization of the Weyl tensor is obtained by a linear rearrangement of indices. The symmetric-pair realization (10) retains the full four-index contraction as its norm.

The orthogonal decomposition is

\[
\operatorname{Sym}^2(E)
=\mathbf1\oplus\operatorname{Sym}^2_0(V)
\oplus\operatorname{Sym}^4_0(V)\oplus W,
\tag{11}
\]

with dimensions \(1,135,3740,5304\), respectively. These dimensions sum to \(135\cdot136/2=9180\). The last component has dimension

\[
D_W=\frac{m(m+1)(m+2)(m-3)}{12}=5304.
\]

The decomposition follows by first separating the completely symmetric fourth-order tensor from the Young \((2,2)\) tensor and then removing all traces. The traceless Young \((2,2)\) component is irreducible for \(SO(16)\); the special splitting of four-dimensional Weyl curvature does not occur here.

Equation (9) also recovers the full \(135\)-direction singlet identity. For any orthonormal basis \(e_\mu\) of \(E\),

\[
\sum_{\mu=1}^{135}\mathcal C(4e_\mu)
=16\operatorname{Tr}_E K
=576Nd\,\mathbf1.
\tag{12}
\]

The factor \(4\) is essential: the BFSS matrices have squared matrix norm \(16\), whereas the \(e_\mu\) have squared norm one.

## Invariant covariance

For tensors \(S,T\in W\), define

\[
\mathfrak b(S,T)
=\left\langle
(S:\mathcal H)(T:\mathcal H)
\right\rangle_s,
\qquad
S:\mathcal H
=\sum_{\alpha,\beta,\gamma,\delta}
S_{\alpha\beta,\gamma\delta}
\mathcal H_{\alpha\beta,\gamma\delta}.
\]

This bilinear form is real, symmetric, and nonnegative on the diagonal. Reality and symmetry follow from cyclicity of the normalized trace on the singlet space. Flavor invariance and irreducibility of \(W\) imply

\[
\mathfrak b(S,T)=\kappa_N\langle S,T\rangle,
\qquad \kappa_N\ge0.
\tag{13}
\]

The mean of \(\mathcal H\) is zero. In an orthonormal basis \(w_r\) of \(W\),

\[
\kappa_N
=\frac1{5304}
\left\langle
\sum_{r=1}^{5304}(w_r:\mathcal H)^2
\right\rangle_s
=\frac1{5304}
\left\langle
\sum_{\alpha,\beta,\gamma,\delta}
\mathcal H_{\alpha\beta,\gamma\delta}^2
\right\rangle_s.
\tag{14}
\]

The last sum is the full tensor norm, not an unnormalized sum over an independent set of symmetric entries. Consequently every variance of a linear contraction of \(K\) is determined by the squared norm of its \(W\)-projection and the single scalar \(\kappa_N\).

## Nine-matrix projection

Put \(\gamma_I=\Gamma^I/4\), so the nine \(\gamma_I\) are orthonormal in \(E\), and let

\[
P_{\alpha\beta,\gamma\delta}
=\sum_{I=1}^9
(\gamma_I)_{\alpha\beta}(\gamma_I)_{\gamma\delta}.
\tag{15}
\]

As an operator on \(E\), \(P\) is an orthogonal rank-nine projector, with

\[
\|P\|^2=9,
\qquad
P_0=\frac1{15}\mathbb I_E,
\qquad
\|P_0\|^2=\frac35.
\tag{16}
\]

Its crossed trace is

\[
\sum_\beta P_{\alpha\beta,\gamma\beta}
=\frac9{16}\delta_{\alpha\gamma}.
\tag{17}
\]

Thus it has no traceless rank-two component. To determine its harmonic rank-four component, write \(P_{\mathrm{sym}}\) for its complete symmetrization. Clifford anticommutation gives

\[
\begin{aligned}
\sum_{\alpha,\beta,\gamma,\delta}
P_{\alpha\beta,\gamma\delta}
P_{\alpha\gamma,\beta\delta}
&=
\frac1{16^2}
\sum_{I,J}
\operatorname{tr}(\Gamma^I\Gamma^J\Gamma^I\Gamma^J)
\\
&=\frac{9-9\cdot8}{16}
=-\frac{63}{16}.
\end{aligned}
\tag{18}
\]

Since complete symmetrization is an orthogonal projection,

\[
\|P_{\mathrm{sym}}\|^2
=\frac13\left(9+2\left(-\frac{63}{16}\right)\right)
=\frac38.
\tag{19}
\]

The scalar part of \(P_{\mathrm{sym}}\) is \(J/48\). Its squared norm is also \(3/8\), because \(\|J\|^2=3m(m+2)=864\). Equations (17)–(19) therefore leave no harmonic rank-four component:

\[
\boxed{
P=P_0+P_W,
\qquad
\|P_W\|^2=\frac{42}{5}.
}
\tag{20}
\]

By (2), (5), and (15),

\[
C_{\mathrm{vec}}=16\,P:K.
\]

Consequently

\[
\operatorname{Var}_s(C_{\mathrm{vec}})
=256\,\frac{42}{5}\,\kappa_N
=\frac{448}{1105}
\left\langle\sum_{\alpha,\beta,\gamma,\delta}
\mathcal H_{\alpha\beta,\gamma\delta}^2\right\rangle_s.
\tag{21}
\]

## Single-matrix projection

Fix one Clifford matrix \(\Gamma\), set \(\gamma=\Gamma/4\), and define the rank-one tensor \(p=\gamma\otimes\gamma\). It obeys

\[
\|p\|^2=1,
\qquad
\|p_0\|^2=\frac1{135}.
\tag{22}
\]

Since \(\gamma^2=\mathbf1/16\), its crossed trace is scalar and its traceless rank-two component vanishes. Its complete symmetrization satisfies

\[
\|p_{\mathrm{sym}}\|^2
=\frac13\left(1+2\operatorname{tr}\gamma^4\right)
=\frac13\left(1+\frac18\right)
=\frac38.
\tag{23}
\]

The scalar part of \(p_{\mathrm{sym}}\) is \(J/432\), with squared norm \(1/216\). Therefore the harmonic fourth-order component has squared norm

\[
\|p_4\|^2=\frac38-\frac1{216}=\frac{10}{27}.
\]

Using the orthogonal decomposition (11) gives

\[
\boxed{
\|p_W\|^2
=1-\frac1{135}-\frac{10}{27}
=\frac{28}{45}.
}
\tag{24}
\]

The harmonic fourth-order component of \(p\) does not contribute to the observable fluctuation because \(\mathcal H\) lies entirely in \(W\). Since \(\mathcal C(\Gamma)=16\,p:K\), equations (13), (20), and (24) prove

\[
\boxed{
\operatorname{Var}_s(C_{\mathrm{vec}})
=\frac{27}{2}\operatorname{Var}_s(\mathcal C(\Gamma)).
}
\tag{25}
\]

In particular, the nine separate variances cannot be added as if the nine observables were independent. The factor \(27/2\) includes all their covariances.

## Intermediate Casimir

Rotate \(\Gamma\) to \(\operatorname{diag}(1,\ldots,1,-1,\ldots,-1)\), with eight signs of each kind. Define

\[
Q_+^a=\sum_{\alpha=1}^8D_{\alpha\alpha}^a,
\qquad
Q_-^a=\sum_{\alpha=9}^{16}D_{\alpha\alpha}^a,
\qquad
C_+=\sum_a(Q_+^a)^2.
\tag{26}
\]

The two charge families commute, and \((Q_+^a+Q_-^a)P_s=0\). Hence the following is an operator identity on the total singlet space:

\[
\mathcal C(\Gamma)
=\sum_a(Q_+^a-Q_-^a)^2
=4C_+.
\tag{27}
\]

Combining (3), (25), and (27) gives the exact reduction

\[
\boxed{
\begin{aligned}
\operatorname{Var}_s(C_{\mathrm{vec}})
&=216\,\operatorname{Var}_s(C_+),\\
\operatorname{Var}_s(A_N)
&=\frac{54}{N^2}\operatorname{Var}_s(C_+).
\end{aligned}
}
\tag{28}
\]

The unresolved invariant is therefore explicit: it is the variance of the gauge Casimir carried by eight real, or four complex, adjoint fermion flavors within the maximally mixed total fermion-singlet state.

Equivalently, decompose the four-complex-flavor representation as

\[
\mathcal R_4
=\bigwedge(\mathbb C^4\otimes\mathfrak{sl}_N\mathbb C)
=\bigoplus_\lambda \mathbb C^{m_\lambda}\otimes V_\lambda,
\qquad
p_\lambda
=\frac{m_\lambda m_{\lambda^*}}
{\sum_\mu m_\mu m_{\mu^*}}.
\tag{29}
\]

Then \(C_+\) has the distribution \(C_2(\lambda)\) with weights \(p_\lambda\), and

\[
\operatorname{Var}_s(A_N)
=\frac{54}{N^2}
\left[
\sum_\lambda p_\lambda C_2(\lambda)^2
-\left(\frac{16}{15}Nd\right)^2
\right].
\tag{30}
\]

The mean Casimir in (30) agrees with the old [single-matrix representation calculation](../../bfss-low-temperature-energy/work/mixed-yukawa-gain.md#single-matrix-representation). The new conclusion is the exact reduction of the full nine-matrix variance to its second Casimir moment.

## Remaining bound

A uniform estimate \(\operatorname{Var}_s(C_+)=O(N^4)\) is equivalent, by (28), to \(\operatorname{Var}_s(A_N)=O(N^2)\). The identities above determine the precise invariant needing that bound; they do not estimate its second moment at the required scale.

This note concerns the \(q=0\) free physical ensemble, where the boson state is its vacuum and the fermion density is \(\rho_s\). At \(q>0\), physical singlets can pair charged fermion sectors with charged boson sectors. The fermion charge \(Q\) then need not vanish, so (6), (9), and (27) are not asserted for that ensemble. The finite-\(q\) mean and Casimir bound in [free fermion Casimir](free-fermion-casimir.md) do not supply the variance identity (28).

## State-uniform obstruction

Flavor invariance and Gauss' law alone cannot prove the required \(O(N^4)\) bound for \(\operatorname{Var}(C_+)\). There are ordinary, flavor-invariant fermion gauge-singlet densities whose variance is at least a positive constant times \(N^2d^2\), of order \(N^6\). The following construction concerns such a density; it is not the actual maximally mixed singlet density \(\rho_s\).

Choose an orthogonal complex structure \(J\) on the real flavor space:

\[
J^T=-J,
\qquad J^2=-\mathbf1.
\]

Let \(\Omega_J\) be the fermion Fock vacuum whose two-point function is

\[
\langle\psi_\alpha^b\psi_\beta^e\rangle_{\Omega_J}
=\frac12(\delta_{\alpha\beta}+iJ_{\alpha\beta})\delta_{be}.
\tag{31}
\]

The gauge action acts identically on all flavor copies and preserves this polarization. Its vacuum charge vanishes, so \(\Omega_J\) is a gauge singlet. The \(SO(16)\) orbit of any one such vacuum stays within the gauge-singlet space. Average the vacuum projector over that orbit:

\[
\widetilde\rho
=\int_{SO(16)}
|\Omega_{gJg^T}\rangle\langle\Omega_{gJg^T}|\,dg.
\tag{32}
\]

This is a normalized, positive, flavor-invariant gauge-singlet density.

For \(\alpha\ne\beta\), Wick contraction of (31) gives

\[
\sum_a
\langle D_{\alpha\alpha}^aD_{\beta\beta}^a\rangle_{\Omega_J}
=-cJ_{\alpha\beta}^2.
\tag{33}
\]

For equal flavors the value is \(c\), by the operator identity already used above. If \(J_{++}\) denotes the \(8\times8\) restriction to the plus-flavor space in (26), then

\[
\langle C_+\rangle_{\Omega_J}
=c(8-S),
\qquad
S=\|J_{++}\|_{\mathrm F}^2.
\tag{34}
\]

The distribution of \(S\) on the flavor orbit is independent of \(N\), and its variance can be evaluated exactly. A row of \(J\), after omitting its zero diagonal entry, is uniformly distributed on the unit sphere in \(\mathbb R^{15}\). Therefore

\[
\mathbb E J_{12}^2=\frac1{15},
\qquad
\mathbb E J_{12}^4=\frac3{15\cdot17},
\qquad
\mathbb E J_{12}^2J_{13}^2=\frac1{15\cdot17}.
\tag{35}
\]

The fixed identity \(\sum_{i<j}J_{ij}^2=8\), multiplied by \(J_{12}^2\) and averaged, determines the disjoint-edge moment:

\[
\mathbb E J_{12}^2J_{34}^2=\frac1{17\cdot13}.
\tag{36}
\]

All these moments are constant over the choices of distinct indices by flavor symmetry. There are \(28\) unordered index pairs in the plus-flavor space. For each pair, twelve other pairs share one endpoint and fifteen are disjoint. Since \(S=2\sum_{1\le i<j\le8}J_{ij}^2\), equations (35)–(36) give

\[
\begin{aligned}
\mathbb E S&=\frac{56}{15},\\
\mathbb E S^2
&=4\cdot28
\left[
\frac3{15\cdot17}
+\frac{12}{15\cdot17}
+\frac{15}{17\cdot13}
\right]
=\frac{3136}{221},\\
\operatorname{Var}(S)
&=\frac{3136}{221}-\frac{3136}{225}
=\frac{12544}{49725}>0.
\end{aligned}
\tag{37}
\]

The law of total variance for a mixture of quantum states follows by expanding both sides of

\[
\operatorname{Var}_{\widetilde\rho}(C_+)
=
\mathbb E_J\operatorname{Var}_{\Omega_J}(C_+)
+
\operatorname{Var}_J\bigl(\langle C_+\rangle_{\Omega_J}\bigr).
\]

The first term is nonnegative. Equations (34) and (37) consequently prove

\[
\boxed{
\operatorname{Var}_{\widetilde\rho}(C_+)
\ge
\frac{784}{49725}N^2d^2.
}
\tag{38}
\]

The Weyl reduction also applies to the symmetrized covariance in any flavor-invariant gauge-singlet density: the positive symmetric form \(\frac12\langle\{S:\mathcal H,T:\mathcal H\}\rangle\) is a scalar multiple of the invariant inner product on \(W\). Its diagonal is the ordinary variance. Thus (28) remains valid for \(\widetilde\rho\), and (38) gives

\[
\boxed{
\operatorname{Var}_{\widetilde\rho}(A_N)
\ge\frac{4704}{5525}d^2.
}
\tag{39}
\]

These are lower bounds of order \(N^6\) and \(N^4\), respectively. They rule out a state-independent operator estimate at the desired smaller scale based only on flavor symmetry, the Clifford algebra, and the singlet constraint. Any successful \(O(N^2)\) bound for the actual \(\operatorname{Var}_s(A_N)\) must use the specific weights of the maximally mixed singlet trace, or another property that excludes the density (32).
