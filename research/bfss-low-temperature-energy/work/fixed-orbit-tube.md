# Fixed-orbit normal tube

This note proves global injectivity of a normal tube about the unitary orbit of a fixed commuting block-center tuple. The admissible displacement is measured in matrix operator norm, and the radius is a numerical constant times the smallest full nine-dimensional center separation. The bound is independent of the rank, block count, multiplicity, center radius, and separation of any one coordinate projection. It also gives an exact associated-bundle isometry into the physical BFSS singlet space.

The [entry](../ENTRY.md) and [prescribed Hamiltonian](../input/problem.md) fix the research scope. The nearest-point proof below was proposed by the block-entropy route and independently checked in full by its gauge-geometry subagent. The root research agent subsequently read and independently passed the complete durable source, as recorded in the [combined macrocloud review](macrocloud-review.md#geometric-input). This geometric result alone does not establish a Gaussian trial-energy bound.

## Setting

Let \(N\ge2\), let \(2\le K\le N\), and fix positive integers \(n_1,\ldots,n_K\) with \(\sum_i n_i=N\). Let \(P_i\) be the corresponding orthogonal block projections. Choose distinct points \(q_i\in\mathbb R^9\) satisfying \(\sum_i n_iq_i=0\), and write

\[
q_I=\sum_{i=1}^K q_i^I P_i,\qquad
\rho=\min_{i\ne j}|q_i-q_j|>0.
\tag{1}
\]

The ambient Euclidean space is \(\mathcal E_N=(\operatorname{Herm}_0(N))^9\), with inner product \(\langle X,Z\rangle=\sum_I\operatorname{Tr}(X_IZ_I)\). Put

\[
G=SU(N),\qquad
H=S\!\left(\prod_{i=1}^K U(n_i)\right),\qquad
\mathcal O_q=\{gqg^\dagger:g\in G\}\cong G/H.
\tag{2}
\]

The stabilizer is exactly \(H\), because the joint center vectors are distinct. Replacing \(SU(N)\) by \(U(N)\) gives the same orbit: a scalar phase changes the determinant without changing conjugation.

The tangent and normal spaces at \(q\) are

\[
\begin{aligned}
T_q\mathcal O_q
&=\{([A,q_I])_{I=1}^9:A^\dagger=-A\},\\
\mathcal N_q
&=\left\{Y\in\mathcal E_N:\sum_{I=1}^9[q_I,Y_I]=0\right\}.
\end{aligned}
\tag{3}
\]

Indeed, orthogonality to every tangent vector is precisely the second condition. In block coordinates it is

\[
(q_i-q_j)\cdot Y_{ij}=0\quad(i\ne j);
\tag{4}
\]

all block-diagonal Hermitian tuples are allowed, subject to the original tracelessness condition for each matrix. Thus the normal fiber includes internal block matrices and relative-center displacements. Its dimension is \(8N^2+\sum_i n_i^2-9\), while the orbit dimension is \(N^2-\sum_i n_i^2\).

For \(Y\in\mathcal N_q\), define

\[
a(Y)=\max_{1\le I\le9}\|Y_I\|_{\rm op}.
\tag{5}
\]

## Nearest-point inequality

**Lemma.** For every \(Y\in\mathcal N_q\), put \(X=q+Y\). Every \(p\in\mathcal O_q\) satisfies

\[
\boxed{
\left(1-\frac{6\sqrt2\,a(Y)}{\rho}\right)\|p-q\|^2
\le \|X-p\|^2-\|X-q\|^2
\le
\left(1+\frac{6\sqrt2\,a(Y)}{\rho}\right)\|p-q\|^2.
}
\tag{6}
\]

In particular, if \(a(Y)<\rho/(6\sqrt2)\), then \(q\) is the unique global nearest point to \(X\) on \(\mathcal O_q\).

**Proof.** Write \(p=UqU^\dagger\), initially with \(U\in U(N)\). Right multiplication by a block-diagonal unitary does not change \(p\). For every square diagonal block \(U_{ii}\), choose a unitary extension of its polar factor so that this right multiplication makes \(U_{ii}\) positive semidefinite. This is possible even when \(U_{ii}\) is singular, by its singular-value decomposition. The resulting \(U\) remains unitary, and every \(U_{ii}\) is a positive contraction. It need not have determinant one; this causes no issue because the \(U(N)\) and \(SU(N)\) conjugation orbits coincide.

Set

\[
s=\sum_{i\ne j}\|U_{ij}\|_{\rm HS}^2,\qquad
Q=\sum_I\|[U,q_I]\|_{\rm HS}^2.
\tag{7}
\]

Using positivity and contractivity of the diagonal blocks,

\[
\begin{aligned}
\|U-1\|_{\rm HS}^2
&=2\sum_i\bigl(n_i-\operatorname{Tr}U_{ii}\bigr)\\
&\le2\sum_i\bigl(n_i-\operatorname{Tr}U_{ii}^2\bigr)
=2s.
\end{aligned}
\tag{8}
\]

The last equality follows from the diagonal blocks of \(UU^\dagger=1\). Direct block calculation also gives

\[
Q=\sum_{i,j}|q_i-q_j|^2\|U_{ij}\|_{\rm HS}^2
\ge\rho^2s,
\qquad
Q=\|p-q\|^2.
\tag{9}
\]

The displacement has the exact expansion

\[
p_I-q_I=[U,q_I]U^\dagger
=[U,q_I]+[U,q_I](U^\dagger-1).
\tag{10}
\]

Normality cancels the entire complex linear trace:

\[
\sum_I\operatorname{Tr}\bigl(Y_I[U,q_I]\bigr)
=\operatorname{Tr}\!\left(\left(\sum_I[q_I,Y_I]\right)U\right)=0.
\tag{11}
\]

For the remaining term, the operator-norm and Hilbert–Schmidt inequalities imply

\[
\begin{aligned}
\left|\sum_I\operatorname{Tr}\bigl(Y_I(p_I-q_I)\bigr)\right|
&\le a(Y)\sum_I\|[U,q_I]\|_{\rm HS}\|U^\dagger-1\|_{\rm HS}\\
&\le3a(Y)\sqrt Q\,\sqrt{2s}
\le\frac{3\sqrt2\,a(Y)}{\rho}\,Q.
\end{aligned}
\tag{12}
\]

Finally,

\[
\|X-p\|^2-\|X-q\|^2
=Q-2\operatorname{Re}\sum_I\operatorname{Tr}\bigl(Y_I(p_I-q_I)\bigr).
\tag{13}
\]

Equations (12)–(13) prove both sides of (6). If its lower coefficient is positive, equality of the two distances forces \(Q=0\), hence \(p=q\). \(\square\)

## Global coordinate

Fix \(0<a_0<\rho/(6\sqrt2)\) and define the \(H\)-invariant open fiber

\[
\mathcal B_{a_0}=\{Y\in\mathcal N_q:a(Y)<a_0\}.
\tag{14}
\]

The normal-bundle map

\[
\Phi:G\times_H\mathcal B_{a_0}\longrightarrow\mathcal E_N,
\qquad
\Phi([g,Y])=g(q+Y)g^\dagger
\tag{15}
\]

is a smooth diffeomorphism onto an open gauge-invariant region \(\Omega_{q,a_0}\).

To prove injectivity, suppose that two bundle points have the same image \(X\). By (6), each of their orbit base points is the unique global nearest point to \(X\). Those base points therefore coincide. Their group representatives differ by \(H\), and their normal vectors differ by the corresponding \(H\)-action, so the bundle points coincide.

For local invertibility, let \(\mathrm{II}\) be the second fundamental form of the fixed orbit, and define its shape operator by

\[
\langle S_Yv,w\rangle=\langle Y,\mathrm{II}(v,w)\rangle,
\qquad v,w\in T_q\mathcal O_q.
\tag{16}
\]

For any smooth orbit curve \(p(t)\) through \(q\) with velocity \(v\), the Hessian at \(q\) of \(p\mapsto\frac12\|q+Y-p\|^2\) is

\[
\langle(1-S_Y)v,v\rangle.
\tag{17}
\]

Expanding (6) along this curve yields

\[
\|S_Y\|_{\rm op}\le\frac{6\sqrt2\,a(Y)}{\rho}<1.
\tag{18}
\]

In a normal-connection splitting, the differential of the normal-bundle map has tangent component \(1-S_Y\) and identity normal component. Equation (18) therefore excludes focal points and makes (15) a local diffeomorphism. Combined with injectivity, this proves the asserted global diffeomorphism and openness of its image.

The lemma concerns the normal bundle of one fixed orbit. It does not claim injectivity for the larger normal bundle of the entire commuting manifold. In the trivial case \(K=1\), tracelessness forces \(q=0\), the orbit is a point, and the coordinate map is simply the identity on the ambient space.

## Singlet isometry

Let \(\mathcal F_N\) be the prescribed finite-dimensional fermion space, with its unitary gauge representation \(\mathcal U_F\). Let \(dY\) be Euclidean measure on \(\mathcal N_q\), and let \(d\mathrm{vol}_{\mathcal O_q}\) be the induced Riemannian orbit measure. Write

\[
J(Y)=\det\nolimits_{T_q\mathcal O_q}(1-S_Y)>0,
\qquad
v_q=\operatorname{vol}(\mathcal O_q).
\tag{19}
\]

The usual normal-coordinate volume formula is exact:

\[
dX=J(Y)\,d\mathrm{vol}_{\mathcal O_q}\,dY.
\tag{20}
\]

For completeness, in local orthonormal tangent and normal frames the horizontal-normal splitting of \(d\Phi\) is block triangular, with diagonal blocks \(1-S_Y\) and \(1\). Taking its Euclidean volume determinant proves (20), including in a nontrivial normal frame. The normal connection changes the off-diagonal block and does not change this determinant. Both the fiber measure and \(J\) are \(H\)-invariant.

Define the reduced Hilbert space

\[
\mathscr H_{\rm red}
=\left\{f\in L^2(\mathcal B_{a_0},dY;\mathcal F_N):
f(hYh^\dagger)=\mathcal U_F(h)f(Y)\text{ for }h\in H\right\}.
\tag{21}
\]

For \(X=g(q+Y)g^\dagger\in\Omega_{q,a_0}\), put

\[
(\mathcal I_qf)(X)
=v_q^{-1/2}J(Y)^{-1/2}\mathcal U_F(g)f(Y),
\tag{22}
\]

and set \(\mathcal I_qf=0\) outside \(\Omega_{q,a_0}\). The equivariance in (21) makes (22) independent of the bundle representative. It has the required gauge covariance

\[
(\mathcal I_qf)(kXk^\dagger)
=\mathcal U_F(k)(\mathcal I_qf)(X),
\tag{23}
\]

which is the gauge-singlet condition in the coordinate realization. Equations (20)–(22) give

\[
\|\mathcal I_qf\|^2
=v_q^{-1}\int_{\mathcal O_q}d\mathrm{vol}
\int_{\mathcal B_{a_0}}\|f(Y)\|^2\,dY
=\|f\|^2.
\tag{24}
\]

Thus \(\mathcal I_q\) is an exact isometry onto the singlet subspace supported in the tube. In particular, it preserves orthonormal families and the nonzero spectrum and entropy of every reduced density operator.

If \(f\) is smooth, compactly supported inside \(\mathcal B_{a_0}\), and \(H\)-equivariant, then (22) is a smooth invariant function with compact support inside \(\Omega_{q,a_0}\). Extension by zero belongs to the original invariant compactly supported smooth core. The same conclusion holds for the form closure of these vectors under the pulled-back physical form. No boundary contribution or projection approximation is required.

## Scope

The fixed-orbit chart and isometry remove a global injectivity assumption for these block-center tubes. They use the full center separation \(\rho\), with no inverse gap from a chosen \(X_1\) projection. The exact kinetic energy still contains the normal metric, horizontal connection, Jacobian derivatives, and fermion connection in any moving frame. No estimate on their expectation in a proposed Gaussian state is asserted here. In particular, neither an \(O(N^2/L^2)\) trial energy nor a low-energy entropy exponent follows from this geometric lemma alone.
