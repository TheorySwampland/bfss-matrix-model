# Dilute block review

This independent review concerns the dilute-block construction being developed in [dilute-block.md](dilute-block.md). The repository instruction, [entry](../ENTRY.md), and [complete problem](../input/problem.md) were read. The Hamiltonian normalization, full singlet space, positive scalar regulator, and rank-first order are retained. This review does not assert the requested thermal limit or the $14/5$ law.

The complete construction and cutoff argument have now been read, and claims (1)--(4) of the construction pass this audit. The energy bound holds uniformly on the entire active fermion-singlet subspace, so its exponential spectral count follows from min-max without an entropy loss. Independent narrower checks are recorded in the [geometry review](dilute-geometry-review.md) and [count review](dilute-count-review.md).

## Independent decomposition check

Write $N=k+n$, with fixed $k/N\to f\in(0,1)$, and decompose the color space into block-diagonal $\mathfrak h=\mathfrak{su}(k)\oplus\mathfrak{su}(n)\oplus\mathfrak u(1)$ and the real cross space $\mathfrak p$, of dimension $2kn$. On the separated spectral region, put

\[
X_1=\operatorname{diag}\left(A_1-\frac nN r1_k,B_1+\frac kN r1_n\right),
\qquad \operatorname{Tr}A_1=\operatorname{Tr}B_1=0.
\]

The cross gaps are $d_{ia}=r+b_a-a_i>0$. For a cross boson at fixed frequency $R$, each complex matrix entry has variance $v=1/(2NR)$. The eight transverse matrices consequently contribute $4R+4d_{ia}^2/R$ per cross pair to kinetic plus $X_1$ commutator energy. The filled balanced fermion sea contributes $-8d_{ia}$. Their exact sum is

\[
\frac4R(d_{ia}-R)^2.
\]

Summing the traceless blocks gives the exact residual

\[
\frac{4kn}{R}\langle(r-R)^2\rangle
+\frac4R\left(n\langle\operatorname{Tr}A_1^2\rangle+k\langle\operatorname{Tr}B_1^2\rangle\right)
+\frac{4knm^2}{R}.
\tag{1}
\]

Thus the use of a constant cross frequency is legitimate. It eliminates derivatives of a varying cross Gaussian while leaving an error of order $L^2/R$ after normalization by $N^2$.

For a transverse block matrix $D=\operatorname{diag}(A-nq1_k/N,B+kq1_n/N)$ and an independent cross Gaussian $Z$,

\[
\mathbb E\|[D,Z]\|_{\mathrm{HS}}^2
=2v\left(n\operatorname{Tr}A^2+k\operatorname{Tr}B^2+knq^2\right).
\tag{2}
\]

There are seven partners for each of the eight transverse matrices. The active variance is $\mathbb E\operatorname{Tr}A_I^2=(k^2-1)/(2N\omega)$, the spectator variance is $\mathbb E\operatorname{Tr}B_I^2=\operatorname{Tr}R_B/(2N)$, and a relative transverse Gaussian of frequency $a$ has $kn\mathbb E q_I^2=1/(2a)$. Equation (2) therefore gives exactly

\[
\frac{14}{R}\left(\frac{n(k^2-1)}{N\omega}+\frac{k\mathbb E\operatorname{Tr}R_B}{N}+\frac1a\right).
\tag{3}
\]

For two independent pure cross matrices, $\mathbb E\operatorname{Tr}(Z_I Z_J Z_I Z_J)=0$ and $\mathbb E\operatorname{Tr}(Z_I^2Z_J^2)=knNv^2$. The 28 transverse pairs contribute

\[
\frac{7kn}{R^2}.
\tag{4}
\]

The mixed block-diagonal/cross quartic interference vanishes because the two cross matrices are independent and centered. These checks retain every transverse commutator term.

## Uniform fermion check

The internal active Yukawa compression vanishes for every active fermion vector, including superpositions, provided the $A_1$ cutoff is even. This follows by integrating its coefficient, which is linear in the active matrix, against the centered boson density. The other eight active matrices are uncut centered Gaussians. Terms with a single cross fermion have zero expectation by cross parity. Transverse Yukawa terms are linear in centered transverse matrices. These facts establish operator-valued compression statements, not merely statements for one chosen mixed state.

The cross fermion Casimir also admits a uniform calculation. For $u\in\mathfrak p$, the adjoint generator maps $\mathfrak h$ to $\mathfrak p$ and conversely. Thus its fermionic lift has one internal and one cross Majorana in every summand. In its squared expectation, the scalar part of the cross covariance contributes

\[
4\sum_{u\in\mathfrak p}\sum_{h\in\mathfrak h,p\in\mathfrak p}|(\operatorname{ad}_u)_{hp}|^2.
\]

The non-scalar cross covariance produces an $S(U(k)\times U(n))$-invariant antisymmetric bilinear form on $\mathfrak h$. It is zero: each nontrivial adjoint summand is of real type, the two adjoint summands belong to independent group factors, and the remaining trivial summand is one dimensional. This argument works for an arbitrary internal fermion state and does not assume Gaussian internal four-point functions.

The chosen generator normalization gives $\|\operatorname{ad}_u\|_{\mathrm{HS}}^2=2N$. Since the generator has only the two off-diagonal $\mathfrak h$--$\mathfrak p$ pieces, its $hp$ square sum is $N$. There are $2kn$ cross generators, proving

\[
\sum_{u\in\mathfrak p}\langle Q_u^2\rangle=8Nkn.
\tag{5}
\]

This supplies one rank-uniform estimate; using the norm of each many-fermion generator separately would give an unnecessarily large power of $N$.

The completed construction uses a simpler conservative bound instead of (5). In the eight-species exterior realization, every torus weight obeys $|\lambda_i|\le8(N-1)$. Hence the Casimir $\sum_i\lambda_i(\lambda_i+N+1-2i)$ is at most $72N(N-1)^2$. This bounds the entire fermion Casimir by $72N^3$, with no condition on the fermion state, and suffices for its stated orbit estimate. This alternative independently checks and avoids dependence on the sharper compressed identity (5).

## Geometric check

The independent [geometry review](dilute-geometry-review.md) derives the block-slice metric, its Jacobian, and the resulting kinetic form. In particular, the other eight matrices cannot be omitted from the gauge-orbit derivative. Its precise form contains the combination of the fermion generator and the bosonic orbital derivative.

Let $W$ be the conditional transverse precision on the full real color space, with extremal ratio $\kappa=\lambda_{\max}(W)/\lambda_{\min}(W)$. For one real Gaussian matrix and one orthogonal color generator $K$, the squared orbital derivative is

\[
\frac18\sum_{ij}|K_{ij}|^2\frac{(w_i-w_j)^2}{w_iw_j}.
\]

The ratio in the summand is at most $\kappa$. Summing over eight matrices and all color generators bounds the bosonic Casimir by $2\kappa N(N^2-1)$. The boson-fermion interference vanishes after integration over the real centered transverse Gaussian. Using (5) and a cross gap lower bound $\delta$ therefore gives

\[
E_{\mathrm{orbit}}\le\frac{\kappa(N^2-1)+4kn}{\delta^2}.
\tag{6}
\]

The square root of the slice Jacobian is the positive cross Vandermonde $h=\prod_{ia}d_{ia}$. It is harmonic under the full flat block-matrix Laplacian, including the relative coordinate with coefficient $N/(kn)$. Indeed, in block eigenvalue coordinates $h=\Delta_N/(\Delta_k\Delta_n)$; conjugation by the block Vandermondes reduces this assertion to harmonicity of the full and block Vandermondes. Multiplication by $h^{-1}$ therefore cancels the radial Jacobian term exactly.

The global construction uses the smooth spectral projector onto the lower cluster. It does not choose individual eigenvectors inside either cluster. The associated bundle has stabilizer $S(U(k)\times U(n))$; internal degeneracies are regular points. The balanced cross fermion sea has trivial stabilizer character because its filled-sea determinant character cancels the spin-vacuum character. Thus there is no residual gauge charge or phase obstruction.

## Active constant and count check

Before cutoffs, the active bosonic Gaussian has compressed energy

\[
(k^2-1)\left(\frac{9\omega}{4}+\frac{9k}{N\omega^2}+\frac{9m^2}{4\omega}\right).
\tag{7}
\]

The quartic coefficient is $9$, not $18$. Minimizing its massless value gives $\omega=2(k/N)^{1/3}$ and normalized limit $\tfrac{27}{4}f^{7/3}$. The previously established fermion singlet count has $\log M_k\ge(7/4-o(1))k^2$. A uniform compression bound therefore permits min-max without an entropy loss.

The proposed pressure constant also checks algebraically:

\[
\sup_{0<f\le1}\left(\frac74f^2-\frac{27\beta}{4}f^{7/3}\right)
=\frac{16}{531441}\beta^{-6},
\qquad \beta\ge\frac29.
\tag{8}
\]

The optimizer is $f=(2/(9\beta))^3$. At the endpoint one can approach $f=1$ from below or use the unglued full-rank oscillator. Positive energy slack must absorb all cutoffs and gluing errors before taking the ordered envelopes; it can subsequently tend to zero.

## Cutoff and limit check

The completed construction supplies a rank-uniform cutoff normalization and derivative estimate. A fixed operator-norm cutoff above the Gaussian spectral support has an exponentially small tail at fixed $f,L,\omega$, obtainable by a sphere-net Gaussian estimate. Its derivative is bounded independently of rank. The construction correctly uses the nonnegative conditional expression after transverse oscillator--Yukawa cancellation for the spectator. Thus conditioning costs at most a factor tending to one, while its longitudinal Gaussian and cutoff derivative errors are controlled separately. The signed total energy has not been bounded by invalid conditioning.

The scale choice $a=L^{-1/2}$, $R=L^3$ is consistent with every checked error: the fast residual is $O(L^2/R)$, and the crude mixed and orbit terms are $O(1/(aR))$. The spectator energy tends to zero by the previously reviewed smooth-frequency bound. At fixed $L,a,R$, all regulator costs are finite multiples of $m^2$, including the separated-center term of order $m^2R^2$. One first takes $N\to\infty$ at these fixed parameters, then $m\downarrow0$, and finally improves the variational bound by choosing $L$ arbitrarily large. No physical limit is reversed by the final variational choice.

The result supplies exponentially many low-energy singlets and a positive pressure lower envelope at each positive temperature. It supplies neither an upper pressure bound nor a full-sequence thermal limit. Its $\beta^{-6}$ pressure lower bound is compatible with a putative $\beta^{-9/5}$ black-D0 pressure and does not refute or prove that equation of state.

## Multiple block extension

The stronger all-active construction is given in [multi-block-entropy.md](multi-block-entropy.md). Its complete draft has now been read; statements (2), (3), (33), and (34) pass this independent audit. The following checks concern a fixed finite number $K$ of Gaussian active blocks, with ranks $n_p/N\to f_p>0$, distinct ordered centers $Rc_p$, and constant cross frequencies $Rd_{pq}$ where $d_{pq}=|c_p-c_q|$.

The flag-bundle geometry and harmonic cross Vandermonde extend as stated in the [geometry review](dilute-geometry-review.md). The special two-block fermion identity (5) should not be transferred: for more than two blocks, the commutator of two cross color directions can itself be cross. The full fermion Casimir bound $72N^3$ remains valid and sufficient.

There is an additional pure-cross quartic contribution from paths through three blocks. It is fully retained by the following exact Wick calculation. For a transverse cross matrix $Z$, put

\[
v_{pq}=\frac1{2NRd_{pq}},\qquad
C=\mathbb E Z^2=\bigoplus_{p=1}^K c'_p1_{n_p},\qquad
c'_p=\sum_{q\ne p}n_qv_{pq}.
\]

For independent transverse matrices $Z_I,Z_J$,

\[
\mathbb E\operatorname{Tr}(Z_I^2 Z_J^2)=\operatorname{Tr}C^2,
\qquad
\mathbb E\operatorname{Tr}(Z_I Z_J Z_I Z_J)=0.
\]

For the second equality, the two Wick contractions force all four matrix indices equal; diagonal entries of a pure cross matrix vanish. Thus all 28 transverse pairs have total quartic energy

\[
E_{c,4}=28N\operatorname{Tr}C^2
=\frac7{NR^2}\sum_p n_p\left(\sum_{q\ne p}\frac{n_q}{d_{pq}}\right)^2
\le\frac{7N^2}{R^2d_{\min}^2}.
\tag{9}
\]

This specializes to $7kn/R^2$ for two blocks with unit center gap. Terms pairing $[D_I,Z_J]+[Z_I,D_J]$ with $[Z_I,Z_J]$ vanish by odd Gaussian parity. Terms pairing the internal $[D_I,D_J]$ with $[Z_I,Z_J]$ vanish because $Z_I,Z_J$ are independent and centered. The two mixed commutator squares are controlled pair by pair by (2), with their own frequencies $Rd_{pq}$, and are $O_K(N^2/R)$ for fixed internal widths.

The construction proves the uniform form bound $\frac{27}{4}\sum_p f_p^{7/3}+o(1)$ after mass removal, with entropy $\frac74\sum_p f_p^2$. For equal block fractions this gives energy $\frac{27}{4}K^{-4/3}$ and entropy $\frac7{4K}$. Continuous optimization of this latter pressure trial gives

\[
K_{\mathrm{opt}}=\left(\frac{36\beta}{7}\right)^3,
\qquad
\sup_{K>0}\left(\frac7{4K}-\frac{27\beta}{4K^{4/3}}\right)
=\frac{2401}{746496}\beta^{-3}.
\tag{10}
\]

For actual integral $K$, (10) is an asymptotic lower-bound coefficient as $\beta\to\infty$, not an exact identity at every $\beta$. The construction correctly handles this distinction: $K=\max\{1,\lceil(36\beta/7)^3\rceil\}$ gives

\[
P_-(\beta)\ge\frac7{16[1+(36\beta/7)^3]}.
\tag{11}
\]

Indeed, $\beta(27/4)K^{-1/3}\le21/16$, while the entropy coefficient is $7/4=28/16$. Thus its pressure trial is at least $7/(16K)$, and $K\le1+(36\beta/7)^3$. This argument also includes the small-$\beta$ case $K=1$. Similarly, $K=\lfloor(27/(4u))^{3/4}\rfloor+1$ gives the strict spectral threshold and the lower bound

\[
s_-(u)\ge\frac7{4[1+(27/(4u))^{3/4}]}.
\tag{12}
\]

The full check also confirms the longitudinal center packet. With orthonormal center coordinate $q=\sqrt N z$, the fixed $z$ packet has $O(N^{-2})$ kinetic energy, and its support bounds each physical block-center displacement. Its scalar regulator energy is $O_K(N^2m^2R^2)$, which vanishes with $m$ at fixed $K,R$. The transverse center covariance in equation (24) of the construction is the orthogonal projector onto traceless block scalars; it produces precisely the $n_i+n_j$ term of its mixed quartic formula (27). That formula, its bound (28), and the pure-cross formula (9) agree independently.

The operator-norm cutoff is even, common to every label, has exponentially small discarded Gaussian mass, and changes the active energy only by $o(N^2)$. All conditional boson factors in the orbit estimate are independent of the fermion labels. The full Casimir bound therefore controls arbitrary entanglement among those labels. The isometry retains their product dimension exactly. These facts establish the uniform form estimate needed for min-max, not just a mean-energy bound.

The proof takes $K$ fixed before $N\to\infty$; optimization over $K$ after obtaining each bound is legitimate. There is no step with $K$ growing with $N$. The auxiliary separation and cutoff scales are also fixed in the inner rank limit. The stronger pressure and entropy lower bounds remain compatible with the candidate black-D0 equation of state and do not supply any of its required full-sequence thermal limits.
