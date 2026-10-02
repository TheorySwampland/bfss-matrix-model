# Two-block heat bound with external charge

The local two-block Gauss heat comparison extends to every finite-dimensional external representation with constants independent of its highest weight. The geometric step optimizes over the complete orbital covector and retains a block kinetic coefficient \(c=1-36/r^3\). A fast operator-norm cone of radius \(r^{-1/2}\) makes the resulting internal Yukawa repair of order \(d/r^2\). The exact residual representation sum then gives a factor \(\dim R\) whenever the internal multiplicity traces are bounded by representation dimension times a common quantity.

The complete [entry](../ENTRY.md), [problem](../input/problem.md), [covariant kinetic comparison](two-block-covariant-kinetic.md), [canonical connection comparison](two-block-canonical-connection.md), and [two-block Gauss heat comparison](two-block-gauss-heat.md) fix the conventions. The theorem concerns an actual injective local Dirichlet tube. It does not construct a global cover or establish a mass-uniform bound for the internal multiplicity traces.

The complete twenty-eight-equation source passed the [independent review](two-block-external-charge-heat-review.md), including a separate specialist audit of the external representation, domain passage, and ambient dilation.

## Domain and multiplicity convention

Write

\[
N=n_1+n_2,\qquad d=N^2-1,\qquad h=n_1n_2,\qquad
H=S(U(n_1)\times U(n_2)).
\tag{1}
\]

Let \(C=\operatorname{diag}(c_1 1_{n_1},c_2 1_{n_2})\), with \(n_1c_1+n_2c_2=0\), and let each block of every \(A_I\) be traceless. Choose constants satisfying

\[
|c_1-c_2|\ge R_0,\qquad
\max_I\|A_I\|_{\rm op}<M\le R_0/64,\qquad
r=R_0-6M\ge256.
\tag{2}
\]

Work on a gauge-invariant Dirichlet domain \(\Omega\) in an injective normal patch of a selected two-block branch, with

\[
L_{C+A}^*Y=0,\qquad
a_Y:=\max_I\|Y_I\|_{\rm op}<r^{-1/2}.
\tag{3}
\]

The selected branch and normal-map injectivity are hypotheses. At \(r\ge256\), the new cone is contained in the earlier dressing cone, because \(r^{-1/2}\le r/4096\).

Let \(R\) be a finite-dimensional unitary representation of \(G=SU(N)\), irreducible unless stated otherwise. Here \(H_{N,m}^{D,\Omega}\) means the canonical ambient Dirichlet Friedrichs operator before gauge projection, defined by the complete supercharge form and positive mass. Define its multiplicity heat trace by

\[
Z_{\Omega,R}(\beta)
=\operatorname{Tr}_{(V_R^*\otimes\mathcal H_\Omega)^G}
 e^{-\beta(1\otimes H_{N,m}^{D,\Omega})},
\qquad \beta,m>0.
\tag{4}
\]

For irreducible \(R\), this trace omits the physical isotypic factor \(\dim R\). For \(R=1\), it is the ordinary physical singlet trace. The auxiliary representation carries no new potential or kinetic term. Upon reducing the gauge-orbit coordinate, its restriction to \(H\) remains in the residual equivariance condition.

Set

\[
\eta=\frac{36}{r^3},\qquad c=1-\eta.
\tag{5}
\]

The physical Hamiltonian uses ambient coefficient \(N\): kinetic coefficient \(1/(2N)\), quartic coefficient \(N/2\) in the unordered-pair convention, and mass \(Nm^2|X|^2/2\).

## Orbital Schur comparison

The two-block shape matrix has the exact form

\[
S_Y=\begin{pmatrix}0&B\\B^*&0\end{pmatrix},\qquad
\mathcal R=1-S_Y,\qquad
\|B\|\le\frac{6a_Y}{r}.
\tag{6}
\]

For every block covector \(u\) and orbital covector \(v\), minimizing the positive quadratic form over \(v\) gives

\[
\begin{aligned}
\langle (u,v),\mathcal R^{-2}(u,v)\rangle
&\ge\langle u,(1+BB^*)^{-1}u\rangle\\
&\ge\frac{|u|^2}{1+36/r^3}\ge c|u|^2.
\end{aligned}
\tag{7}
\]

Indeed, the Schur complement of \(\mathcal R^{-2}\) in its orbital block is the inverse of the block-block corner of \(\mathcal R^2\), namely \((1+BB^*)^{-1}\). Equation (7) is an inequality for arbitrary orbital covectors. It therefore applies to external charged sections without estimating either the external generator or the fermionic orbital generator. No external Casimir enters.

Flatten the physical measure \(wJ\) as in the covariant source. The block covector in (7) includes the complete real drift \(-\tfrac12 d^h\log(wJ)\). Since \(c\) is constant throughout the patch, the same integration by parts gives

\[
q_{\rm kin}\ge
c\bigl(T_C^\nabla+T_A^\nabla\bigr)+T_Y
-\frac{14d}{r^2}.
\tag{8}
\]

Here the vertical Jacobian costs at most \(11d/r^2\), and the complete horizontal drift costs at most \(3cd/r^2\le3d/r^2\). The former \(6d/r^2\) singlet orbital-generator cost is absent. Choose the local gauge section as a function of the coset coordinate alone. Block derivatives at fixed coset coordinate then act trivially on the external factor; their Kato normal connection is precisely the one in the canonical source. Thus no external internal curvature enters the supercharge estimate below. This choice is compatible with residual equivariance, and the Schur inequality already controls the complete covector in the coset directions.

## Coherent internal repair

The complete frozen normal-fiber comparison gives

\[
\begin{aligned}
\widetilde H_{\Omega,R}\ge{}&
cT_C^\nabla+M_m(C)
+cT_A^\nabla+(1-\varepsilon)V_{\rm int}
+F_{\rm int}+M_m(A)\\
&+\tfrac12N_{\rm b}+F_{\rm exc}+M_m(Y)
-\frac{494d}{r^2},
\qquad
\varepsilon=\frac{2(1+2\sqrt2)}{r^3}.
\end{aligned}
\tag{9}
\]

The coefficient \(494\) is \(480+11+3\). All fast fermion states remain. The frozen estimate is unchanged by tensoring with the external representation.

Since \(\eta\ge\varepsilon\), the internal expression in (9) satisfies

\[
\begin{aligned}
cT_A^\nabla+(1-\varepsilon)V_{\rm int}
+F_{\rm int}+M_m(A)
&=cH_{{\rm int},m}^{\nabla}
+(\eta-\varepsilon)V_{\rm int}
+\eta F_{\rm int}+\eta M_m(A)\\
&\ge cH_{{\rm int},m}^{\nabla}
-72\eta M d_{\rm int},
\end{aligned}
\tag{10}
\]

where \(d_{\rm int}=n_1^2+n_2^2-2\le d\). The internal fermion bound \(\|F_{\rm int}\|\le72Md_{\rm int}\) is the same complete-space bound used in the canonical source. Since \(r\ge58M\),

\[
72\eta M d_{\rm int}
\le\frac{2592}{58}\frac d{r^2}<\frac{45d}{r^2}.
\tag{11}
\]

The coherent canonical comparison, valid before imposing internal singlet constraints, is

\[
H_{{\rm int},m}^{\nabla}
\ge\frac12H_{{\rm int},m}^{\rm can}
-\left(\frac1{512}+\frac{52}{r^3}\right)N_{\rm b}
-\frac{292d}{r^2}.
\tag{12}
\]

At \(r\ge256\), \(c/2\ge1/4\) and \(1/2-c(1/512+52/r^3)\ge1/4\). The full-space nonnegativity of the canonical internal BFSS operator thus gives

\[
\widetilde H_{\Omega,R}\ge
cT_C^\nabla+M_m(C)
+\frac14H_{{\rm int},m}^{\rm can}
+\frac14N_{\rm b}+F_{\rm exc}
-\frac{831d}{r^2}.
\tag{13}
\]

The normal mass was dropped only after (10). The coefficient \(831\) is \(494+45+292\).

Apply the equivariant bosonic squeeze and fermionic direct rotation of the Gauss heat source. Their internal derivative costs and excitation gaps are unchanged on the smaller cone. In the resulting frame, with

\[
Q_{\rm ref}(C)=Q_{\rm b}^0(C)+\mathsf n_{\rm ex}^0(C),
\tag{14}
\]

their complete-square estimate yields

\[
\boxed{
\widehat H_{\Omega,R}\ge
cT_C^{\rm dressed}+M_m(C)
+\frac18H_{{\rm int},m}^{\rm can}
+\frac r{16}Q_{\rm ref}(C)
-\frac{56000d}{r^2}.
}
\tag{15}
\]

For completeness, the scalar cost is at most \(831+143+55000=55974<56000\). The bosonic excitation coefficient is bounded below by

\[
\frac{29}{128\sqrt2}
-\frac12\left[
\left(\frac{720}{4096}\right)^2+\frac{143}{2r_0^3}
\right]>\frac1{16},\qquad r_0=|c_1-c_2|\ge256,
\tag{16}
\]

and the fermionic coefficient is at least \(23r_0/32\). The two dressings intertwine the full \(H\) action and act trivially on \(V_R^*\). Both reference fast vacua are \(H\)-trivial, including the relative \(U(1)\) and fermion determinant character.

## Projected heat and exact branching sum

Let \(\mathcal A_M=\{A:\max_I\|A_I\|_{\rm op}<M\}\), a product of internal block domains. As in the Gauss heat theorem, establish (15) on the actual transformed Dirichlet domain before extending sections by zero into the comparison product domain with complete fast fiber. This does not enlarge the physical normal map or assert its injectivity elsewhere.

Decompose the canonical internal Hilbert space under \(H\):

\[
\mathcal I_M=\bigoplus_{\lambda\in\widehat H_0}
V_\lambda\otimes\mathcal M_\lambda,\qquad
Z_\lambda(u)=\operatorname{Tr}_{\mathcal M_\lambda}e^{-u h_\lambda}.
\tag{17}
\]

The subscript \(0\) means trivial relative central action. These are multiplicity traces, without \(d_\lambda=\dim V_\lambda\). Let \(\mathcal F_j\) be the degree-\(j\) reference fast representation. Define the nonnegative external branching weight

\[
w_{R,\lambda}(s)
=\sum_{j\ge0}e^{-sj}
\dim\operatorname{Inv}_H
\left(V_R^*|_H\otimes V_\lambda\otimes\mathcal F_j\right),
\qquad
\mathcal Z_{R,M}^{H}(u,s)
=\sum_{\lambda\in\widehat H_0}Z_\lambda(u)w_{R,\lambda}(s).
\tag{18}
\]

Frobenius reciprocity identifies the external multiplicity space on the physical tube with the residual equivariant space on its actual sliced Dirichlet domain, after the orbit and Jacobian transformations. Zero extension embeds that space into the comparison product space with fiber \(\operatorname{Inv}_H(V_R^*|_H\otimes\mathcal I_M\otimes\mathcal F)\) at each center. Equation (18) is the exact projected heat sum for this enlarged comparison operator. No external dimension factor is inserted at this stage. In degree zero,

\[
w_{R,\lambda}(s)\big|_{j=0}
=\dim\operatorname{Hom}_H(V_R|_H,V_\lambda).
\tag{19}
\]

For \(R=1\), the fast vacuum contribution is exactly the internal singlet trace. For a general \(R\), a charged internal representation may already occur in the fast vacuum, and nontrivial external relative central charge permits odd fast degrees.

The projected Golden--Thompson and positive-diagonal-kernel argument from the Gauss heat theorem applies with \(P_H\) acting on the additional external factor. It uses the scalar bound for the center operator \(cT_C^{\rm dressed}+M_m(C)\). Its nine-dimensional scalar oscillator has frequency \(m\sqrt c\), hence

\[
\boxed{
Z_{\Omega,R}(\beta)
\le
\exp\!\left(\frac{56000\beta d}{r^2}\right)
\frac{256}{[2\sinh(\beta m\sqrt c/2)]^9}
\mathcal Z_{R,M}^{H}\!\left(\frac\beta8,\frac{\beta r}{16}\right).
}
\tag{20}
\]

The \(256\) factor is the sixteen-real-fermion relative-center multiplicity. The center connection remains unitary and need not preserve fast occupation. Exact restriction to finite reference Hermite bundles produces a unitary compressed connection plus a nonnegative discarded square; the same exhaustion and closed-form argument as in the Gauss heat source proves (20). The projector acts nonlocally on internal coordinates, and the proof uses the diagonal of the projected positive operator, not positivity of individual gauge-twisted kernels.

## Representation-uniform consequence

For a block \(i\), let \(Z_{i,\lambda_i}^{(N),M}(u)\) denote the canonical \(SU(n_i)\) multiplicity trace with ambient coefficient \(N\), and suppose

\[
Z_{i,\lambda_i}^{(N),M}(u)
\le d_{\lambda_i} B_i(u)
\quad\hbox{for every occurring internal representation }\lambda_i.
\tag{21}
\]

The \(B_i\) may be any common bounds; (21) does not assume they are singlet traces. In particular, the full internal heat trace is always one admissible \(B_i\) at positive mass, although that choice alone gives no mass-uniform control. For rank one, take \(B_i=1\).

Because the internal coordinate domain is a product, \(Z_\lambda=Z_{1,\lambda_1}Z_{2,\lambda_2}\) and \(d_\lambda=d_{\lambda_1}d_{\lambda_2}\). For each finite-dimensional \(H\)-representation \(W\),

\[
\sum_{\lambda\in\widehat H_0}
d_\lambda\dim\operatorname{Inv}_H(V_\lambda\otimes W)
\le\dim W.
\tag{22}
\]

This is simply the dimension decomposition of \(W\) into irreducible representations; restricting the sum to internal types can only decrease it. Apply (22) with \(W=V_R^*|_H\otimes\mathcal F_j\), then sum the nonnegative degrees. The exact fast factor is

\[
\mathfrak F(s)=\sum_j e^{-sj}\dim\mathcal F_j
=\left(\frac{1+e^{-s}}{1-e^{-s}}\right)^{16h}
=\coth(s/2)^{16h}.
\tag{23}
\]

Equations (18), (21), and (22) prove

\[
\boxed{
\mathcal Z_{R,M}^{H}(u,s)
\le(\dim R)\,\mathfrak F(s)B_1(u)B_2(u).
}
\tag{24}
\]

Thus the physical local theorem closes on representation-normalized multiplicity envelopes:

\[
\boxed{
\frac{Z_{\Omega,R}(\beta)}{\dim R}
\le
e^{56000\beta d/r^2}
\frac{256\,\coth(\beta r/32)^{16n_1n_2}}
{[2\sinh(\beta m\sqrt{1-36/r^3}/2)]^9}
B_1(\beta/8)B_2(\beta/8).
}
\tag{25}
\]

All coefficients and cone assumptions in (25) are independent of the highest weight and dimension of \(R\). The same bound holds for a reducible external representation by additivity. The physical isotypic trace for irreducible \(R\) is \(\dim R\) times (4), so a statement about that trace contains the corresponding second dimension factor.

## Ambient coefficient by dilation

Internal blocks retain their parent's ambient coefficient. A direct dilation gives a precise version of (25) for rank \(n=n_1+n_2\) and an ambient coefficient \(K\ge n\), with no reinspection of inherited constants. Put

\[
\gamma=(n/K)^{1/3},\qquad
X=\gamma Z,\qquad
H_{n\mid K,m}\simeq\gamma H_{n\mid n,m/\gamma}.
\tag{26}
\]

The unitary equivalence includes the coordinate Jacobian and commutes with gauge projection. It follows by scaling kinetic, quartic, Yukawa, and mass terms separately. Assume the same relative internal cap \(M\le R_0/64\), set \(r=R_0-6M\), and replace the narrow-cone conditions by

\[
r\ge256\gamma,\qquad
a_Y<\frac{\gamma^{3/2}}{\sqrt r},\qquad
c_\gamma=1-\frac{36\gamma^3}{r^3}.
\tag{27}
\]

Indeed, the unit-ambient variables have \(r_Z=r/\gamma\), \(M_Z=M/\gamma\), and \(a_{Y,Z}=a_Y/\gamma\), so (27) is exactly \(r_Z\ge256\) and \(a_{Y,Z}<r_Z^{-1/2}\). In particular, simply dilating the unscaled cone would be insufficient when \(\gamma<1\).

Let the internal \(B_i\) now bound multiplicity traces with common ambient coefficient \(K\). Apply (25) at inverse temperature \(\beta\gamma\) and mass \(m/\gamma\), then undo the dilation of each internal block. The result is

\[
\boxed{
\frac{Z_{\Omega,R}^{(K)}(\beta)}{\dim R}
\le
e^{56000\beta\gamma^3(n^2-1)/r^2}
\frac{256\,\coth(\beta r/32)^{16n_1n_2}}
{[2\sinh(\beta m\sqrt{c_\gamma}/2)]^9}
B_1(\beta/8)B_2(\beta/8).
}
\tag{28}
\]

This is an exact consequence of the established narrow theorem. It carries an explicit scaled cone; no assertion about a larger ambient-\(K\) cone is needed.

## Scope

The new estimate removes the external-Casimir obstruction from the local two-block comparison. Its input is a common bound for normalized internal multiplicity traces, and its output has the same normalization for arbitrary external charge. The fast vacuum may carry external charge through the internal representation, as (19) records; no universal excitation penalty is claimed for that contribution.

The physical domain remains a selected injective tube, and the fast radius \(r^{-1/2}\) is an explicit hypothesis. A collision cover, control of the complementary region, localization cost, and a mass-uniform bound for the resulting global normalized charged envelopes remain to be proved. Equation (25) does not by itself establish the prescribed rank-first thermal limit or identify the \(B_i\) with singlet traces.
