# Physical star counterexample to the resolvent row bound

This continuation-39 calculation disproves the proposed uniform bound \(C_a\leq 4N\) for the actual adjoint inertia of the nine physical matrix coordinates. It leaves open a weaker bound \(C_a\leq cN\) with a uniform constant \(c<6\).

## Convention

Let \(\mathfrak h_N\) be the real space of traceless Hermitian matrices, with \(\langle u,v\rangle=\operatorname{Tr}(uv)\), and use its complexification for adjoint operators. For Hermitian \(X_I\), put

\[
D_I=\operatorname{ad}_{X_I},\qquad
\mathcal I=\sum_{I=1}^{9}D_I^2.
\]

Choose a Hermitian orthonormal eigenbasis \(t_b\) of \(\mathcal I\), with eigenvalues \(\lambda_b>0\). For any Hermitian orthonormal basis \(t_c\), the row under consideration is

\[
b_{ab}=\sum_{I,c}\left|\left\langle t_b,
 \{\operatorname{ad}_{t_c},D_I\}t_a\right\rangle\right|^2,
\qquad
C_a=\sum_b\frac{b_{ab}}{\lambda_a+\lambda_b}.
\]

Writing \(A=\operatorname{ad}_{t_a}\), cyclicity of the fundamental trace and the Jacobi identity give the direct Parseval formula

\[
b_{ab}=\sum_I\left\|(D_IA-2AD_I)t_b\right\|_{\mathrm{HS}}^2.
\tag{1}
\]

Indeed, the coefficient of \(t_c\) before taking its squared norm is \([[X_I,t_a],t_b]-[t_a,[X_I,t_b]]=(D_IA-2AD_I)t_b\). Formula (1) therefore computes the original row, without assuming a bound on \(J,Z,E\).

## Physical configuration

Take \(N=n+1\), with \(2\leq n\leq9\), and label fundamental indices by \(0,1,\ldots,n\). Let

\[
X_l=E_{0l}+E_{l0}\quad(1\leq l\leq n),
\qquad X_I=0\quad(n<I\leq9),
\]

\[
a=t_a=\frac{\operatorname{diag}(n,-1,\ldots,-1)}{\sqrt{n(n+1)}},
\qquad \lambda_a=2(n+1),
\qquad \delta^2=\frac{n+1}{n}.
\tag{2}
\]

Here \(\operatorname{Tr}a=0\) and \(\operatorname{Tr}a^2=1\). Decompose \(\mathfrak h_N\) into the radial line \(\mathbb Ra\), the traceless Hermitian leaf block \(\mathfrak h_n\), and the center-to-leaf vectors

\[
S_l=\frac{E_{0l}+E_{l0}}{\sqrt2},
\qquad T_l=\frac{i(E_{0l}-E_{l0})}{\sqrt2}.
\]

The inertia and the original row are diagonal by sector in the following sense: every unit vector in a listed sector has the displayed \(\lambda_b\) and \(b_{ab}\).

| Sector | Dimension | \(\lambda_b\) | \(b_{ab}\) |
| --- | ---: | ---: | ---: |
| \(\mathbb Ra\) | \(1\) | \(2(n+1)\) | \(8\delta^2(n+1)\) |
| \(\mathfrak h_n\) | \(n^2-1\) | \(2\) | \(8\delta^2\) |
| \(\operatorname{span}\{S_l\}\) | \(n\) | \(n-1\) | \(\delta^2(n+3)\) |
| \(\operatorname{span}\{T_l\}\) | \(n\) | \(n+3\) | \(\delta^2(n-1)\) |

To verify the inertia column, use

\[
\mathcal I(u)=Qu+uQ-2\sum_{l=1}^nX_luX_l,
\qquad Q=\sum_lX_l^2=\operatorname{diag}(n,1,\ldots,1).
\tag{3}
\]

All four displayed eigenvalues are positive, so this is a valid configuration with strictly positive traceless inertia.

For the row column, \(A\) annihilates the entire block diagonal sector \(\mathbb Ra\oplus\mathfrak h_n\), and \(A^2=\delta^2\) on the center-to-leaf sector. Every \(D_l\) exchanges those two sectors. Thus, for a block diagonal eigenvector, (1) gives \(b_{ab}=4\delta^2\lambda_b\). For a center-to-leaf eigenvector, \(AD_lt_b=0\), so (1) gives \(b_{ab}=\langle At_b,\mathcal I At_b\rangle\). The operator \(A\) exchanges the \(S\) and \(T\) sectors with squared coefficient \(\delta^2\), proving the last two entries.

## Exact violation

Summing the row in the table gives

\[
\begin{aligned}
C_a
&=\delta^2\left(2+\frac{4(n^2-1)}{n+2}\right)
 +(n+1)\left(\frac{n+3}{3n+1}+\frac{n-1}{3n+5}\right),\\
\frac{C_a}{N}
&=\frac{14}{3}-\frac{6}{n+2}
 +\frac{32}{3(3n+1)(3n+5)}.
\end{aligned}
\tag{4}
\]

In particular, \(n=7\) uses seven of the nine original coordinates and gives

\[
N=8,\qquad
C_a=\frac{13792}{429}
=32+\frac{64}{429}>4N.
\tag{5}
\]

The inertia spectrum is \(2\) with multiplicity \(48\), \(6\) with multiplicity \(7\), \(10\) with multiplicity \(7\), and the simple eigenvalue \(16\). Positivity and simplicity imply that the radial eigenvector and its row continue continuously under sufficiently small physical perturbations. The strict violation therefore persists on an open neighborhood, including configurations with all nine coordinates nonzero.

As a separate exact algebraic check, with \(R=(\mathcal I+16)^{-1}\), the same configuration gives

\[
\operatorname{Tr}_{\mathrm{ad}}A^2=16,\qquad
J=\operatorname{Tr}_{\mathrm{ad}}RA^2=\frac{96}{143},\qquad
Z=\operatorname{Tr}_{\mathrm{ad}}RA\mathcal IA=\frac{784}{143},
\]

\[
E=\sum_I\operatorname{Tr}_{\mathrm{ad}}
 R[D_I,A]^*[D_I,A]=\frac{5212}{429}.
\]

These values reproduce (5) through \(C_a=4N-4\lambda_aJ-Z+4E\). Direct rational matrix algebra on the full \(8\times8\) matrix-unit space also gives \(\operatorname{Tr}R\sum_I(D_IA-2AD_I)^*(D_IA-2AD_I)=13792/429\); the scalar identity contributes zero, so the full-space calculation equals the traceless one.

## Scope

This physical example refutes \(C_a\leq4N\), rather than merely refuting a consequence of the abstract eigenoperator relation. Within this family the nine-coordinate restriction requires \(n\leq9\); no unrestricted large-\(n\) limit is being asserted. At \(n=9\), \(C_a/N=1273/308\), which remains below \(6\). A uniform constant \(c<6\), and any downstream Hardy or Gibbs statement that would require it, remain unproved by this calculation.

## Verification

The author freshly read [ENTRY.md](../ENTRY.md) and [input/problem.md](../input/problem.md) before this attempt. The candidate bound came from the continuation-38 [resolvent probe](../work/journal.md#uniform-coarse-rounding-and-actual-tube-suppression). The star configuration was proposed analytically; the sole independent peer checked its mechanism and then audited the complete assembled source, as recorded in the [sole review](resolvent-row-star-review39.md). The root agent subsequently freshly read the entire five-display proof and the whole review and passed both. This paragraph records provenance only and changes no formula or claim.
