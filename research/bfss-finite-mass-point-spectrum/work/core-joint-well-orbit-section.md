# The balanced well as a physical orbit section

**Batch 90 continuation.** The [quantitative inverse-inertia theorem](core-well-inverse-inertia.md) proves a rescaled active commutator gap for a sequence in the same Gaussian well family, bounds the complete inverse inertia and orbit kinetic cost, and gives an explicit tube radius proportional to $N^{-1/2}$. Its reach argument controls close orbit returns as well as curvature. The resulting tube source bound improves the energy coefficient by $N^{-1}$; it still supplies no global covering or low-energy trial state.

## Result and scope

The negative joint-potential witness can be chosen invariant under its actual gauge stabilizer. Its color-cut projection then defines a genuine covariant section along the gauge orbit, with an exact inverse-inertia kinetic cost. This removes a compatibility issue that a fiber vector alone does not address. It does not make that section a low-energy physical source: localization transverse to the orbit still costs energy.

There is also a direct estimate for that transverse cost. Inside a tube whose radius is controlled by the actual reach and second fundamental form, normal codimension gives a Dirichlet lower bound proportional to the inverse squared tube radius, without an orbit-cover entropy factor. A single physical IMS localization transfers it to the original nonnegative Hamiltonian: any normalized source of energy $e$ has mass at most $\eta^2 e/12+\pi^2h^2/12$ in the inner half-tube. The tube radius may depend on rank, and no adequate covering of the complete surviving core follows.

The earlier [orbit-tube calculation](core-interacting-band-quantum.md#native-orbit-tube-gap) already gave a general invariant-tube gap using volume and a group cover. The new contributions here are the stabilizer-compatible balanced occupation, exact color-projected orbit energy, the codimension refinement under explicit geometric hypotheses, and the stated source observation. These batch-89 derivations await independent review.

## Stabilizer-compatible balanced level

Retain the eight-direction embedded tuple of [the joint well construction](core-joint-gauge-well-limitation.md):

$$
\begin{gathered}
d=N^2-1,\qquad h=d^{-1},\qquad
m/N\longrightarrow63/64,\qquad k=N-m,\\
y_i=x_i\oplus0_k\quad(1\le i\le8),\qquad y_9=0,\\
|y|^2\longrightarrow3,\qquad U_N(y)\longrightarrow4,
\qquad -\min\sigma\Phi_N(y)>81/10+o(1).
\end{gathered}
\tag{1}
$$

The active tuple may additionally be chosen to have scalar common commutant. Indeed, the Gaussian construction used there has this property with probability one: the first Hermitian matrix has simple spectrum almost surely, and in its eigenbasis a second independent matrix has all off-diagonal entries nonzero almost surely. A commuting matrix must then be scalar. Intersecting this probability-one event with the existing concentration events changes none of the established bounds.

The actual stabilizer in $SU(N)$ is consequently

$$
H_y=\{\operatorname{diag}(zI_m,V): |z|=1,\ V\in U(k),\ z^m\det V=1\}.
\tag{2}
$$

This group is connected. For example, the determinant constraint defines the kernel of the map $U(1)\times U(k)\to U(1)$ whose induced map on fundamental groups is $(a,b)\mapsto ma+b$; its image is all of $\mathbb Z$. Its dimension is $k^2$, so the orbit dimension is $q=d-k^2$.

Let $J_y$ be the one-particle Hermitian imaginary-skew field, let $\Gamma=\gamma_9\otimes I_d$, and write $J_y=i\left(\begin{smallmatrix}0&B\\-B^T&0\end{smallmatrix}\right)$ in the two real $\Gamma$ eigenspaces. The stabilizer commutes with both $J_y$ and $\Gamma$. Its real representations on the two $\Gamma$ eigenspaces are equivalent. The color representation splits into active trivial directions, the spectator adjoint plus a trivial direction, and the real mixed block underlying $\mathbb C^m\otimes\overline{\mathbb C^k}$. The field vanishes on the spectator adjoint and the stabilizer direction. Every nonzero singular-value space of $B$ therefore decomposes into stabilizer irreducibles of real dimension at most $2k$: active directions are trivial and mixed directions are copies of the real fundamental representation with its $U(1)$ charge.

An equivariant singular-value decomposition pairs equivalent stabilizer blocks in the two chiral spaces. This is obtained by diagonalizing the positive intertwiner $B^TB$ and using $B/\sigma$ on each positive singular space. The zero spaces can also be paired equivariantly: the original chiral representations agree, and the invertible positive-singular parts have already been matched. Choosing an occupation sign on each complete irreducible block gives a pure quasifree eigenvector with covariance $K$ satisfying

$$
K^2=I,\qquad \Gamma K\Gamma=-K,\qquad [K,U_g]=0\quad(g\in H_y).
\tag{3}
$$

All original fermion modes are retained. The uniform matrix cap in the well construction bounds each one-mode occupation increment by $\Lambda/d$ for a fixed $\Lambda$. Start with the ground occupation and flip whole stabilizer blocks successively. The energy increases monotonically from the ground to the top level, with each step at most $2k\Lambda/d$. Stop at the first level above $-2U_N(y)$. This gives a stabilizer-compatible balanced eigenlevel

$$
\Phi_N(y)\psi_N=\mu_N\psi_N,\qquad
0\le\mu_N+2U_N(y)\le\frac{2k\Lambda}{d}=O(\sqrt h),
\qquad \mu_N\longrightarrow-8.
\tag{4}
$$

The error is larger than the unrestricted one-mode spacing, but its square is still $O(h)$. No spectral gap for $J_y$ or regularity of its zero eigenspace is assumed.

The chiral identity in (3) gives $\langle\psi_N,G_a\psi_N\rangle=0$ for every color generator, exactly as in the earlier balanced construction. Since the pure state line is invariant under $H_y$, that connected group acts on the line by a character. Its derivative is the displayed zero mean, so the character is trivial. Thus $\psi_N$ itself is stabilizer invariant. The same Wick calculation also retains

$$
\frac{\langle\psi_N,C_G\psi_N\rangle}{Nd}\le8.
\tag{5}
$$

The limits and moment bounds needed by [the surviving joint-well theorem](core-surviving-joint-well.md) are unchanged. In particular its small-color-cut negative multiplication-potential conclusion applies to this modified choice. That conclusion used $\mu_N\to-8$, not the smaller unrestricted occupation error.

## Exact orbit kinetic energy after color deletion

Let $P=\mathbf1_{\{C_G\le cNd\}}$, $Q=I-P$, $p=\|P\psi_N\|^2$, and $v=Q\psi_N/\sqrt{1-p}$ at a threshold covered by the surviving-well theorem. Since $P$ commutes with every color rotation, $v$ is also stabilizer invariant. Consequently

$$
v(gy)=U_gv
\tag{6}
$$

is a well-defined normalized smooth section on the actual gauge orbit. It also extends locally to a physical covariant section in a tubular neighborhood by composing with nearest-point projection. A scalar invariant cutoff makes the extension compactly supported. This construction says nothing yet about its Rayleigh quotient.

For an unnormalized stabilizer-invariant vector $w$, define

$$
\mathcal E_{\rm orb}(w;y)
=h^2\sum_{a,b}(\Lambda_y^+)_{ab}
\operatorname{Re}\langle G_aw,G_bw\rangle.
\tag{7}
$$

This is the exact least squared ambient derivative required by covariance at the orbit, multiplied by $h^2$. To see this, let $R_y$ be the orbit tangent matrix. A derivative row $T$ must satisfy $TR_y e_a=iG_aw$. The least Hilbert--Schmidt-norm solution is its tangential solution using $R_y\Lambda_y^+$, and its norm is (7). Stabilizer generators annihilate $w$, so the null inertia directions cause no ambiguity. A nearest-projection extension has this tangential derivative and zero normal derivative at the orbit.

The color Casimir commutes with each $G_a$, hence with the positive quadratic operator defining (7). Orthogonal splitting by $P$ gives the exact identity and upper bound

$$
\boxed{
\mathcal E_{\rm orb}(v;y)
=\frac{\mathcal E_{\rm orb}(\psi_N;y)-\mathcal E_{\rm orb}(P\psi_N;y)}{1-p}
\le\frac{\mathcal E_{\rm orb}(\psi_N;y)}{1-p}.
}
\tag{8}
$$

Thus constant Casimir deletion has a controlled effect on the full inverse-inertia orbit cost, not merely on the unweighted color moment. No commutation of the field with the cut is used.

For the unprojected quasifree vector the accepted variance formula makes this cost explicit. With $A_a=I_{16}\otimes\operatorname{ad}_{t_a}$ in the Hermitian one-particle convention,

$$
\begin{aligned}
\mathcal E_{\rm orb}(\psi_N;y)
&=\frac{h^2}{16}\sum_{a,b}(\Lambda_y^+)_{ab}
\operatorname{Re}\operatorname{Tr}\bigl([A_a,K]^*[A_b,K]\bigr),\\
\frac{h^2\langle C_G\rangle_{\psi_N}}{\|\Lambda_y\|}
&\le\mathcal E_{\rm orb}(\psi_N;y)
\le8Nh^2\operatorname{Tr}\Lambda_y^+.
\end{aligned}
\tag{9}
$$

For the upper bound diagonalize $\Lambda_y^+$, use $\|[A,K]\|_{\rm HS}^2\le4\operatorname{Tr}A^2$, and use $\operatorname{Tr}(A_aA_b)=32N\delta_{ab}$. The lower bound holds because the vectors $G_a\psi_N$ have no stabilizer component.

There is a useful exact decomposition for the embedded tuple. Set $A_x=\sum_{i=1}^8x_i^2$. Since the active common commutant is scalar, $\sum_i\operatorname{ad}_{x_i}^*\operatorname{ad}_{x_i}$ is positive on $\mathfrak{su}(m)$ and $A_x$ is positive on $\mathbb C^m$. The active, mixed and stabilizer blocks give

$$
\operatorname{Tr}\Lambda_y^+
=\operatorname{Tr}_{\mathfrak{su}(m)}
\left(\sum_i\operatorname{ad}_{x_i}^*\operatorname{ad}_{x_i}\right)^{-1}
+2k\operatorname{Tr}_{\mathbb C^m}A_x^{-1}.
\tag{10}
$$

The factor $2k$ counts real mixed directions. This identifies the actual inverse-inertia information missing from the former largest-inertia estimate. No sufficient rank-uniform upper bound on (10), or on the sharper expression in (9), is proved here. In particular (8) does not imply that the orbit kinetic energy is negligible.

## Normal codimension estimate

Let $\mathcal O_N=SU(N)y$ be the preceding compact orbit. The following argument also applies to any compact gauge orbit of dimension $q\le d$. Let $\kappa_N$ be the supremum of the operator norm of its shape operator over unit normal vectors, and choose

$$
0<\eta_N\le\frac14,\qquad
\eta_N<\operatorname{reach}(\mathcal O_N),\qquad
\kappa_N\eta_N\le\frac14.
\tag{11}
$$

A positive choice exists at every fixed rank because a compact smooth embedded orbit has a normal tubular neighborhood. The inequality involving the reach states precisely that nearest-point projection is unique throughout the tube. No rank-uniform lower bound for $\eta_N$ is asserted.

Write $\pi(z)$ for that projection, $\mathcal N(z)=z-\pi(z)$, and $s(z)=|\mathcal N(z)|$. The ambient dimension is $n=9d$. In the tube the tangential derivative of $\pi$ is $(I-S_{\mathcal N})^{-1}$, while its normal derivative vanishes. Since $\|S_{\mathcal N}\|\le\kappa_Ns$, the normal vector field obeys

$$
\begin{aligned}
\operatorname{div}\mathcal N
&=n-\operatorname{Tr}D\pi
\ge n-\frac{q}{1-\kappa_N\eta_N},\\
\operatorname{div}\left(\frac{\mathcal N}{s^2}\right)
&=\frac{\operatorname{div}\mathcal N-2}{s^2}
\ge\frac{n-4q/3-2}{s^2}
\ge\frac{(23/3)d-2}{s^2}.
\end{aligned}
\tag{12}
$$

For a smooth vector-valued function $f$ supported in the tube, complete the square with the real vector field $a\mathcal N/s^2$. Integration by parts gives

$$
\int|\nabla f|^2
\ge\int\left[a\operatorname{div}(\mathcal N/s^2)-a^2/s^2\right]|f|^2.
\tag{13}
$$

Initially remove a small neighborhood of the orbit; its normal codimension is at least $8d>2$, and the standard radial cutoff passage in these normal coordinates removes that restriction in the form limit. Taking $a=((23/3)d-2)/2$, and then using $s\le\eta_N$, proves

$$
\boxed{
-h^2\Delta_{T_{\eta_N}(\mathcal O_N)}^D
\ge\frac{(23/3-2/d)^2}{4s^2}
\ge\frac{(23/3-2/d)^2}{4\eta_N^2}.
}
\tag{14}
$$

The calculation is componentwise and therefore remains valid for the complete Fock space, its physical subspace, and a constant color-cut restriction. It spends the full kinetic form and is not added to another estimate spending that same form. In comparison with the earlier volume argument, its sharper radius dependence is purchased by the explicit curvature and reach conditions in (11).

## Actual tube gap and source observation

For all sufficiently large ranks in the well family, $|y|\le7/4$. Thus the tube in (11) lies in $|z|\le2$. On it, the full potential satisfies

$$
2U_N(z)+2\Phi_N(z)\ge-16\sqrt2\,I,
\tag{15}
$$

using $U_N\ge0$ and the accepted full-Fock bound $\|\Phi_N(z)\|\le4\sqrt2|z|$. Since $d\ge8$ and $\eta_N\le1/4$, (14) yields the simple uniform estimate

$$
\boxed{
L_{T_{\eta_N}(\mathcal O_N)}^D\ge\frac{12}{\eta_N^2}I.
}
\tag{16}
$$

Indeed the coefficient after multiplying by $\eta_N^2$ is at least $(89/12)^2/4-\sqrt2>12$. Restricting to an intersection with the original native Dirichlet domain only strengthens (16). This is a genuine confined physical operator statement; it is not an assertion that the original Hamiltonian has a global gap.

There is nevertheless a direct local observation on the original physical form. Let $\Psi$ be any vector in a gauge-invariant physical native Dirichlet form domain on which $L\ge0$. Choose a Lipschitz angle $a(s)$ equal to zero for $s\le\eta_N/2$, equal to $\pi/2$ for $s\ge\eta_N$, and with $|a'|\le\pi/\eta_N$. Put $\chi=\cos a$ and $\vartheta=\sin a$. Both are gauge invariant, preserve the physical form domain and any constant color restriction, and satisfy $\chi^2+\vartheta^2=1$. The exact IMS identity, (16), and physical nonnegativity of the other localized form give

$$
\begin{aligned}
\frac{12}{\eta_N^2}\|\chi\Psi\|^2
&\le q_L[\chi\Psi]+q_L[\vartheta\Psi]\\
&=q_L[\Psi]+h^2\int|\nabla a|^2|\Psi|^2.
\end{aligned}
\tag{17}
$$

Consequently

$$
\boxed{
\left\|\mathbf1_{\{\operatorname{dist}(z,\mathcal O_N)\le\eta_N/2\}}\Psi\right\|^2
\le\frac{\eta_N^2}{12}q_L[\Psi]
+\frac{\pi^2h^2}{12}\|\Psi\|^2.
}
\tag{18}
$$

This applies directly to the ordinary compressed Hamiltonian from [spectral deletion](core-low-casimir-spectral-deletion.md), because the color projection commutes with both scalar masks and the kinetic operator. It also applies to source maps columnwise, retaining a matrix inequality when their full form and norm bounds are given. For a normalized actual source with $q_L=o(h)$, the observed mass is $o(h)+O(h^2)$. The vanishing estimate does not require a rank-uniform tube radius, although a global use would require quantitative geometric information.

The new stabilizer-compatible well section therefore cannot be turned into an actual low-energy source simply by confining it to one sufficiently narrow orbit tube. The estimate does not exclude a section spread over many transverse directions or many tubes, and it does not control the entropy or overlap of a cover of the surviving core. Those remain part of the unresolved strict heat-capacity problem.

## Provenance

The unit entry was read in full. The accepted inputs are the eight-direction well construction, chiral pure-state variance formula, full-Fock field norm, constant Casimir projection, physical nonnegativity, and the earlier orbit-tube gap at its stated scope. The representation-block occupation, exact projected orbit kinetic identity, normal-vector-field comparison and single-mask source estimate are derived here. The Markdown style skill is applied. No other unit, forum, AGENTS2.md, external theorem citation, numerical spectral certificate, shared metadata edit or commit is part of this focused derivation. No unchanged proof was broadly re-audited. The original finite-mass point-spectrum question remains unresolved.
