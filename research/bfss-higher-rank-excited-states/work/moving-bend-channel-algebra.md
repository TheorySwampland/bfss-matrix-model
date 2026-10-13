# Moving bend channel algebra

Date: 2026-10-14. Status: exact finite-cluster Clifford and representation calculation, pending independent review. The result concerns the equal-spacing frozen coefficients and their generated observation algebra. It is not a coherent passage coefficient or a radiation theorem.

The unit [ENTRY.md](../ENTRY.md) was reread in full. The actual splitting maps, Cartan chiralities, and moment normalization are those of [the factorized crossing channel](factorized-crossing-channel.md), based on [the decorated vertex](decorated-yukawa-vertex.md) and [the actual collinear internal generator](collinear-internal-transport.md). The previous coefficient calculation is used without repeating its audit.

## Result

Fix equal spacing $a=b=\ell>0$, an initial real unit bend $u\in\mathbb R^8$, and put

$$
s=2\ell,\qquad \lambda=\frac4{\ell^3},\qquad c=3,
\qquad \omega^2=\frac{c}{2s}.
\tag{1}
$$

For an arbitrary fast–Cartan coefficient $C$, the initial derivative-dark triangle is

$$
\psi_C^{(u)}=
\bigl((K_{+,u}\otimes I)C,-(I\otimes K_{-,u})C\bigr),
\qquad \|\psi_C^{(u)}\|^2=2\lambda\|C\|^2.
\tag{2}
$$

There are two distinct conclusions.

* The seven mixed-bend, two-Yukawa long-pair observations have a nonzero common kernel. Its relative Cartan dimension is exactly **two**, corresponding to one vector intertwiner and one spinor intertwiner. Including the unconstrained collective spectators, its coefficient dimension is $2\cdot256^2=131072$.
* A path through the double-short-pair occupation removes **both** residual intertwiners. For any mutually orthonormal $u,v,w$, one additional word containing three bend vertices and two internal factors is injective on that two-dimensional remainder. Thus no nonzero state of the form (2) belongs to a long-pair-invisible invariant subspace for the entire frozen family of bend vertices and the actual internal Yukawa operator.

The statement does not extend to all decorated triangle inputs. Each orientation has an explicit $35$ dimensional short-sector subspace, after removal of its collective spectator, annihilated by every merging vertex and by its relative Yukawa term. These give genuine long-pair-invisible invariant subspaces for the whole frozen family. They are orthogonal to every initial family (2), but can contain other triangle inputs that convert into the double-short-pair occupation.

## Relative factor

At equal spacing the collective and relative Cartan generators are orthogonal. The one-orientation long source factors as

$$
U_\pm\widehat\otimes\mathcal F_{C,\pm}
\simeq\mathcal M_\pm\otimes\mathcal C_\pm,
\qquad \dim\mathcal M_\pm=256,\qquad
\dim\mathcal C_\pm=16.
\tag{3}
$$

$\mathcal M_\pm$ contains the collective fast–Cartan Clifford module. The relative Cartan generators $\xi_A=\zeta_A/\sqrt c$ act on $\mathcal C_\pm$. As in the preceding note, the short factor has a relative Clifford multiplicity $\mathcal R_\pm$ of dimension sixteen, and

$$
K_{\pm,v}=\sqrt\lambda\,I_{\mathcal M_\pm}
\otimes\bigl(|v\rangle\otimes I_{\mathcal C_\pm}\bigr),
\qquad
Z_\pm=i\omega\sum_{A=1}^8r_{\pm,A}\xi_{\pm,A}.
\tag{4}
$$

The products in $Z$ are graded. The bend vector $|v\rangle$ lies in one chiral eight-dimensional part of $\mathcal R_\pm$. The collective generator acts only on $\mathcal M_\pm$, commutes with $Z_\pm$, and intertwines every $K_{\pm,v}$.

Let $V$ be the physical transverse vector representation of Spin(8), and call its two real half-spinor representations $S_+$ and $S_-$. Up to exchanging the names of the two orientations,

$$
\mathcal R_+\simeq\mathcal C_+\simeq V\oplus S_+,
\qquad
\mathcal R_-\simeq\mathcal C_-\simeq V\oplus S_-.
\tag{5}
$$

The identified bend subspace of $\mathcal R_\pm$ is $V$. Equation (5) uses the actual opposite Cartan chiralities; replacing both orientations by the same physical half-spinor representation would give the wrong kernel below.

For a direct realization of (5), the root Clifford matrices are

$$
q_A=i\begin{pmatrix}0&-G_A^t\\G_A&0\end{pmatrix}
\quad\text{on }V\oplus S,
\qquad (G_A)_{\mu i}=(\gamma_i)_{\mu A}.
\tag{6}
$$

Their index $A$ has the opposite spinor chirality. These matrices realize the Clifford module of that eight-dimensional Cartan spinor space as $V\oplus S$. The two orientations use the two triality tensors related by transpose. This establishes the representation assignment without choosing a state of the collective module.

After removing $\mathcal M_\pm$, the complete factor is only

$$
\mathcal E_\pm^{\mathrm{rel}}
=\mathcal C_\pm\oplus
(\mathcal R_\pm\widehat\otimes\mathcal C_\pm),
\qquad \dim\mathcal E_\pm^{\mathrm{rel}}=16+16^2=272.
\tag{7}
$$

No operator on the complete Cartan Fock space is needed.

## Mixed observation

For physical transverse vectors $v,u$, set

$$
E(v,u)=vu^t-uv^t\in\mathfrak{so}(V).
$$

Let $\rho_\pm$ denote the physical $\mathfrak{so}(8)$ representations on $\mathcal C_\pm$. The previous relative Clifford two-form obeys the exact normalization

$$
\boxed{\Omega_\pm(v,u)=4c\,\rho_\pm(E(v,u)).}
\tag{8}
$$

To verify the coefficient, use the identification of bends with the chiral $V$ in $\mathcal R_\pm$ and write

$$
\phi_{AB}(v,u)=\langle v,r_Ar_Bu\rangle,
\qquad A<B.
$$

On this real eight-dimensional representation, the twenty-eight matrices $r_Ar_B$ form an orthogonal basis of skew-symmetric matrices with squared Hilbert–Schmidt norm eight. Moreover

$$
\operatorname{Tr}\bigl((r_Ar_B)^tE(v,u)\bigr)
=2\phi_{AB}(v,u).
$$

Hence $E(v,u)=\frac14\sum_{A<B}\phi_{AB}(v,u)r_Ar_B$. Passing to the other Clifford realization $\xi_A$ gives $\rho(E)=\frac14\sum\phi_{AB}\xi_A\xi_B$. Since $\zeta_A=\sqrt c\,\xi_A$, this is exactly (8).

The known mixed moment is therefore

$$
\begin{aligned}
\mathcal O_v C
&:=L_{P,v}Y_T^2\psi_C^{(u)}\\
&=\frac\lambda s
\bigl(\Omega_+(v,u)\otimes I-I\otimes\Omega_-(v,u)\bigr)C\\
&=\frac{4\lambda c}{s}
\bigl(\rho_+(E(v,u))\otimes I
-I\otimes\rho_-(E(v,u))\bigr)C.
\end{aligned}
\tag{9}
$$

The lower mixed moments vanish. The collective spectator acts as identity in (9).

## Common kernel

Choose an orthonormal basis $e_1,\ldots,e_7$ of $u^\perp$ and put $L_i=E(e_i,u)$. The seven relevant operators, after dropping the nonzero scalar in (9), are

$$
D_i=\rho_+(L_i)\otimes I-I\otimes\rho_-(L_i).
\tag{10}
$$

They are not an antidiagonal action of all $\mathfrak{so}(8)$. Their commutators have the other sign:

$$
[D_i,D_j]
=\rho_+([L_i,L_j])\otimes I
+I\otimes\rho_-([L_i,L_j]).
\tag{11}
$$

Let $R_u=I-2uu^t$ be the reflection reversing $u$, and let $\tau_u(X)=R_uXR_u$. This involution is $-1$ on the seven generators $L_i$ and $+1$ on their $\mathfrak{so}(7)$ commutators. Consequently the Lie algebra generated by (10) is precisely

$$
X\longmapsto
\rho_+(X)\otimes I+I\otimes\rho_-(\tau_uX),
\qquad X\in\mathfrak{so}(8).
\tag{12}
$$

The seven $L_i$ generate $\mathfrak{so}(8)$, so annihilation by (10) is equivalent to invariance under (12). Reflection preserves $V$ and exchanges the two half-spinor representations. Thus

$$
\mathcal C_-\circ\tau_u\simeq V\oplus S_+
\simeq\mathcal C_+.
\tag{13}
$$

The real representations $V,S_+$ are irreducible, self-dual, and inequivalent. Schur's lemma now gives exactly one invariant in the vector–vector block and one in the spinor–spinor block, and none in the two mixed blocks. Therefore

$$
\boxed{
\bigcap_{i=1}^7\ker\mathcal O_{e_i}
=\mathcal M_+\otimes\mathcal M_-
\otimes\operatorname{span}\{C_V(u),C_S(u)\},
\qquad \dim=2\cdot256^2.
}
\tag{14}
$$

In matrix-vector notation the normalized representatives can be chosen as

$$
C_V(u)=\frac1{\sqrt8}R_u,
\qquad
C_S(u)=\frac1{\sqrt8}\gamma(u),
\tag{15}
$$

supported respectively in $V\otimes V$ and $S_+\otimes S_-$. Here $\gamma(u)$ is the real Pin intertwiner between the two half-spinor modules. It implements $\tau_u$ on their rotation generators. The two vectors have norm one and orthogonal support.

The reflection in (12) is essential. Treating all twenty-eight generators as differences with no sign change would miss this two-dimensional kernel. Conversely, finding two kernels of selected matrices would not suffice; (11)–(13) prove the complete common kernel.

## Repeated transition

Let $\mathcal V_v$ be the entire Hermitian bend vertex on the main cluster:

$$
\mathcal V_v=
(K_{+,v}+K_{+,v}^*)\otimes I
+I\otimes(K_{-,v}+K_{-,v}^*).
\tag{16}
$$

The operators in a summand act between that orientation's long and short occupations and are extended by zero elsewhere. The Cartan factor is unchanged by $K$. For three mutually orthonormal bends $u,v,w$, define the long-pair word

$$
\mathcal B_{u,v,w}C
:=P_P\mathcal V_u\mathcal V_wY^2\mathcal V_v\psi_C^{(u)}.
\tag{17}
$$

Here $Y$ is the complete frozen internal Yukawa operator on the main cluster. The first vertex has no long-pair output and gives exactly

$$
\mathcal V_v\psi_C^{(u)}
=\bigl(K_{+,u}\otimes K_{-,v}
-K_{+,v}\otimes K_{-,u}\bigr)C\in D.
\tag{18}
$$

Thus the path in (17) is triangle to double short pair, two internal factors inside that occupation, then two merges ending in the long pair. No additional occupation projection is hidden in the word.

The exact value is

$$
\boxed{
\mathcal B_{u,v,w}C
=-\frac{\lambda^2}{s}
\bigl(\Omega_+(w,v)\otimes I
-I\otimes\Omega_-(w,v)\bigr)C.
}
\tag{19}
$$

For completeness, this identity follows from two-factor contractions alone. On $D$,

$$
P_P\mathcal V_u\mathcal V_w
=K_{+,u}^*\otimes K_{-,w}^*
+K_{+,w}^*\otimes K_{-,u}^*.
\tag{20}
$$

Write $M_{x,y}^{(n)}=K_x^*Z^nK_y$. The basic contractions are

$$
\begin{aligned}
M_{x,y}^{(0)}&=\lambda(x\cdot y)I,\\
M_{x,y}^{(1)}&=0,\\
M_{x,y}^{(2)}&=8\lambda\omega^2(x\cdot y)I
+\frac\lambda s\Omega(x,y).
\end{aligned}
\tag{21}
$$

Expanding $(Z_++Z_-)^2$ between (18) and (20), orthogonality of $u,v,w$ leaves only

$$
\lambda\bigl(I\otimes M_{w,v,-}^{(2)}
-M_{w,v,+}^{(2)}\otimes I\bigr),
$$

which is (19). Restoring the collective generator in $Y$ changes nothing: it commutes through all the vertices, and the terms with zero or one relative $Z$ vanish by the first two lines of (21).

Now restrict to the common kernel (14). Since $E(w,v)$ lies in the stabilizer $\mathfrak{so}(7)$ of $u$, (12) gives

$$
\bigl(\rho_+(E(w,v))\otimes I
+I\otimes\rho_-(E(w,v))\bigr)C=0.
\tag{22}
$$

Its difference is therefore twice its first summand. For each normalized vector in (15),

$$
\bigl\|(\rho_+(E(w,v))\otimes I)C_V(u)\bigr\|^2
=\bigl\|(\rho_+(E(w,v))\otimes I)C_S(u)\bigr\|^2
=\frac14.
\tag{23}
$$

On $V$, $E(w,v)$ is a rank-two unit rotation, with squared Hilbert–Schmidt norm two; divide by eight for (15). On a half-spinor module, it is one-half of the product of the two corresponding Clifford matrices, so its squared Hilbert–Schmidt norm is again two. The two outputs remain orthogonal because they lie in different Cartan representation blocks.

Combining (8), (19), and (22)–(23) proves the exact residual norm identity

$$
\boxed{
\|\mathcal B_{u,v,w}C\|^2
=\frac{16\lambda^4c^2}{s^2}\|C\|^2,
\qquad C\in\bigcap_{i=1}^7\ker\mathcal O_{e_i}.
}
\tag{24}
$$

It holds with arbitrary entanglement of the collective spectator. At $\ell=1$, the coefficient is $9216$. Equivalently, it is $1152$ times the squared norm of the initial triangle (2).

Consequently the finite family has trivial common kernel:

$$
\boxed{
\left(\bigcap_{i=1}^7\ker\mathcal O_{e_i}\right)
\cap\ker\mathcal B_{u,v,w}=\{0\}.
}
\tag{25}
$$

This proves finite-word long-pair observability on the entire initial family (2). If a subspace were invariant under every frozen bend vertex and $Y$ and orthogonal to $P$, every word in (9) and (17) would have zero $P$ output. By (25), such a subspace cannot contain any nonzero vector of the form (2).

The use of several independent vertices is deliberate. Equation (25) does not prove observability along one prescribed time-dependent bend trajectory, and does not assert that an arbitrary actual packet realizes the word (17) with a nonzero uncanceled amplitude.

## Persistent short sector

The conclusion (25) does not make the complete frozen cluster observable at $P$. The representation factor (5) gives explicit exceptions.

Consider one orientation and write $S=S_+$ or $S_-$. Its short relative space is

$$
(V\oplus S)\widehat\otimes(V\oplus S).
\tag{26}
$$

The first factor is the relative fast Clifford module; the second is relative Cartan. The operator $Z$ is Spin(8)-invariant and flips both chiral parts, so it sends $S\otimes S$ into $V\otimes V$. The irreducible decompositions are

$$
V\otimes V=\mathbf1\oplus\mathbf{28}\oplus\mathbf{35}_v,
\qquad
S\otimes S=\mathbf1\oplus\mathbf{28}\oplus\mathbf{35}_S.
\tag{27}
$$

The symmetric traceless representation $\mathbf{35}_S$ is inequivalent to $\mathbf{35}_v$. There is no target of that type in $V\otimes V$, so Schur's lemma gives

$$
Z\big|_{\mathbf{35}_S}=0.
\tag{28}
$$

Every merging map $K_v^*$ also vanishes there: it contracts the first relative factor with a vector in $V$, while $\mathbf{35}_S$ lies in $S\otimes S$. Its adjoint splitting map has no action on a short input. Hence the subspace

$$
\mathcal D_+=\mathbf{35}_{+},\qquad
\mathcal D_-=\mathbf{35}_{-}
\tag{29}
$$

is invariant under the entire one-orientation frozen family and is always in its short occupation. Detuning multiplies it by the short energy. The collective generator acts only on the previously removed spectator and preserves it as well.

It follows that

$$
\bigl(\mathcal D_+\otimes\mathcal E_-^{\mathrm{rel}}\bigr)
+\bigl(\mathcal E_+^{\mathrm{rel}}\otimes\mathcal D_-\bigr)
\tag{30}
$$

is a genuine common invariant subspace orthogonal to $P$ for all bends. Its relative dimension is $2\cdot35\cdot272-35^2=17815$. Its triangle intersection has relative dimension $2\cdot35\cdot16=1120$. These dimensions are before tensoring the collective module of dimension $256^2$ and before restricting the physical rotation/parity sector.

Every vector (2) is orthogonal to (30), because its short relative fast component is in the bend copy of $V$. This reconciles the finite-word injectivity with the existence of frozen long-pair-invisible states. An input in $\mathcal D_+\otimes\mathcal C_-$ can still split the second orientation and enter $D$; local conversion into $D$ does not remove its permanently short first factor.

Equation (30) is an explicit invariant subspace, not a claimed classification of the largest such subspace in the complete cluster. Its existence already excludes a uniform frozen long-pair observation bound on all decorated triangle inputs.

## Scope

The fixed-bend matched-Cayley protection does not survive the entire bend family on its initial derivative-dark triangle states: the exact common two-moment kernel is (14), and the repeated-transition word (17) removes it with the scalar norm (24). This result uses the actual opposite Cartan chiralities and the actual Yukawa coefficient.

The full frozen family nevertheless retains the explicit short-sector protection (30). Moving center geometry, nonfrozen coefficients, Berry transport, and other occupation couplings can change that protection; no claim about their effect is made here.

Finally, the observation algebra is larger than a single coherent propagation history. An oscillatory crossing calculation can cancel particular words or combine them with coefficient jets. The result identifies an exact route to $P$ within the frozen coefficient algebra for (2), not an actual nonzero escape amplitude. Propagation from the long-pair occupation to an asymptotic radiation channel and the physical angular-sector selection remain separate requirements.

The later [moving short-sector calculation](moving-short-sector.md) identifies a $294$-dimensional one-orientation space, including its Cartan factor, that survives all positive aspect ratios and all bend coefficients of the stated resonant model. The [zero-angular geometry](zero-angular-crossing-geometry.md) also shows that one fixed-type principal ray has only a fixed parallel bend line, so it cannot freely implement the independent directions used in the finite observation word above.
