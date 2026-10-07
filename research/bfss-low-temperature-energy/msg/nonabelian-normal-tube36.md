# Nonabelian normal tube

The regular commutant type \(\mathbb C\oplus M_2\) has a canonical normal tube of radius \(2^{-16}\sqrt g\), uniformly in the total rank and both isotypic dimensions. Every point in this tube has its base as the unique nearest point in the entire closed locus admitting that commutant algebra, including every allowed rank type and all more degenerate tuples. The normal map is a smooth injective local diffeomorphism, its inverse is gauge-equivariant, and its shape operator has norm less than \(1/4\). The whole-\(M_2\) type has the same result.

Lacia read the full [entry](../ENTRY.md) and [prescribed problem](../input/problem.md). The conditional-expectation and polar-logarithm strategy of [three-block inertia rounding](three-block-inertia-rounding26.md) is reused, but its abelian projector theorem is not assumed to cover a noncommutative commutant. The new step aligns a complete \(M_2\) matrix-unit system, identifies its central complement, and proves rank-type stability. A final separation lemma distinguishes this locus from the abelian five-block locus.

The accompanying [focused independent review](nonabelian-normal-tube-review36.md) records the verification of the complete source.

## Locus and statement

Work in the real Euclidean space of nine traceless Hermitian \(N\times N\) matrices, with

\[
\|X\|^2=\sum_I\operatorname{Tr}X_I^2,\qquad
L_XK=(i[K,X_I])_I,\qquad
\mathcal I_X=L_X^*L_X,\qquad
\|L_X-L_{X'}\|_{\rm op}\le2\|X-X'\|.
\tag{1}
\]

The ordered inertia eigenvalues refer to the real traceless Hermitian color space. Write \(\mathcal A^c\) for the matrix commutant of a unital algebra \(\mathcal A\); this notation does not denote a vector-space orthogonal complement.

For \(n,d\ge1\), \(N=n+2d\), consider the represented algebra

\[
\mathcal A_{n,d}
=\mathbb CP\oplus(I_d\otimes M_2),\qquad
\mathcal A_{n,d}^c=M_n\oplus(M_d\otimes I_2),
\qquad \operatorname{rank}P=n.
\tag{2}
\]

Let \(\mathcal R_{1,2}\) consist of all tuples commuting with some unitary conjugate of \(\mathcal A_{n,d}\), for any allowed \(d\). Equivalently, the tuple admits commuting matrix units \(E_{ij}\), \(1\le i,j\le2\), of common rank \(d\), and a nonzero complementary projection \(P=I-E_{11}-E_{22}\). No irreducibility is imposed on the tuple in this definition.

This locus is closed, and a nearest point to any \(X\) exists. For each of the finitely many \(d\), embeddings are parameterized by a compact unitary orbit. For a fixed embedding the permitted tuples form the closed linear space \((\mathcal A_{n,d}^c)_{\rm sa}^9\) with the global trace constraints; the closest tuple is its Hilbert–Schmidt orthogonal projection. The resulting distance is continuous in the compact embedding parameter, so its minimum is attained.

For \(g>0\), define

\[
\Gamma_{1,2,g}
=\{B\in\mathcal R_{1,2}:\lambda_5(\mathcal I_B)>g\}.
\tag{3}
\]

Every admitted algebra has complex dimension five, hence supplies four traceless Hermitian zero modes. The gap in (3) forces the entire commutant to equal that admitted algebra. Thus the regular tuple has form \(U\operatorname{diag}(A,C\otimes I_2)U^*\), with the two irreducible tuples inequivalent. The integers \(n,d\) and the embedded commutant algebra are intrinsic; no ordering or matrix-unit basis is included in a point of \(\Gamma_{1,2,g}\).

Use the disjoint union of the physical normal bundles of its rank-type components. The theorem is

\[
\boxed{
\begin{gathered}
\Phi(B,Y)=B+Y,\qquad
B\in\Gamma_{1,2,g},\quad
Y\in N_B\Gamma_{1,2,g},\quad
\|Y\|<2^{-16}\sqrt g,\\
\Phi\text{ is smooth, globally injective, and a local diffeomorphism},\\
B\text{ is the unique nearest point to }B+Y\text{ in }\mathcal R_{1,2},\\
\|S_Y\|\le2^{14}\|Y\|/\sqrt g<1/4.
\end{gathered}}
\tag{4}
\]

Its image is open, and the inverse base and normal maps are smooth and gauge-equivariant. All constants are independent of \(N,n,d\). The pointwise nearest-point estimate also works at a regular base with gap at least \(g\), using its normal to the regular commutant stratum; that normal is independent of which smaller open gap threshold is used.

## Matrix-unit alignment

Fix a base \(B\) with commutant \(\mathcal A=\mathcal A_{n,d}\) and gap at least \(g\). Take a true normal \(Y\), write \(\rho=\|Y\|<2^{-16}\sqrt g\), and compare with \(B'\in\mathcal R_{1,2}\). Put

\[
D=B'-B,\qquad d_1=\|D\|,\qquad
0<d_1\le2\rho,\qquad
\delta=d_1/\sqrt g<2^{-15}.
\tag{5}
\]

The competitor with \(d_1=0\) needs no argument, and the case \(d_1>2\rho\) will be treated directly. By (1),
\(\sqrt{\lambda_5(\mathcal I_{B'})}\ge\sqrt g-2d_1>0\).
Since \(B'\) admits a five-dimensional algebra, its full commutant \(\mathcal A'\) is exactly of type \(\mathbb C\oplus M_2\). Choose any matrix units \(E'_{ij}\) in its \(M_2\) summand, and let \(P'=I-E'_{11}-E'_{22}\). Their ranks \(d',n'\) have not yet been identified with \(d,n\).

Let \(\mathbb E_{\mathcal A}\) be the trace-preserving Hilbert–Schmidt conditional expectation onto \(\mathcal A\). The inertia gap extends by complexification to all complex matrices orthogonal to \(\mathcal A\). Thus, for \(Z'\in\mathcal A'\),

\[
\|Z'-\mathbb E_{\mathcal A}Z'\|_{\rm HS}
\le\frac{\|[B,Z']\|}{\sqrt g}
=\frac{\|[D,Z']\|}{\sqrt g}.
\tag{6}
\]

Here \(\|[B,Z]\|^2=\sum_I\|[B_I,Z]\|_{\rm HS}^2\). A projection has commutator norm at most one as an operator on Hilbert–Schmidt matrices; a matrix unit has operator norm one. Consequently, with \(F'_i=E'_{ii}\),

\[
\|F'_i-\mathbb E_{\mathcal A}F'_i\|_{\rm HS}\le\delta,\qquad
\|P'-\mathbb E_{\mathcal A}P'\|_{\rm HS}\le\delta,\qquad
\|E'_{12}-\mathbb E_{\mathcal A}E'_{12}\|_{\rm HS}\le2\delta.
\tag{7}
\]

First round \(A_1=\mathbb E_{\mathcal A}F'_1\) at \(1/2\), obtaining \(Q_1\in\mathcal A\). Positivity and unitality make \(A_1\) a positive contraction. Trace preservation and orthogonality of conditional expectation give the following spectral calculation, with eigenvalues counted with their Hilbert-space multiplicities:

\[
\begin{aligned}
\|F'_1-Q_1\|_{\rm HS}^2
&=\sum_{\lambda\in\operatorname{spec}A_1}\min(\lambda,1-\lambda)\\
&\le2\sum_{\lambda}\lambda(1-\lambda)
=2\|F'_1-A_1\|_{\rm HS}^2
\le2\delta^2.
\end{aligned}
\tag{8}
\]

Next define

\[
\begin{aligned}
C_2&=(I-Q_1)(\mathbb E_{\mathcal A}F'_2)(I-Q_1),&
Q_2&=\mathbf1_{[1/2,\infty)}(C_2),\\
\|C_2-F'_2\|_{\rm HS}&\le5\delta,&
\|Q_2-F'_2\|_{\rm HS}&\le10\delta.
\end{aligned}
\tag{9}
\]

For the first bound, replace \(\mathbb E_{\mathcal A}F'_2\) by \(F'_2\) at cost \(\delta\). The remaining compression changes \(F'_2\) by at most \(2\|Q_1F'_2\|_{\rm HS}\le2\|Q_1-F'_1\|_{\rm HS}\le4\delta\). For the second bound, spectral rounding of a self-adjoint matrix at \(1/2\) minimizes Hilbert–Schmidt distance among all orthogonal projections. Comparing with \(F'_2\), and then using the triangle inequality, gives twice the first bound. This comparison does not require \(F'_2\) to lie in the corner \(I-Q_1\). Since \(C_2\) is zero on \(Q_1\), the rounded \(Q_2\) lies in that corner.

Put \(Q_0=I-Q_1-Q_2\). The three \(Q_i\) are orthogonal projections in \(\mathcal A\), and

\[
\|Q_1-F'_1\|_{\rm HS}\le2\delta,\qquad
\|Q_2-F'_2\|_{\rm HS}\le10\delta,\qquad
\|Q_0-P'\|_{\rm HS}\le12\delta.
\tag{10}
\]

All three errors are less than one. Each \(Q_i\) is therefore nonzero and has the same rank as its corresponding primed projection: projections of different rank have squared Hilbert–Schmidt distance at least one. There are at most three nonzero mutually orthogonal projections in \(\mathbb C\oplus M_2\), so these three are minimal projections of that algebra. It remains essential to identify which one belongs to its scalar summand.

The off-diagonal matrix unit does this. Set

\[
Z=Q_1(\mathbb E_{\mathcal A}E'_{12})Q_2\in Q_1\mathcal A Q_2,\qquad
\|Z-E'_{12}\|_{\rm HS}
\le2\delta+2\delta+10\delta=14\delta<1.
\tag{11}
\]

The estimate uses \(E'_{12}=F'_1E'_{12}F'_2\) and operator norm one for matrix units and projections. Since \(\|E'_{12}\|_{\rm HS}=\sqrt{d'}\ge1\), \(Z\ne0\). If either \(Q_1\) or \(Q_2\) were the scalar minimal projection \(P\), their corner would be zero. Thus both lie in the \(M_2\) summand, \(Q_0=P\), and (10) proves \(d'=d\) and \(n'=n\).

The nonzero corner \(Q_1\mathcal A Q_2\) is one dimensional. Let \(E_{12}\) be the polar partial isometry of \(Z\), and set \(E_{21}=E_{12}^*\), \(E_{ii}=Q_i\). These are exact matrix units in \(\mathcal A\), with

\[
\|E_{12}-E'_{12}\|_{\rm HS}
=\|E_{21}-E'_{21}\|_{\rm HS}
\le28\delta.
\tag{12}
\]

Indeed \(Z=zV\) for a rank-\(d\) partial isometry \(V\). Its polar partial isometry is nearest to \(Z\), in Hilbert–Schmidt norm, among rank-\(d\) partial isometries. This follows directly from \(\operatorname{Re}\operatorname{Tr}(T^*Z)\le d|z|\) for any such \(T\). The ranks have already been matched, so \(T=E'_{12}\) is an admissible comparison; a triangle inequality and (11) prove (12).

Define the simultaneous intertwiner

\[
M=P'P+\frac12\sum_{i,j=1}^2E'_{ij}E_{ji}.
\tag{13}
\]

Matrix-unit multiplication gives \(P'M=MP\) and \(E'_{ij}M=ME_{ij}\). Subtract the same formula with primed and unprimed units equal, which is \(I\). Equations (10)–(12) imply

\[
\|M-I\|_{\rm HS}
\le12\delta+\tfrac12(2+10+28+28)\delta
=46\delta\le50\delta.
\tag{14}
\]

All unprimed factors commute with \(B\). Using \([B,Z']=-[D,Z']\) and their operator norms at most one gives, independently of the rank,

\[
\|[B,M]\|
\le\|[B,P']\|
+\frac12\sum_{i,j}\|[B,E'_{ij}]\|
\le5d_1.
\tag{15}
\]

The direct count gives \(4d_1\); the weaker constant in (15) is retained below.

## Polar alignment and chord estimate

Put \(\mu=\|M-I\|_{\rm op}\le50\delta<1/100\), \(J=M^*M\), and \(U=MJ^{-1/2}\). Invertibility follows from the bound on \(\mu\). The intertwining identities imply that \(J\) commutes with \(\mathcal A\), so \(U\mathcal A U^*=\mathcal A'\). Every singular value of \(M\) lies in \([1-\mu,1+\mu]\), whence

\[
\|U-I\|_{\rm op}\le2\mu,\qquad
J\ge(1-\mu)^2I,\qquad
\|M\|_{\rm op}\le1+\mu.
\tag{16}
\]

No assertion that \(M\) is a contraction is used. The spectral divided-difference bound for \(x^{-1/2}\), followed by the commutator product rule, gives

\[
\begin{aligned}
\|[B,J^{-1/2}]\|
&\le\tfrac12(1-\mu)^{-3}\|[B,J]\|,\\
\|[B,J]\|&\le2(1+\mu)\|[B,M]\|,\\
\|[B,U]\|
&\le5d_1\left[(1-\mu)^{-1}+(1+\mu)^2(1-\mu)^{-3}\right]
<12d_1.
\end{aligned}
\tag{17}
\]

The divided-difference statement is entrywise in an eigenbasis of \(J\) and therefore holds in the Hilbert–Schmidt norm, also after summing the nine tuple components.

Let \(K=-i\log U\) be the small Hermitian principal logarithm. The phase-angle formula and the norm-convergent series for \(\log(I+(U-I))\) imply

\[
k:=\|K\|_{\rm op}
\le2\arcsin\mu\le3\mu\le150\delta,\qquad
\|[B,K]\|
\le\frac{\|[B,U]\|}{1-\|U-I\|_{\rm op}}
<14d_1.
\tag{18}
\]

A scalar part of \(K\) need not be removed: it changes neither conjugation nor the orbit derivative, and \(U(N)\) and \(SU(N)\) give the same conjugation orbits.

Set \(H=U^*B'U-B\in(\mathcal A^c)_{\rm sa}^9\), with its inherited trace constraints, and \(v=i[K,B]\). Then \(\|H\|\le d_1+\|[B,U]\|<13d_1\), \(\|v\|<14d_1\), and

\[
\begin{aligned}
D&=H+v+\mathcal E,\\
\|\mathcal E\|
&\le k\|v\|+2k\|H\|
\le6000\,\frac{d_1^2}{\sqrt g}
<2^{13}\frac{d_1^2}{\sqrt g}.
\end{aligned}
\tag{19}
\]

The first remainder comes from conjugating \(B\) and subtracting its first orbit derivative: the integral remainder is bounded by \(k\|[K,B]\|\). The second is \(UHU^*-H\), bounded by \(2k\|H\|\). In particular, no operator-norm bound on the base matrices is required.

Every fixed-algebra tuple variation \(H\) and orbit derivative \(v\) is tangent to the regular locus at \(B\). True normality of \(Y\) therefore gives

\[
\boxed{
\begin{aligned}
|\langle Y,B'-B\rangle|
&\le2^{13}\frac{\rho}{\sqrt g}\|B'-B\|^2,\\
\|B+Y-B'\|^2
&\ge\rho^2+
\left(1-2^{14}\frac{\rho}{\sqrt g}\right)\|B'-B\|^2.
\end{aligned}}
\tag{20}
\]

The coefficient exceeds \(3/4\). If instead \(d_1>2\rho\), the triangle inequality gives \(\|B+Y-B'\|\ge d_1-\rho>\rho\). This proves that \(B\) is the unique nearest point in the entire closed locus \(\mathcal R_{1,2}\), not only in the regular component or among bases of the same rank type.

## Regular chart and true normal

Here are the manifold details used in the preceding normality and in the tube assertion. Fix the represented algebra \(\mathcal A\), let \(\mathcal N(\mathcal A)\subset U(N)\) be its normalizer, and let \(\mathcal F_g\) be the open subset of \((\mathcal A^c)_{\rm sa}^9\), with global trace constraints, whose commutant is exactly \(\mathcal A\) and whose indicated gap exceeds \(g\). The chart construction is the associated bundle map

\[
U(N)\times_{\mathcal N(\mathcal A)}\mathcal F_g
\longrightarrow\Gamma_{1,2,g},\qquad
[V,C]\longmapsto VCV^*.
\tag{21}
\]

For the fixed rank type it is globally one-to-one: equality of the output tuples gives equality of their commutant algebras, so the relative conjugator normalizes \(\mathcal A\). Its normalizer Lie algebra, written with Hermitian generators, is
\(\mathfrak n(\mathcal A)=\mathcal A_{\rm sa}+(\mathcal A^c)_{\rm sa}\).
To see this explicitly, a continuous normalizer fixes the distinguished central projection \(P\). On its complementary block expand the generator in the four Pauli matrices. Preservation of \(I_d\otimes M_2\) forces the three nonscalar Pauli coefficients to be scalar multiples of \(I_d\); the identity-Pauli coefficient is unrestricted. The \(P\) block is unrestricted. These are exactly the stated two summands.

Choose the horizontal color space
\(\mathfrak h=(\mathcal A_{\rm sa}+(\mathcal A^c)_{\rm sa})^\perp\).
The tangent decomposition is

\[
T_B\Gamma_{1,2,g}
=\left((\mathcal A^c)_{\rm sa}^9\cap\{\text{global trace constraints}\}\right)
\mathbin{\oplus}L_B\mathfrak h.
\tag{22}
\]

The two summands are orthogonal: if \(H_I,B_I\in\mathcal A^c\), then \(i[B_I,H_I]\in(\mathcal A^c)_{\rm sa}\), which pairs to zero with a horizontal generator. The gap makes \(L_B\) injective on \(\mathfrak h\subset\mathcal A^\perp\). Thus (21) is an immersion. It is an embedded chart, not an additional local branch: compactness of \(U(N)\) shows that any converging tuple sequence in this rank type has a subsequence of conjugators converging to a conjugator of the limit. At a regular limit, the corresponding internal tuple still has commutant exactly \(\mathcal A\), so it belongs to the same bundle chart. Injectivity then makes the inverse continuous. The quantitative alignment in (8)–(12) excludes any other rank type sufficiently near \(B\).

The resulting physical normal is precisely

\[
\boxed{
Y\in N_B\Gamma_{1,2,g}
\ \Longleftrightarrow\
\mathbb E_{\mathcal A^c}(Y_I)=0\ \text{for every }I,\quad
\sum_I[B_I,Y_I]=0.
}
\tag{23}
\]

In the block coordinates of (2), the first condition is \(PY_IP=0\) and \(\operatorname{Tr}_{\mathbb C^2}(QY_IQ)=0\), where \(Q=I-P\). Cross-block components must also satisfy the displayed orbit-normality condition. Global tracelessness ensures that orthogonality to the trace-constrained fixed-algebra variations is equivalent to the zero conditional expectation in (23). Although (22) uses horizontal generators, (23) is equivalent to orthogonality to every orbit derivative, since the remaining generators either commute with \(B\) or give a derivative in \(\mathcal A^c\).

Apply the first inequality in (20) to a smooth curve in the regular branch through \(B\). Its second-order expansion gives

\[
\|S_Y\|\le2^{14}\|Y\|/\sqrt g<1/4.
\tag{24}
\]

The inequality is valid for every sufficiently close competitor, so taking this limit loses no constant. The differential of the normal map has tangent factor \(I-S_Y\) and an invertible normal block, hence is invertible. The map is a local diffeomorphism. Global nearest-point uniqueness in (20), together with the far-competitor argument, makes it injective. Its image is open and its smooth local inverse maps agree. Unitary conjugation preserves the metric, the inertia gap, and the closed locus; nearest-point uniqueness therefore proves gauge equivariance. This establishes every assertion of (4).

## Whole multiplicity-two type

For \(N=2d\ge4\), define \(\mathcal R_2^{\rm iso}\) by admitting a unital represented algebra \(I_d\otimes M_2\), and put

\[
\Gamma_{2,g}^{\rm iso}
=\{B\in\mathcal R_2^{\rm iso}:\lambda_4(\mathcal I_B)>g\}.
\tag{25}
\]

This closed locus and its nearest-point existence have the same compact-embedding proof. The gap forces the commutant to be exactly \(M_2\), with three traceless zero modes. For a nearby competitor use \(F'_1+F'_2=I\). Round \(Q_1\) as in (8), and set \(Q_2=I-Q_1\). Then

\[
\|Q_i-F'_i\|_{\rm HS}\le2\delta,\qquad
\|Q_1(\mathbb E_{\mathcal A}E'_{12})Q_2-E'_{12}\|_{\rm HS}\le6\delta.
\tag{26}
\]

The two nonzero orthogonal projections in \(M_2\) are its minimal projections. Polar rounding supplies exact off-diagonal units with error at most \(12\delta\). With the \(P'P\) term omitted, the intertwiner (13) satisfies \(\|M-I\|_{\rm HS}\le14\delta\le50\delta\) and the same commutator bound (15). Thus (16)–(24) hold with exactly the same constants. The associated-bundle and normalizer arguments are unchanged; in (23) only the partial-trace condition and orbit normality remain. The normal tube therefore has radius \(2^{-16}\sqrt g\), global nearest-point uniqueness in all of \(\mathcal R_2^{\rm iso}\), and the same smoothness, shape, and equivariance statements.

For \(N=2\), the entire locus is \(\{0\}\): every tuple commuting with the full \(M_2\) algebra is scalar, and the global trace constraint makes it zero. Its normal map is the identity map from the ambient normal space onto the ambient tuple space, so nearest-point uniqueness and smoothness are trivial. The indices \(\lambda_4,\lambda_5\) do not exist at this rank; no condition using those indices is asserted there.

## Separation from an abelian type

There is a uniform separation stronger than the five-block case requested for this chart. Let \(B\) have commutant \(\mathbb C\oplus M_2\) and gap at least \(g\), and let \(B'\) admit four nonzero pairwise orthogonal commuting projections \(P'_1,\ldots,P'_4\). They need not sum to the identity. Define \(\delta=\|B'-B\|/\sqrt g\). Equation (6) gives \(\|\mathbb E_{\mathcal A}P'_i-P'_i\|_{\rm HS}\le\delta\). Recursively set

\[
\begin{aligned}
Q_{<i}&=\sum_{j<i}Q_j,\qquad
C_i=(I-Q_{<i})(\mathbb E_{\mathcal A}P'_i)(I-Q_{<i}),\\
Q_i&=\mathbf1_{[1/2,\infty)}(C_i),\qquad
r_i=\|Q_i-P'_i\|_{\rm HS}
\le2\delta+4\sum_{j<i}r_j.
\end{aligned}
\tag{27}
\]

The recurrence follows by comparing \(C_i\) with \(P'_i\), at cost at most \(\delta+2\|Q_{<i}P'_i\|_{\rm HS}\le\delta+2\sum_{j<i}r_j\), and applying the nearest-projection rounding bound. The \(Q_i\) are pairwise orthogonal projections in \(\mathcal A\). Iteration gives

\[
(r_1,r_2,r_3,r_4)\le(2,10,50,250)\delta.
\qquad
\boxed{\operatorname{dist}(B,\{\text{tuples admitting four such projections}\})
\ge\sqrt g/250.}
\tag{28}
\]

If \(\delta<1/250\), all four \(Q_i\) would remain nonzero, contradicting the maximum of three orthogonal nonzero projections in \(\mathbb C\oplus M_2\). This proves the distance bound without an assumption on the competitor's inertia spectrum.

An abelian \(\mathbb C^5\) commutant supplies five such projections and hence is covered by (28). In particular, its canonical abelian tube and the tube (4) are disjoint when both are restricted to radius \(2^{-16}\sqrt g\), because an intersection would force their bases to satisfy

\[
\|B_{\rm nonab}-B_{\rm ab}\|
<2^{-15}\sqrt g<\sqrt g/250.
\tag{29}
\]

No disjointness is inferred here for the larger radius \(\sqrt g/100\) of the earlier abelian theorem.

## Scope

This proof supplies the canonical geometry of the first nonabelian isotypic type and of the whole-\(M_2\) type, including rank-type alignment, genuine normals, nearest points in the entire closed type locus, and uniform smooth tubes. It does not derive a spectral-rounding implication taking an arbitrary tuple with four small inertia eigenvalues into this nonabelian tube. Nor does it by itself construct a transported fermionic frame, establish its kinetic or heat estimate, compare all remaining commutant types, or prove any pressure, energy, regulator-removal, or low-temperature limit in the prescribed problem.
