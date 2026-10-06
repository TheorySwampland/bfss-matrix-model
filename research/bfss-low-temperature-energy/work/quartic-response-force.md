# Quartic response force reduction

This canonical source preserves every mathematical expression and proof from the frozen [force reduction](../msg/quartic-response-force18.md). Only this provenance paragraph and relative links were adjusted. The [completion record](../msg/quartic-response-completion18.md) records the canonical comparison and closeout.

The actual original full-singlet Gibbs force target reduces to one signed kinetic stress. Its complete color and spatial contraction can be evaluated before using Gauss: the constraint controls the color-charge trace of a mixed position–momentum array, while a positive antisymmetric part survives. No estimate at the improved rank order is proved here.

There is also a useful positive reduction. At fixed positive mass, the established Gaussian radial tail implies that an unweighted force bound of order \(N^3\) would give the radius-weighted force bound of order \(N^4\), and hence the desired order \(N^2\) Haar corner variance. This step uses the actual Gibbs tail, with explicit uniform constants below.

The [canonical corner variance](quartic-corner-variance.md), [complete mixed moment theorem](../msg/quartic-corner-moment18.md), [radial core theorem](radial-core-reduction.md), and the three new focused calculations are the sources for this note. The [Ward calculation](../msg/quartic-response-ward18.md) gives the physical domain and cutoff proof, the [color and current calculation](../msg/quartic-response-yukawa18.md) gives the contracted Gauss algebra, and the [thermal calculation](../msg/quartic-response-thermal18.md) checks invariant double commutators and thermal metrics. Every expectation below concerns the original ordinary Gibbs trace over the complete prescribed singlet space, with all fermions retained.

The [response task](../msg/quartic-response-task18.md), read in full, specifies this investigation. Its gradient branch is the scope of this note.

## Target

Fix \(m>0\) and \(I=[\beta_-,\beta_+]\Subset(0,\infty)\). Write

\[
d=N^2-1,\qquad D=9d,\qquad
H=\frac{p^2}{2N}+V+F+\frac{Nm^2}{2}R^2,\qquad
p=-i\nabla,\qquad \rho=Z_s^{-1}e^{-\beta H}.
\tag{1}
\]

Here \(F\) denotes the full matrix-valued Yukawa potential, and \(G=\nabla V\) denotes the bosonic force. Set

\[
U_0=\langle|G|^2\rangle,\qquad
U_1=\langle R^2|G|^2\rangle,\qquad
K=\frac12\sum_I\{X_I,G_I\},\qquad
K_0=K-\frac{4V}{N}\mathbf1.
\tag{2}
\]

Let \(P\) be a Haar rank-\(N-k\) color projector and \(V_A(P)=(N/4)\sum_{I,J}\|[PX_IP,PX_JP]\|_{\mathrm{HS}}^2\). The canonical variance theorem proves, for each fixed deletion \(k\ge1\) and \(N\ge k+2\),

\[
\begin{gathered}
\langle\operatorname{Var}_{\mathrm{Haar}}(V_A)\rangle=O_k(N^2)
\quad\Longleftrightarrow\quad
\langle\operatorname{Tr}K_0^2\rangle=O(N^4),\\
\operatorname{Tr}K_0^2\le R^2|G|^2,\qquad
|G|^2\le16NR^2V,\qquad V\le\frac N2R^4.
\end{gathered}
\tag{3}
\]

The complete scalar mixed moments are
\(\langle R^{2p}V^q\rangle=O_{p,q,m,I}(N^{p+2q})\).
They give \(U_0=O(N^4)\), \(U_1=O(N^5)\), and the existing corner variance \(O_k(N^3)\). A force improvement is sufficient for the matrix response target; no reverse implication from that matrix target to either force bound is asserted.

## Physical Ward identity

Use quadratic-form expectations to define

\[
\begin{aligned}
\mathcal S_0&=\frac1N\langle p_\mu(\operatorname{Hess}V)_{\mu\nu}p_\nu\rangle,\\
\mathcal S_1&=\frac1N\langle p_\mu\mathcal A_{\mu\nu}p_\nu\rangle,\qquad
\mathcal A=R^2\operatorname{Hess}V+X\otimes G+G\otimes X.
\end{aligned}
\tag{4}
\]

These are finite signed coefficient forms against the gradients of a normalized physical eigenbasis \(H\psi_b=E_b\psi_b\), with Gibbs weights \(p_b=e^{-\beta E_b}/Z_s\). A compact smooth radial cutoff of \(G\), or of \(R^2G\), is gauge equivariant. Its complete coordinate flow, acting by half-density pullback, preserves the full singlet space and the form domain. Gibbs variational stationarity therefore gives the compact-flow identity. The weighted derivative bound
\(\mathcal P_j:=\sum_b p_b\int R^{2j}|\nabla\psi_b|^2=O(N^{j+3})\), proved in the Ward calculation from the actual radial multiplier lemma, dominates the derivative terms when the cutoff is removed.

In particular, this procedure rigorously proves

\[
\begin{aligned}
\mathcal S_0
&=U_0+4Nm^2\langle V\rangle+\langle F(G)\rangle+72Nd,\\
\mathcal S_1
&=U_1+4Nm^2\langle R^2V\rangle+\langle R^2F(G)\rangle
+16N(D+4)\langle R^2\rangle.
\end{aligned}
\tag{5}
\]

The quantum corrections follow from
\(\Delta V=16N^2R^2\), \(\Delta^2V=288N^2d\), and
\(\Delta\operatorname{div}(R^2G)=64N^2(D+4)R^2\).
No cyclic trace of an unbounded commutator is used. In particular the identity does not invoke physical stationarity of an individual color coordinate or momentum.

The complete-fermion norm bound \(\|F(Z)\|\le\sqrt{32Nd}|Z|\), valid for every traceless Hermitian tuple \(Z\), gives

\[
|\langle R^{2a}F(G)\rangle|
\le\varepsilon U_a+\frac{8Nd}{\varepsilon}\langle R^{2a}\rangle,
\qquad a=0,1.
\tag{6}
\]

Taking \(\varepsilon=\tfrac12\) even proves thermal positivity of both signed stresses:

\[
\begin{aligned}
\tfrac12U_0+4Nm^2\langle V\rangle+56Nd
&\le\mathcal S_0
\le\tfrac32U_0+4Nm^2\langle V\rangle+88Nd,\\
\tfrac12U_1+4Nm^2\langle R^2V\rangle
+16N(8d+4)\langle R^2\rangle
&\le\mathcal S_1\\
&\le\tfrac32U_1+4Nm^2\langle R^2V\rangle
+16N(10d+4)\langle R^2\rangle.
\end{aligned}
\tag{7}
\]

Consequently,

\[
\boxed{
U_0=O(N^3)\ \Longleftrightarrow\ \mathcal S_0=O(N^3),
\qquad
U_1=O(N^4)\ \Longleftrightarrow\ \mathcal S_1=O(N^4).}
\tag{8}
\]

All constants are uniform for \(\beta\in I\). The current absorption remainder and quantum correction have the required orders, so they introduce no additional rank loss. The presently proved estimates remain
\(0\le\mathcal S_0\le6\mathcal P_1=O(N^4)\) and
\(0\le\mathcal S_1\le10\mathcal P_2=O(N^5)\).
They follow from \(\|\operatorname{Hess}V\|\le6NR^2\), \(\|\mathcal A\|\le10NR^4\), and the weighted derivative moments; they do not improve (3).

## Gauss contraction

Choose the real structure constants in
\([t^a,t^b]=if^{abc}t^c\), with \(\operatorname{Tr}t^at^b=\delta_{ab}\), and define the Hermitian first-order components

\[
\mathsf U_{IJ}^a=f^{abc}x_I^b p_J^c,\qquad
Q_B^a=\sum_I\mathsf U_{II}^a,\qquad
\mathsf A_{IJ}^a=\frac{\mathsf U_{IJ}^a-\mathsf U_{JI}^a}{2},\qquad
\mathsf S_{IJ}^a=\frac{\mathsf U_{IJ}^a+\mathsf U_{JI}^a}{2}
-\frac{\delta_{IJ}}9Q_B^a.
\tag{9}
\]

The letters \(\mathsf A,\mathsf S\) here denote the spatially antisymmetric and symmetric traceless arrays. They are distinct from the coordinate matrix \(\mathcal A\) in (4). Their individual color components need not preserve singlets; the following statements are invariant sums of ambient norms of physical wavefunctions and require no charged thermal trace.

The complete Hessian contraction is

\[
\frac1N p\,\operatorname{Hess}V\,p
=\sum_{I,J,a}(\mathsf U_{IJ}^a)^2
+Q_B^2-2\sum_{I,J,a}\mathsf U_{IJ}^a\mathsf U_{JI}^a.
\tag{10}
\]

This is an exact quadratic-form identity. To verify it without assuming commutativity of differential operators, first contract the classical Hessian against a commuting tangent tuple. The square of the commutator variation gives
\(\sum\mathsf U_{IJ}^2-\sum\mathsf U_{IJ}\mathsf U_{JI}\).
Invariance of the Lie-algebra inner product and Jacobi give the remaining
\(Q_B^2-\sum\mathsf U_{IJ}\mathsf U_{JI}\).
This is a pointwise equality of real symmetric coefficient matrices, so replacing the tangent components by the weak derivatives of a spinor and integrating gives (10). Direct normal ordering gives the same first-order term \(-i32N X\cdot p\) on both sides and no added scalar.

Let \(Q_F\) be the complete fermion color charge and \(C_F=\sum_a(Q_F^a)^2\). Physical Gauss is \((Q_B+Q_F)\psi=0\). Decomposing the array in (9) therefore gives

\[
\boxed{
\mathcal S_0
=3\mathfrak a_0-\mathfrak s_0+\frac89\langle C_F\rangle,
\qquad
\mathfrak a_j=\sum_b p_b\int R^{2j}\sum_{I,J,a}|\mathsf A_{IJ}^a\psi_b|^2,\quad
\mathfrak s_j=\sum_b p_b\int R^{2j}\sum_{I,J,a}|\mathsf S_{IJ}^a\psi_b|^2.}
\tag{11}
\]

The canonical current bound gives \(0\le C_F\le24Nd\mathbf1\). Thus the exact remaining unweighted estimate is an order \(N^3\) upper bound on
\(3\mathfrak a_0-\mathfrak s_0\). Thermal positivity in (7) already gives a lower bound of that order. The stronger positive estimate \(\mathfrak a_0=O(N^3)\) would suffice, but is not proved. Gauss controls only the spatial trace \(Q_B\); it does not control the antisymmetric array \(\mathsf A\).

This identifies the contribution that is lost by the earlier operator-norm estimate. Dropping the negative symmetric term gives a valid upper bound, but no estimate shows that the resulting positive bound has the desired rank order. Nor does this identity make the Hessian positive or replace the momentum covariance by a multiple of the identity. For example, on the embedded two-coordinate plane \(X_1=x\sigma_1/\sqrt2\), \(X_2=y\sigma_2/\sqrt2\), one has \(V=Nx^2y^2\). Its Hessian at \(x=y=1\) has eigenvalues \(6N\) and \(-2N\).

## Weighted cross term

The same pointwise coefficient identity gives the \(R^2\)-weighted Hessian part of \(\mathcal S_1\). The extra term in (4) is

\[
\mathcal C=\frac2N\operatorname{Re}\sum_b p_b
\int (X\cdot p\psi_b)^*(G\cdot p\psi_b),
\qquad
\mathcal S_1=3\mathfrak a_1-\mathfrak s_1
+\frac89\langle R^2C_F\rangle+\mathcal C.
\tag{12}
\]

It has a useful estimate better than the coarse \(R^4\)-weighted kinetic bound. Put
\(c_{IJ}^a=f^{abc}x_I^b x_J^c\). The exact force contraction
\(G\cdot p=N\sum_{I,J,a}c_{IJ}^a\mathsf A_{IJ}^a\), together with
\(\sum|c_{IJ}|^2=4V/N\), gives

\[
|\mathcal C|\le\varepsilon\mathfrak a_1
+\frac8\varepsilon\mathcal K_V,\qquad
\mathcal K_V=\frac1{2N}\sum_b p_b\int V|p\psi_b|^2=O(N^4).
\tag{13}
\]

For completeness, the last order follows on each normalized eigenvector from the scalar \(\sqrt V\) multiplier identity and the kinetic product rule:

\[
\mathcal K_V(\psi)
\le(E+C_N)\langle V\rangle_\psi
+\frac1{4N}\langle\Delta V\rangle_\psi
=(E+C_N)\langle V\rangle_\psi+4N\langle R^2\rangle_\psi,
\qquad C_N=\frac{32d}{m^2}.
\tag{14}
\]

One may first use radial cutoffs and \(\sqrt{V+\delta}\). The force inequality in (3) gives
\(|\nabla\sqrt{V+\delta}|^2\le4NR^2\), uniformly in \(\delta>0\), and the mixed moments remove the cutoffs. The gradient-square term cancels between the IMS identity and the kinetic product rule, leaving (14). Since
\(\langle V\rangle_\psi\le E+C_N\), Gibbs spectral second moments prove (13).

Thus the extra radial cross term introduces no independent order \(N^5\) obstruction if the positive antisymmetric moment \(\mathfrak a_1\) is controlled. The sufficient estimate \(\mathfrak a_1=O(N^4)\), and the required signed weighted stress estimate, remain unproved. This observation does not turn the negative \(-\mathfrak s_1\) contribution into a positive quantity.

## Radial transfer

The established original-Gibbs tail is

\[
\Pr_\rho\{R^2\ge uN\}
\le \exp\!\left[d\,C_0(\beta,m)
-\frac{q_{\beta,m}}2uN^2\right],
\qquad
q_{\beta,m}=\frac m{\sqrt2}\tanh\!\left(\frac{\beta m}{2\sqrt2}\right)>0,
\tag{15}
\]

where \(C_0\) is the explicit finite continuous function in the radial core theorem. Define

\[
C_*=\max_{\beta\in I}\max\{C_0(\beta,m),0\},\qquad
a_*=\frac12\min_{\beta\in I}q_{\beta,m}>0.
\tag{16}
\]

Given any \(\gamma>0\), choose a single \(K>(C_*+\gamma)/a_*\), independent of \(N,\beta\), and put \(\theta=a_*K-C_*>\gamma\). For \(S=R^2/N\) and \(u\ge K\), (15) yields
\(\Pr(S\ge u)\le e^{-\theta N^2}e^{-a_*N^2(u-K)}\).
Layer-cake integration consequently gives the explicit fourth tail moment

\[
\begin{aligned}
\langle S^4\mathbf1_{\{S\ge K\}}\rangle
&\le D_4(K,a_*N^2)e^{-\theta N^2},\\
D_4(K,b)&=K^4+\frac{4K^3}{b}
+\frac{12K^2}{b^2}+\frac{24K}{b^3}+\frac{24}{b^4}.
\end{aligned}
\tag{17}
\]

Using (3), the weighted force on the exterior is bounded pointwise by
\(R^2|G|^2\le8N^2R^8=8N^6S^4\).
On the core it is at most \(KN|G|^2\). Therefore

\[
\boxed{
U_1\le KN U_0+
8N^6D_4(K,a_*N^2)e^{-\theta N^2}.}
\tag{18}
\]

In particular,

\[
\boxed{
\mathcal S_0=O(N^3)
\Longleftrightarrow U_0=O(N^3)
\ \Longrightarrow\ U_1=O(N^4)
\ \Longrightarrow\ \langle\operatorname{Tr}K_0^2\rangle=O(N^4)
\Longleftrightarrow
\langle\operatorname{Var}_{\mathrm{Haar}}(V_A)\rangle=O_k(N^2).}
\tag{19}
\]

This transfers an unweighted force estimate at its exact desired power. Merely combining fixed polynomial moments by Hölder would not give the same endpoint. The constants in (16)–(18) depend on \(m,I,K\); no mass-uniform conclusion as \(m\downarrow0\) is asserted.

## Thermal alternative

The invariant scalar multipliers \(V\) and \(RV\) stay inside the physical Hilbert space. The thermal calculation rigorously proves the form identities

\[
\langle[V,[H,V]]\rangle=\frac{U_0}{N},\qquad
\langle[RV,[H,RV]]\rangle=\frac{U_1+9\langle V^2\rangle}{N}.
\tag{20}
\]

For the physical spectral current \(J_f=i[H,f]\), its Kubo–Mori form is exactly
\((J_f,J_f)_{\mathrm{KM}}=\langle[f,[H,f]]\rangle/\beta\).
This reformulates the force targets but retains a position-dependent momentum current. The checked Wigner–Yanase, symmetric logarithmic derivative, fluctuation, and spatial Fisher inequalities bound quantities by the force or give force lower bounds. They do not provide the upper bound needed in (19). The actual position marginal is not identified with a classical Gibbs weight. A calculation using individual color components would additionally require charged intermediate states, and cannot use the singlet Gibbs spectral formula componentwise.

The result is a rigorous sufficient route with a specified unresolved estimate:
\(3\mathfrak a_0-\mathfrak s_0=O(N^3)\) in the actual original Gibbs state. The existing mixed moments, physical Gauss law, and the displayed standard thermal identities do not prove it. This is a limitation of those arguments, not a counterexample to the desired BFSS correlation or an exclusion of another route. No potential-pin transport or rank-limit conclusion is claimed.

## Check

The [independent full-file review](quartic-response-force-review.md) passes all twenty numbered displays and all proof prose, including the weighted kinetic domain argument, Gauss and ordering constants, radial cross estimate, and uniform tail transfer. The main author read all three focused calculations and the canonical variance and radial sources in full. Each focused calculation also passed complete independent review. These checks establish the displayed identities and conditional reductions; the improved stress and response estimates remain unproved.
