# A uniform normal tube for every commutant type

## Statement

Work in the Euclidean space \(V=\operatorname{Herm}_0(N)^9\), with \(\|X\|^2=\sum_J\operatorname{Tr}X_J^2\). On Hermitian matrices put \(L_Xu=(i[u,X_J])_J\) and \(\mathcal I_X=L_X^*L_X\). Complexification gives the same commutator norm on arbitrary matrices.

Fix a unital finite-dimensional coefficient algebra and its commutant, in a unitary representation of total dimension \(N\):

\[
\begin{gathered}
\mathcal A=\bigoplus_{\alpha=1}^r
(M_{n_\alpha}\otimes I_{m_\alpha}),\qquad
\mathcal C=\mathcal A'
=\bigoplus_{\alpha=1}^r(I_{n_\alpha}\otimes M_{m_\alpha}),\\
N=\sum_\alpha n_\alpha m_\alpha,\qquad
\mathcal Q=\mathcal A\cap\mathcal C=Z(\mathcal A),\qquad
a=\sum_\alpha n_\alpha^2,\quad c=\sum_\alpha m_\alpha^2.
\end{gathered}
\tag{1}
\]

Let \(\tau\) denote the unitary conjugacy class of this embedded algebra. Write \(\mathcal A_0=\mathcal A\cap\operatorname{Herm}_0(N)\). The exact stratum \(\mathcal S_\tau\) consists of tuples whose generated unital algebra is conjugate to \(\mathcal A\). Its closure is

\[
\mathcal R_\tau
=\{U b U^*:U\in U(N),\ b\in\mathcal A_0^9\}.
\tag{2}
\]

An element of \(\mathcal R_\tau\) may generate a smaller algebra. Such elements remain competitors in every nearest-point statement below.

Suppose \(B\in\mathcal S_\tau\), its coefficient algebra is \(\mathcal A\), and its nonzero inertia spectrum is at least \(G>0\). Equivalently, \(\mathcal I_B\ge G\) on \(\mathcal C_{\rm sa}^{\perp}\). Set

\[
\begin{gathered}
\mathfrak n=\mathcal A_{\rm sa}+\mathcal C_{\rm sa},\qquad
\mathfrak m=\mathfrak n^\perp,\\
H_B=\mathcal A_0^9\mathbin{\oplus}^{\perp}L_B\mathfrak m,
\qquad E_B=H_B^\perp,\\
D=\dim E_B=8(N^2-a)+c-r,
\qquad c_{\rm tube}=2^{-24}.
\end{gathered}
\tag{3}
\]

Then \(\mathcal S_\tau\) is a smooth embedded submanifold, with tangent \(H_B\), full normal space \(E_B\), and zero mean curvature. For every \(Y\in E_B\) with \(\rho=\|Y\|<c_{\rm tube}\sqrt G\), the point \(B\) is the unique global nearest point to \(X=B+Y\) in the entire closed set \(\mathcal R_\tau\). The shape operator satisfies

\[
\|S_Y\|_{\rm op}\le4\rho/\sqrt G,
\qquad \operatorname{Tr}S_Y=0,
\qquad \operatorname{Tr}(S_Y^2)\le6N\rho^2/G.
\tag{4}
\]

For one common \(G\), these tubes are disjoint across distinct exact types. On the open domain with base gap strictly greater than \(G\), their normal maps are smooth diffeomorphisms onto their images. Their inverses commute with unitary conjugation. There is no choice of a color eigenbasis or a label among equal summands in these maps.

The principal type \(\mathcal A=M_N\) has \(D=0\), so its normal fiber contributes no radial dimension. The scalar type \(\mathcal A=\mathbb C I\) has \(\mathcal S_\tau=\mathcal R_\tau=\{0\}\), \(E_0=V\), and \(D=9(N^2-1)\). Its gap condition on \(\mathcal C_{\rm sa}^{\perp}=0\) is vacuous. For this type use the ball of the same fixed radius \(c_{\rm tube}\sqrt G\); its nearest point is globally \(0\), and its normal Jacobian is one.

## Exact type and tangent

The set in (2) is closed. Indeed, for a convergent sequence \(U_jb_jU_j^*\), compactness of \(U(N)\) gives a convergent subsequence of \(U_j\), and \(b_j\) converges along that subsequence into the linear space \(\mathcal A_0^9\).

Tuples generating \(\mathcal A\) are dense in \(\mathcal A_0^9\). To see that one such tuple exists, choose a diagonal Hermitian element with distinct eigenvalues at all matrix indices of the direct-sum coefficient algebra, and a second Hermitian element connecting adjacent indices within each simple summand. Their spectral projectors and the connecting entries generate every summand. Subtracting their global scalar traces preserves the generated unital algebra. The failure to generate is the condition that the commutator map have rank smaller than \(N^2-c\), hence is the common zero set of maximal minors. Since at least one maximal minor is nonzero somewhere, this set has empty interior. This also proves that (2) is the closure of the exact stratum.

Let \(K_\tau\) be the unitary normalizer of \(\mathcal A\). Its Lie algebra, in Hermitian convention, is \(\mathfrak n\). For completeness, a \(*\)-automorphism of a full matrix algebra is implemented by a unitary, as follows by transporting a system of matrix units. A normalizer near the identity preserves each minimal central projection and therefore acts by an inner automorphism on each coefficient summand. After removing that inner implementation, it lies in \(U(\mathcal C)\). This gives \(\mathfrak n=\mathcal A_{\rm sa}+\mathcal C_{\rm sa}\); discrete permutations of identical represented summands do not change the Lie algebra. Its dimension is \(a+c-r\).

The associated bundle

\[
U(N)\times_{K_\tau}
\{b\in\mathcal A_0^9:\operatorname{Alg}(b)=\mathcal A\}
\longrightarrow V,
\qquad [U,b]\longmapsto U b U^*,
\tag{5}
\]

is injective. Equality of two tuples implies equality of their generated algebras, so the two unitary representatives differ by a normalizer. Its differential is \((u,h)\mapsto L_Bu+h\), for \(u\in\mathfrak m\), \(h\in\mathcal A_0^9\). The two summands are orthogonal, since \(\operatorname{ad}(B_J)\) preserves \(\mathcal A\) and \(\mathcal A^\perp\). Moreover, \(L_B\) is injective on \(\mathfrak m\), because its kernel is \(\mathcal C_{\rm sa}\). Thus (5) is an immersion. Compactness of the unitary group, applied to any convergent sequence whose limit is in the exact stratum, gives continuity of its inverse in the associated-bundle topology. It is consequently an embedding.

The tangent dimension is \(9(a-1)+N^2-a-c+r\), which proves (3). If \(\mathbb E_{\mathcal A}\) denotes the trace-preserving conditional expectation, the full normal condition has the useful form

\[
Y\in E_B
\quad\Longleftrightarrow\quad
\mathbb E_{\mathcal A}Y_J=0\quad\hbox{for every }J,
\qquad \sum_J[B_J,Y_J]=0.
\tag{6}
\]

For the converse direction concerning the second condition, \(i\sum_J[B_J,Y_J]\) is already perpendicular to both \(\mathcal A_{\rm sa}\) and \(\mathcal C_{\rm sa}\). Perpendicularity to \(L_B\mathfrak m\) therefore makes this matrix zero. In particular, (6) is orthogonality to the entire unitary orbit, including the orbit directions already lying in the coefficient tangent.

## Near inclusion of a finite algebra

The following elementary perturbation statement uses the operator norm unit ball. Normalized Hilbert–Schmidt closeness of orthogonal projections onto algebra subspaces would not give the needed control of representation multiplicity.

Let \(\mathcal D,\mathcal F\subset M_N\) be unital finite-dimensional \(*\)-algebras, and assume

\[
\sup_{u\in U(\mathcal F)}
\|u-\mathbb E_{\mathcal D}u\|_{\rm op}\le\gamma,
\qquad 0\le\gamma<1/32.
\tag{7}
\]

There is a unitary \(U\in M_N\) such that

\[
U\mathcal F U^*\subset\mathcal D,
\qquad \|U-I\|_{\rm op}\le18\gamma.
\tag{8}
\]

If the two algebras have equal complex dimension, inclusion is equality. Here is a complete finite-dimensional proof.

In a representation \(\mathcal D=\bigoplus_\alpha(I_{n_\alpha}\otimes M_{m_\alpha})\), take the Kraus operators \(K_{\alpha ij}=n_\alpha^{-1/2}(E_{ij}\otimes I_{m_\alpha})\), supported on the \(\alpha\)-th central block. They satisfy

\[
\mathbb E_{\mathcal D}(x)=\sum_{\alpha,i,j}K_{\alpha ij}^*xK_{\alpha ij},
\qquad \sum_{\alpha,i,j}K_{\alpha ij}^*K_{\alpha ij}=I.
\tag{9}
\]

On the direct sum of one copy of \(\mathbb C^N\) for each Kraus operator, let \(\pi(x)\) act diagonally and let \(V\xi=(K_{\alpha ij}\xi)_{\alpha ij}\). Thus \(V^*V=I\), \(p=VV^*\) is a projection, and \(V^*\pi(x)V=\mathbb E_{\mathcal D}(x)\). Every \(\pi(d)\), \(d\in\mathcal D\), commutes with \(p\): this follows directly from \(\pi(d)V=Vd\) and its adjoint.

Let \(\mathcal R\) be the finite-dimensional \(*\)-algebra generated by \(\pi(M_N)\) and \(p\). Its corner is

\[
p\mathcal R p=V\mathcal D V^*.
\tag{10}
\]

Indeed, after compression, a word in the generators is a product of conditional expectations, all in \(\mathcal D\); conversely every element of \(\mathcal D\) occurs as such a compression. Since \(\|[T,p]\|\le\|T\|\) for every operator \(T\), (7) gives \(\|[\pi(u),p]\|\le\gamma\).

Average over the compact unitary group of \(\mathcal F\):

\[
p_0=\int_{U(\mathcal F)}\pi(u)p\pi(u)^*\,du
\in\mathcal R\cap\pi(\mathcal F)',
\qquad \|p_0-p\|\le\gamma.
\tag{11}
\]

The spectral projection \(q=1_{[1/2,\infty)}(p_0)\) belongs to the same algebra and commutant, and \(\|q-p\|\le2\gamma\). Put \(A=pq+(1-p)(1-q)\). Then \(Aq=pA\) and \(\|A-I\|\le2\gamma<1\). The polar unitary \(U_0\in\mathcal R\) obeys \(U_0qU_0^*=p\) and \(\|U_0-I\|\le4\gamma\).

The elementary polar bound used here and below is \(\|\operatorname{polar}(W)-I\|\le2\|W-I\|\) whenever \(\|W-I\|<1\). To verify it, write \(W=U|W|\). For an eigenvector of \(U\) with eigenvalue \(e^{i\theta}\), its expectation of \(W\) lies on the positive ray of angle \(\theta\) and in the disk centered at one of radius \(\delta=\|W-I\|<1\). Thus \(|\theta|<\pi/2\), \(|\sin\theta|\le\delta\), and \(|e^{i\theta}-1|\le\sqrt2\delta\le2\delta\).

Because \(q\) commutes with \(\pi(\mathcal F)\), the map

\[
\varphi(f)=V^*U_0\pi(f)U_0^*V
\quad(f\in\mathcal F)
\tag{12}
\]

is a unital \(*\)-homomorphism into \(\mathcal D\), by (10). For each unitary \(u\in\mathcal F\),

\[
\|\varphi(u)-u\|
\le2\|U_0-I\|+\|\mathbb E_{\mathcal D}u-u\|
\le9\gamma.
\tag{13}
\]

Finally set \(W=\int\varphi(u)u^*\,du\). Haar invariance gives \(\varphi(v)W=Wv\) for every \(v\in U(\mathcal F)\), while \(\|W-I\|\le9\gamma<1\). Hence \(W\) is invertible, \(W^*W\) commutes with \(\mathcal F\), and the polar unitary \(U\) satisfies \(\varphi(f)=UfU^*\). The polar bound gives (8).

## A small representative modulo the normalizer

The trace-orthogonal projection onto \(\mathfrak n\) is

\[
P_{\mathfrak n}
=\mathbb E_{\mathcal A}+\mathbb E_{\mathcal C}-\mathbb E_{\mathcal Q},
\qquad
\|P_{\mathfrak n}\|_{{\rm op}\to{\rm op}}\le3,
\qquad \|P_{\mathfrak m}\|_{{\rm op}\to{\rm op}}\le4.
\tag{14}
\]

The conditional expectations commute and have product \(\mathbb E_{\mathcal Q}\), as is seen blockwise from the two tensor-factor traces. Each expectation is operator-norm contractive, proving these bounds.

If a unitary \(V_0\) satisfies \(\kappa=\|-i\log V_0\|_{\rm op}\le2^{-12}\), with the principal logarithm, then

\[
V_0=e^{it}v,
\qquad t=t^*\in\mathfrak m,
\quad v\in K_\tau,
\qquad \|t\|_{\rm op}\le8\kappa.
\tag{15}
\]

This factorization admits a dimension-independent construction. Put \(x_0=-i\log V_0\), and recursively set

\[
r_j=P_{\mathfrak n}x_j,
\qquad
x_{j+1}=-i\log(e^{ix_j}e^{-ir_j}),
\qquad
R_j=x_{j+1}-x_j+r_j.
\tag{16}
\]

For \(\|x_j\|\le1/16\), the path \(F(s)=-i\log(e^{ix_j}e^{-isr_j})\) is defined on the principal branch. Indeed, the unitary inside the logarithm has distance at most \(4\|x_j\|\le1/4\) from the identity, and \(\|F(s)\|\le8\|x_j\|\le1/2\). Differentiating the exponential gives

\[
\mathcal J_{F(s)}F'(s)=-r_j,
\qquad
\mathcal J_F(h)=\int_0^1e^{-iuF}h e^{iuF}\,du,
\qquad \|\mathcal J_F-I\|\le\|F\|.
\tag{17}
\]

The norm here is the induced operator norm on matrices with their operator norm. Thus \(\|\mathcal J_F^{-1}\|\le2\), and integration yields

\[
\|R_j\|\le16\|x_j\|\|r_j\|,
\qquad
\|r_{j+1}\|\le48\|x_j\|\|r_j\|.
\tag{18}
\]

A bootstrap with \(\|x_j\|\le8\kappa\) gives contraction factor \(384\kappa<1/2\) for the \(r_j\), since \(\|r_0\|\le3\kappa\). Therefore \(\sum_j\|r_j\|\le6\kappa\), \(\sum_j\|R_j\|\le768\kappa^2\), and

\[
\|x_j\|\le\kappa+6\kappa+768\kappa^2\le8\kappa.
\tag{19}
\]

These bounds close the bootstrap and give a limit \(x_j\to t\) with \(P_{\mathfrak n}t=0\). Each \(e^{-ir_j}\) lies in \(K_\tau\), and their ordered product converges because their distances from the identity are summable. Taking its inverse in the limit proves (15).

## Alignment and the chord estimate

Let \(B\in\mathcal S_\tau\) have inertia gap at least \(G\), and let \(T\in\mathcal R_\tau\) satisfy

\[
d=\|T-B\|\le2^{-20}\sqrt G.
\tag{20}
\]

Choose any witness algebra \(\mathcal A_T\), conjugate to \(\mathcal A\), with \(T_J\in\mathcal A_T\). Its commutant \(\mathcal C_T\) has dimension \(c\) and commutes with \(T\), even if \(T\) has a larger actual commutant. For every \(u\in U(\mathcal C_T)\), the gap at \(B\) gives

\[
\|u-\mathbb E_{\mathcal C}u\|_{\rm HS}
\le G^{-1/2}\Big(\sum_J\|[B_J,u]\|_{\rm HS}^2\Big)^{1/2}
\le2d/\sqrt G.
\tag{21}
\]

Thus the near-inclusion lemma applies with \(\gamma=2d/\sqrt G\), and equal dimensions give a unitary \(U\) such that

\[
U\mathcal C_TU^*=\mathcal C,
\qquad U\mathcal A_TU^*=\mathcal A,
\qquad \|U-I\|_{\rm op}\le36d/\sqrt G.
\tag{22}
\]

Apply (15) to \(V_0=U^*\), for which \(\kappa\le72d/\sqrt G\le2^{-12}\). Since its normalizer factor preserves \(\mathcal A\), there are \(t\in\mathfrak m\), \(h\in\mathcal A_0^9\) with

\[
T=e^{it}(B+h)e^{-it},
\qquad r_t:=\|t\|_{\rm op}\le576d/\sqrt G<1/4.
\tag{23}
\]

This initial operator-norm bound is improved by projecting the actual chord. Put \(L=\|L_Bt\|\). The tuple \(L_Bt\) lies in \((\mathcal A^\perp)^9\). The first-order unitary expansion of \(e^{-it}Be^{it}\) has remainder norm at most \(r_tL\), because \(\|[t,L_Bt]\|\le2r_tL\) and the second-order integral has mass \(1/2\). Projecting \(e^{-it}(T-B)e^{it}=B+h-e^{-it}Be^{it}\) onto \((\mathcal A^\perp)^9\) consequently gives \((1-r_t)L\le d\). Hence

\[
L\le4d/3,
\qquad \|t\|_{\rm HS}\le4d/(3\sqrt G),
\qquad \|h\|\le d+L\le7d/3.
\tag{24}
\]

The bound on \(h\) uses the first-order integral estimate \(\|e^{-it}Be^{it}-B\|\le L\). Expanding (23) once more now gives the quadratic chord bound

\[
\begin{gathered}
\|T-B-h-L_Bt\|
\le r_t(L+2\|h\|)
\le8d^2/\sqrt G,\\
\boxed{\quad
|\langle Y,T-B\rangle|
\le8\|Y\|\,\|T-B\|^2/\sqrt G
\quad(Y\in E_B).
\quad}
\end{gathered}
\tag{25}
\]

No upper bound on \(\|B\|\), no gap for the competitor \(T\), and no fixed multiplicity bound enter this estimate.

## Curvature and normal dimension

For \(H=h+L_Bu\in H_B\), with \(h\in\mathcal A_0^9\) and \(u\in\mathfrak m\), the curve \(e^{isu}(B+sh)e^{-isu}\) lies in the exact stratum for sufficiently small \(s\). Its second derivative at zero is \(2i[u,h]-[u,[u,B]]\). Therefore

\[
\begin{aligned}
|\langle S_YH,H\rangle|
&\le\rho\bigl(4\|u\|_{\rm op}\|h\|
+2\|u\|_{\rm op}\|L_Bu\|\bigr)\\
&\le\frac{\rho}{\sqrt G}
\bigl(4\|h\|\|L_Bu\|+2\|L_Bu\|^2\bigr)\\
&\le(1+\sqrt5)\frac{\rho}{\sqrt G}\|H\|^2
\le4\frac{\rho}{\sqrt G}\|H\|^2.
\end{aligned}
\tag{26}
\]

The orbit–orbit term is retained. In general it does not vanish for these coefficient algebras.

The isotropy group \(U(\mathcal C)\) fixes \(B\) and acts by ambient isometries preserving the stratum. Its action therefore fixes the mean-curvature vector at \(B\): conjugating an orthonormal tangent basis merely replaces it by another orthonormal basis in the trace of the second fundamental form. But the vectors in \(V\) fixed by \(U(\mathcal C)\) are exactly \(\mathcal A_0^9\), which lies in the tangent. The mean-curvature vector is normal, so it is zero. This proves \(\operatorname{Tr}S_Y=0\) for every normal \(Y\).

For the squared shape bound, take \(e_i=L_Bu_i\) orthonormal on \(L_B\mathfrak m\). The gap gives the covariance bound \(\sum_i|u_i\rangle\langle u_i|\le G^{-1}P_{\mathfrak m}\) in Hermitian Hilbert–Schmidt space. The coefficient–coefficient shape block vanishes. The mixed block has entries \(\langle Y,i[u_i,h_j]\rangle\), so its squared Hilbert–Schmidt norm is at most \(\sum_i\|[u_i,Y]\|^2\). The two orbit terms in the polarized version of (26) agree after pairing with \(Y\), because their difference is an orbit tangent by the Jacobi identity and (6). Bessel's inequality bounds the squared orbit–orbit block by the same sum. Finally, for an orthonormal basis \(T_b\) of all Hermitian matrices,

\[
\begin{gathered}
\sum_b\|[T_b,Z]\|_{\rm HS}^2
=2N\|Z\|_{\rm HS}^2-2|\operatorname{Tr}Z|^2,\\
\sum_i\|[u_i,Y]\|^2\le2N\rho^2/G,
\qquad
\operatorname{Tr}(S_Y^2)\le3\sum_i\|[u_i,Y]\|^2
\le6N\rho^2/G.
\end{gathered}
\tag{27}
\]

The matrix identity on the first line follows directly by summing matrix units, or equivalently from \(\sum_b[T_b,[T_b,Z]]=2NZ-2\operatorname{Tr}(Z)I\). The factor three counts the mixed block twice and the orbit block once.

## Global nearest point and type separation

Let \(X=B+Y\), with \(Y\in E_B\), \(\rho<c_{\rm tube}\sqrt G\). A competitor \(T\in\mathcal R_\tau\) with \(\|X-T\|\le\rho\) satisfies \(d=\|T-B\|\le2\rho<2^{-20}\sqrt G\). The chord estimate gives

\[
\|X-T\|^2
=\rho^2+d^2-2\langle Y,T-B\rangle
\ge\rho^2+
\left(1-\frac{16\rho}{\sqrt G}\right)d^2.
\tag{28}
\]

The coefficient is positive. Thus no such competitor exists unless \(T=B\). All other competitors have distance greater than \(\rho\) by definition, proving that \(B\) is the unique global nearest point in the entire closed locus, including its more degenerate part.

Now suppose \(X=B+Y=T+Z\), where the two bases have arbitrary exact types and both nonzero inertia spectra are at least the same \(G\), while \(\|Y\|,\|Z\|<c_{\rm tube}\sqrt G\). Then \(d=\|T-B\|<2c_{\rm tube}\sqrt G\). Commutator singular values change by at most \(2d\), since

\[
\|L_B-L_T\|_{{\rm HS}\to{\rm HS}}
\le2\|B-T\|.
\tag{29}
\]

Consequently the kernel dimensions of \(\mathcal I_B\) and \(\mathcal I_T\) are equal: a difference would place a positive singular value of one base, of size at least \(\sqrt G\), within \(2d\) of a zero singular value of the other. Apply (21) to the actual commutant of \(T\). The near-inclusion lemma and equality of dimensions conjugate it onto the commutant of \(B\); taking commutants shows that the two embedded coefficient algebras have the same exact type. The global nearest-point result (28), applied to that type, then gives \(B=T\) and \(Y=Z\).

If one base is the scalar origin, the same singular-value argument excludes every nonzero-gap base within distance \(2c_{\rm tube}\sqrt G\). If both are the origin, equality is immediate. Thus the vacuous scalar gap does not create an exception to separation at a common fixed radius.

## Smooth coordinate and intrinsic gap

For a non-scalar fixed type, let

\[
q(B)=\sqrt{\lambda_c(\mathcal I_B)} >0,
\tag{30}
\]

where eigenvalues are ordered increasingly on \(\operatorname{Herm}_0(N)\), whose inertia kernel has dimension \(c-1\). Equation (29) gives \(|q(B)-q(T)|\le2\|B-T\|\) for bases in that fixed type. In particular its tangential weak gradient has norm at most two, including at spectral crossings in the almost-everywhere sense.

The normal map \(\Phi(B,Y)=B+Y\) has tangent block \(I-S_Y\) and identity normal block when the normal connection is used to split its differential. By (26), it is a local diffeomorphism whenever \(\|Y\|<c_{\rm tube}q(B)\). The nearest-point proof applies at each such base with \(G=q(B)^2\), so this map is injective on the open normal-bundle domain for this one fixed type. Its local inverses therefore glue to a smooth inverse on its open image. Its Euclidean Jacobian in these coordinates is

\[
J(B,Y)=\det(I-S_Y)>0.
\tag{31}
\]

For all types together use a common \(G>0\) and the open domains

\[
B\in\mathcal S_\tau,\quad q(B)>\sqrt G,
\qquad Y\in E_B,\quad \|Y\|<c_{\rm tube}\sqrt G,
\tag{32}
\]

including the scalar-origin ball as a separate type. There are finitely many types at fixed \(N\), and their images are disjoint by the preceding argument. The inverse on their union is smooth on each component and unitary-equivariant by uniqueness. Points with base gap exactly \(G\) retain the nearest-point and injectivity conclusions and have smooth coordinates in a slightly enlarged local domain.

For use with cutoffs on a non-scalar type, the nearest-point derivative and intrinsic gap on the common tube satisfy

\[
\|D\pi(X)\|\le
\left(1-4\|Y\|/\sqrt G\right)^{-1},
\qquad
\|\nabla_X(q\circ\pi)\|
\le\frac{2}{1-4\|Y\|/\sqrt G}<3
\quad\hbox{a.e.}
\tag{33}
\]

The function \(q\) need not be smooth at a positive-eigenvalue crossing; the Lipschitz and weak-gradient bounds are what (33) asserts. For the scalar origin one may use \(q=+\infty\) as bookkeeping for absence of positive color modes, keeping its tube radius fixed as in (32).

Separate fixed-type tubes with radii proportional to their own \(q(B)\) must not be united and declared disjoint across types. Splitting a degeneracy is a normal displacement from a more singular stratum and can land in another exact stratum. Type separation in this manuscript always uses the common positive gap and common radius in (32).

## Scope and provenance

This is a geometric theorem in the original trace-orthonormal matrix coordinates. It treats every represented finite-dimensional coefficient algebra, including repeated irreducible summands and nongeneric competitors in a type closure. It supplies the full normal dimension, minimality, curvature control, and a canonical nearest-point map. It assigns no Gibbs weight to the tube or its complement. The principal type has no positive normal radial dimension; any later radial estimate must exclude that type explicitly.

The near-inclusion argument was derived here as a finite-dimensional proof. Its dilation, averaging, projection-rounding, and polar-intertwiner method agrees with the method of Erik Christensen, “Near inclusions of C*-algebras,” *Acta Mathematica* **144** (1980), 249–265, [Corollary 4.2(e), printed page 256](https://archive.ymsc.tsinghua.edu.cn/pacm_download/117/6276-11511_2006_Article_BF02392125.pdf), DOI 10.1007/BF02392125. No perturbation theorem from that paper is assumed: (7)–(13) prove the needed statement and constants directly. The global chord argument additionally uses the explicit normalizer factorization (14)–(19) and projection estimate (24).

The mechanism was checked during shared development by the author, the same continuing reviewer, and the coordinating author. The sole [review](commutant-normal-tube-review39.md) records the reviewer's fresh complete read of all 33 numbered equations and all prose, followed by independent verification of the one-sentence non-scalar qualifier at (33). The author freshly read the entire manuscript and the complete sole review; the coordinating author and author of the physical companion also freshly read the full manuscript. This final provenance update changes no mathematical statement.
