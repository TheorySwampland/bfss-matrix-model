# Ground overlap between forest trees

## Result

There is an exact geometric separation statement for the actual adaptive forest, and an actual overlap comparison for its fully broken sector.

* Distinct terminal-core centers on the analysis support satisfy a fixed-rank lower separation proportional to the total coefficient radius. This follows from the adaptive stopping rule and preservation of an ancestor spectral interval under subsequent compression. It is not an assumption that all physical cluster separations are comparable.
* At a commuting configuration with distinct labeled particles, every binary tree gives exactly the same normalized fast vacuum after the canonical normal-coordinate identification. Every unordered color pair occurs once, at its least common ancestor. The equality includes the bosonic half-density, fermionic phase, and finite Weyl convention.
* For actual fully broken coefficients, the nonlinear cross-tree Gram kernels differ from the corresponding scalar Cartan-frame kernels by an operator from $H^1$ into the first-moment space. The retained connection has the corresponding three-halves weighted comparison with the recursively retained free scalar connection. The estimates include the nested dependence of each ancestor vacuum on its descendant fast coordinates.

The free reference retains virtual internal Cartan coordinates on its stopped labels. Only its fully broken blocks are identified with actual coefficient spaces here. Consequently this note does not replace a stopped interacting core by a free space and does not prove a first-moment theorem for the entire higher-rank physical eigenstate. Coupling to a different terminal partition remains outside the comparison.

The construction uses [Adaptive forest frame](adaptive-forest-frame.md), the new [Smooth spectral-cut frame](spectral-cut-frame.md), and the explicit one-pair normalization in [Rank-two channel propagation](forest-channel-propagation.md). Written 2026-10-12, sixteenth batch; no separate independent review has been added.

## Terminal-center separation

Use the sequential adaptive forest, with

$$
R(z)=\sqrt{R_0^2+\delta^2|z|^2},\qquad 0<\delta\le1.
\tag{1}
$$

Every bosonic coordinate other than the child currently processed is included in $z$. At an exterior operation its child radius $r_v$ satisfies $r_v\ge R(z)$ on the closed kernel support. If $\Omega_j^2=R_0^2+r_v^2+|z|^2$ is the current total squared radius, then

$$
r_v\ge\frac{\delta}{\sqrt{1+\delta^2}}\Omega_j.
\tag{2}
$$

The selected axis $e_v$ and binary spectral cut have an actual gap

$$
g_v\ge\frac{r_v}{16n_v^{3/2}}.
\tag{3}
$$

The spectral-cut replacement gives the stronger factor $1/8$; the older conservative factor in (3) is sufficient. Here $r_v$ is the radius before fast integration. In the selected axis the off-block fast coordinate is zero, so the gap in (3) is unchanged by that integration.

Let the final terminal ranks be $n_1,\ldots,n_p$, and write $y_a\in\mathbb R^9$ for their physical block means. Thus

$$
\sum_an_ay_a=0,\qquad
Z^2=\sum_an_a|y_a|^2,
\qquad
\Omega_m^2=R_0^2+Z^2+\sum_ar_a^2.
\tag{4}
$$

The $r_a$ are the final stopped internal radii; they are zero for rank-one leaves. Formula (4) is the orthogonal Jacobi-coordinate identity, independent of the tree used to write the relative centers.

Consider two different terminal leaves $a,b$, and their least common ancestor $v$. At that split the two child matrices in axis $e_v$ satisfy an operator interval separation: for some $A<B$ with $B-A\ge g_v$, the first is at most $AI$ and the second is at least $BI$, after adding their common ancestor center. Later unitary changes of basis preserve these inequalities. Every later pinching or compression preserves them as well, since

$$
S\le AI\quad\Longrightarrow\quad PSP\le AP
\tag{5}
$$

for an orthogonal projection $P$. Iterating (5) down a descendant chain and taking its normalized trace puts every final descendant mean in its original ancestor interval. Thus

$$
|y_a-y_b|\ge|(y_a-y_b)_{e_v}|\ge g_v.
\tag{6}
$$

This argument allows subsequent cuts in different axes; it does not assume simultaneous diagonalization of the intermediate child matrices.

The exact gated radius identity gives $\Omega_j\ge\Omega_m$ along every analysis-kernel path. Combining (2), (3), and (6) proves

$$
\boxed{
|y_a-y_b|\ge\gamma_N\Omega_m,
\qquad
\gamma_N=\frac{\delta}{16\sqrt{1+\delta^2}\,N^{3/2}},
\qquad a\ne b.
}
\tag{7}
$$

The proof is initially a support statement for the composed gated kernel and then extends by bounded closure to the actual analyzed coefficient. It is not a support restriction on arbitrary vectors in the ambient forest space.

Projection of the stopped internal coordinates onto their ground product does not change the center variables. Although it destroys the support in the $r_a$, it preserves the weaker pure-center cone

$$
\boxed{
|y_a-y_b|\ge\gamma_N\sqrt{R_0^2+Z^2}.
}
\tag{8}
$$

In particular, coincident centers belong to a coarser terminal grouping, not to the support of two distinct terminal cores in the same analyzed forest label. Constants deteriorate with rank and with $\delta$; no uniform large-rank separation is inferred.

## Common commuting vacuum

First take the fully broken terminal partition. Write

$$
C_i=\operatorname{diag}(x_{1i},\ldots,x_{Ni}),\qquad
\sum_ax_a=0,\qquad
\lambda_{ab}=x_a-x_b,\qquad r_{ab}=|\lambda_{ab}|>0.
\tag{9}
$$

Use one fixed labeled Cartan Clifford module. For a binary tree $T$, assign the unordered pair $ab$ to its least common ancestor. These assignments partition the $\binom N2$ pairs. At a commuting background the frozen cross-block charge at each vertex is the graded sum of precisely its assigned pair charges. Distinct pair charges anticommute, so the averaged fast Hamiltonian is their tensor sum. Its normalized common zero vector is their product.

The pair frequencies in this statement are the actual $r_{ab}$. Replacing all cross-child differences at a vertex by the difference of the two child means would change that oscillator and would invalidate the equality below.

For one pair let $\lambda=rn$, $|n|=1$. In its orthogonal normal coordinates $q\in n^\perp\otimes\mathbb R^2$, use

$$
\chi_\lambda(q)
=\left(\frac{\nu r}{\pi}\right)^4
\exp\left(-\frac{\nu r|q|^2}{2}\right)f(n).
\tag{10}
$$

Here $\nu>0$ is the fixed root-frequency normalization, common to every chart, and

$$
f(n)\in\det E_-(\gamma\cdot n)
\tag{11}
$$

is the normalized real fermionic determinant section. It has even parity, residual color charge zero, and zero Berry form.

In an axial slice $t_e=0$, the map $A_e=P_{n^\perp}|_{e^\perp}$ has absolute determinant $|n_e|$ on one real color copy and $|n_e|^2$ on both. Its positive unitary pullback therefore gives

$$
\boxed{
\chi_{\lambda,e}(t)
=|n_e|\left(\frac{\nu r}{\pi}\right)^4
\exp\left(-\frac{\nu r|P_{n^\perp}t|^2}{2}\right)f(n).
}
\tag{12}
$$

With consistent orthonormal gauge-volume normalization, a tree whose vertex $v$ uses axis $e_v$ has physical density on the commuting slice

$$
j_T(C)=\prod_{a<b}|(\lambda_{ab})_{e_{\operatorname{LCA}_T(a,b)}}|^2.
\tag{13}
$$

Relative to the orthogonal normal density $j_\perp(C)=\prod_{a<b}r_{ab}^2$, its positive square-root ratio is exactly the product of the factors $|n_e|$ in (12).

Let $U_T$ be the product of these positive unitary normal-coordinate pullbacks. The resulting normalized tree vacuum satisfies

$$
\chi_T=U_T\bigotimes_{a<b}\chi_{\lambda_{ab}},
\qquad
\boxed{\langle\chi_S,U_SU_T^{-1}\chi_T\rangle=1.}
\tag{14}
$$

Thus $((12)3)$ and $(1(23))$ both give $\chi_{12}\chi_{13}\chi_{23}$. For rank four, the balanced split $(12)|(34)$ gives the same six pair factors as any comb tree. Regrouping the even pair factors introduces no Koszul sign. Positive coordinate pullbacks compose strictly, so no extra half-density phase occurs.

This matches the established section prescription. The Kato path in [Ordered line connection](block-line-connection.md#equivariant-phase) stays commuting when its endpoint is commuting. The positive Gaussian and real determinant product has zero Berry form along that path and the prescribed scalar-center initial value. Hence it realizes that Kato transport. The common-band section equals the selected section when the background is commuting, since all fast charges kill the latter there.

## Weyl convention and hierarchy

The fermion module may be realized as $\Lambda(\mathbb C^8\otimes\mathfrak{su}(N)_{\mathbb C})$ using a fixed complex structure on the real spinor factor. The gauge action is the honest exterior action of $I_8\otimes\operatorname{Ad}_g$; in particular the center acts trivially. Two representatives of a Weyl permutation differ by a torus element. That torus acts trivially on every pair vacuum and on the Cartan fermions. The induced constant operators on the slow module consequently satisfy

$$
W_\sigma W_\tau=W_{\sigma\tau}.
\tag{15}
$$

Any convention-dependent constant real character can be retained in $W$. There is no necessary projective cocycle. Fixing the global Cartan module also identifies all orthogonal Jacobi-coordinate choices without independent spin-lift choices. The comparison can equivalently be performed on a labeled Cartan cover and then restricted to its Weyl-equivariant subspace.

Equation (14) needs no lower bound on a ratio $r_{ab}/|C|$: it holds for every set of nonzero pair gaps. Its derivatives do depend on the smallest gap. One exact statement makes this distinction precise. Equip each bosonic bundle $n_{ab}^\perp\otimes\mathbb R^2$ with its projected Euclidean metric connection, and keep the fermionic factors in a fixed ambient spinor basis. For a trace-zero Cartan variation $h=(h_a)$,

$$
\boxed{
\|D_h\chi_N\|^2
=2\sum_{a<b}\frac{|h_a-h_b|^2}{r_{ab}^2},
\qquad \langle\chi_N,D_h\chi_N\rangle=0.
}
\tag{16}
$$

The normalized sixteen-dimensional Gaussian contributes $2(dr/r)^2$. The determinant section contributes $2|dn|^2$, which follows by differentiating $P_-(n)P_-(m)P_-(n)=(1+n\cdot m)P_-(n)/2$ and its eight-dimensional Slater determinant. The two contributions are orthogonal, as are derivatives in different pair factors. Their sum proves (16).

If $d=\min r_{ab}$, then $\|D_h\chi_N\|^2\le2Nd^{-2}|h|^2$. A fixed close pair and a third particle moving to infinity show that $d^{-2}$ cannot be replaced by $C_N|C|^{-2}$ on arbitrary commuting configurations. On the actual fully broken support, (7) supplies precisely the missing bound. The angular collars additionally control the directional gaps appearing in a particular axial slice.

## Free scalar reference

Let $\mathcal H_C$ be the free Cartan coefficient space on $\sum_ax_a=0$, with its fixed Clifford module and Weyl convention. Its radius is

$$
\rho=|C|=\left(\sum_a|x_a|^2\right)^{1/2}.
\tag{17}
$$

Evaluate every scalar operation of the adaptive spectral-cut forest on this same diagonal tuple, using the selected spectral subset at each cut. Ordered chart copies are lifted to the labeled cover with the finite Weyl convention (15); the constant normalization of each lift is included in this identification. If a label stops a block, keep the latent Cartan coordinates of that block in this reference construction. They are virtual coordinates and are not identified with a physical stopped-core ground state. Each resulting scalar map $V_j^\infty$ is an isometry, since its full stop/split partition is still quadratic. Put

$$
I=V_{m-1}^\infty\cdots V_0^\infty.
\tag{18}
$$

The reference coefficient charge on every component is the full free Cartan charge $D_{C,\alpha}$. Define the local scalar connections by the usual commutator-column formula and retain them recursively:

$$
B_{0,\alpha}^\infty=0,
\qquad
B_{j+1,\alpha}^\infty
=C_{j,\alpha}^\infty
 +V_j^\infty B_{j,\alpha}^\infty(V_j^\infty)^*.
\tag{19}
$$

Because every $V_j^\infty$ is an isometry, this is an exact free scalar frame:

$$
(\operatorname{diag}D_{C,\alpha}-B_{m,\alpha}^\infty)I
=ID_{C,\alpha},\qquad I^*I=I_{\mathcal H_C}.
\tag{20}
$$

Let $P_f$ select the fully broken forest labels. Their actual canonical spaces and their reference spaces have the same dimension and are identified by their orthogonal Jacobi coordinates on the labeled cover. Define

$$
G_f^\infty=P_fII^*P_f,
\qquad K_{f,\alpha}^\infty=P_fB_{m,\alpha}^\infty P_f.
\tag{21}
$$

The column $P_fI$ need not be an isometry: some of the reference scalar weight lies on virtual stopped labels. In particular, (20) cannot be applied to $P_fI$ by discarding those labels.

## Actual fully broken comparison

Write $G=\mathfrak F\mathfrak F^*$ and $\mathfrak K_\alpha$ for the actual forest Gram operator and retained connection, and use the same identifications on their fully broken blocks. For fixed $N,\delta,R_0$, there is a sufficiently large fixed exterior threshold such that, for $R_*$ above it and $\xi\in H^1$ in the fully broken direct sum,

$$
\boxed{
\begin{aligned}
\|\mathbf1_{\rho\ge R_*}\rho^{1/2}
 (G_{ff}-G_f^\infty)\xi\|
&\le C_{N,\delta}\left(
R_*^{-1}\|\xi\|+R_*^{-3/2}\|\nabla_C\xi\|\right),\\
\|\mathbf1_{\rho\ge R_*}\rho^{3/2}
 (\mathfrak K_{ff,\alpha}-K_{f,\alpha}^\infty)\xi\|
&\le C_{N,\delta}\left(
R_*^{-1}\|\xi\|+R_*^{-3/2}\|\nabla_C\xi\|\right).
\end{aligned}
}
\tag{22}
$$

The threshold can depend on $N,\delta,R_0$; the displayed exterior constant does not depend on $R_*$. On a fixed output ball all weights are bounded and both actual and reference operators are bounded, so (22) also gives global weighted bounds with a fixed constant times $\|\xi\|_{H^1}$. No first moment of $\xi$ is assumed.

### Slice transition

Here are the details reducing (22) to finite-dimensional normal estimates. Fix the discrete tree and axis data and work first with smooth coefficients. At a fully diagonal point, a tree slice imposes one linear constraint

$$
(t_{ab})_{e_{\operatorname{LCA}(a,b)}}=0
\tag{23}
$$

on every root pair. Recursive gauge fixing gives exactly this linear slice in a fixed labeled color basis. Near the commuting locus its gauge-orbit parametrization is smooth: the derivative of the gauge constraint in the $ab$ gauge direction is multiplication by the selected component of $\lambda_{ab}$. On an enlarged ordered collar every such component is at least a fixed multiple of $\rho$.

For two tree slices, the implicit function theorem, homogeneity, and compactness of the normalized enlarged collars consequently give

$$
\begin{aligned}
C'&=C+\Delta(C,t),
&|\Delta|&\le C|t|^2/\rho,
&|\partial_C\Delta|&\le C|t|^2/\rho^2,\\
t'&=L(C)t+T(C,t),
&|T|&\le C|t|^2/\rho.
\end{aligned}
\tag{24}
$$

The gauge implementer differs from its fixed permutation value by $O(|t|/\rho)$. The absence of a linear Cartan shift follows because the first commutator of a diagonal matrix with an off-diagonal gauge generator is off diagonal. The linear map $L(C)$ acts pairwise and preserves $P_{\lambda_{ab}^\perp}t_{ab}$. The positive half-density at $t=0$ is its ordinary linear-coordinate half-density, exactly the factor used in (14). Its relative variation on a fixed tube is $O(|t|/\rho)$, which suffices below.

For the Gram operator, (7) ensures these collars on the actual output support. The passage from an actual nested background to its zero-fast diagonal tuple changes each ordered matrix by at most a fixed multiple of $|t|$. Thus, at sufficiently large $\rho$, the required diagonal collars follow from the actual ones. This avoids assuming their validity before imposing the forest support.

### Nested section

In a tree synthesis, the background entering an ancestor fast section contains descendant fast coordinates. Write it as $C_v+u_v(t)$, with $|u_v(t)|\le C|t|$. The common-band parameter estimates, now with every relevant gap bounded below by $c_{N,\delta}\rho$, imply

$$
\|\partial_b\chi_v\|\le C/\rho.
\tag{25}
$$

The same estimates with oscillator moments give pointwise Gaussian-polynomial majorants: a derivative of a normalized quadratic-oscillator ground is a polynomial of bounded degree times a Gaussian, with its precision uniformly comparable to $\rho$. The global phase contributes only another ground component. Along $C_v+s u_v$, $0\le s\le1$, the enlarged gap collar is preserved for large $\rho$ on every fixed fast tube. Thus replacing all nested sections by their commuting values changes their product, on the scale $t=\rho^{-1/2}z$, by

$$
C\rho^{-3/2}(1+|z|)^M e^{-a|z|^2}
\tag{26}
$$

times the Gaussian normalization. This follows directly from $|u_v|/\rho$, summing over at most $N-1$ vertices. It is the contribution that would be missed by treating an ancestor vacuum as independent of its descendants.

The common-band cutoffs equal one on these fixed tubes for sufficiently large $\rho$. Indeed $\delta_{b_v}=O(\rho|t|+|t|^2)$ there, so $e_0/\delta_0=O(\rho^{-2})$ by the actual curvature estimate. Fixed fast-gate tails are exponentially small in $\rho$. The scalar spectral-cut weights are smooth in their label Hilbert space; at a commuting tuple their normal derivatives vanish. Hence their deviations are $O(|t|^2/\rho^2)$ and their normal derivative deviations are $O(|t|/\rho^2)$. The adaptive radial factors have the same property. These bounds follow from the fixed-rank derivative estimates and orthogonality of Cartan and off-diagonal coordinates.

### Kernel estimate

Let $d$ be the real number of fast coordinates involved in one term. Pulling the input slice to the output slice expresses a Gram block as

$$
(G_{ST}\xi_T)(C)=\int H_{ST}(C,t)
\xi_T(C+\Delta(C,t))\,dt.
\tag{27}
$$

Its leading kernel is the corresponding scalar reference block times the normalized commuting Gaussian density on the output slice. Equation (14) makes its slow-fermion matrix exactly the identity. Equations (24)--(26) give

$$
\|H_{ST}-H_{ST}^\infty\|
\le C\rho^{d/2-3/2}
(1+|\sqrt\rho\,t|)^M e^{-a\rho|t|^2}.
\tag{28}
$$

Besides the nested-section term, the relevant errors are the $O(|t|/\rho)$ spin and half-density changes and the $O(|t|^2/\rho)$ transverse-coordinate remainder. The latter multiplies a Gaussian logarithmic derivative of order $\rho|t|$, giving $O(|t|^3)$ and therefore the same $\rho^{-3/2}$ scale.

For the connection, expand its exact finite recurrence as a sum of local connections compressed by subsequent analysis maps. Before compression each local entry is the actual multiplication operator $[Q,a_j]a_k-a_j[Q,a_k]$. At the diagonal tuple its Cartan symbol is precisely the local entry in (19); its normal symbol vanishes. The Cartan symbol is $O(\rho^{-1})$, its variation is $O(|t|/\rho^2)$, and so the corresponding kernel satisfies

$$
\|J_{ST,\alpha}-J_{ST,\alpha}^\infty\|
\le C\rho^{d/2-5/2}
(1+|\sqrt\rho\,t|)^M e^{-a\rho|t|^2}.
\tag{29}
$$

A later local connection acts in a common prefix component. For that term only the still-active physical children require fast integration; previously extracted pair modes are absent on both sides. The separation proof (2)--(7), started at that component, bounds all remaining extracted gaps by the same total radius because every spectator is measured. Thus (24)--(29) apply to each summand even on arbitrary ambient inputs that do not obey an earlier ancestor support condition. Previously extracted spectator centers may coincide in that ambient extension; they introduce no missing fast denominator in that summand.

For continuous cut labels, these kernel statements are square-integrated label bounds, using the smooth $\mathscr L_N$-valued derivatives of the spectral-cut frame. Later local terms are direct integrals over their common prefix labels. Finite sums over discrete trees and axes, Cauchy--Schwarz in each cut label, and at most $N-1$ connection summands preserve the estimates with a fixed-rank constant. No derivative in a cut label is taken.

After multiplying (28) by $\rho^{1/2}$ or (29) by $\rho^{3/2}$, their integrated amplitude errors are $O(\rho^{-1})$. The input translation is handled by

$$
\xi(C+\Delta)-\xi(C)
=\int_0^1\Delta\cdot\nabla_C\xi(C+s\Delta)\,ds.
\tag{30}
$$

The positive Gaussian majorant $p_\rho(t)=C\rho^{d/2}(1+|\sqrt\rho t|)^M e^{-a\rho|t|^2}$ has bounded integral and obeys

$$
\int p_\rho(t)\,\rho|\Delta(C,t)|^2\,dt
\le C\rho^{-3}.
\tag{31}
$$

At fixed gated $t$, (24) makes $C\mapsto C+s\Delta$ a uniformly controlled change of variables after a harmless enlarged angular cutoff. Its Jacobian is $1+O(|t|^2/\rho^2)$ and its radii are comparable. Cauchy--Schwarz in $t$ and that change of variables bound (30) by $CR_*^{-3/2}\|\nabla_C\xi\|$. For the connection the extra leading factor $\rho^{-1}$ converts its squared output weight $\rho^3$ into the same $\rho$ in (31). The amplitude estimates give $CR_*^{-1}\|\xi\|$. This proves (22), first on smooth coefficients and then by $H^1$ approximation.

## Physical use and remaining comparison

The actual fully broken part of $\mathfrak Fu$ is in $H^1$ for every physical form vector $u$, by the canonical forest graph estimate: its canonical Hamiltonian is the free Cartan Laplacian. Thus both errors in (22) are genuine weighted errors when evaluated on that part of an actual coefficient. The source does not require its unknown first moment.

The theorem compares different extraction orders with the same fully broken terminal partition. It does not yet compare a rank-two stopped ground core with two separately extracted rank-one leaves, or the analogous competing groupings at higher rank. In the scalar reference those stopped labels still carry latent Cartan coordinates, whereas the actual stopped ground row contains the interacting $\Omega_n$ and fewer center coordinates. Its coupling to an arbitrary excited stopped-core input is also not covered by (22).

The established result is therefore a coherent actual cross-tree comparison on the fully broken block, together with the support theorem (7)--(8) for every terminal partition. The remaining physical step concerns different terminal groupings and their interacting ground insertions; it cannot be removed by treating $P_fI$ as a complete free frame.
