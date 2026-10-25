# Adjacent rank Gram comparison

Algebraic restriction from rank \(N+1\) to rank \(N\) has a uniform \(e^{O_K(N)}\) condition bound on its surviving invariant Fock space when the bosonic occupation is at most \(KN^2\), with every fermion retained. This holds for the actual traceless creation variables and includes their physical Gaussian normalization. It is much smaller than the extensive logarithmic distortion possible for a fixed fractional rank deletion. It does not control the Hamiltonian after orthonormalization.

There is a separate obstruction to discarding the restriction kernel by a small-dimension argument: already at bosonic occupation zero, that kernel contains \(\exp[(3/2-o(1))N^2]\) fermion singlets. These are actual physical states. Their dimension does not establish their thermal weight.

The [entry](../ENTRY.md), [input authority](../input/README.md), and [question](../input/21-bfss-low-temperature-energy.md) were read in full. The Markdown style skill was applied. The starting Gaussian Schur identity and the macroscopic deletion obstruction are recorded in the old [cutoff rank comparison](../../bfss-low-temperature-energy/work/cutoff-rank-comparison.md#restriction-condition-number), used read only. The deductions below are new and have not undergone independent review.

## Full matrix creation space

For this section only, append the scalar color direction to each of the nine complex bosonic creation matrices and eight complex fermionic creation matrices. At rank \(M\), the resulting Fock space is

\[
\mathcal F_M^U
=\operatorname{Sym}(\mathbb C^9\otimes\operatorname{End}\mathbb C^M)
\otimes\Lambda(\mathbb C^8\otimes\operatorname{End}\mathbb C^M).
\tag{1}
\]

All creation coefficients first have covariance one. Fix a bosonic degree \(b\), fermionic degree \(f\), and total degree \(L=b+f\). One may refine this further to any species multidegree. Let \(R_N^U\) evaluate every creation matrix on a common upper-left \(N\times N\) block, setting its last row and column to zero. It maps the invariant degree space at rank \(N+1\) onto that at rank \(N\). This invariant-polynomial restriction is not an ambient Fock coisometry; its norm is precisely what the Gram calculation determines.

Here is the Gram calculation including the species statistics. Before symmetrizing the \(L\) creation slots, the invariant color tensors are the permutation contractions \(T_\sigma\), \(\sigma\in S_L\), and

\[
\langle T_\sigma,T_\tau\rangle_M
=M^{\#\operatorname{cycle}(\sigma^{-1}\tau)}.
\tag{2}
\]

Thus their Gram operator on \(\mathbb C[S_L]\) is convolution by the central element

\[
\Omega_M=\sum_{\pi\in S_L}M^{\#\operatorname{cycle}(\pi)}\pi.
\tag{3}
\]

In the \(\lambda\)-isotypic matrix block of the symmetric-group algebra, it acts by

\[
f_\lambda(M)=\prod_{(i,j)\in\lambda}(M+j-i),
\qquad\lambda\vdash L.
\tag{4}
\]

For example, (4) follows by writing \(M^{\#\operatorname{cycle}(\pi)}\) as the trace of the permutation \(\pi\) on \((\mathbb C^M)^{\otimes L}\), applying Schur–Weyl decomposition, and using the hook dimension formulas. The scalar of (3) is \(L!\dim S_\lambda(\mathbb C^M)/\dim[\lambda]\), which is exactly the product in (4). It is positive for \(\ell(\lambda)\le M\) and zero otherwise.

Permuting the creation slots acts on \(T_\sigma\) by conjugating \(\sigma\), and also permutes the species tensors. The bosonic symmetrizer and fermionic antisymmetrizer are therefore rank-independent orthogonal projections commuting with \(\Omega_M\). Equivalently, one may use the graded symmetrizer for species space \(\mathbb C^{9|8}\). Restricting the Gram order to any of these projected spaces preserves (4). This argument includes mixed species and all fermion occupations; it does not infer a many-species formula from a single trace polynomial alone.

Consequently the nonzero squared singular values of \(R_N^U\) belong to

\[
\left\{\frac{f_\lambda(N)}{f_\lambda(N+1)}:
\lambda\vdash L,\ \ell(\lambda)\le N\right\}.
\tag{5}
\]

Only those blocks surviving the species projection occur. The blocks with \(\ell(\lambda)=N+1\) lie in the restriction kernel. Surjectivity follows either from this common-block description or from the fact that contractions generate the invariant tensors at rank \(N\).

## Sharp product bound

Write \(L=kN+r\), where \(k\ge0\) and \(0\le r<N\). Define

\[
B_{N,L}
=\binom{N+k}{N}\frac{N+k+1}{N+k-r+1}.
\tag{6}
\]

Then, over all partitions of \(L\) with at most \(N\) rows,

\[
\boxed{
1+\frac LN
\ \le\ \frac{f_\lambda(N+1)}{f_\lambda(N)}
\ \le\ B_{N,L}.
}
\tag{7}
\]

Both endpoints are attained in the full one-boson invariant space. They need not be attained after restricting to a specified multidegree or to traceless matrices.

Indeed, telescoping each row gives the exact identity

\[
\frac{f_\lambda(N+1)}{f_\lambda(N)}
=\prod_{i=1}^N\frac{N+1-i+\lambda_i}{N+1-i}.
\tag{8}
\]

The product is at least \(1+\sum_i\lambda_i/(N+1-i)\ge1+L/N\), with equality for the one-row partition \((L)\). For the maximum, if the largest and smallest row lengths differ by at least two, transfer a box from the last row of maximal length to the first row of minimal length. This preserves the partition order. If those rows are \(i<j\), and \(a_i=N+1-i\), the ratio of the new product to the old one is

\[
\left(1-\frac1{a_i+\lambda_i}\right)
\left(1+\frac1{a_j+\lambda_j}\right)>1,
\tag{9}
\]

because \(a_i+\lambda_i>a_j+\lambda_j+1\). Repeating reaches the balanced partition \(((k+1)^r,k^{N-r})\). Substitution in (8) gives (6).

Let

\[
h(x)=(1+x)\log(1+x)-x\log x,
\qquad h(0)=0.
\tag{10}
\]

Since the last factor of (6) is at most \(N+1\), the elementary entropy bound for the binomial coefficient yields

\[
L\le KN^2
\quad\Longrightarrow\quad
\log B_{N,L}\le Nh(K)+\log(N+1).
\tag{11}
\]

At \(L/N^2\to K>0\), the balanced partition gives \(N^{-1}\log B_{N,L}\to h(K)\). Thus the linear logarithmic scale in (11) is sharp for the full matrix creation space.

## Physical scaling and trace removal

For bosonic polynomials in the physical variables, use covariance \(1/M\) at rank \(M\), as in the old restriction calculation. Leave the fermionic creation covariance equal to one. At fixed bosonic degree \(b\), this multiplies the rank-\(M\) Gram by \(M^{-b}\). Hence (5) becomes

\[
\sigma^2
=\left(\frac{N+1}{N}\right)^b
\frac{f_\lambda(N)}{f_\lambda(N+1)}.
\tag{12}
\]

Put \(t_N=(N+1)/N\). On the full target degree space,

\[
\frac{t_N^b}{B_{N,L}}I
\ \preceq\ R_N^U(R_N^U)^*
\ \preceq\ \frac{t_N^b}{1+L/N}I.
\tag{13}
\]

The actual BFSS space is obtained by removing each scalar color oscillator and scalar color fermion. Let \(A_M\) evaluate those normalized scalar creation coordinates at zero. It is a coisometry from the invariant full-matrix space onto the invariant traceless space: its adjoint inserts the scalar vacuum. The Gaussian trace/traceless decomposition is orthogonal also at covariance \(1/M\), so this assertion includes the physical bosonic normalization.

Let \(R_N^{\rm sl}\) be evaluation on a traceless upper-left block. There is an exact commutative square,

\[
A_N R_N^U=R_N^{\rm sl}A_{N+1}.
\tag{14}
\]

Both sides evaluate the original polynomial on \(\operatorname{diag}(B,0)\), with \(\operatorname{Tr}B=0\), and do the same for the Grassmann matrices. In particular every source factor proportional to a scalar color coordinate vanishes on both sides. Taking adjoints gives

\[
(R_N^U)^*A_N^*
=A_{N+1}^*(R_N^{\rm sl})^*.
\tag{15}
\]

Since both \(A_M^*\) are isometries, applying (13) to \(A_N^*v\) proves the actual traceless bound

\[
\boxed{
\frac{t_N^b}{B_{N,L}}I
\ \preceq\ R_N^{\rm sl}(R_N^{\rm sl})^*
\ \preceq\ \frac{t_N^b}{1+L/N}I.
}
\tag{16}
\]

This also proves surjectivity of \(R_N^{\rm sl}\). It does not require the Schur blocks themselves to remain orthogonal after trace removal.

If \(b\le KN^2\) and all target fermions are retained, then \(f\le8(N^2-1)\), so \(L\le(K+8)N^2\). Equations (11), (16), and \(b\log t_N\le KN\) imply, on the direct sum of all such target degrees,

\[
e^{-N h(K+8)-\log(N+1)}I
\ \preceq\ R_N^{\rm sl}(R_N^{\rm sl})^*
\ \preceq\ e^{KN}I.
\tag{17}
\]

The source may retain its entire fermion space; degrees impossible at rank \(N\) simply belong to the kernel. A common absolute bosonic cutoff \(b\le KN^2\) is used in (17), rather than silently identifying it with \(K(N+1)^2\).

The polar lift

\[
U_N=(R_N^{\rm sl})^*
\left[R_N^{\rm sl}(R_N^{\rm sl})^*\right]^{-1/2}
\tag{18}
\]

is therefore an exact isometry from the target cutoff space onto the orthogonal complement of the restriction kernel in the source cutoff space. The unnormalized minimum-norm right inverse has norm at most \(\exp[Nh(K+8)/2+\log(N+1)/2]\). These are Hilbert-space statements. They supply neither a small commutator with the Hamiltonian nor an energy bound for the lift (18).

## Extensive kernel

Set \(M=N+1\) and \(d_M=M^2-1\). In the first complex adjoint fermion species, take its top exterior vector

\[
\Omega_M^{\rm top}\in\Lambda^{d_M}\mathfrak{sl}_M\mathbb C.
\tag{19}
\]

It is a singlet because \(\det\operatorname{Ad}_{SU(M)}=1\). Tensor it with an arbitrary singlet in the remaining seven fermion species and the bosonic vacuum. Every such vector is annihilated by \(R_N^{\rm sl}\): its first species has degree \(d_M>d_N\), while restriction has image in the \(d_N\)-dimensional lower adjoint space. Thus

\[
\dim\ker R_N^{\rm sl}\big|_{b=0}
\ge M_M^{(7)},
\qquad
M_M^{(7)}
=\dim\left[\Lambda(\mathbb C^7\otimes\mathfrak{sl}_M\mathbb C)\right]^{SU(M)}.
\tag{20}
\]

For an explicit lower bound, the positive Weyl character formula is the old fermion-singlet formula with exponent eight replaced by seven:

\[
M_M^{(7)}
=\frac{2^{7(M-1)}}{M!}
\int_{\mathbb T^M}
\exp\left[\sum_{i\ne j}K_7(\theta_i-\theta_j)\right]d\lambda^{\otimes M},
\quad
K_7(\delta)=\log|1-e^{i\delta}|+7\log|1+e^{i\delta}|.
\tag{21}
\]

Here \(\lambda\) is probability Lebesgue measure. Insert the product probability density \(\rho(\theta)=1+\cos\theta\) and apply Jensen, exactly as in the old reference entropy proof. Its sole nonzero nonconstant Fourier coefficient is \(\widehat\rho(1)=1/2\). The first cosine coefficient of \(K_7\) is six, hence

\[
\iint K_7(\theta-\phi)\rho(\theta)\rho(\phi)
d\lambda(\theta)d\lambda(\phi)=\frac32.
\tag{22}
\]

The logarithmic singularities and \(\rho\log\rho\) are integrable. Jensen therefore gives

\[
\log M_M^{(7)}
\ge\frac32M(M-1)+7(M-1)\log2-\log M!
-M\int\rho\log\rho\,d\lambda
=\frac32M^2-O(M\log M).
\tag{23}
\]

If a common fermionic degree cap \(f\le8d_N\) is desired, keep only remaining-species degrees at most \(7d_M/2\). Hodge duality preserves the singlet space and exchanges degree \(q\) with \(7d_M-q\), so this retains at least half of \(M_M^{(7)}\). Its total degree is at most \(9d_M/2\le8d_N\) for all sufficiently large \(N\). Consequently the same exponential lower bound holds even in that common degree cap:

\[
\boxed{
\dim\ker R_N^{\rm sl}\big|_{b=0,\ f\le8d_N}
\ge\exp\left[\left(\frac32-o(1)\right)N^2\right].
}
\tag{24}
\]

The chosen bosonic frequency-one vacuum compresses the complete prescribed Hamiltonian to the scalar \(c_m d_M\), where \(c_m=(45+9m^2)/4\), on every fermion subspace. The Yukawa term has zero bosonic vacuum compression; the quartic vacuum term is retained. Thus the finite kernel subspace in (24) also has an actual variational free entropy at least

\[
\log\dim\mathcal K_M-\beta c_m d_M,
\tag{25}
\]

with \(\mathcal K_M\) the displayed subspace. This is only a trial value; no comparison with the dominant actual free entropy is inferred.

## Remaining thermal comparison

The adjacent Gram distortion on the surviving space is subquadratic in its logarithm, uniformly on the occupation range needed for the established Galerkin approximation. The earlier macroscopic-rank condition-number witness therefore cannot be reused as an adjacent-rank obstruction with the same extensive exponent. Conversely, a subquadratic logarithmic norm distortion does not bound the change of an unbounded Hamiltonian under the polar lift. The inverse Gram and the restriction kernel remain part of the actual operator comparison.

Two new estimates would be needed to turn this construction into a thermal rank theorem: control of the full quartic and Yukawa Hamiltonian transported by (18), and a pressure comparison for the kernel contribution rather than a small-dimension deletion. Equation (24) rules out the simplest subexponential-dimension argument for that contribution. None of (7), (16), or (24) proves or refutes fixed-mass pressure convergence, energy convergence, scalar-regulator removal, or the specified low-temperature coefficient.
