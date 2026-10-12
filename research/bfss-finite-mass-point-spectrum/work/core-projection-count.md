# Projection comparison and a rounded packet count

Status: a comparison of smooth global and Dirichlet spectral filters, followed by a positive-packet count rounded upward to a multiple of 256. The lower-cluster hypothesis concerns only the outer ball. No uniform tail estimate for the global ground state is assumed. Written 2026-10-12. The derivation has not received a separate independent review.

## Result

Write $\lambda_i(R)$ for the physical BFSS Dirichlet eigenvalues on $B_R$, counted with multiplicity. Fix integers $0\leq K<J$ and constants $0\leq a_0<a\leq b$. Suppose, along a sequence of ranks and radii $R_0<R_1$,

$$
L:=R_1-R_0,\qquad \frac L{\sqrt N}\longrightarrow\infty,
\qquad \lambda_J(R_0)\leq\frac b{2N},
\qquad \lambda_{K+1}(R_1)\geq\frac a{2N},
\tag{1}
$$

and, when $K>0$,

$$
\lambda_K(R_1)\leq\frac{a_0}{2N}.
\tag{2}
$$

Set

$$
m=J-K,\qquad d=256\left\lceil\frac m{256}\right\rceil.
$$

Then

$$
\boxed{\limsup_{N\to\infty}2N\lambda_{K+d}(R_1)\leq b.}
\tag{3}
$$

For each fixed $B>b$ and $M>0$, a more explicit version is

$$
\boxed{
\lambda_{K+d}(R_1)
\leq
\frac{B/(2N)+C/L^2}
 {1-C_M(1+L/\sqrt N)^{-2M}}
}
\tag{4}
$$

for all sufficiently large $N$. Constants depend on the fixed thresholds, $m$, and scalar filter functions, but not on the BFSS potential bound. They are not asserted uniform as $B\downarrow b$.

For $K=1$, $J=2$, this gives the 257th level under an outer lower gap and a persistent second level. The first inner-ball level need not satisfy (2). More generally, the positive packet contributes at least $d$ states in addition to the $K$ lower outer-ball directions. This improves on a count of 256 total states from one persistent level.

A stable-packet consequence follows immediately. If, in addition, some fixed $\delta>0$ satisfies

$$
\lambda_{J+1}(R_1)\geq\frac{b+\delta}{2N},
\tag{5}
$$

then

$$
\boxed{256\mid(J-K).}
\tag{6}
$$

Indeed, otherwise $K+d\geq J+1$, contradicting (3) and (5). The same statements hold for bounded varying indices $K_N,J_N$: there are only finitely many index pairs, and all constants can be chosen uniformly over them.

## Operator input

The accepted threshold manuscript, [section 2, `prop:square`, `lem:domains`, and `alg:symbol`](../input/openai/threshold-bound-state/sections/02-algebra.tex), supplies self-adjoint global physical charges $Q_\alpha$, the common positive Hamiltonian $H=Q_\alpha^2$, and

$$
\|[Q_\alpha,\chi](x)\|_{\mathrm{op}}
=\frac{|\nabla\chi(x)|}{\sqrt2}.
\tag{7}
$$

Its authority is fixed by [the input register](../input/README.md). Equality of the closed charge forms gives the square identity as an operator identity. Each charge strongly commutes with $H$. Polarizing the charge squares on a bounded positive spectral band gives the exact normalized Clifford relations there. Thus on the positive global subspace,

$$
S_\alpha=Q_\alpha H^{-1/2},\qquad
S_\alpha^*=S_\alpha,\qquad
\{S_\alpha,S_\beta\}=2\delta_{\alpha\beta}I.
\tag{8}
$$

The first construction using these operators is [core-propagation-count.md](core-propagation-count.md). The additional ingredient below compares the full smooth spectral filters with those of the outer Dirichlet Hamiltonian. The doubled operator used for this comparison is a device for wave propagation; its second component is not asserted to have compact resolvent or to count the positive Dirichlet packet.

## Interior spectral comparison

Let $\Omega=B_R$, let $A=Q_{\alpha,\min,\Omega}$ be the closed minimal ball charge, and write $H_D=A^*A$. Let $\mathcal J$ denote zero extension from the physical ball Hilbert space to the global physical space. For a ball vector $u$ supported at distance at least $s>0$ from $\partial\Omega$,

$$
\boxed{
\mathcal J\cos(t\sqrt{H_D})u
=\cos(t\sqrt H)\mathcal Ju
\qquad (|t|/\sqrt2<s).
}
\tag{9}
$$

Here is a domain proof of this identity. Real radial Lipschitz multipliers preserve both $D(A)$ and $D(A^*)$, and their product rules have commutator (7). For the minimal domain this follows by graph closure; for the maximal domain it follows by the distributional product rule or duality. Consequently the self-adjoint operator

$$
\mathcal D_\Omega=
\begin{pmatrix}0&A^*\\ A&0\end{pmatrix},
\qquad
D(\mathcal D_\Omega)=D(A)\oplus D(A^*),
\qquad
\mathcal D_\Omega^2=
\begin{pmatrix}H_D&0\\0&AA^*\end{pmatrix}
\tag{10}
$$

has the same bounded multiplier commutator norm as a single charge. For a bounded radial Lipschitz function $\rho$ with $|\nabla\rho|\leq1$, the weighted evolution estimate is

$$
\|e^{q\rho}e^{it\mathcal D_\Omega}e^{-q\rho}\|
\leq e^{q|t|/\sqrt2}\qquad(q>0).
\tag{11}
$$

It follows by differentiating the weighted norm and using the commutator bound. Choosing $\rho$ to separate two radial support sets and then letting $q\to\infty$ proves propagation speed at most $1/\sqrt2$. The Hermitian matrix multiplication term commutes with the weight and contributes no constant.

An element of $D(A^*)$ whose support is a positive distance inside $\Omega$ is also in $D(A)$, and its zero extension belongs to $D(Q_\alpha)$ with the same charge image. To justify this identification, mollify inside a fixed compact subset of the ball. The principal coefficients are constant, so the only additional term is the commutator of the smooth multiplication potential with convolution; it tends to zero in $L^2$. Gauge averaging gives physical smooth approximants and preserves their radial support. Only local smoothness is used here, with no quantitative potential bound.

For smooth interior initial data, finite propagation therefore keeps $e^{it\mathcal D_\Omega}(u,0)$ inside the ball until boundary contact. Its zero extension solves the global evolution for

$$
\mathcal D_X=\begin{pmatrix}0&Q_\alpha\\Q_\alpha&0\end{pmatrix}.
$$

Uniqueness of that self-adjoint evolution gives agreement before boundary contact. Taking the first component gives (9). Interior approximation extends the identity to supported $L^2$ data.

For a fixed smooth compactly supported scalar filter $f$, put $h(t)=f(t^2)$. Fourier inversion of this even function, (9), and the contraction bounds for the two cosine families give

$$
\begin{aligned}
\|\mathcal Jf(2NH_D)u-f(2NH)\mathcal Ju\|
&\leq\frac{\|u\|}{\pi}
\int_{|t|\geq s/\sqrt N}|\widehat h(t)|\,dt\\
&\leq C_{f,M}(1+s/\sqrt N)^{-M}\|u\|.
\end{aligned}
\tag{12}
$$

Thus the comparison is uniform over all interior-supported inputs in operator norm. Its constants depend only on the scalar filter and the fixed exponent. This statement concerns smooth filters; closeness of sharp projections needs the separating spectral intervals used below.

## Positive-band subspace

Choose a radial $0\leq\chi\leq1$ equal to one on $B_{R_0+L/3}$, supported in $B_{R_0+2L/3}$, with $|\nabla\chi|\leq C/L$. Write $Z$ for the projection onto the first $K$ outer eigenvectors. By (1)--(2), when $K>0$ it is also the full projection onto outer energies at most $a_0/(2N)$. For $K=0$ set $Z=0$.

Take fixed thresholds

$$
a_0<a_1<a_-<a_+<a,
\qquad b<b'<B.
\tag{13}
$$

Let $U$ be the $J$-dimensional span of the first $J$ inner eigenvectors, extended by zero. Its global form obeys

$$
q_H[u]\leq\frac b{2N}\|u\|^2\qquad(u\in U).
\tag{14}
$$

Choose $0\leq f_0\leq1$ smooth, equal to one on $[0,a_-]$ and zero on $[a_+,\infty)$. Define

$$
U'=\ker\bigl(Z\chi f_0(2NH)|_U\bigr).
\tag{15}
$$

Its dimension is at least $m=J-K$; retain any $m$-dimensional subspace if the dimension is larger. For $u\in U'$ let $z_0=f_0(2NH)u$.

Global charge propagation, Fourier inversion, and a time truncation give the following bound for this filter, uniformly for $u\in U'$:

$$
\|\sqrt{1-\chi^2}\,z_0\|\leq\epsilon_N\|u\|,
\qquad
\epsilon_N=C_M(1+L/\sqrt N)^{-M}.
\tag{16}
$$

For completeness, $f_0(2NH)=h_0(\sqrt{2N}Q_1)$ with $h_0(t)=f_0(t^2)\in C_c^\infty$. Truncate its Fourier representation at a fixed fraction of $L/\sqrt N$. The truncated operator cannot move the support from $B_{R_0}$ beyond $B_{R_0+L/3}$, and its operator-norm error is the Schwartz Fourier tail. The same argument applies to products of any fixed number of such filters.

For a global vector $w$ spectrally supported in $[0,E]$, the exact IMS identity gives

$$
q_H[\chi w]
=\operatorname{Re}\langle Hw,\chi^2w\rangle
+\frac12\|\nabla\chi\,w\|^2
\leq(E+C/L^2)\|w\|^2.
\tag{17}
$$

Since $Z\chi z_0=0$, outer min--max, (16), and (17) imply

$$
\left(a-a_+-\frac{C(2N)}{L^2}\right)\|z_0\|^2
\leq a\epsilon_N^2\|u\|^2.
\tag{18}
$$

The parenthesis is positive for large $N$. In particular the global spectral part below $a_-/(2N)$ has norm $O(\epsilon_N)\|u\|$, uniformly on $U'$.

Choose $0\leq f\leq1$ smooth, equal to one on $[a_-,b']$, and compactly supported in $(a_1,B)$. By (14), the global spectral mass at energies at least $b'/(2N)$ is at most $(b/b')\|u\|^2$. Equation (18) therefore gives

$$
\|f(2NH)u\|^2
\geq\left(1-\frac b{b'}-C\epsilon_N^2\right)\|u\|^2
\geq c\|u\|^2
\tag{19}
$$

for a fixed $c>0$ and all large $N$. Thus

$$
V=f(2NH)U'
\tag{20}
$$

has dimension $m$, lies in the global band $[a_1/(2N),B/(2N)]$, and the inverse of the map in (20) has norm at most $c^{-1/2}$.

Every signed Clifford monomial $U_g$ obeys the uniform localization estimate

$$
\|\sqrt{1-\chi^2}\,U_gv\|
\leq C\epsilon_N\|v\|\qquad(v\in V).
\tag{21}
$$

To verify it, insert after each $S_\alpha$ a smooth function $\psi(2NH)$ equal to one on $\operatorname{supp}f$ and supported away from zero. Then

$$
S_\alpha\psi(2NH)
=g_\alpha(\sqrt{2N}Q_\alpha),
\qquad
g_\alpha(t)=\operatorname{sign}(t)\psi(t^2)\in C_c^\infty.
\tag{22}
$$

A monomial has at most sixteen factors. Time truncation of these factors and of $f(2NH)$ gives (21); the constant includes the inverse bound in (19). This estimate is uniform over the whole subspace $V$, not just over a chosen basis.

## Rank rounding

Let $P_V$ be the orthogonal projection onto $V$, let $G$ be the finite group of signed Clifford monomials, and put

$$
T=\frac1{|G|}\sum_{g\in G}U_gP_VU_g^*.
\tag{23}
$$

Then

$$
0\leq T\leq I,\qquad
\operatorname{Tr}T=m,\qquad
\operatorname{rank}T\leq2^{16}m,
\tag{24}
$$

and $T$ commutes with all sixteen $S_\alpha$. The rank bound uses the $2^{16}$ unsigned monomials; their signs repeat the same summands.

Define

$$
r=256\left\lfloor\frac{m-1}{256}\right\rfloor,
\qquad
\tau=\frac{m-r}{2^{17}m},
\qquad
W=\mathbf1_{[\tau,\infty)}(T)\mathcal H.
\tag{25}
$$

The space $W$ is finite dimensional and invariant under all $S_\alpha$. Its dimension is divisible by 256: the eight commuting involutions $iS_{2k-1}S_{2k}$ have 256 joint sign sectors, and the odd generators give isomorphisms between all sectors. If $\dim W\leq r$, then (24) would give

$$
m=\operatorname{Tr}T
\leq r+\tau\operatorname{rank}T
\leq r+\frac{m-r}{2}<m,
$$

a contradiction. Hence

$$
\boxed{\dim W\geq r+256=d.}
\tag{26}
$$

Furthermore $W$ lies in the same global spectral band $[a_1/(2N),B/(2N)]$. Equation (21), applied to an orthonormal basis of $V$, yields

$$
\operatorname{Tr}((1-\chi^2)T)\leq Cm\epsilon_N^2.
$$

Since $T\geq\tau P_W$, it follows that

$$
\|\sqrt{1-\chi^2}\,w\|^2
\leq C\frac m\tau\epsilon_N^2\|w\|^2
=O(\epsilon_N^2)\|w\|^2
\qquad(w\in W).
\tag{27}
$$

The last constant is uniform for fixed or bounded $m$. The construction does not assert that $W$ is invariant under $H$: being contained in a spectral band and invariant under the normalized charges is sufficient here.

## Separation from the lower outer subspace

Choose a smooth filter $p$ equal to one on $[0,a_0]$ and vanishing on $[a_1,\infty)$. It satisfies $p(2NH)w=0$ for $w\in W$. The vector $\chi w$ is supported a distance at least $L/3$ inside the outer ball. Applying (12) to that vector, and then using (27), gives

$$
\begin{aligned}
\|Z\chi w\|
&\leq\|p(2NH_D(R_1))\chi w\|\\
&\leq C\epsilon_N\|w\|+
\|p(2NH)(\chi-1)w\|\\
&\leq C\epsilon_N\|w\|.
\end{aligned}
\tag{28}
$$

When $K=0$, this step is unnecessary. Notice that (28) uses only the outer low-energy ceiling (2); there is no corresponding hypothesis at the inner radius.

Set $Y=(I-Z)\chi W$. Equations (27)--(28) show

$$
\|(I-Z)\chi w\|^2\geq(1-C\epsilon_N^2)\|w\|^2.
\tag{29}
$$

Thus $\dim Y=\dim W\geq d$ for large $N$. Since $Z$ is a spectral projection of the outer Dirichlet Hamiltonian,

$$
q_{H_D}[(I-Z)\chi w]
=q_{H_D}[\chi w]-q_{H_D}[Z\chi w]
\leq\left(\frac B{2N}+\frac C{L^2}\right)\|w\|^2.
\tag{30}
$$

The subspaces $Z\mathcal H$ and $Y$ are orthogonal both in norm and in the Dirichlet form. Applying min--max to their direct sum, whose dimension is at least $K+d$, proves

$$
\lambda_{K+d}(R_1)
\leq
\max\left\{\frac{a_0}{2N},
\frac{B/(2N)+C/L^2}{1-C\epsilon_N^2}\right\}.
\tag{31}
$$

Since $B>b\geq a>a_0$, the second term is the larger one. This proves (4), and then (3) by decreasing any fixed $B>b$ toward $b$.

## Comparison of a stable packet

Under the extra upper gap (5), the construction also compares the entire outer packet with a global Clifford module. Choose the auxiliary upper cutoff $B$ strictly between $b$ and $b+\delta$, and write $P=P_J-Z$ for the outer spectral packet of rank $m=J-K$. Select a real smooth compactly supported function $p_1$ equal to one on $[a_1,B]$ and supported in $(a_0,b+\delta)$. Then

$$
p_1(2NH_D(R_1))=P,
\qquad p_1(2NH)w=w\quad(w\in W).
\tag{32}
$$

Apply the interior comparison (12) to $\chi w$ and use the collar bound (27). With $\mathcal J$ again denoting zero extension, this gives

$$
\begin{aligned}
\|\mathcal JP\chi w-w\|
&\leq\|\mathcal Jp_1(2NH_D)\chi w-p_1(2NH)\chi w\|
+\|p_1(2NH)(\chi-1)w\|\\
&\leq C\epsilon_N\|w\|.
\end{aligned}
\tag{33}
$$

For large $N$, $P\chi$ is therefore injective on $W$, so $\dim W\leq m$. Equation (26) gives the opposite inequality $\dim W\geq d\geq m$. Consequently $d=m$, $256\mid m$, and $\dim W=m$. If $\widetilde P=\mathcal JP\mathcal J^*$, then (33) implies $\|(I-\widetilde P)P_W\|\leq C\epsilon_N$. For orthogonal projections of equal finite rank, this one-sided distance equals the norm of their difference, as follows from the singular values of the projection map between the two subspaces. Hence

$$
\boxed{
\|P_W-\mathcal J(P_J-Z)\mathcal J^*\|
\leq C_M(1+L/\sqrt N)^{-M}
\quad\text{for every fixed }M>0.
}
\tag{34}
$$

Thus the whole isolated outer Dirichlet packet is close in Hilbert-space norm to a global finite-dimensional subspace invariant under the sixteen normalized charges. Equation (34) is not a comparison in the Hamiltonian operator norm, and the global subspace remains unasserted to be invariant under $H$.

## Scope

The comparison (12) is independent of the size of the matrix multiplication potential. The exact algebra is the physical global algebra, and the only ball charge used to prove propagation is the closed minimal charge inside the doubled self-adjoint operator (10). No common elliptic self-adjoint boundary condition for the sixteen charges is introduced.

The new count differs from [the first propagation count](core-propagation-count.md) in two ways: it rounds the entire positive packet size $J-K$ upward to a multiple of 256, and it appends the actual $K$ lower outer-ball directions using (28). The lower spectral gap is imposed only on the outer ball. Accepted uniqueness of the global zero state is not needed, and no uniform localization of that state is inferred.

The finite-dimensional global space $W$ is a Clifford module inside a global energy band. It need not be an invariant subspace for the Hamiltonian and does not consist of global eigenvectors. Consequently neither the rounded local count nor its stable-packet corollary supplies a positive global spectral atom or resolves Physics Atlas #70.
