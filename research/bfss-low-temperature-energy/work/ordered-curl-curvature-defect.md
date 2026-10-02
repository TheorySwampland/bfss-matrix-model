# Ordered curl curvature defect

For an arbitrary ordered two-block background, the axial linear-curl oscillator covers the negative fast fermion minimum up to an explicit background-curvature trace norm. The proof first establishes an exact supersquare on all nine flat cross coordinates, then compares its curl matrix with the eight-coordinate oblique oscillator. The resulting scalar allowance after a fractional internal-quartic loss has extensive rank scaling. That fractional quartic loss is not a loss of a complete child Hamiltonian.

The [entry](../ENTRY.md) and [problem](../input/problem.md) fix the normalization. The [operator audit](operator-audit.md#positivity) supplies the full-space supercharge convention; its restricted calculation is repeated below. The [ordered oblique kinetic form](ordered-oblique-block-kinetic.md) supplies the exact frozen metric. The [ordered scalar block energy](ordered-scalar-block-energy.md) distinguishes the positive linear-curl potential from the complete quadratic Hessian. The zero-defect [central-gap](central-gap-curl-heat.md) and [commuting-transverse](noncentral-commuting-curl-heat.md) theorems cover separate special classes.

## Background and color

Fix \(N=p+q\), with \(p,q\ge1\). Let \(\mathfrak k\) be the real block-diagonal traceless Hermitian color space and \(\mathfrak m\) its cross-block orthogonal complement. Choose an orthonormal Hermitian basis with

\[
\operatorname{Tr}(t^at^b)=\delta_{ab},\qquad
[t^a,t^b]=if^{abc}t^c,
\qquad \dim_{\mathbb R}\mathfrak m=2h,\quad h=pq.
\tag{1}
\]

The structure constants are real and totally antisymmetric. Under the Hermitian bracket \(-i[\cdot,\cdot]\), the decomposition satisfies \([\mathfrak k,\mathfrak m]\subset\mathfrak m\) and \([\mathfrak m,\mathfrak m]\subset\mathfrak k\). The space \(\mathfrak m\) itself is not a Lie subalgebra.

Fix nine background matrices \(B_I=B_I^+\oplus B_I^-\in\mathfrak k\). On \(\mathcal H=\operatorname{Hom}(\mathbb C^q,\mathbb C^p)\), define

\[
D_I Z=B_I^+Z-ZB_I^-,\qquad
e=D_1\ge rI>0,\qquad S=\sum_{I=1}^9D_I^2.
\tag{2}
\]

Each \(D_I\) is Hermitian in the complex Hilbert--Schmidt inner product. No pairwise commutation, internal amplitude, or small-curvature hypothesis is imposed. The ordered condition in (2) is needed for the axial comparison; the nine-coordinate supersquare below does not need it.

## Nine-coordinate supersquare

In this section let \(Y\) range over all of \(\mathfrak m^9\), including \(Y_1\). Let \(P_{Y_I}^a=-i\partial_{Y_I^a}\). For \(a\in\mathfrak m\), define the real linear commutator coefficients

\[
\begin{aligned}
\mathcal L_{IJ}^a
&=-i\operatorname{Tr}\bigl(t^a([B_I,Y_J]-[B_J,Y_I])\bigr)\\
&=\sum_{b\in\mathfrak k,\,c\in\mathfrak m}
f^{abc}(B_I^bY_J^c-B_J^bY_I^c),\qquad I<J.
\end{aligned}
\tag{3}
\]

Let \(\psi_\beta^a\), \(a\in\mathfrak m\), be the complete fast Majorana generators, with \(\{\psi_\beta^a,\psi_\gamma^b\}=\delta_{ab}\delta_{\beta\gamma}\). There are \(32h\) real generators, acting on the fast Fock space of dimension \(2^{16h}\). Write \(\Gamma^{IJ}=\tfrac12[\Gamma^I,\Gamma^J]\), and set

\[
\begin{aligned}
K_\alpha&=\frac1{\sqrt N}
\sum_{I,a\in\mathfrak m,\beta}
\Gamma^I_{\alpha\beta}\psi_\beta^aP_{Y_I}^a,\\
W_\alpha&=\sqrt N
\sum_{I<J,a\in\mathfrak m,\beta}
\mathcal L_{IJ}^a\Gamma^{IJ}_{\alpha\beta}\psi_\beta^a,
\qquad Q_\alpha^{\rm lin}=K_\alpha+W_\alpha.
\end{aligned}
\tag{4}
\]

These operators are symmetric on the full compact smooth fast core. Define

\[
T_9=\frac1{2N}\sum_{I,a\in\mathfrak m}(P_{Y_I}^a)^2,
\qquad
V_{{\rm lin},9}=\frac N2\sum_{I<J,a\in\mathfrak m}(\mathcal L_{IJ}^a)^2,
\tag{5}
\]
\[
F_{\rm f}(B)=\frac i2
\sum_{a,b\in\mathfrak m,\,c\in\mathfrak k,I,\beta,\gamma}
f^{abc}B_I^c\Gamma^I_{\beta\gamma}\psi_\beta^a\psi_\gamma^b.
\tag{6}
\]

The potential in (5) is the physical unordered-pair normalization. The fermion expression is exactly the cross part of the Yukawa operator at the block background.

The coefficients within each kinetic or potential square commute. Symmetrizing the Majoranas and using the Clifford traces gives

\[
\operatorname{tr}_{16}(\Gamma^I\Gamma^J)=16\delta_{IJ},\qquad
\operatorname{tr}_{16}\bigl((\Gamma^{IJ})^{\mathsf T}\Gamma^{KL}\bigr)
=16(\delta_{IK}\delta_{JL}-\delta_{IL}\delta_{JK}),
\tag{7}
\]
\[
\sum_\alpha K_\alpha^2=16T_9,\qquad
\sum_\alpha W_\alpha^2
=8N\sum_{I<J,a\in\mathfrak m}(\mathcal L_{IJ}^a)^2
=16V_{{\rm lin},9}.
\tag{8}
\]

For the mixed term, the coefficient of a remaining first derivative vanishes because \(\operatorname{tr}_{16}(\Gamma^K\Gamma^{IJ})=0\). The derivative of the linear potential coefficient is

\[
\partial_{Y_K^a}\mathcal L_{IJ}^b
=\sum_{c\in\mathfrak k}
f^{bac}(\delta_{KI}B_J^c-\delta_{KJ}B_I^c),
\qquad a,b\in\mathfrak m.
\tag{9}
\]

Here all nine spatial derivatives are retained. The gamma contraction in the unordered-pair sum has \(\Gamma^I\Gamma^{IJ}=\Gamma^J\) and \(\Gamma^J\Gamma^{IJ}=-\Gamma^I\) for \(I<J\). Each surviving spatial index occurs in eight pairs. Consequently

\[
\begin{aligned}
\sum_\alpha\{K_\alpha,W_\alpha\}
&=-8i\sum_{a,b\in\mathfrak m,c\in\mathfrak k,J,\beta,\gamma}
f^{bac}B_J^c\Gamma^J_{\beta\gamma}\psi_\beta^a\psi_\gamma^b\\
&=16F_{\rm f}(B).
\end{aligned}
\tag{10}
\]

This calculation uses the explicit derivative (9), rather than closure of the fast color space under its bracket. Equations (8) and (10) prove the exact identity

\[
\boxed{\quad
T_9+V_{{\rm lin},9}+F_{\rm f}(B)
=\frac1{16}\sum_{\alpha=1}^{16}(Q_\alpha^{\rm lin})^2\ge0.
\quad}
\tag{11}
\]

No Gauss projection, background commutation, internal derivative, or internal-curvature subtraction enters (11). It is a compact-core form identity and extends to the corresponding semibounded closed quadratic-oscillator form.

## Raw spectral consequence

On \(\mathcal H^9\), define the complete curl

\[
(\mathcal C_9 Z)_{IJ}=D_IZ_J-D_JZ_I\quad(I<J),
\qquad K_9=\mathcal C_9^*\mathcal C_9,
\qquad (K_9)_{IJ}=\delta_{IJ}S-D_JD_I.
\tag{12}
\]

The squared full real cross norm is twice the squared rectangular complex norm. Each complex eigenmode therefore gives two real oscillator modes, and the raw bosonic spectral infimum is

\[
E_9=\operatorname{Tr}_{\mathcal H^9}\sqrt{K_9}
=\|\mathcal C_9\|_1.
\tag{13}
\]

This statement permits zero eigenvalues of \(K_9\). Those directions are free coordinates with spectral infimum zero, approached by broad normalized packets. A normalizable oscillator ground state in every direction is not assumed.

Put \(\mathscr D=\sum_I\Gamma^I\otimes D_I\) on \(\mathbb C^{16}\otimes\mathcal H\). The opposite oriented complex color block has the negative transpose spectrum. The usual Majorana ground-energy formula therefore gives

\[
\epsilon_{\rm f}(B)=-\frac12\operatorname{Tr}|\mathscr D|.
\tag{14}
\]

The factor follows also by applying the full adjoint formula \(-\tfrac14\operatorname{Tr}|\mathscr D_{\rm ad}|\) to the two opposite cross orientations. Bosonic and fermionic factors commute at fixed \(B\). Taking the infimum in (11) thus proves

\[
\boxed{\quad
E_9\ge\frac12\operatorname{Tr}|\mathscr D|.
\quad}
\tag{15}
\]

Equation (15) is a spectral lower bound, not a heat bound for the raw operator; free raw directions can make its heat trace infinite.

## Axial comparison

Return to the axial space \(\mathcal H^8\) with \(Y_1=0\). Let \(D:\mathcal H\to\mathcal H^8\) be the transverse column. Decompose the full curl by its first column:

\[
\mathcal C_9=[b,C],\qquad
(bu)_{1j}=-D_ju,\quad (bu)_{ij}=0\ (i,j\ge2),
\tag{16}
\]
\[
(CY)_{1j}=eY_j,\qquad
(CY)_{ij}=D_iY_j-D_jY_i\quad(2\le i<j\le9).
\tag{17}
\]

The actual positive axial linear-curl matrix is \(K_0=C^*C\), and the exact oblique metric and its zero point are

\[
G=I+De^{-2}D^*,\qquad
\Omega=(G^{1/2}K_0G^{1/2})^{1/2},\qquad
E_{\rm B}=\operatorname{Tr}_{\mathcal H^8}\Omega
=\|[C,CDe^{-1}]\|_1.
\tag{18}
\]

Indeed, the last rectangular matrix times its adjoint is \(CGC^*\), with the same nonzero eigenvalues as \(G^{1/2}C^*CG^{1/2}\). Column permutation and a column sign do not change a trace norm, so \(E_9=\|[C,-b]\|_1\).

Define the curvature column

\[
\mathcal R=CDe^{-1}+b,
\qquad
\mathcal R_{1j}=[e,D_j]e^{-1},\qquad
\mathcal R_{ij}=[D_i,D_j]e^{-1}\quad(2\le i<j\le9),
\tag{19}
\]
\[
\Delta_{\rm curl}(B):=\|\mathcal R\|_1
=\operatorname{Tr}\sqrt{
e^{-1}\left(\sum_{I<J}[D_I,D_J]^*[D_I,D_J]\right)e^{-1}}.
\tag{20}
\]

For example, the \(1j\) entry is \(eD_je^{-1}-D_j=[e,D_j]e^{-1}\), which fixes the sign in (19). The matrices \([C,CDe^{-1}]\) and \([C,-b]\) differ exactly by the final column \([0,\mathcal R]\). The triangle inequality and (15) give the general ordered-gap replacement

\[
\boxed{\quad
E_{\rm B}+\epsilon_{\rm f}
\ge-\Delta_{\rm curl}(B).
\quad}
\tag{21}
\]

This estimate preserves the actual axial metric and all eight transverse modes. It does not assert the generally false ordering \(E_{\rm B}\ge E_9\).

## Physical curvature norm

The column \(\mathcal R\) has domain dimension \(h=pq\). Thus

\[
\Delta_{\rm curl}\le\sqrt h\,\|\mathcal R\|_{\rm HS}
\le\frac{\sqrt h}{r}
\left(\sum_{I<J}\|[D_I,D_J]\|_{\rm HS}^2\right)^{1/2}.
\tag{22}
\]

The Hilbert--Schmidt norms in (22) are norms of operators on the complex rectangular space. To relate them to physical block matrices, put \(F_{IJ}^{\pm}=[B_I^{\pm},B_J^{\pm}]\). The commutator operator is \([D_I,D_J]=L_{F_{IJ}^+}-R_{F_{IJ}^-}\). On \(p\times q\) matrices,

\[
\begin{aligned}
\|L_A-R_B\|_{\rm HS}^2
&=q\|A\|_{\rm HS}^2+p\|B\|_{\rm HS}^2
-2\operatorname{Re}\bigl(\overline{\operatorname{Tr}A}\operatorname{Tr}B\bigr),\\
\sum_{I<J}\|[D_I,D_J]\|_{\rm HS}^2
&=q\sum_{I<J}\|F_{IJ}^+\|_{\rm HS}^2
+p\sum_{I<J}\|F_{IJ}^-\|_{\rm HS}^2.
\end{aligned}
\tag{23}
\]

The first identity follows by expanding on rectangular matrix units; the traces of left and right multiplication on that space are \(q\operatorname{Tr}A\) and \(p\operatorname{Tr}B\). The mixed trace is \(\overline{\operatorname{Tr}A}\operatorname{Tr}B\). In the second line both individual block commutators have trace zero, so the mixed term vanishes exactly.

With the physical internal quartic

\[
V_{\rm int}(B)=\frac N2\sum_{I<J}
\left(\|F_{IJ}^+\|_{\rm HS}^2+\|F_{IJ}^-\|_{\rm HS}^2\right),
\qquad
\Delta_{\rm curl}(B)
\le\frac1r\sqrt{\frac{2pq\max(p,q)}N}\sqrt{V_{\rm int}(B)}.
\tag{24}
\]

Consequently, for every \(\delta>0\),

\[
\boxed{\quad
E_{\rm B}+\epsilon_{\rm f}
\ge-\delta V_{\rm int}
-\frac{pq\max(p,q)}{2N\delta r^2}.
\quad}
\tag{25}
\]

This is the scalar inequality \(a\sqrt v\le\delta v+a^2/(4\delta)\). Since \(pq\max(p,q)/N\le pq\le N^2/4\), the final allowance is at most \(N^2/(8\delta r^2)\). The estimate spends a fraction of the multiplication operator \(V_{\rm int}\). Supersymmetric cancellation means that this term cannot simply be replaced by the same fraction of a complete child Hamiltonian.

## Frozen charged consequence

The ordered condition alone gives \(K_0\ge r^2I\), \(G\ge I\), and hence \(\Omega\ge rI\). It also gives \(|\mathscr D|\ge rI\): the anticommutator \(\{\Gamma^1\otimes I,\mathscr D\}=2I\otimes e\) applied to any normalized Dirac eigenvector proves the gap.

On \(L^2(\mathbb R^{16h})\otimes\mathcal E\), with \(\mathcal E=\mathcal A\otimes\mathcal F_{\rm f}\), keep any finite Hermitian orbital charge tuple \(\ell\). Define \(H_{\rm fr}\) by the frozen form

\[
q_{\rm fr}[f]
=\frac1{2N}\left(\|P_Yf\|^2+
\|e^{-1}(\ell f-D^*P_Yf)\|^2\right)
+\frac N2\|K_0^{1/2}Yf\|^2
+\langle f,(I_{\mathcal A}\otimes F_{\rm f})f\rangle.
\tag{26}
\]

The charge can mix the finite factors and need not commute with the fermion operator. Set \(F_{\rm exc}=F_{\rm f}-\epsilon_{\rm f}I\ge0\). The exact completion and annihilation identity use

\[
\Pi=P_Y-DS^{-1}\ell,\qquad
\mathcal B=G^{1/2}\Pi-iN\Omega G^{-1/2}Y,
\tag{27}
\]
\[
H_{\rm fr}
=\frac1{2N}\mathcal B^*\mathcal B
+\frac1{2N}\ell^*S^{-1}\ell
+(E_{\rm B}+\epsilon_{\rm f})I
+I_{\mathcal A}\otimes F_{\rm exc}
\ge-\Delta_{\rm curl}(B)I.
\tag{28}
\]

All other terms are positive, and only the position commutators enter the annihilation sum. Constant finite shifts preserve the ordinary oscillator form domain; the positive axial quadratic potential gives compact resolvent. Thus (28) is an identity and inequality of closed Friedrichs forms, not merely of principal symbols.

The unitary-connection diagonal-kernel domination and Golden--Thompson argument in the [complete frozen heat proof](noncentral-commuting-curl-heat.md#frozen-heat) use no transverse commutation beyond the zero-point estimate there. Replacing that estimate by (21) gives

\[
\boxed{\quad
\operatorname{Tr}e^{-\beta H_{\rm fr}}
\le(\dim\mathcal A)e^{\beta\Delta_{\rm curl}(B)}
\coth(\beta r/2)^{16h}.
\quad}
\tag{29}
\]

Explicitly, dropping the positive charge remainder by min--max, separating the bounded fermion matrix by Golden--Thompson, and using the positive dominated diagonal kernel bound the trace by
\((\dim\mathcal A)e^{-\beta(E_{\rm B}+\epsilon_{\rm f})}
\prod_k(1+e^{-\beta|\lambda_k|})/\prod_j(1-e^{-\beta\omega_j})\).
There are exactly \(16h\) factors of each type, with \(|\lambda_k|,\omega_j\ge r\). This proves (29). The scalar operator with \(\ell=0\), a one-dimensional coefficient space, and fermions retained only through their exact minimum has heat trace at most \(e^{\beta\Delta_{\rm curl}(B)}(1-e^{-\beta r})^{-16h}\). No external charge norm or Casimir appears.

## Why the raw trace cannot be retained

A small exact example shows the need for a comparison step between the nine-coordinate and axial oscillators. Take \(p=2,q=1\), and choose

\[
e=I_2,\qquad D_2=t\sigma_x,\qquad D_3=t\sigma_y,
\qquad D_j=0\ (j\ge4),\qquad t>0.
\tag{30}
\]

These are actual block differences, for example with \(B_1^+=I_2/3\), \(B_1^-=-2/3\), transverse upper blocks as displayed, and transverse lower blocks zero. The axial four active complex frequencies are \(1,1,1+2t^2,1+2t^2\). The active three-coordinate raw curl matrix has characteristic polynomial

\[
\det(\lambda I-K_{9,{\rm active}})
=(\lambda-1)^2
\bigl[\lambda^2-(1+4t^2)\lambda+4t^4\bigr]^2.
\tag{31}
\]

This follows by inserting the Pauli products into (12). The two positive roots of the quadratic have sum \(1+4t^2\) and product \(4t^4\), so the sum of their square roots is \(\sqrt{1+8t^2}\). Each of the six inactive transverse components adds \(2\sqrt{1+2t^2}\) to either zero point. Hence

\[
\begin{aligned}
E_{\rm B}&=4+4t^2+12\sqrt{1+2t^2},\\
E_9&=2+2\sqrt{1+8t^2}+12\sqrt{1+2t^2},\\
t=\tfrac12&:\qquad E_9-E_{\rm B}=2\sqrt3-3>0.
\end{aligned}
\tag{32}
\]

Thus the nine-coordinate positivity theorem alone does not justify \(E_{\rm B}\ge E_9\). In this example \(\Delta_{\rm curl}=4t^2\), consistent with (21). The example concerns this intermediate trace ordering; the central-gap theorem still proves the zero-defect lower bound for the same background.

## Scope

The raw supersquare (11), axial trace defect (21), physical curvature estimate (24), and complete charged frozen trace bound (29) hold without a centrality or transverse-commutation restriction. They retain every fast coordinate and fermion mode at the relevant stage. The raw operator can have free directions; the final ordered axial operator is confining in all fast coordinates.

The curvature column in (19) depends only on the fixed background. Its trace norm is distinct from the signed, cross-coordinate-dependent curvature pairing in the actual quartic potential. The actual full Hessian need not equal \(K_0\), and the live kinetic term \(C_Y^*P_B\) and Yukawa mixing are also outside \(H_{\rm fr}\). In particular, spending \(\delta V_{\rm int}\) in (25) does not provide a stable comparison with unchanged canonical child Hamiltonians. These results give a rigorous general frozen replacement, with a quantified defect; they do not prove a live child heat theorem, a mass-uniform global pressure bound, or any prescribed thermal limit.

The complete derivation and its scope passed an [independent full-read review](ordered-curl-curvature-defect-review.md), including the supercharge signs and normalization, the rectangular trace norm comparison, the finite-charge heat argument, and an exact symbolic check of the Pauli example.
