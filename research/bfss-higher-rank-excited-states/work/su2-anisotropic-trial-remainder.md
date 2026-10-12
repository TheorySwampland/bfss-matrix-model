# SU(2) anisotropic trial remainder

Date: 2026-10-12. Status: new exact-type variational derivation, pending independent review. This note upgrades the [highest-polynomial upper trial](su2-semiclassical-trial.md) to a quantitative remainder on every compact strict positive ray cone, and on the strict two-row boundary when the third label is bounded. Coincident positive limiting weights and unbounded sublinear third labels remain outside the uniform statements proved here. No SU(3) bound state is constructed.

## Result

Let $K$ be a compact subset of

$$
\{u\in\mathbb R^3:u_1>u_2>u_3>0\}.
$$

Suppose $m=(m_1,m_2,m_3)$ consists of dominant nonnegative integers with common parity, and $m/k\in K$. In the physical ordinary SU(2) sector,

$$
\boxed{
e_2(m_1,m_2,m_3,0)
\le F(m_1,m_2,m_3)+C_K k^{1/3}.
}
\tag{1}
$$

Here $F$ is the exact classical function from [su2-classical-minimum.md](su2-classical-minimum.md). The constant is uniform in $k$ and $m/k\in K$.

More generally, let $\eta$ be a fixed normalized gauge-singlet fermionic highest vector of Spin(9) weight $\sigma$. The same construction has exact type

$$
\mu=(m_1,m_2,m_3,0)+\sigma
$$

and energy at most $F(m)+C_Kk^{1/3}$. Since $\sigma$ is fixed and $F$ is smooth and homogeneous of degree $4/3$ on the positive octant, this also equals an upper bound $F(\mu_1,\mu_2,\mu_3)+O_K(k^{1/3})$. This bounded type shift does not by itself prove admission into a prescribed superspin channel or a prescribed conjugation sign.

## Trial

Write the scaled coordinate as a real $9\times3$ matrix $Y$. Pair its first six rows into

$$
Z_{ia}=Y_{2i-1,a}+iY_{2i,a},\qquad 1\le i,a\le3,
$$

and denote its last three real rows by $C$. Define

$$
\Delta_1=\sum_aZ_{1a}^2,\qquad
\Delta_2=\det\bigl((ZZ^t)_{\{1,2\},\{1,2\}}\bigr),\qquad
D=\det Z,
$$

$$
P_m=\Delta_1^{(m_1-m_2)/2}
\Delta_2^{(m_2-m_3)/2}D^{m_3}.
\tag{2}
$$

The existing exact-type construction proves that $P_m$ is gauge invariant, harmonic on $\mathbb R^{27}$, and a highest vector of weight $(m_1,m_2,m_3,0)$. If $q_1\ge q_2\ge q_3$ are the eigenvalues of $Y^tY$, it also proves

$$
|P_m(Y)|^2\le\prod_iq_i^{m_i}.
\tag{3}
$$

Put $u=m/k$, and let $q^*=q^*(u)$ be the unique minimizer of

$$
\frac12\sum_i\frac{u_i^2}{q_i}+\sum_{i<j}q_iq_j.
$$

The classical minimization gives $q_1^*>q_2^*>q_3^*>0$. The minimizer depends smoothly on $u$, and $q^*(K)$ is compact in this strict region. Choose a smooth scalar cutoff $\chi_u(q)$ equal to one in a fixed-size neighborhood of $q^*(u)$ and supported in a slightly larger regular shape neighborhood; all its derivatives needed below are uniformly bounded for $u\in K$. Set

$$
A_{m,u}(Y)=\chi_u(q(Y))\exp\left[-\frac12\sum_i\frac{m_iq_i(Y)}{q_i^*}\right],
\qquad f_{m,u}=A_{m,u}P_m.
\tag{4}
$$

Because the cutoff stays in the strict positive shape region, (4) is smooth and compactly supported. Its exact type and gauge invariance are preserved. Unlike the earlier leading-order proof, no auxiliary sublinear localization exponent is needed.

## Maximum

On the support of the trial, define the phase, with value $-\infty$ at a zero of $P_m$,

$$
\Phi_{m,u}(Y)=\log|P_m(Y)|^2-\sum_i\frac{m_iq_i(Y)}{q_i^*}.
\tag{5}
$$

Equation (3) and $\log t-t+1\le0$ show that

$$
\Phi_{m,u}(Y)\le H_{m,u}^*
:=\sum_i m_i(\log q_i^*-1).
\tag{6}
$$

Since every $m_i$ is positive, equality forces $q=q^*$. Since all three exponents in (2) are positive for sufficiently large $k$, equality also forces equality separately in the three polynomial bounds used to prove (3).

The equality set can be described without an angular integration formula. For a real positive semidefinite matrix $S=YY^t$, $|\Delta_1|$ is the difference of the two eigenvalues of its compression to the first coordinate two-plane. The compression eigenvalues lie between zero and $q_1^*$. Thus $|\Delta_1|=q_1^*$ means that this two-plane contains a $q_1^*$ eigenvector and a kernel vector. A rotation in that plane and an orthogonal color change put its two rows in the form $(\sqrt{q_1^*},0,0)$ and zero. Orthogonality to the top spatial eigenvector then makes the first color entry of every other row vanish.

In these coordinates $\Delta_2=q_1^*\sum_aZ_{2a}^2$. The same two-dimensional compression argument for the residual rank-two matrix identifies the $q_2^*$ eigenvector in the second coordinate two-plane. A rotation there and a residual orthogonal color change put the second complex row in the form $(0,\sqrt{q_2^*},0)$. Finally $|D|^2=q_1^*q_2^*q_3^*$ forces the remaining rank-one vector into the third coordinate two-plane; the inactive real rows vanish.

Consequently the full maximum set is

$$
\mathcal M_u=
\left\{
Z=\operatorname{diag}(e^{i\theta_i}\sqrt{q_i^*})R,
\quad C=0:
\theta\in\mathbb T^3,\ R\in O(3)
\right\}.
\tag{7}
$$

Its finite identifications do not affect the following local argument. It is a compact smooth manifold of dimension six. Spatial phase rotations and orthogonal color transformations preserve the phase, including the absolute determinant factor under color reflections, so it suffices to calculate the Hessian at $Z=\operatorname{diag}(s_i)$ with $s_i=\sqrt{q_i^*}$.

## Hessian

For this section abbreviate $q_i=q_i^*$ and $\omega_i=m_i/q_i$. Write a perturbation as

$$
Z=\operatorname{diag}(s_i)+t(U+iV),\qquad C=tC_0,
$$

where $U,V,C_0$ are real matrices. The coefficient of $t^2$ in the Taylor expansion of (5) is as follows.

The diagonal and inactive contributions are

$$
-2\sum_i\omega_iU_{ii}^2
-\sum_i\omega_i\sum_r(C_0)_{ri}^2.
\tag{8}
$$

For each pair $i<j$, its real off-diagonal contribution is

$$
-\frac{m_i-m_j}{q_i(q_i-q_j)}
\left(s_jU_{ij}+s_iU_{ji}\right)^2.
\tag{9}
$$

Its imaginary off-diagonal contribution is

$$
-a_{ij}V_{ij}^2-\omega_iV_{ji}^2
+\frac{2m_j}{s_is_j}V_{ij}V_{ji},
\qquad
a_{ij}=\omega_j+\frac{m_i-m_j}{q_i}.
\tag{10}
$$

The positive quadratic matrix in (10) has determinant

$$
a_{ij}\omega_i-\frac{m_j^2}{q_iq_j}
=(m_i-m_j)
\left(\frac{m_i}{q_i^2}+\frac{m_j}{q_iq_j}\right)>0.
\tag{11}
$$

For clarity, these formulas follow by expanding the eigenvalues of the real Gram matrix. Their first-order variation is $2s_iU_{ii}$, and their second-order coefficient is

$$
\sum_r(U_{ri}^2+V_{ri}^2+(C_0)_{ri}^2)
+\sum_{j\ne i}\frac{(s_iU_{ij}+s_jU_{ji})^2}{q_i-q_j}.
\tag{12}
$$

The coefficient of $t^2$ in $\log|P_m|^2$ is

$$
-\sum_i\frac{m_i}{q_i}(U_{ii}^2-V_{ii}^2)
+\sum_{i<j}\left[
\frac{m_i-m_j}{q_i}(U_{ij}^2-V_{ij}^2)
-\frac{2m_j}{s_is_j}(U_{ij}U_{ji}-V_{ij}V_{ji})
\right].
\tag{13}
$$

Subtracting the $\omega_i$-weighted sum of (12) from (13) gives (8)–(10). The linear terms cancel.

Equations (8)–(11) show that the kernel is exactly the three diagonal imaginary directions and the three directions

$$
U_{ij}=s_i\alpha_{ij},\qquad
U_{ji}=-s_j\alpha_{ij}.
$$

These are precisely the tangent vectors of (7). Every other direction has strictly negative curvature. After division of the phase by $k$, the negative normal Hessian is uniformly positive definite for $u\in K$. This proves that the maximum is Morse–Bott, with normal dimension $27-6=21$.

## Laplace estimate

Let $\mathbb E_{m,u}$ denote expectation against the normalized scalar density $|f_{m,u}|^2dY$. The maximum classification and Hessian computation give the uniform estimates

$$
\|f_{m,u}\|^2
=e^{H_{m,u}^*}k^{-21/2}
\left[a_0(u)+O_K(k^{-1})\right],
\qquad \inf_{u\in K}a_0(u)>0,
\tag{14}
$$

$$
\mathbb E_{m,u}(q_i-q_i^*)=O_K(k^{-1}),\qquad
\mathbb E_{m,u}\bigl[(q_i-q_i^*)(q_j-q_j^*)\bigr]=O_K(k^{-1}).
\tag{15}
$$

Here is the relevant content of the Laplace argument. Cover the compact manifold (7) by finitely many normal-coordinate charts with uniformly bounded smooth densities, and use a partition equal to one near the manifold. Rescale the 21 normal coordinates by $k^{-1/2}$. The leading density is a nondegenerate Gaussian whose coefficients vary smoothly with $u$ and the point of the maximum manifold. The degree-three phase term and degree-one volume term are odd, so their integrals have no order-$k^{-1/2}$ contribution. This gives (14). For the first expression in (15), the observable vanishes on the maximum manifold, and its linear normal term is also odd; its first nonzero integral is of order $k^{-1}$. The second expression starts at quadratic normal order and has the same bound. Uniform negative curvature controls the Taylor remainder and the Gaussian tails. Outside a fixed tubular neighborhood, compactness and the equality classification give a uniform strict phase loss, so the remaining contribution is exponentially small. Zeros of the polynomial are in this latter region and need no logarithmic regularity.

In particular the cutoff derivative support has exponentially small mass relative to (14), even after multiplication by any fixed power of $k$.

## Energy

For a harmonic polynomial $P$ and a real smooth compactly supported amplitude $A$, integration by parts gives

$$
\int|\nabla(AP)|^2=\int|P|^2|\nabla A|^2.
\tag{16}
$$

The eigenvalue derivative identity $\nabla q_i\cdot\nabla q_j=4q_i\delta_{ij}$ implies, away from the cutoff derivative support,

$$
|\nabla\log A_{m,u}|^2
=\sum_i\frac{m_i^2q_i}{(q_i^*)^2}.
$$

Equations (15)–(16), with the exponentially small cutoff terms retained and estimated, therefore give

$$
\frac12\frac{\|\nabla f_{m,u}\|^2}{\|f_{m,u}\|^2}
=\frac{k^2}{2}\sum_i\frac{u_i^2}{q_i^*}+O_K(k),
\tag{17}
$$

$$
\mathbb E_{m,u}\left[\sum_{i<j}q_iq_j\right]
=\sum_{i<j}q_i^*q_j^*+O_K(k^{-1}).
\tag{18}
$$

Multiply the normalized scalar vector by a fixed normalized color and Spin(9) singlet $s$, and dilate to physical coordinates by $X=k^{1/3}Y$. The kinetic form scales by $k^{-2/3}$ and the quartic potential by $k^{4/3}$. The Yukawa expectation is zero pointwise: its coefficient linear in each spatial row transforms as a color adjoint, while a color-singlet fermionic vector has no invariant adjoint expectation. This argument also applies to the fixed highest vector $\eta$ described after (1).

The resulting physical Rayleigh quotient is

$$
k^{4/3}\left[
\frac12\sum_i\frac{u_i^2}{q_i^*}
+\sum_{i<j}q_i^*q_j^*
\right]+O_K(k^{1/3})
=F(m)+O_K(k^{1/3}).
\tag{19}
$$

The variational principle proves (1) and its fixed-seed extension.

## Bounded third label

There is a second uniform statement at the rank-two boundary. Fix $R<\infty$ and a compact set $K_2\subset\{(a,b):a>b>0\}$. If $m$ has the same polynomial parity as before, $r=m_3\le R$, and $(m_1/k,m_2/k)\in K_2$, then

$$
\boxed{
e_2(m_1,m_2,r,0)\le F(m_1,m_2,r)+C_{K_2,R}k^{1/3}.
}
\tag{20}
$$

The same fixed gauge-singlet fermionic seed extension holds.

Put $n_1=m_1-r$, $n_2=m_2-r$. These two integers are even, and the exact identity

$$
P_m=P_{(n_1,n_2,0)}D^r
\tag{21}
$$

separates a fixed-degree factor from the large polynomial. Let $(q_1^*,q_2^*)$ minimize the two-row classical objective for $u_i=n_i/k$, and let $q_3^*=0$. Fix $\beta>0$, and use

$$
A=\chi(q)\exp\left[-\frac12
\left(\frac{n_1q_1}{q_1^*}+
\frac{n_2q_2}{q_2^*}+k\beta q_3\right)\right].
\tag{22}
$$

The cutoff is one near $(q_1^*,q_2^*,0)$ and supported where the two large eigenvalues and the small eigenvalue remain separated. The zero eigenvalue of $Y^tY$ at rank two is simple, so all three eigenvalue functions are smooth in this neighborhood as functions of $Y$. In particular (22) is smooth through rank two; it need not vanish there.

Use the phase of $P_{(n_1,n_2,0)}$ with the exponential in (22), leaving $D^r$ as an amplitude. Its exact maximum is

$$
Z=\operatorname{diag}(e^{i\theta_1}s_1,e^{i\theta_2}s_2,0)R,
\qquad C=0,\quad R\in O(3),
\tag{23}
$$

where $s_i=\sqrt{q_i^*}$. The proof is the first two compression steps used for (7), followed by $q_3=0$. This maximum manifold has dimension five.

An explicit Hessian also proves normal nondegeneracy here. Write $Z=\operatorname{diag}(s_1,s_2,0)+t(U+iV)$, $C=tC_0$, and $\omega_i=n_i/q_i^*$ for $i=1,2$. The active diagonal and active pair $(1,2)$ are exactly (8)–(11), restricted to these two indices. The remaining quadratic terms are

$$
-\sum_{i=1}^2\left[
(\omega_i+k\beta)V_{i3}^2
+\omega_i(U_{3i}^2+V_{3i}^2)
+\omega_i\sum_r(C_0)_{ri}^2
\right]
-k\beta\left[U_{33}^2+V_{33}^2+\sum_r(C_0)_{r3}^2\right].
\tag{24}
$$

There is no $U_{13}^2$ or $U_{23}^2$ term: these are the two remaining infinitesimal color rotations in (23). Together with the active color rotation and the two phase rotations, they give exactly the five tangent zero directions. Every other direction has negative curvature of order $k$ uniformly on $K_2$.

For example, the second-order coefficient of the small eigenvalue is

$$
q_3(Y)=t^2\left[
U_{33}^2+V_{13}^2+V_{23}^2+V_{33}^2
+\sum_r(C_0)_{r3}^2
\right]+O(t^3).
\tag{25}
$$

Formula (24) follows either directly from the Gram eigenvalue expansion or by subtracting $k\beta$ times (25) after expanding the two active polynomial factors. Thus this is a Morse–Bott maximum with normal dimension 22.

At its canonical point,

$$
D=t\,s_1s_2(U_{33}+iV_{33})+O(t^2).
$$

After the normal rescaling $t\sim k^{-1/2}$, the fixed amplitude $|D|^{2r}$ contributes $k^{-r}$ times a nonzero even homogeneous polynomial of degree $2r$. Hence the normalized leading transverse measure is a Gaussian times this polynomial. The normalization is of order $e^{H^*}k^{-11-r}$ with a strictly positive uniform leading coefficient. The same oddness argument as for (15) gives

$$
\mathbb E(q_i-q_i^*)=O(k^{-1})\quad(i=1,2),
\qquad \mathbb E q_3=O(k^{-1}),
\tag{26}
$$

and quadratic shape moments are $O(k^{-1})$. The next term from the fixed polynomial amplitude is odd, so it does not create an order-$k^{-1/2}$ mean shift. There are finitely many integers $r\le R$, making these estimates uniform in $r$.

The harmonic identity is applied to the full harmonic polynomial $P_m$, not to a separately differentiated factor of (21). Its kinetic integrand is

$$
|\nabla\log A|^2
=\frac{n_1^2q_1}{(q_1^*)^2}
+\frac{n_2^2q_2}{(q_2^*)^2}+k^2\beta^2q_3.
$$

By (26), the last term costs $O(k)$ before physical dilation; the first two give the classical active kinetic energy with the same $O(k)$ error. The quartic expectation equals $q_1^*q_2^*+O(k^{-1})$. Thus the physical trial energy is

$$
F(n_1,n_2,0)+O_{K_2,R}(k^{1/3})
\le F(m_1,m_2,r)+O_{K_2,R}(k^{1/3}),
$$

where the last inequality is coordinatewise monotonicity of $F$. This proves (20).

## Signed threshold consequence

The [constant-seed parity construction](superspin-parity-seed.md) admits bounded-shift physical internal types for both signs and both Spin(9) weight lattices. Its integral positive-fourth-row formulas (9)–(11) use $P_{(a,b,c)}t_A$ with $t_A$ of weight $(2,1,1,1)$. Its half-integral formula (17a) uses $P_{(\widetilde a,b,c)}t_C$ with $t_C$ of weight $(3/2,1/2,1/2,1/2)$. The scalar polynomial labels differ from the dropped target rows by a bounded amount. Both seeds are constant gauge singlets, so (19) applies with no Yukawa expectation.

Consequently, when the scaled dropped rows $(\kappa_2/k,\kappa_3/k,\kappa_4/k)$ stay in a compact strict positive cone, the exact positive-superspin threshold satisfies

$$
\boxed{
\tau^W_{\kappa,\chi}
\le F(\kappa_2,\kappa_3,\kappa_4)+C_Kk^{1/3},
\qquad \chi=\pm1.
}
\tag{27}
$$

For integral $\kappa_4=0$, the two formulas (13)–(15) in the parity construction instead use the scalar seed and the constant seed $t_B$ of weight $(3,1,0,0)$. Their scalar third labels are in $\{0,1\}$. Equation (20) therefore proves (27) also when $(\kappa_2/k,\kappa_3/k)$ stays in a compact strict two-row cone and $\kappa_4=0$. More generally the same argument covers bounded fourth labels, using the appropriate positive or half-integral seed formula. The bounded label shifts change $F$ by $O(k^{1/3})$; at the rank-two boundary this follows directly from the classical two-row formula and its one-sided third-weight expansion.

These channel upper estimates concern actual essential thresholds by the established [superspin exterior equality](superspin-exterior-threshold.md), since $\kappa_3>2$ eventually. The ordinary channel construction in [su2-semiclassical-trial.md](su2-semiclassical-trial.md) gives the corresponding ordinary threshold upper bound in the same regimes.

## Scope

The common-parity hypothesis makes (2) a polynomial. It is an exact realization condition for this construction; the result does not assert that every physical type must satisfy it. The singlet construction realizes ordinary type $(m_1,m_2,m_3,0)$, while a fixed fermion seed shifts it by that seed's highest weight. Admission into a prescribed superspin channel and its conjugation sign use the constant-seed representation construction in the preceding section; they do not follow from the scalar energy estimate alone.

At a repeated positive limiting weight, (11) can lose its uniform lower bound and the maximum manifold changes dimension. The rectangular determinant calculation in [rectangular-threshold-remainder.md](rectangular-threshold-remainder.md) handles one such stratum, but the proof above does not provide a uniform bound across stratum transitions. In particular, $m/k\to(a,a,c)$ with unbounded subleading $m_1-m_2$ is not covered by declaring that difference bounded. Similarly, the boundary theorem (20) treats bounded $m_3$; it does not treat every sequence with $m_3=o(k)$.
