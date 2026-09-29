# Normal cloud geometry

This note bounds the complete geometric kinetic cost of a compactly supported Gaussian trial state around a fixed orbit of commuting block centers. The constants in the principal estimate do not depend on the number or rank of the blocks. In particular, the proof retains the normal Jacobian, the normal connection, the fermion angular derivative, and the derivative of the compact-support cutoff.

The complete [entry](../ENTRY.md) and [problem](../input/problem.md) were read. The exact physical tube isometry and its global injectivity are inputs from [fixed orbit tube](fixed-orbit-tube.md). The generic Euclidean normal-bundle metric calculation in [normal tube metric review](normal-tube-metric-review.md) supplies the exact horizontal metric and Jacobian-conjugated form used below; that calculation applies to this fixed orbit as well. The complete estimate passed an [independent review](macrocloud-review.md). The present estimate is an upper bound for the energy of a trial state; it is not an operator lower bound or a thermal trace estimate.

## Setting

Let \(n_1+\cdots+n_K=N\), let \(f_i=n_i/N\), and put \(f_* =\max_i f_i\). Fix distinct centers \(c_i\in\mathbb R^p\), where \(p=9\), with weighted mean zero. Write

\[
C_I=\bigoplus_i c_i^I1_{n_i},\qquad
r_{ij}=|c_i-c_j|,\qquad
\rho=\min_{i\ne j}r_{ij},
\]
\[
\mathsf A=\max_i\sum_{j\ne i}\frac{f_j}{r_{ij}},\qquad
\mathsf B=\max_i\sum_{j\ne i}\frac{f_j}{r_{ij}^2}.
\tag{1}
\]

The compact orbit is \(\mathcal O=SU(N)/S(\prod_iU(n_i))\). Its tangent space at \(C\) consists of \([K,C]\), with \(K\) anti-Hermitian and off block diagonal. Its normal space \(\mathcal N\) is characterized by \(\sum_I[C_I,Y_I]=0\). This normal space includes all block-diagonal traceless tuples and the eight spatial directions perpendicular to each cross-block gap.

For every Hilbert–Schmidt unit real cross-root generator \(t\), joining blocks \(i,j\), the orbit vector \([t,C]/r_{ij}\) is a unit tangent. Let \(P_{\mathcal N}\) denote orthogonal projection onto the normal space and put
\[
\mathcal C_t=P_{\mathcal N}\operatorname{ad}_tP_{\mathcal N}.
\tag{2}
\]
This is a skew operator on the real normal space. Give all block-diagonal normal coordinates, including relative centers, the common Gaussian frequency \(w>0\). Give each cross-block normal coordinate frequency \(r_{ij}\). The resulting positive operator is \(W\), and
\[
\phi_W(Y)=\det(NW/\pi)^{1/4}
\exp[-N\langle Y,WY\rangle/2],\qquad
\mathbb E(Y\otimes Y)=(2NW)^{-1}.
\tag{3}
\]
Throughout assume \(\rho\ge w\).

Let \(\chi\) be a fixed pure Gaussian fermion vector invariant under the stabilizer \(S(\prod_iU(n_i))\). The intended choice is the internal and relative fermion vacuum together with the filled cross-block ground sea for \(\Gamma\cdot(c_i-c_j)\). Only purity and stabilizer invariance enter the geometric estimate.

## Curvature

For unit orbit vectors \(v_t=[t,C]/r_t\), the second fundamental form obeys
\[
\mathrm{II}(v_t,v_s)=P_{\mathcal N}[t/r_t,v_s].
\tag{4}
\]
The right side is symmetric: the difference of the two orders is \([[t/r_t,s/r_s],C]\), which is tangent. The weighted color identity gives, for every spatial tuple \(Z\),
\[
\sum_{t\text{ cross}}r_t^{-2}\|[t,Z]\|^2
\le4N\mathsf B\|Z\|^2.
\tag{5}
\]
Indeed, each color index in block \(i\) has weighted degree \(\sum_{j\ne i}n_j/r_{ij}^2\le N\mathsf B\). On off-diagonal color entries the weighted commutator Casimir is the sum of the two degrees; on diagonal entries it is twice the weighted graph Laplacian, whose norm is at most twice the largest degree.

Let \(S_Z\) be the shape operator and \(q=\dim\mathcal O=N^2-\sum_i n_i^2\le N^2\). Summing (4) and using (5) gives
\[
\|\mathrm{II}\|^2\le4N^3\mathsf B,
\qquad
\|S_Z\|_{\mathrm{HS}}^2\le4N\mathsf B\|Z\|^2.
\tag{6}
\]
Unlike the complete commuting manifold, this fixed orbit is not minimal. Its unaveraged mean curvature is block scalar:
\[
\mathcal H_i=2\sum_{j\ne i}
n_j\frac{c_j-c_i}{r_{ij}^2}\,1_{n_i},\qquad
\|\mathcal H\|^2\le4N^3\mathsf A^2.
\tag{7}
\]
Each of the two real root generators contributes the diagonal acceleration \((c_j-c_i)(E_{aa}-E_{bb})/r_{ij}^2\), which proves the displayed formula without a multiplicity convention ambiguity.

Write \(a(Y)=\max_I\|Y_I\|_{\mathrm{op}}\). The commutator pairing and \(\rho\|K\|_{\mathrm{HS}}\le\|[K,C]\|\) yield
\[
\|S_Y\|_{\mathrm{op}}\le2\sqrt p\,a(Y)/\rho=6a(Y)/\rho.
\tag{8}
\]

## Jacobian

On the tube \(a(Y)<\rho/64\), set \(A_Y=1-S_Y\), \(J(Y)=\det A_Y\), and \(\ell=\log J\). Use the convenient uniform bound \(\kappa=1/8\) for \(\|S_Y\|_{\mathrm{op}}\); (8) is slightly stronger. If \(LZ=S_Z\), then
\[
G:=\nabla_Y\ell=-L^*A_Y^{-1}
=-\mathcal H-L^*(A_Y^{-1}-1).
\]
For the estimate it is simpler to apply (6) directly to \(A_Y^{-1}\), using \(\sqrt q\le N\), rather than split off the mean curvature. This gives
\[
|G|\le\frac{2N^{3/2}\sqrt{\mathsf B}}{1-\kappa},\qquad
|G|^2\le\frac{256}{49}N^3\mathsf B.
\tag{9}
\]
The exact scalar from flattening the normal Jacobian is
\[
V_J=\frac{\Delta_Y\ell}{4N}+\frac{|G|^2}{8N}.
\]
Since \(S_Y\) is linear in \(Y\), each second derivative is
\(\partial_Z^2\ell=-\operatorname{Tr}(A_Y^{-1}S_ZA_Y^{-1}S_Z)\le0\). Consequently,
\[
V_J\le\frac{32}{49}N^2\mathsf B.
\tag{10}
\]

The horizontal derivative includes normal parallel transport. Equivariance along the orbit gives
\[
H_{[K,C]}\ell=-\langle G,[K,Y]\rangle.
\]
Parseval in the anti-Hermitian color generators and the operator-norm commutator estimate give
\[
|\nabla^h\ell|^2
\le\frac{4pa(Y)^2}{\rho^2}|G|^2
\le\frac9{1024}|G|^2.
\tag{11}
\]
This is the complete horizontal derivative, not a derivative with \(Y\) incorrectly held parallel in the ambient frame.

The exact flattened horizontal form has \(A_Y^{-2}\) as its metric and derivative \(D^h u-\tfrac12u\nabla^h\ell\). Therefore
\[
q_{\mathrm{hor}}^J[u]
\le\frac{2}{(1-\kappa)^2}\frac1{2N}\|D^h u\|^2
+\frac1{4N(1-\kappa)^2}\int|\nabla^h\ell|^2|u|^2.
\tag{12}
\]
The first factor is at most \(128/49<3\). By (9)–(11), the second term is at most
\[
\frac{N^2\mathsf B}{64}\|u\|^2.
\tag{13}
\]

## Gaussian angular derivative

For a real skew operator \(\mathcal C\), the Gaussian derivative \(\mathcal L_{\mathcal C}\phi_W=d\phi_W(\mathcal C Y)\) has mean zero and exact squared norm
\[
\|\mathcal L_{\mathcal C}\phi_W\|^2
=\frac18\operatorname{Tr}
W^{-1}[\mathcal C,W]W^{-1}[\mathcal C,W].
\tag{14}
\]
This is the centered quadratic-form variance with covariance \((2NW)^{-1}\). Both \(\mathcal C\) and the frequency operator act on the actual normal space.

Let \(\mathcal S\) be the sum of the trace on the right of (14), weighted by \(r_t^{-2}\), over all real cross-root generators \(t\). In a \(W\)-eigenbasis, each summand has coefficient
\((\omega_x-\omega_y)^2/(\omega_x\omega_y r_t^2)\) multiplying the squared matrix element of \(\mathcal C_t\).

For a fixed generator joining blocks \(i,j\), the block-diagonal to cross-block Frobenius sum is exactly \((p-1)(n_i+n_j)\). The color factor is the restricted block Casimir \(n_i+n_j\); normal projection removes one of the \(p\) spatial directions. Count both argument orders, then both real generators for each of the \(n_in_j\) roots. Since \((r_{ij}-w)^2/r_{ij}^2\le1\),
\[
\mathcal S_{\mathrm{int,cross}}
\le4(p-1)\sum_{i<j}
\frac{n_in_j(n_i+n_j)}{w r_{ij}}
\le4(p-1)f_*N^3\mathsf A/w.
\tag{15}
\]

For cross-block to cross-block terms, a nonzero entry uses three different blocks. The Euclidean triangle inequality gives
\(|r_{ik}-r_{jk}|\le r_{ij}\). For a fixed real generator \(t\) and each third color index, summing the real generators of the two possible input-root families gives at most \(2\operatorname{Tr}(P_{ik}P_{jk})\le2(p-1)\). Summing the two real choices of \(t\) supplies the further factor two in the following bound:
\[
\begin{aligned}
\mathcal S_{\mathrm{cross,cross}}
&\le4(p-1)\sum_{i<j}\sum_{k\ne i,j}
\frac{n_in_jn_k}{r_{ik}r_{jk}}\\
&\le2(p-1)\sum_k n_k
\left(\sum_{i\ne k}\frac{n_i}{r_{ik}}\right)^2
\le2(p-1)N^3\mathsf A^2.
\end{aligned}
\tag{16}
\]
There is no largest-gap factor and no discarded normal projection. Equations (14)–(16), with \(p=9\), prove
\[
\frac1{2N}\sum_t r_t^{-2}
\|\mathcal L_{\mathcal C_t}\phi_W\|^2
\le N^2(\mathsf A^2+2f_*\mathsf A/w).
\tag{17}
\]

## Fermion angular derivative

For a Hilbert–Schmidt unit anti-Hermitian color generator \(t\), let \(Q_F(t)\) be its Hermitian fermion gauge generator. With Majoranas \(c=\sqrt2\psi\), it has the form \(i c^{\mathsf T}Rc/4\), where \(R=1_{16}\otimes\operatorname{ad}_t\), up to the immaterial common sign. The adjoint Casimir gives \(\|R\|_{\mathrm{HS}}^2=32N\).

For a pure Gaussian fermion vector, Wick's identity gives variance at most \(\|R\|_{\mathrm{HS}}^2/4\). Stabilizer invariance implies \(\langle Q_F(t)\rangle=0\) for cross-block \(t\). Hence
\[
\|Q_F(t)\chi\|^2\le8N,\qquad
\frac1{2N}\sum_t r_t^{-2}\|Q_F(t)\chi\|^2
\le4N^2\mathsf B.
\tag{18}
\]
The boson–fermion cross term vanishes because the Gaussian boson derivative has zero mean, and also because the fermion mean is zero. The complete uncut bare horizontal kinetic energy is therefore bounded by
\[
N^2(\mathsf A^2+2f_*\mathsf A/w+4\mathsf B).
\tag{19}
\]

## Compact support

Choose a stabilizer-invariant Lipschitz cutoff \(\eta(Y)\) equal to one for \(a(Y)\le\rho/128\), zero for \(a(Y)\ge\rho/64\), with \(0\le\eta\le1\) and \(\|\nabla\eta\|\le256/\rho\). The cutoff is subsequently approximated in the compact form core. Use the globally injective tube \(a(Y)<\rho/32\) as the coordinate chart; the cutoff support lies strictly inside this chart. The physical state is the actual tube lift of
\[
u(Y)=\frac{\eta(Y)\phi_W(Y)\chi}{\|\eta\phi_W\|},
\qquad
\Psi(g(C+Y)g^{-1})
=\operatorname{vol}(\mathcal O)^{-1/2}
J(Y)^{-1/2}U_F(g)u(Y).
\tag{20}
\]
The stabilizer invariance makes this well defined, and the tube isometry makes it normalized and gauge singlet. The support is compact because the orbit is compact and \(a(Y)\le\rho/64\) implies \(\|Y\|^2\le9N\rho^2/64^2\).

A sharp Gaussian variance-profile theorem is unnecessary. Since \(W\ge w1\), every quadratic form \(v^*Y_Iv\), with \(|v|=1\), has variance at most \(1/(2Nw)\). A \(1/4\)-net of the complex unit sphere of cardinality at most \(9^{2N}\), followed by the union bound over the nine matrices, gives
\[
\mathbb P\{a(Y)\ge s\}
\le18\exp\left[N\left(2\log9-ws^2/4\right)\right].
\tag{21}
\]
If \(w\rho^2\ge2^{20}\), the cutoff region \(a(Y)\ge\rho/128\) consequently has probability at most \(18e^{-cN}\) for a positive universal \(c\).

All flat kinetic and Hamiltonian potential changes due to this cutoff, including normalization, are \(o(N^2)\) at fixed block number, frequencies, and centers. To see this directly, the Gaussian derivatives and BFSS coefficients are polynomials in \(Y\), with coefficients growing at most polynomially in \(N\). Their Gaussian moments grow at most polynomially in \(N\). Cauchy–Schwarz with (21) controls the deleted tail, while the normal derivative of \(\eta\) is bounded by \(256/\rho\).

The angular cutoff derivative is also retained. In the equivariant frame,
\[
\sum_t|H_{v_t}\eta|^2
\le\frac{256^2}{\rho^2}
\sum_t r_t^{-2}\|P_{\mathcal N}[t,Y]\|^2
\le\frac{4\cdot256^2N\mathsf B}{\rho^2}\|Y\|^2
\tag{22}
\]
on the same exponentially small tail. Gaussian moments and Cauchy–Schwarz again make its squared term and its cross term with the uncut derivative \(o(N^2)\) after the kinetic prefactor. The bounded \(A_Y^{-2}\) metric does not change this conclusion. The Jacobian terms are already bounded pointwise on the complete cutoff support by (10)–(13).

## Complete estimate

Let \(E_{\mathrm{flat}}\) denote the energy expectation using the complete uncut normal kinetic energy and all multiplication terms of \(H_{N,m}\), namely the quartic boson potential, the Yukawa fermion operator, and the positive scalar regulator \(Nm^2|C+Y|^2/2\), evaluated in the state \(\phi_W\chi\). No expansion of that potential is used in this definition. Combining (10), (12)–(13), and (19)–(22) proves
\[
\boxed{
\langle\Psi,H_{N,m}\Psi\rangle
\le E_{\mathrm{flat}}
+N^2\left(3\mathsf A^2+6f_*\mathsf A/w+13\mathsf B\right)
+o(N^2).}
\tag{23}
\]
The remainder is for the full sequence \(N\to\infty\) with the macrocenter data and number of blocks fixed; block-rank fractions may converge along this sequence. The displayed coefficients are uniform in those macrocenter data and block number under the stated gap and cutoff assumptions. No uniform assertion for simultaneous \(K,N\to\infty\) is made or needed.

For the intended integer grid \(K=M^9\), centers \(c_i=M^5(i-\text{mean})\) with \(i\in\{1,\ldots,M\}^9\), and \(w=2M^{-3}\), one has \(\rho=M^5\) and \(w\rho^2=2M^7\). Thus the compact-support condition holds for every \(M\ge7\). Nine-dimensional shell counting gives \(\mathsf A=O(M^{-6})\) and \(\mathsf B=O(M^{-12})\) for asymptotically equal fractions. Also \(f_*/w\to M^{-6}/2\). Every displayed geometric correction in (23), divided by \(N^2\), is consequently \(O(M^{-12})\).

The complete proof through (23), together with the global tube input, passed separate independent audits by the curvature-count and block-gauge collaborators. The finite-matrix check [check-normal-cloud-geometry.py](check-normal-cloud-geometry.py) constructs the actual normal projector for eight noncollinear configurations with block ranks \((1,1,1)\), \((2,1,1)\), \((1,2,2)\), and \((1,1,1,1)\). It verifies normal/tangent orthogonality, symmetry and bounds for the second fundamental form, the exact mean curvature, the internal-to-cross projection factor \(p-1\), and the full angular trace inequality. All checks pass; the largest error in the exact internal projection identity is \(2.14\times10^{-14}\). These finite checks supplement the proof and do not prove its all-rank or cutoff assertions.

The remaining input to a complete vacuum construction is the independently computed flat normal expectation, together with the cited global tube isometry. This note alone makes no assertion about any thermal limit.
