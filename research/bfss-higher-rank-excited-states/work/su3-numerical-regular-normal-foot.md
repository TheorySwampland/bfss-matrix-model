# SU(3) numerical regular normal foot

Date: 2026-10-22. Batch: 078. This note proves a global uniqueness radius for the true normal bundle of the regular commuting stratum, quantitative recovery of the regular nearest foot from an approximate commuting tuple, and explicit first and second derivatives of that foot. The proof is intrinsic to matrix tuples and includes comparison with singular and distant commuting tuples. No flag patch, global eigenvalue labeling, or finite chart count is required.

The research [entry](../ENTRY.md) was read in full. All bounds below are derived here from the commutation equations and the trace metric. No previous calculation is rerun, and no Batch 077 result is modified. The result is a geometric component of a numerical cover; it does not by itself construct that cover or assemble its current.

## Ambient space and normal fiber

Let \(V=\mathfrak{su}(3)^9\), realized as nine traceless Hermitian matrices, with
\[
|X|^2=\sum_i\operatorname{tr}(X_i^2),\qquad
[U,V]_{\mathbb R}=(UV-VU)/i.
\]
The elementary trace-norm inequality is
\[
\|[U,V]_{\mathbb R}\|\le\sqrt2\,|U|\,|V|.
\tag{1}
\]
Let \(\mathcal C\subset V\) be the full closed commuting variety and \(\mathcal M\subset\mathcal C\) its regular stratum. For a commuting tuple, write its joint eigenvalues as \(a^1,a^2,a^3\in\mathbb R^9\), with \(\sum_\alpha a^\alpha=0\), and define
\[
m_A=\min_{\alpha<\beta}|a^\alpha-a^\beta|.
\tag{2}
\]
This definition is independent of simultaneous diagonalization and labeling. The regular stratum is exactly \(m_A>0\).

Locally, simultaneous conjugation of a labeled diagonal tuple parametrizes \(\mathcal M\) by eighteen diagonal coordinates and six orbit coordinates. The derivative is injective when \(m_A>0\). Local diagonalization can also be obtained from any spatial linear combination with distinct eigenvalues. Thus \(\mathcal M\) is a smooth embedded manifold of dimension twenty-four. This qualitative description is used only to identify its tangent space; the quantitative bounds below do not differentiate a chosen spectral flag.

Define
\[
\mathcal F(X)_{ij}=[X_i,X_j]_{\mathbb R}\quad(i<j),
\qquad
J_A=D\mathcal F(A).
\]
At a diagonal \(A\),
\[
(J_Av)_{ij}=[A_i,v_j]_{\mathbb R}-[A_j,v_i]_{\mathbb R}.
\tag{3}
\]
Its kernel is \(T_A\mathcal M\): the Cartan variations and the six orbit tangents. The normal space \(N_A\mathcal M\) has real dimension forty-eight. In each real two-dimensional root color plane, normality is the usual spatial perpendicularity to \(\lambda_{\alpha\beta}=a^\alpha-a^\beta\). The wedge identity gives
\[
\|J_A n\|^2
=\sum_{\alpha<\beta}|\lambda_{\alpha\beta}|^2|n_{\alpha\beta}|^2
\ge m_A^2|n|^2,\qquad n\in N_A\mathcal M.
\tag{4}
\]
Consequently \(J_A\) has constant rank forty-eight along \(\mathcal M\),
\[
J_A^\dagger J_A=P_{N_A},\qquad
\|J_A^\dagger\|\le m_A^{-1}.
\tag{5}
\]
Here \(\dagger\) denotes the Moore--Penrose inverse, with the displayed Euclidean metrics.

## Global chord bound

For every \(D\in V\), equation (1) gives
\[
\|\mathcal F(D)\|^2
\le2\sum_{i<j}|D_i|^2|D_j|^2
\le |D|^4.
\tag{6}
\]
Now fix \(A\in\mathcal M\) and take any \(B\in\mathcal C\), without a proximity or regularity assumption on \(B\). With \(D=B-A\), exact commutativity gives
\[
J_AD=-\mathcal F(D).
\]
Since \(J_A\) annihilates \(T_A\mathcal M\), equations (4)--(6) prove
\[
\boxed{\displaystyle
|P_{N_A}(B-A)|\le\frac{|B-A|^2}{m_A}
\qquad(B\in\mathcal C).}
\tag{7}
\]
In particular, this estimate also applies to singular or distant commuting tuples.

Let \(X=A+n\), with \(n\in N_A\mathcal M\). Expanding the distance to any \(B\in\mathcal C\) and using (7) gives
\[
\boxed{\displaystyle
|X-B|^2
\ge |n|^2+
\left(1-\frac{2|n|}{m_A}\right)|B-A|^2.}
\tag{8}
\]
Thus every normal vector with
\[
|n|<m_A/2
\tag{9}
\]
has \(A\) as its unique global nearest commuting tuple. This proves global self-overlap uniqueness of the variable-radius true-normal tube. There is no assumption that a competing foot already lies in the same coordinate patch.

## Gap stability and approximate foot

There is a global joint-eigenvalue matching bound. Diagonalize commuting \(A\) and \(B\) by orthonormal joint bases \((u_\alpha)\) and \((v_\beta)\), and put
\[
p_{\alpha\beta}=|\langle u_\alpha,v_\beta\rangle|^2.
\]
The matrix \(p\) is doubly stochastic, and direct expansion of the trace norm gives
\[
|A-B|^2
=\sum_{\alpha,\beta}p_{\alpha\beta}|a^\alpha-b^\beta|^2.
\tag{10}
\]
A doubly stochastic matrix is a convex combination of permutation matrices: this follows by successively subtracting a positive multiple of a permutation supported on its positive entries and repeating on the remaining doubly stochastic matrix. Applying this decomposition to (10), at least one permutation \(\sigma\) satisfies
\[
\sum_\alpha|a^\alpha-b^{\sigma(\alpha)}|^2\le|A-B|^2.
\]
For each pair of indices, the corresponding root difference therefore changes by at most \(\sqrt2|A-B|\). In particular,
\[
\boxed{\displaystyle
|m_A-m_B|\le\sqrt2\,|A-B|\le2|A-B|
\qquad(A,B\in\mathcal C).}
\tag{11}
\]
Degenerate joint eigenvalues are allowed in this argument.

Suppose a known regular commuting tuple \(A_0\) satisfies
\[
|X-A_0|\le\eta,\qquad m_0=m_{A_0}>0.
\tag{12}
\]
The distance to \(\mathcal C\) is attained because \(\mathcal C\) is closed and the relevant distance sublevel is bounded. Any nearest point \(A\) satisfies
\[
|X-A|\le\eta,\qquad |A-A_0|\le2\eta,\qquad
m_A\ge m_0-2\sqrt2\,\eta.
\tag{13}
\]
The sufficient numerical hypothesis
\[
m_0\ge12\eta
\tag{14}
\]
implies \(m_A\ge3m_0/4>0\) and \(|X-A|\le m_A/8\). Since \(A\) is regular, the first variation of distance gives \(X-A\in N_A\mathcal M\). Equation (8) then proves that this nearest point is unique.

For the fixed approximation width used in the cover calculation, a convenient specialization is
\[
\boxed{\displaystyle
|X-A_0|\le7/32,\quad m_0\ge4
\ \Longrightarrow\
\begin{cases}
A=\pi(X)\text{ is the unique global nearest commuting tuple},\\
|X-A|\le7/32,\\
m_A\ge m_0-7/8\ge3m_0/4,\\
|X-A|<m_A/8.
\end{cases}}
\tag{15}
\]
The weaker subtraction \(7/8\) uses the last inequality in (11). Its numerical margin is sufficient; no optimization is needed.

## Curvature and foot derivative

Let \(H=D^2\mathcal F\), a constant symmetric bilinear map. Equation (6), or direct polarization, gives
\[
\|H(u,v)\|\le2|u|\,|v|,\qquad
\|D_uJ_A\|\le2|u|.
\tag{16}
\]
Differentiating \(\mathcal F=0\) twice along \(\mathcal M\), then using the normal inverse in (5), gives its second fundamental form:
\[
\mathrm{II}_A(u,v)=-J_A^\dagger H(u,v),\qquad
\|\mathrm{II}_A(u,v)\|\le\frac{2}{m_A}|u|\,|v|.
\tag{17}
\]

For completeness, differentiating the Moore--Penrose identities along the constant-rank stratum gives
\[
\begin{aligned}
D J^\dagger={}&-J^\dagger(DJ)J^\dagger\\
&+J^\dagger J^{\dagger *}(DJ)^*(I-JJ^\dagger)\\
&+(I-J^\dagger J)(DJ)^*J^{\dagger *}J^\dagger .
\end{aligned}
\]
Each of the three terms is bounded by \(\|J^\dagger\|^2\|DJ\|\). Thus
\[
\|D_wJ^\dagger\|\le6|w|/m_A^2.
\tag{18}
\]
Take tangent fields \(u,v\) intrinsically parallel along \(w\). Their ambient derivatives are \(\mathrm{II}(w,u)\) and \(\mathrm{II}(w,v)\). Differentiating (17) and projecting normally gives
\[
\boxed{\displaystyle
\|\nabla_w\mathrm{II}(u,v)\|
\le\frac{20}{m_A^2}|w|\,|u|\,|v|.}
\tag{19}
\]
The two contributions are \(12/m_A^2\) from (18) and \(8/m_A^2\) from differentiating the two tangent arguments.

At \(X=A+n\), define the shape operator by
\[
\langle S_nu,v\rangle=\langle n,\mathrm{II}(u,v)\rangle,\qquad
R_n=(I-S_n)^{-1}.
\]
Equation (17) implies \(\|S_n\|\le2|n|/m_A\). Hence the normal-bundle map \((A,n)\mapsto A+n\) has invertible differential throughout (9). Local inversion proves smoothness, and the global uniqueness from (8) identifies these local inverses with one globally defined smooth foot map \(\pi\) on the image of that tube.

On the smaller tube
\[
|n|\le m_A/8,
\tag{20}
\]
one has
\[
D\pi=R_nP_{T_A},\qquad \|R_n\|\le4/3.
\tag{21}
\]
To bound the second derivative, set \(u_h=D\pi[h]\). Differentiating (21) with the tangent and normal connections yields
\[
\begin{aligned}
D^2\pi[h,k]
={}&\mathrm{II}(u_h,u_k)\\
&+R_n\bigl(
S_{P_Nk}u_h+S_{P_Nh}u_k
+(\nabla S)_n[u_h]u_k
\bigr).
\end{aligned}
\tag{22}
\]
Here the last term is the contraction of \(\nabla\mathrm{II}\) with the fixed normal argument \(n\). Equations (17), (19), and (21) give
\[
\|D^2\pi\|
\le\frac{6(4/3)^2}{m_A}
+\frac{20|n|(4/3)^3}{m_A^2}
\le\frac{448}{27m_A}<\frac{32}{m_A}.
\]
The following rounded constants are therefore available on (20):
\[
\boxed{\displaystyle
\|D\pi\|\le4/3<2,\qquad
\|D^2\pi\|\le32/m_A\le64/m_A.}
\tag{23}
\]
These are ambient Euclidean derivatives of the actual matrix-valued nearest foot, not derivatives of its coordinates in a gauge patch.

## Distance and radial identity

The commuting variety is a cone. Its radial direction \(A\) belongs to \(T_A\mathcal M\), so \(\langle A,n\rangle=0\). Put
\[
\rho=|X|,\qquad a=|\pi(X)|,\qquad d(X)=\operatorname{dist}(X,\mathcal C)=|n|.
\]
Then
\[
\boxed{\displaystyle
\rho^2=a^2+d(X)^2.}
\tag{24}
\]
The foot map is homogeneous, \(\pi(tX)=t\pi(X)\) for \(t>0\), wherever the normal-tube condition holds.

The squared distance is smooth even at \(n=0\), with
\[
\boxed{\displaystyle
\nabla d^2=2n,\qquad D^2d^2=2(I-D\pi).}
\tag{25}
\]
On (20), \(D\pi\) is self-adjoint, with eigenvalues in \([4/5,4/3]\) on the tangent space and zero on the normal space. Consequently
\[
\|D(X-\pi X)\|=1,\qquad \|D^2d^2\|=2.
\tag{26}
\]

The cone identity also gives \(\mathrm{II}(A,v)=0\), hence \(S_nA=0\). Therefore
\[
\boxed{\displaystyle
\nabla a=A/a,\qquad |\nabla a|=1,\qquad
\|D^2a\|\le\frac4{3a}.}
\tag{27}
\]
No absolute value of the normal vector is differentiated at its zero set in (25)--(27).

For \(\rho\ge1\) and \(d\le7/32\), (24) implies the convenient radial comparison
\[
\frac{31}{32}\rho\le a\le\rho.
\tag{28}
\]
For the larger fixed fast tube \(d<3/4\), one may instead use
\[
\rho\ge2\quad\Longrightarrow\quad
\frac9{10}\rho<a\le\rho.
\tag{29}
\]
Both comparisons concern the homogeneous radius \(|X|\).

## Numerical interface for the cover

The preceding theorem is independent of a pinching construction. If a separate pinching step produces
\[
|X-A_0|\le7/32,\qquad m_{A_0}\ge\epsilon\rho/32,\qquad
\epsilon=1/4096,
\]
then the explicit onset
\[
\rho\ge2^{19}
\tag{30}
\]
makes \(m_{A_0}\ge4\), so (15) and (23)--(28) apply. In particular,
\[
m_{\pi(X)}\ge3\epsilon\rho/128,\qquad
\|D^2\pi(X)\|\le\frac{2^{13}}{3\epsilon\rho}
<\frac{2^{12}}{\epsilon\rho}.
\tag{31}
\]
The first fraction in (31) uses the convenient \(64/m\) version of (23).

For an already constructed true-normal point \(X=A+n\), the whole active fixed tube
\[
|n|<3/4,\qquad m_A\ge8
\tag{32}
\]
lies in (20). Thus the same derivative and distance bounds hold across that entire active tube. For example, the independent base-gap condition
\[
m_A\ge\epsilon |A|/\sqrt8,\qquad |A|\ge2^{17}
\]
implies (32). These are local numerical onsets only; the larger onset chosen in an assembled argument may be retained.

The foot \(\pi(X)\) is a unique ambient commuting tuple. A simultaneous diagonal representative is consequently unique only up to the usual Weyl permutation and torus gauge freedom. All estimates are intrinsic and require no choice among those representatives. The construction proves the regular true-normal part of a global cover, while the binary normal foot, the partition weights, the potential gate, and the summed current budget remain separate components.
