# Sparse graph fermion identity

Lacia derives the exact Yukawa decomposition for the [sparse slow graph task](live-graph-next-task18.md), in the normalization of the [problem](../input/problem.md). The result gives a graph-controlled scalar estimate for the terms linear in fast bosons that involve at least one slow fermion. It also exhibits the extensive fast-fermion multiplicity of a single slow edge. Every fermion remains present. This is a frozen-coordinate statement, not a physical moving-frame or thermal comparison.

The calculation uses the actual root coefficient and ordinary-annihilator identity of [fermion weighted-gap comparison](../work/fermion-weighted-gap.md). The new graph decomposition and estimates are checked independently in [the graph fermion check](live-graph-fermion-check18.md).

## Color split

Fix a commuting diagonal tuple \(D\), an arbitrary simple undirected graph \(G\) on \(\{1,\ldots,N\}\), and the orthogonal decomposition of traceless Hermitian color space

\[
\mathfrak h=\mathfrak h_{\rm s}\oplus\mathfrak h_{\rm f},
\qquad
\mathfrak h_{\rm s}=\mathfrak t\oplus
\bigoplus_{\{a,b\}\in E(G)}\mathcal R_{ab},
\qquad
\mathfrak h_{\rm f}=\bigoplus_{\{a,b\}\notin E(G)}\mathcal R_{ab}.
\tag{1}
\]

Here \(\mathfrak t\) is the traceless diagonal space and \(\mathcal R_{ab}\) is the two-dimensional real root plane with orthonormal basis

\[
t_{ab}^{\rm R}=\frac{E_{ab}+E_{ba}}{\sqrt2},
\qquad
t_{ab}^{\rm I}=\frac{-i(E_{ab}-E_{ba})}{\sqrt2}.
\tag{2}
\]

Let \(p_{\rm s},p_{\rm f}\) denote these color projections, and use their spin extensions without changing the symbols. The complete real Majorana space is \(\mathbb R^{16}\otimes\mathfrak h\), with \(\{\psi_u,\psi_v\}=\delta_{uv}\). For a Hermitian tuple \(X\), define

\[
C_{X_I}(Z)=i[X_I,Z],\qquad
A(X)=\sum_I\Gamma^I\otimes C_{X_I},\qquad
K(X)=iA(X).
\tag{3}
\]

The color matrices \(C_{X_I}\) and \(A(X)\) are real skew symmetric; \(K(X)\) is Hermitian. The exact BFSS Yukawa operator is

\[
F(X)=\frac i2\psi^{\mathsf T}A(X)\psi.
\tag{4}
\]

Write \(X=D+S+Y\), where \(S_I\in\mathfrak h_{\rm s}\) and \(Y_I\in\mathfrak h_{\rm f}\). For any tuple \(Z\), the identity

\[
F(Z)=F_{\rm ss}(Z)+F_{\rm ff}(Z)+F_{\rm mix}(Z)
\tag{5}
\]

uses the two diagonal blocks \(p_{\rm s}A(Z)p_{\rm s}\), \(p_{\rm f}A(Z)p_{\rm f}\), and

\[
F_{\rm mix}(Z)=i\psi_{\rm s}^{\mathsf T}
\bigl(p_{\rm s}A(Z)p_{\rm f}\bigr)\psi_{\rm f}.
\tag{6}
\]

The factor in (6) follows from both off-diagonal blocks and fermion anticommutation. No fermion mode has been traced out. Since \(D\) is diagonal, \(F_{\rm mix}(D)=0\), and linearity gives the exact formula

\[
\begin{aligned}
F(D+S+Y)
={}&F_{\rm ss}(D+S)+F_{\rm ff}(D+S)
+F_{\rm mix}(S)\\
&+F_{\rm ss}(Y)+F_{\rm ff}(Y)+F_{\rm mix}(Y).
\end{aligned}
\tag{7}
\]

Formula (7) holds for any graph, whether or not its slow color space is closed under commutators.

## Root count

For an unordered pair \(e=\{a,b\}\), put

\[
\chi_e=1_{e\in E(G)},\qquad
d_a=\deg_G(a),\qquad
c_e=|N_G(a)\cap N_G(b)|,
\tag{8}
\]

and partition the third vertices \(c\ne a,b\) according to the two edges \(ac,bc\):

\[
\begin{aligned}
q_e&=c_e &&\text{(both slow)},\\
m_e&=d_a+d_b-2\chi_e-2c_e &&\text{(exactly one slow)},\\
f_e&=N-2-d_a-d_b+2\chi_e+c_e &&\text{(both fast)}.
\end{aligned}
\tag{9}
\]

These nonnegative integers sum to \(N-2\). Let \(t\) be either normalized root generator in (2), and let \(u\in\mathbb R^9\) be a unit vector. Its exact Yukawa coefficient is

\[
B_e(u,t)=\frac i2\psi^{\mathsf T}
\bigl(\Gamma(u)\otimes C_t\bigr)\psi.
\tag{10}
\]

The matrix-unit identity \([E_{ij},E_{kl}]=\delta_{jk}E_{il}-\delta_{li}E_{kj}\) gives an orthogonal invariant color decomposition. The local space is

\[
\operatorname{span}_{\mathbb R}\{t_{ab}^{\rm R},t_{ab}^{\rm I},(E_{aa}-E_{bb})/\sqrt2\}.
\]

On it \(C_t\) has one nonzero real skew block of frequency \(\sqrt2\). For each third vertex \(c\), the space \(\mathcal R_{ac}\oplus\mathcal R_{bc}\) has two real skew blocks of frequency \(1/\sqrt2\). All remaining color directions are in the kernel. The local block lies in the slow space if \(\chi_e=1\), and is mixed if \(\chi_e=0\). Each triangle block is entirely slow, entirely fast, or mixed according to (9).

Since \(\Gamma(u)^2=1\), every local block and every triangle block has spin-16 fermion norm \(8\sqrt2\). Indeed, a real skew frequency \(\sigma\) gives \(\sigma(c^\dagger c-1/2)\); the norm of independent such blocks is half the sum of their absolute frequencies. The disjoint blocks commute and their extremal signs can be chosen simultaneously on the complete Clifford module. Consequently the following are exact norms, not only upper bounds:

\[
\boxed{
\begin{aligned}
\|B_{e,\rm ss}\|&=8\sqrt2\,(c_e+\chi_e),\\
\|B_{e,\rm ff}\|&=8\sqrt2\,f_e,\\
\|B_{e,\rm mix}\|&=8\sqrt2\,(m_e+1-\chi_e).
\end{aligned}}
\tag{11}
\]

The corresponding exact color Hilbert–Schmidt identities are

\[
\begin{aligned}
\|p_{\rm s}C_tp_{\rm s}\|_{\rm HS}^2&=4\chi_e+2c_e,\\
\|p_{\rm f}C_tp_{\rm f}\|_{\rm HS}^2&=2f_e,\\
\|p_{\rm s}C_tp_{\rm f}\|_{\rm HS}^2&=2(1-\chi_e)+m_e.
\end{aligned}
\tag{12}
\]

The first two plus twice the third equal \(2N\), the full adjoint Hilbert–Schmidt square for a normalized traceless generator. Spin multiplication multiplies each square by \(16\).

In particular, if \(d=\max_a d_a\), then a fast bosonic root satisfies

\[
\|B_{e,\rm ss}\|\le8\sqrt2\,d,
\qquad
\|B_{e,\rm mix}\|\le8\sqrt2\,(2d+1).
\tag{13}
\]

For a slow bosonic root, \(m_e\le2(d-1)\), but \(f_e\) may be \(N-O(d)\). Thus bounded graph degree controls the new slow–slow and mixed coefficients, and does not control the full-Fock norm of the slow-boson fast–fast coefficient independently of \(N\).

## Fast-coordinate scalar estimate

Now choose the threshold graph \(e\in E(G)\iff\omega_e=|d_a-d_b|\le R\), so each fast root has \(\omega_e>R>0\). At fixed \(D\), restrict fast bosons to the physical transverse normal plane \((d_a-d_b)\cdot Y_{ab}=0\). There are sixteen real orthonormal coordinates per fast root. Choose the product frame \(u_{e,k}\otimes t_e^{\rm R},u_{e,k}\otimes t_e^{\rm I}\), where \(u_{e,1},\ldots,u_{e,8}\) is an orthonormal basis of the spatial transverse plane. This makes each coordinate coefficient precisely of the form (10). Slow bosons remain parameters here; this restriction alone is not a construction of the moving physical slice.

For a fast root, define

\[
r_e=1+c_e+m_e=1+d_a+d_b-c_e\le1+2d.
\tag{14}
\]

The coefficient \(B_{e,\partial}=B_{e,\rm ss}+B_{e,\rm mix}\) is the sum of the local block and all triangle blocks with at least one slow root. Their color supports are disjoint, so

\[
\|B_{e,\partial}\|=8\sqrt2\,r_e.
\tag{15}
\]

Set \(F_{\partial}(Y)=F_{\rm ss}(Y)+F_{\rm mix}(Y)=\sum_jY_j B_{j,\partial}\), and retain the ordinary fast oscillator excitation

\[
a_j=\partial_{Y_j}+N\omega_jY_j,
\qquad
N_{{\rm b},\rm f}=\frac1{2N}\sum_ja_j^*a_j.
\tag{16}
\]

For every \(\delta>0\), the exact completion is

\[
\delta N_{{\rm b},\rm f}\pm F_{\partial}(Y)
+\frac1{2N\delta}\sum_j\frac{B_{j,\partial}^2}{\omega_j^2}
=\frac1{2N}\sum_j
\left(\sqrt\delta\,a_j\pm\frac{B_{j,\partial}}{\sqrt\delta\,\omega_j}\right)^*
\left(\sqrt\delta\,a_j\pm\frac{B_{j,\partial}}{\sqrt\delta\,\omega_j}\right).
\tag{17}
\]

There is no need for different \(B_j\) to commute. Using (15) and the sixteen normal coordinates per root yields the all-state bound

\[
\boxed{
\pm F_{\partial}(Y)
\le\delta N_{{\rm b},\rm f}
+\frac{1024}{N\delta}
\sum_{e\notin E(G)}\frac{r_e^2}{\omega_e^2}\,1
\le\delta N_{{\rm b},\rm f}
+\frac{512(N-1)(1+2d)^2}{\delta R^2}\,1.}
\tag{18}
\]

The slow–slow term alone has the sharper error \(1024(N\delta)^{-1}\sum_{e\notin E(G)}c_e^2/\omega_e^2\). The sum \(\sum_{j\in e}B_{j,\partial}^2\) is invariant under a simultaneous orthogonal change of the sixteen coordinates and their coefficients, so the scalar estimate does not depend on the product frame. On all eighteen real spatial root coordinates, completion against an auxiliary oscillator of frequency \(\omega_e\) in every direction gives the constants \(1152,576\) instead. That auxiliary oscillator also confines the longitudinal directions, whereas the actual commuting-background commutator Hessian has longitudinal zero modes; the eighteen-coordinate variant is not thereby a physical Hessian estimate. The algebraic coefficient identities (7)–(15) themselves retain all nine spatial directions.

The form identity and inequality hold on compactly supported smooth fast-coordinate vectors with arbitrary full fermion values. For fixed \(D\), they extend to the ordinary oscillator form domain and its Dirichlet restrictions by approximation. They are unchanged on tensoring arbitrary slow-coordinate or spectator spaces. They do not control the remaining \(F_{\rm ff}(Y)\).

## Slow-coordinate mixed estimate

There is also a useful full-state estimate for \(F_{\rm mix}(S)\), but its error is a function of the slow bosons. Let

\[
M(S)=p_{\rm s}A(S)p_{\rm f},
\qquad
F_{{\rm ex},D}=\sum_{e\notin E(G)}\omega_e n_e.
\tag{19}
\]

Here \(F_{{\rm ex},D}\) is the complete positive fast-fermion excitation at the fixed diagonal background, with sixteen complex modes per fast root. Let \(\Omega_{\rm f}\) put \(\omega_e\) on both real Majoranas of every canonical fast pair.

After diagonalizing this fixed fast quadratic form, one can write

\[
F_{\rm mix}(S)=\sum_k(c_k^\dagger b_k+b_k^\dagger c_k),
\qquad b_k=\sum_jz_{kj}\psi_{{\rm s},j},
\qquad
\sum_k\frac{\|z_k\|^2}{\omega_k}
=\frac12\operatorname{Tr}\bigl(M\Omega_{\rm f}^{-1}M^{\mathsf T}\bigr).
\tag{20}
\]

The factor \(1/2\) comes from \(c=(\xi_1+i\xi_2)/\sqrt2\). CAR gives \(b_k^\dagger b_k\le\{b_k^\dagger,b_k\}=\|z_k\|^2\,1\). The form Cauchy inequality applied to \(\langle c_k\Psi,b_k\Psi\rangle\) therefore proves, for \(\varepsilon>0\),

\[
\pm F_{\rm mix}(S)
\le\varepsilon F_{{\rm ex},D}
+\frac1{2\varepsilon}\operatorname{Tr}
\bigl(M\Omega_{\rm f}^{-1}M^{\mathsf T}\bigr)\,1.
\tag{21}
\]

This does not assume a fast vacuum or any slow fermion state. For a tuple supported on slow roots, the trace identities \(\operatorname{Tr}(\Gamma^I\Gamma^J)=16\delta_{IJ}\) and (12) give

\[
\|M(S)\|_{\rm HS}^2
=16\sum_{I,e\in E(G)}m_e
\bigl((s_{I,e}^{\rm R})^2+(s_{I,e}^{\rm I})^2\bigr).
\tag{22}
\]

Different root planes have zero cross inner product: the graph projections commute with the diagonal torus, so the quadratic form in (22) is torus invariant, with a scalar multiple of the Euclidean metric on each root plane and no pairing between distinct roots. A diagonal part of \(S\) has zero mixed block. Consequently

\[
\boxed{
\pm F_{\rm mix}(S)
\le\varepsilon F_{{\rm ex},D}
+\frac8{\varepsilon R}\sum_{I,e\in E(G)}m_e|s_{I,e}|_{\mathbb R^2}^2\,1
\le\varepsilon F_{{\rm ex},D}
+\frac{16(d-1)}{\varepsilon R}\,|S_{\rm off}|_{\rm HS}^2\,1.}
\tag{23}
\]

The last inequality is intended for a graph with an edge, hence \(d\ge1\); for an edgeless graph both mixed terms vanish. The quadratic slow-coordinate error in (23) is not a uniform scalar constant on an unrestricted slow region. It cannot be absorbed into a complete signed slow Hamiltonian solely by positivity of its kinetic or quartic part. On a specified region \(|S_{\rm off}|_{\rm HS}^2\le L^2\), it is a constant \(16(d-1)L^2/(\varepsilon R)\).

## Sparse multiplicity obstruction

Take the path graph \(G=\{\{j,j+1\}:1\le j<N\}\), realized by the collinear commuting background \(d_j=aj e_1\) after subtracting its center, with \(a\le R<2a\). It has degree at most two and at most one common neighbor for each pair. Choose the slow boson \(S_2=s\,t_{12}^{\rm R}\), all other components zero. For \(e=12\),

\[
c_{12}=0,\qquad m_{12}=1,\qquad f_{12}=N-3.
\]

For \(N\ge4\), formulas (11)–(12) give

\[
\boxed{
\|F_{\rm ff}(S)\|=8\sqrt2\,(N-3)|s|,
\quad
\|p_{\rm f}K(S)p_{\rm f}\|=|s|/\sqrt2,
\quad
\|p_{\rm f}K(S)p_{\rm f}\|_{\rm HS}^2=32(N-3)s^2.}
\tag{24}
\]

Thus bounded degree and bounded common-neighbor multiplicity do not bound the full-Fock scalar cost of discarding \(F_{\rm ff}(S)\) independently of rank, even at fixed arbitrarily small \(s\). Its spectrum is symmetric about zero, so any inequality \(\pm F_{\rm ff}(S)\le C\,1\) must pay at least the first quantity in (24). This is a multiplicity obstruction to that particular scalar treatment; it does not exclude a comparison that retains this term, uses fast excitation, or combines it with the bosonic structure.

At \(N=3\), the same path gives the separate closure obstruction: \(13\) is fast, yet

\[
C_{t_{13}^{\rm R}}(t_{12}^{\rm R})
=\frac1{\sqrt2}t_{23}^{\rm I},
\qquad
C_{t_{13}^{\rm R}}(t_{12}^{\rm I})
=\frac1{\sqrt2}t_{23}^{\rm R}.
\tag{25}
\]

Hence the fast coordinate has a nonzero slow–slow Yukawa coefficient of exact norm \(8\sqrt2\). A block Lie-subalgebra decomposition would have no such term.

## Retained fast operator

The extensive coefficient in (24) can be retained as part of the full fast one-particle operator

\[
K_{\rm f}(D+S)=p_{\rm f}K(D+S)p_{\rm f}.
\]

Because \(|K_{\rm f}(D)|>R\), the elementary norm bound

\[
\|p_{\rm f}K(S)p_{\rm f}\|
\le2\sum_I\|S_I\|_{\rm op}
\tag{26}
\]

preserves a gap at least \(R-2\sum_I\|S_I\|_{\rm op}\) whenever this quantity is positive. For off-diagonal slow matrices with \(\max_{ab}|(S_I)_{ab}|\le a_I\), the row bound gives \(\|S_I\|_{\rm op}\le d a_I\). This is a rank-independent gap criterion under an explicit amplitude assumption. It supplies neither a moving-frame derivative estimate nor a cancellation of the corresponding fermion vacuum energy against the actual bosonic normal frequencies.

The completed block representation estimate cannot simply replace block rank by graph degree. Compressed adjoint generators need not be a representation. For example, with \(T_s=p_{\rm f}C_sp_{\rm f}\),

\[
[T_s,T_t]
=p_{\rm f}[C_s,C_t]p_{\rm f}
-p_{\rm f}C_sp_{\rm s}C_tp_{\rm f}
+p_{\rm f}C_tp_{\rm s}C_sp_{\rm f}.
\tag{27}
\]

Both the leakage terms and the possibly fast color direction \(i[s,t]\) are absent from the block Lie-algebra argument. The degree controls some of these matrix entries and their Hilbert–Schmidt sums, but does not create the missing representation identity.

## Scope

Equations (7), (11), (18), and (23) are exact algebra or all-state frozen form estimates. They keep the entire Majorana space, including Cartan zero modes. Their inequality directions remain valid under restriction to any subspace on which the displayed forms are defined; no charge sector or vacuum projection was used. The fixed graph and its color projections are not invariant under arbitrary physical conjugation, so this observation alone is not a gauge-singlet moving-coordinate theorem.

The graph route has a concrete gain: the fast-boson terms involving slow fermions admit the scalar cost in (18), controlled by degree or common-neighbor counts. The remaining tasks are the bosonic comparison, the slow-coordinate mixed error, the retained fast fermion operator and its derivative, and the physical Gauss and moving-frame implementation. No global heat or low-temperature conclusion follows here.

## Deleted leakage supercharge

The parent requested the following further direct check of a coherent comparison. This paragraph returns to the full flat coordinate core, with every one of the nine spatial kinetic components in every color direction. Put \(Z=p_{\rm s}X\), so \(Z=D+S\) in the earlier notation, and set

\[
B_{IJ}=-i[X_I,X_J],\qquad
L_{IJ}=p_{\rm f}\bigl(-i[Z_I,Z_J]\bigr),\qquad
W_{L,\alpha}=\frac{\sqrt N}{2}
\sum_{I,J,b,\beta}L_{IJ}^b\Gamma^{IJ}_{\alpha\beta}\psi_\beta^b,
\qquad Q_{{\rm cut},\alpha}=Q_\alpha-W_{L,\alpha}.
\tag{28}
\]

The spatial sums in (28) are ordered. The graph projections are fixed; \(b\) is fast in the leakage term. Since a diagonal matrix preserves every root plane, \(L=p_{\rm f}(-i[S_I,S_J])\), and \(F_{\rm mix}(Z)=F_{\rm mix}(S)\).

Use \([t^a,t^b]=if^{abc}t^c\). For slow derivative color \(a\), fast output color \(b\), and slow input color \(c\),

\[
\partial_{x_K^a}L_{IJ}^b
=f^{bac}(\delta_{KI}Z_J^c-\delta_{KJ}Z_I^c).
\]

All fast-coordinate derivatives vanish. The first-order momentum coefficient in the traced anticommutator is zero by \(\operatorname{Tr}(\Gamma^K\Gamma^{IJ})=0\). For its remaining derivative, the ordered sum and \(\sum_I\Gamma^I\Gamma^{IJ}=8\Gamma^J\) give

\[
\begin{aligned}
\frac1{16}\sum_\alpha\{K_\alpha,W_{L,\alpha}\}
&=-\frac i2
\sum_{\substack{a,c\in\mathfrak h_{\rm s},\ b\in\mathfrak h_{\rm f}\\J,\beta,\gamma}}
f^{bac}Z_J^c\Gamma^J_{\beta\gamma}\psi_\beta^a\psi_\gamma^b\\
&=\frac12F_{\rm mix}(Z).
\end{aligned}
\tag{29}
\]

For the last equality, total antisymmetry gives \(f^{bac}=-f^{abc}\), while the complete mixed Yukawa term is
\(F_{\rm mix}(Z)=i\sum_{a,c\in\mathfrak h_{\rm s},\ b\in\mathfrak h_{\rm f},J,\beta,\gamma}f^{abc}Z_J^c\Gamma^J_{\beta\gamma}\psi_\beta^a\psi_\gamma^b\).
Both mixed fermion-color orientations contribute to this coefficient; the derivative of \(L\) supplies only the slow-derivative orientation. This is the source of the factor \(1/2\).

The kinetic and multiplication squares have their unchanged gamma-trace contractions. Thus the exact full-core identity is

\[
\boxed{
H_{\rm cut}:=\frac1{16}\sum_\alpha Q_{{\rm cut},\alpha}^2
=T+\frac N2\|B-L\|_{\wedge,\rm HS}^2
+F(X)-\frac12F_{\rm mix}(S)\ge0.}
\tag{30}
\]

Here \(\|A\|_{\wedge,\rm HS}^2=\sum_{I<J}\|A_{IJ}\|_{\rm HS}^2\). Applying the vector Cauchy inequality to \(Q=Q_{\rm cut}+W_L\), and using \(16^{-1}\sum_\alpha W_{L,\alpha}^2=N\|L\|_{\wedge,\rm HS}^2/2\), proves for \(0<\theta<1\)

\[
\boxed{
H\ge(1-\theta)H_{\rm cut}
-\left(\theta^{-1}-1\right)\frac N2\|L\|_{\wedge,\rm HS}^2.}
\tag{31}
\]

The same inequality holds after adding the original nonnegative mass to both \(H\) and \(H_{\rm cut}\), since the unretained fraction of the mass is nonnegative. Equations (30)–(31) retain all coordinates and fermions and do not separately discard the signed mixed Yukawa term. They require fixed projections and initially hold on the full compact smooth core, without imposing a reduced graph Gauss algebra. The pointwise leakage term in (31) becomes a constant only after a specified amplitude cap; moving projections and physical localization still require their own analysis.
