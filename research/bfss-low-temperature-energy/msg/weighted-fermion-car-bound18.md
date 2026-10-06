# Weighted fermion current bound

For the rank-one Yukawa covariance audit. This note establishes a finite CAR statement on the full exterior Fock space. It does not assert the remaining BFSS covariance reduction.

## Statement

Let \(c_{ij,s}\), \(1\le i,j\le N\), \(1\le s\le q\), be canonical complex fermions. Let \(\sigma_s\in\{\pm1\}\), let \(X=X^\dagger\), and let \(\{Z_a\}_{a=1}^{N^2}\) be a real Hilbert–Schmidt orthonormal basis of the Hermitian \(N\times N\) matrices, normalized by \(\operatorname{tr}(Z_aZ_b)=\delta_{ab}\). With \(L_XY=XY\) and \(R_ZY=YZ\), define

\[
B_a=\sum_s\sigma_s\,d\Gamma_s(L_XR_{Z_a}),
\qquad
A_a=\sum_s\sigma_s\,d\Gamma_s(L_{XZ_a+Z_aX}).
\]

Then, on the entire fermion Fock space,

\[
\boxed{
\sum_aB_a^2\le4q^2N^2\operatorname{tr}(X^2)\,I,
\qquad
\sum_aA_a^2\le q^2(6N^2-2N)\operatorname{tr}(X^2)\,I.
}
\]

These are operator inequalities, so no gauge restriction, occupation restriction, or choice of density matrix is needed. The constants in these two displayed estimates are sufficient rather than optimal. Removing any orthonormal subset of \(Z_a\) preserves the inequalities because each removed square is positive.

## Reduction

For self-adjoint \(H_s\),

\[
\left(\sum_s\sigma_sH_s\right)^2
\le q\sum_sH_s^2.
\]

Consequently, the \(q=1\) estimates imply the displayed \(q^2\) estimates. Unitary covariance permits \(X=\operatorname{diag}(x_1,\ldots,x_N)\). In the remainder of the right-current calculation, \(q=1\).

Set

\[
E_{il}=\sum_jc_{ij}^\dagger c_{lj},
\quad n_i=E_{ii},
\quad T_{jk}=\sum_ix_ic_{ij}^\dagger c_{ik}.
\]

Completeness of the Hermitian basis gives

\[
\sum_aB_a^2=\sum_{j,k}T_{jk}T_{kj},
\qquad
\sum_aA_a^2=\sum_{i,l}(x_i+x_l)^2E_{il}E_{li}.
\]

Each \(E_{il}E_{li}\) is positive and \(0\le n_i\le N I\).

## Right current proof

Direct CAR expansion gives the exact identity

\[
\sum_{j,k}T_{jk}T_{kj}
=N\sum_ix_i^2n_i
+\left(\sum_ix_i\right)\left(\sum_ix_in_i\right)
-\sum_{i,l}x_ix_lE_{il}E_{li}.
\tag{1}
\]

For example, the quartic term follows from

\[
E_{il}E_{li}
=n_i+\sum_{j,k}c_{ij}^\dagger c_{lk}^\dagger c_{ik}c_{lj}.
\]

If every \(x_i\ge0\), the final term of (1) is negative semidefinite. Therefore

\[
\begin{aligned}
\sum_aB_a^2
&\le N^2\sum_ix_i^2 I+N\left(\sum_ix_i\right)^2I\\
&\le2N^2\sum_ix_i^2I.
\end{aligned}
\]

For arbitrary signs, write \(X=X_+-X_-\), with diagonal nonnegative parts having disjoint support. For every \(a\),

\[
(B_a(X_+)-B_a(X_-))^2
\le2B_a(X_+)^2+2B_a(X_-)^2.
\]

Summing and using \(\operatorname{tr}(X_+^2)+\operatorname{tr}(X_-^2)=\operatorname{tr}(X^2)\) proves the constant \(4\).

## Creation matrix lemma

The following elementary estimate avoids a branching or Casimir calculation. Allow \(n\) rows and \(m\) flavors, with

\[
E_{jk}=\sum_{a=1}^m c_{ja}^\dagger c_{ka}.
\]

Let the operator matrix \(C:\mathbb C^m\otimes\mathcal F\to\mathbb C^n\otimes\mathcal F\) have entries \(C_{ja}=c_{ja}^\dagger\). Then

\[
M:=CC^\dagger=[E_{jk}],
\qquad
\boxed{\|C\|^2=\|M\|\le n+m-1.}
\tag{2}
\]

To prove this using only finite-dimensional spectral algebra, let \(e_{ab}\) denote matrix units on \(\mathbb C^n\) and define

\[
G_{ab}=I\otimes E_{ab}-e_{ba}\otimes I.
\]

The CAR current commutator is

\[
[E_{ab},E_{jk}]=\delta_{bj}E_{ak}-\delta_{ak}E_{jb}.
\]

It gives \([G_{ab},M]=0\). For strictly decreasing real numbers \(h_1>\cdots>h_n\), put

\[
H=\sum_jh_jG_{jj}.
\]

Inside an eigenspace \(M\Psi=\lambda\Psi\), choose a nonzero \(H\)-eigenvector with maximal eigenvalue. Since

\[
[H,G_{ab}]=(h_a-h_b)G_{ab},
\]

maximality gives \(G_{ab}\Psi=0\) for \(a<b\). Write

\[
\Psi=\sum_je_j\otimes\psi_j.
\]

The highest-weight condition just derived means

\[
E_{ab}\psi_j=\delta_{jb}\psi_a,\qquad a<b.
\]

Let \(r\) be the smallest index with \(\psi_r\ne0\). The \(r\)-th component of \(M\Psi=\lambda\Psi\) is then

\[
\lambda\psi_r
=E_{rr}\psi_r+\sum_{k>r}E_{rk}\psi_k
=(E_{rr}+n-r)\psi_r.
\]

Because \(0\le E_{rr}\le mI\), this proves \(\lambda\le m+n-r\le m+n-1\). Positivity of \(M=CC^\dagger\) completes (2). In particular, no representation classification enters this argument.

## Fixed-row lemma

With \(n,m\) as above, set \(p=E_{ii}\) and \(L=n+m-1\). Applying \(C\) to the column vector \((c_{ia}\psi)_a\) gives

\[
\sum_j\|E_{ji}\psi\|^2
\le L\sum_a\|c_{ia}\psi\|^2
=L\langle\psi,p\psi\rangle.
\]

Thus

\[
Q_i:=\sum_jE_{ij}E_{ji}\le Lp.
\tag{3}
\]

Apply the same statement to the hole annihilators \(d_{ja}=c_{ja}^\dagger\), whose currents are

\[
E^{\mathrm h}_{jk}=m\delta_{jk}-E_{kj}.
\]

Writing \(\widetilde Q_i=\sum_jE_{ji}E_{ij}\), the hole version of (3) is

\[
\widetilde Q_i-2mp+m^2I\le L(mI-p).
\]

Adding the two inequalities gives the sharp full-Fock row estimate

\[
\boxed{
Q_i+\widetilde Q_i
\le m(n-1)I+2mp
\le m(n+2m-1)I.
}
\tag{4}
\]

The final constant is attained by the occupation state with all \(m\) modes in row \(i\) filled and every other row empty. Indeed, this state has \(Q_i=m(m+n-1)\) and \(\widetilde Q_i=m^2\).

## Left current proof

Return to \(n=m=N\), \(q=1\). Formula (4) gives

\[
S_i:=\sum_l(E_{il}E_{li}+E_{li}E_{il})
\le(3N^2-N)I.
\]

The scalar inequality \((x_i+x_l)^2\le2x_i^2+2x_l^2\), positivity of \(E_{il}E_{li}\), and interchange of \(i,l\) yield

\[
\sum_aA_a^2
\le2\sum_ix_i^2S_i
\le(6N^2-2N)\sum_ix_i^2I.
\]

The earlier species reduction completes the asserted bound.

## Failed shortcut

For two distinct rows define the color-current contraction

\[
K_{il}=\sum_{j,k}
(c_{ij}^\dagger c_{ik})(c_{lk}^\dagger c_{lj}).
\]

The conjectured absolute operator bound \(\lVert K_{il}\rVert=O(N)\) is false. On the determinant component of \(\bigwedge^p\mathbb C^N\otimes\bigwedge^{N-p}\mathbb C^N\), its eigenvalue is \(-p(N-p)\), hence order \(N^2\). The one-sided bound \(K_{il}\le NI\) remains true, since \(K_{il}=n_i-E_{il}E_{li}\). The positive/negative decomposition in the right-current proof permits use of a one-sided estimate without losing the desired power of \(N\).

## Independent check

The creation-matrix maximal-weight proof was independently derived by the CAR cross-check subagent and checked component by component by this note's author. The sharp particle-hole bound (4) was derived independently by both agents, including its equality state. An initial separate polynomial-branching proof gave the weaker \(S_i\le5N^2I\), consistent with (4).

Direct sparse CAR matrices on full Fock space were also constructed with occupation-basis signs, using the NumPy and SciPy dependencies through uv. For \(N=2,3\), all entries of identity (1) agreed to at worst \(5.4\times10^{-15}\). The tested \(X\) were \(\operatorname{diag}(1,0,\ldots)\), \(I/\sqrt N\), and \(\operatorname{diag}(1,-1,0,\ldots)/\sqrt2\).

| \(N\) | \(\lVert S_i\rVert\) | \(\lVert\sum B_a^2\rVert\), in the stated order | \(\lVert\sum A_a^2\rVert\), in the stated order |
| --- | --- | --- | --- |
| \(2\) | \(10=3N^2-N\) | \(2,4,3\) | \(18,16,16\) |
| \(3\) | \(24=3N^2-N\) | \(4,9,5.5\) | \(42,36,39\) |

These computations check convention and ordering; the all-\(N\) conclusion follows from the proofs above.

## Assembly review

The assembled [adjacent Yukawa variance bound](joint-yukawa-rank-one-bound18.md), equations (17)–(29), was independently read in full and passes. Its weaker constant \(10\) for the left-current estimate is a valid corollary of this note, and its separate branching proof also passes algebraically.

The following normalization-sensitive points were checked.

* Equation (18) has the correct diagonal and off-diagonal CAR ordering, including the case of equal row indices.
* Equations (20)–(22) use the correct trace-normalized \(U(N)\) Casimir, interlacing difference, and extra copy of the last-row occupation square.
* Direct expansion of the four left/right products and the central projection gives equation (24), including its factor \(2i\).
* The pairing of each real gamma sign sector into four complex species gives eight species in total. For a real skew color matrix \(B\), the two-Majorana lift is exactly \(d\Gamma(iB)\), without a scalar correction.
* Compression through the empty trace-mode isometry gives \(d\Gamma(P_0HP_0)=J^*d\Gamma(H)J\), and \((J^*TJ)^2\le J^*T^2J\). Thus this use of the full matrix CAR bound does not discard any adjoint fermion state.
* The response factor is \(2^2\cdot4=16\), giving \(16\cdot8^2(10+10+4+4)=28672\); the nine-direction inequality gives \(258048\).
* The covariance coefficient yields \(C_{1,N}=64512N^3/[(N+1)(N+2)^2]<64512\).
* For equation (29), \(a(1-a)=3(N-2)/(N+1)^2\). Its final inequality is equivalent to \(13N^2-38N-3\ge0\), with equality at \(N=3\) and positivity thereafter.
* The harmonic Clifford sum in equations (13)–(15) and its constant arithmetic also pass, conditional only on the previously established current estimate quoted in equation (11).
* The twirl identity \(\mathcal V_A=4Na(1-a)R^2I+\mathcal Q_A\) confirms the assembly's concluding one-sided grade-four bound.

This review establishes the lemma applications and their numerical constants. The independent covariance check cited by the assembly remains the source of its earlier projector covariance calculation. No assertion of the full low-temperature limit or of the remaining scalar Gram estimate follows from this review.
