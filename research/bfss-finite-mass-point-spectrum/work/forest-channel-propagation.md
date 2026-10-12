# Rank-two channel propagation

Sixteenth-batch continuation: [Rank-two continuum propagation](child-continuum-propagation.md) localizes these actual maps, proves Schwartz regularity of every positive eigenvector, and establishes reduced limiting absorption and $CR$ local smoothing through every compact positive-energy interval. Its child uncertainty estimate retains the finite point component and the exact projection-induced support loss.

## Result

The actual $SU(2)$ frame admits a free comparison that proves a finite first physical-radius moment for every positive-energy eigenstate. The comparison uses the explicit change between its nine axial slices. It does not invert the Gram matrix, discard the retained core, or assume a moment of the coefficient being estimated.

**Theorem.** Let $H_2$ be the canonical physical $SU(2)$ BFSS Hamiltonian in the normalization of this unit. If

$$
H_2\psi=\varepsilon\psi,
\qquad \psi\in\mathcal H_2,
\qquad \varepsilon>0,
$$

then

$$
\boxed{\quad \int r(X)|\psi(X)|^2\,dX<\infty.\quad}
\tag{1}
$$

For any fixed sufficiently large frame radius $R_0$, the proof gives

$$
\|r^{1/2}\psi\|
\le C_{R_0}(1+\sqrt\varepsilon)\|\psi\|.
\tag{2}
$$

The integration and norm in these formulas are physical, including gauge invariance and the fermionic fiber. Constants are fixed-rank constants. The result does not assert absence of positive eigenvalues, and it does not address the large-rank existence question on its own.

The uniform energy dependence also implies finite total positive point multiplicity in every bounded interval $(0,E]$, by local Rellich compactness and uniform tails. The corollary below excludes positive-point accumulation at zero without asserting a gap in the continuous spectrum.

The inputs are the complete all-form row, form-domain map, and discarded-vector moment of [Common-frame connection](common-frame-connection.md), the exact commuting-background cancellation in [Ordered line remainder row](block-line-row.md), and the free Dirac division theorem in [Root threshold propagation](root-threshold-propagation.md). The new ingredient is the concrete Gram and connection comparison proved below. This note belongs to the fifteenth exploration batch.

## Nine-axis frame

Use an orthonormal color basis $(T_1,T_2,H)$ of $\mathfrak{su}(2)$. Write $r^2=\sum_i\|X_i\|^2$. Choose a nonnegative smooth function $f$ which vanishes for $s\le1/4$ and is positive for $s\ge1/3$, with a harmless adjustment of these constants if desired. Set

$$
\omega_e(X)=
\frac{f(\|X_e\|/r)}
 {\bigl(\sum_{j=1}^9 f(\|X_j\|/r)^2\bigr)^{1/2}},
\qquad e=1,\ldots,9.
\tag{3}
$$

Since some $\|X_e\|/r\ge1/3$, the denominator is uniformly positive. These functions are smooth away from $X=0$: each potentially nonsmooth norm is composed with a function constant near zero. They satisfy

$$
\sum_e\omega_e^2=1,
\qquad \sum_e|\nabla\omega_e|^2\le C/r^2.
\tag{4}
$$

On the support of $\omega_e$, the two eigenvalues of $X_e$ have a gap at least a fixed multiple of $r$. Thus there is one ordered binary cut, of type $1+1$, for every active axis. Gap labels are unnecessary at rank two.

Let $\rho_0(r/R_0)^2+\rho_1(r/R_0)^2=1$, where $\rho_0=1$ below $R_0$ and $\rho_0=0$ above $2R_0$. Define

$$
a_0=\rho_0(r/R_0),
\qquad a_e=\rho_1(r/R_0)\omega_e.
\tag{5}
$$

Apply the actual common-frame construction with these scalar weights. Its proofs use the quadratic identity, derivative budget, and ordered-gap support, all supplied by (4). They therefore apply to this frame with fixed-rank constants. Denote its maps and operators by

$$
F=\mathcal A V,
\qquad Vu=(a_0u,a_1u,\ldots,a_9u),
\qquad G=FF^*,
$$

$$
\mathcal C_\alpha=[Q_\alpha,V]V^*
 +V[Q_\alpha,V]^*,
\qquad K_\alpha=\mathcal A\mathcal C_\alpha\mathcal A^*.
\tag{6}
$$

The component extraction keeps its fixed fast gate $\zeta_e$, supported in $|t_e|<2$, and the slow collar from the common-frame construction. The collar is identically one on every analyzed branch and on the relevant scalar-derivative support.

In each exterior branch the slow color algebra consists only of the Cartan center. Consequently

$$
[b_i,b_j]=0,
\qquad \sigma_e=1,
\qquad E_{e,\alpha}\chi_e=0,
\qquad W_{e,\alpha}=0.
\tag{7}
$$

Here $\sigma_e$ is the common spectral-band cutoff, $E_{e,\alpha}$ is the frozen fast charge, and $W_{e,\alpha}$ is the full diagonal correction, including Berry connection. Equation (7) follows from the actual commuting calculation, not from dropping the normal section derivative. Those derivatives remain in the known complete source.

Let $D_\alpha$ denote the standard free center charge on $\mathbb R^9$, with

$$
D_\alpha^2=-\tfrac12\Delta_c.
\tag{8}
$$

The canonical coefficient charge is $Q_\alpha$ on the core and $D_\alpha$ on the nine exterior branches. For every physical form vector $u$, the actual coefficients $\eta=Fu$ obey

$$
\eta_0\in D(q_2),
\qquad \eta_e\in H^1(\mathbb R^9),
\qquad
\|\eta_f\|_{H^1}\le C_{R_0}
 \bigl(q_2[u]^{1/2}+\|u\|\bigr).
\tag{9}
$$

The subscript $f$ denotes the entire nine-component exterior vector. The zero extension in (9) is the one in the common-frame construction. All actual exterior coefficients vanish near their ordering plane and near $c=0$.

## Exact slice transition

In the $e$ slice write

$$
X_i=c_iH+t_i^1T_1+t_i^2T_2,
\qquad t_e=0,
\qquad c_e>0.
\tag{10}
$$

Put $b=|c|$. On each active chart $c_e\ge c_*b$, for a fixed $c_*>0$, after enlarging the radius threshold to absorb the bounded fast gate. The physical half-density in this slice is a constant times $c_e$.

Suppose the $f$ chart is also active. Its positive longitudinal coordinate is exactly

$$
c'_i=
\frac{c_fc_i+t_f\mathbin{\cdot}t_i}
 {\sqrt{c_f^2+|t_f|^2}}.
\tag{11}
$$

Let $s=\operatorname{sgn}c_f$. Compose the negative-sign case with the constant Weyl transformation, so that both coordinates are compared on the same Cartan cover. Then

$$
sc'=c+\delta(c,t),
\qquad
|\delta(c,t)|\le C|t|^2/b,
\qquad
|\partial_c\delta(c,t)|\le C|t|^2/b^2.
\tag{12}
$$

The derivative in (12) holds with $t$ fixed. The corresponding transverse transformation has the expansion

$$
t'=L_{ef}(c)t+\mathcal T(c,t),
\qquad
|\mathcal T(c,t)|\le C|t|^2/b.
\tag{13}
$$

The estimates are uniform on enlarged angular collars. The linear map, after the same constant Weyl adjustment, is the change from the constraint $t_e=0$ to the constraint $t'_f=0$:

$$
t'_i=t_i-\frac{c_i}{c_f}t_f.
\tag{14}
$$

It acts on each of the two color copies. It preserves the normal vector $P_{c^\perp}t$ and has absolute determinant $|c_e/c_f|$ on each eight-dimensional copy. A smooth color rotation realizing the exact transition differs from its constant value at $t=0$ by $O(|t|/b)$; its fermionic implementer has the same bound.

These statements follow directly by rotating the nonzero color vector $X_f$ onto the positive $H$ axis. The denominators in that rotation are bounded below by $c_*b$. In particular its derivatives on the fixed fast gate are uniformly controlled. The exact flat-coordinate transition has half-density

$$
h_{ef}(c,t)=\frac{c_e}{\sqrt{c_f^2+|t_f|^2}},
\qquad
h_{ef}(c,0)=|c_e/c_f|.
\tag{15}
$$

This factor is essential to the leading overlap below.

## Common Gaussian and Weyl phase

The bosonic frozen vacuum is explicit. On one eight-dimensional transverse color copy the kinetic matrix, its inverse, and Gaussian precision are

$$
G_e=I+\frac{c_\perp c_\perp^t}{c_e^2},
\qquad
G_e^{-1}=I-\frac{c_\perp c_\perp^t}{b^2},
\qquad
M_e=\nu b\,G_e^{-1},
\tag{16}
$$

where $\nu>0$ is the fixed normalization of the root frequency. The quadratic potential matrix is $(\nu b)^2G_e^{-1}$, so $M_eG_eM_e$ equals that potential matrix. With both transverse color copies the normalized bosonic section is

$$
\chi_e^B(c,t)=
\pi^{-4}(\det M_e)^{1/2}
\exp\left[-\frac12\sum_{a=1}^2
 (t^a)^tM_et^a\right],
$$

$$
\det M_e=(\nu b)^8c_e^2/b^2.
\tag{17}
$$

The precision is uniformly comparable to $bI$ on the angular collar. Equations (14), (16), and (17) give the exact linear-transition identity

$$
|c_e/c_f|\,\chi_f^B(c,L_{ef}(c)t)
=\chi_e^B(c,t).
\tag{18}
$$

The equality uses both the invariant normal quadratic form and the normalization; equality of the exponents alone would be insufficient.

For the fermions, use real symmetric gamma matrices in nine dimensions. The fast vacuum line is

$$
\mathcal L(c)=\det E_-(\gamma\mathbin{\cdot}\widehat c)
\subset\Lambda^8\mathbb R^{16}.
\tag{19}
$$

It has a global smooth real unit section on $S^8$. Indeed its real determinant line is orientable because $H^1(S^8;\mathbb Z_2)=0$; equivalently, the connected $\operatorname{Spin}(8)$ stabilizer acts with determinant $+1$. A normalized real section has zero Berry form. This is the commuting phase used by the common fast section, up to harmless constant chart phases.

The possible sign under the Weyl involution is constant and can be retained explicitly. Normalize the real fermions as $\lambda_{A\beta}=\sqrt2\theta_{A\beta}$. The color rotation $\operatorname{diag}(1,-1,-1)$ has gauge implementer

$$
U_w=\prod_{\beta=1}^{16}
 (\lambda_{2\beta}\lambda_{3\beta})
=C_f\Pi_s,
\qquad
C_f=\prod_\beta\lambda_{2\beta},
\qquad
\Pi_s=\prod_\beta\lambda_{3\beta}.
\tag{20}
$$

Both factors are Hermitian involutions. Their product squares to one, as required by the trivial action of the $SU(2)$ center on sixteen adjoint fermion copies. The fast factor interchanges creation and annihilation operators, and hence

$$
C_f\chi_F(c)=s_0\chi_F(-c),
\qquad s_0\in\{1,-1\}
\tag{21}
$$

with $s_0$ constant by continuity. The coefficient Weyl matrix is therefore

$$
W=s_0\Pi_s,
\qquad W^2=I,
\qquad W\mathsf c_{\alpha i}W^*=-\mathsf c_{\alpha i},
\tag{22}
$$

where $\mathsf c_{\alpha i}$ is any free-center Clifford coefficient. The possible real-line sign on $\mathbb{RP}^8$ is fully represented by this constant $W$.

The residual Cartan $U(1)$ ambiguity contributes no phase: its fast generator is the occupation number minus eight and annihilates the eight-filled vacuum. There is also a stronger local overlap fact. If $J_n\xi=\chi_F(n)\otimes\xi$ and $g=\exp(\theta_aG_a)$ is a small color rotation, then

$$
\|J_{n'}^*U_gJ_n-I\|
\le C\bigl(|\theta|^2+|n'-n|^2\bigr).
\tag{22a}
$$

Indeed every off-Cartan infinitesimal generator is odd in the fast fermions and has zero matrix element between any two such even vacua, while the Cartan generator annihilates each vacuum. The linear term in $U_g$ vanishes. The remaining zeroth-order overlap is real and satisfies $\langle\chi_F(n'),\chi_F(n)\rangle=1-\tfrac12\|\chi_F(n')-\chi_F(n)\|^2$. Smoothness on $S^8$ proves (22a), uniformly on the full slow fermion module. The kernel estimate below needs only its weaker linear bound.

It is convenient to lift each ordered coefficient to

$$
\mathcal H_W=
\{v\in L^2(\mathbb R^9;\mathcal F_s):
 v(-c)=Wv(c)\}.
\tag{23}
$$

The lift is $2^{-1/2}\eta_e(c)$ for $c_e>0$ and $2^{-1/2}W\eta_e(-c)$ for $c_e<0$. It is a unitary map from the ordered half-space $L^2$ to $\mathcal H_W$. The half-density remains positive, $|c_e|$, on this cover; extending it as the signed function $c_e$ would introduce an artificial sign. The involution $v(c)\mapsto Wv(-c)$ commutes with every free charge, so $D_\alpha$ restricted to $H^1\cap\mathcal H_W$ is self-adjoint.

There is no assertion that zero extension of an arbitrary half-space $H^1$ vector lies in global $H^1$. The actual coefficients and sources vanish on an angular neighborhood of $c_e=0$, so their lift does preserve $H^1$ and intertwines the free charge. All compressed kernels have the same collar on both sides. Consequently their lifted bounded operators are defined on the full $\mathcal H_W$ even when a test vector is nonzero at the ordering plane. The comparisons below concern these operators on $H^1\cap\mathcal H_W$.

## Kernel comparison

Let $\mathcal K_f=\mathcal H_W^{\oplus9}$ and $T_\alpha=\operatorname{diag}(D_\alpha)$. Use the preceding lifts on the exterior blocks of $G$ and $K_\alpha$, without changing their notation. On the Cartan cover set

$$
\omega_e(c)=
\frac{f(|c_e|/b)}
 {\bigl(\sum_jf(|c_j|/b)^2\bigr)^{1/2}}.
\tag{24}
$$

Outside a fixed ball these give a smooth even Parseval column. Extend that column smoothly across the ball while preserving $\sum_e\omega_e^2=1$. For example, interpolate its nonnegative entries with the strictly positive constant column and normalize. Write $I$ for the resulting multiplication isometry $\mathcal H_W\to\mathcal K_f$. It commutes with radial weights and preserves $H^1$.

The exact free-frame connection and corrected free charge are

$$
C_{I,\alpha}=[T_\alpha,I]I^*
 +I[T_\alpha,I]^*,
\qquad M_\alpha=T_\alpha-C_{I,\alpha}.
\tag{25}
$$

They satisfy

$$
M_\alpha I=ID_\alpha,
\qquad I^*M_\alpha=D_\alpha I^*.
\tag{26}
$$

Thus $\operatorname{ran}I$ reduces $M_\alpha$. This is the exact scalar-frame identity; no inverse overlap matrix occurs.

**Kernel lemma.** For every $\xi\in H^1\cap\mathcal K_f$,

$$
\boxed{
\begin{aligned}
\|b^{1/2}(G_{ff}-II^*)\xi\|
&\le C_{R_0}\|\xi\|_{H^1},\\
\|b^{3/2}(K_{ff,\alpha}-C_{I,\alpha})\xi\|
&\le C_{R_0}\|\xi\|_{H^1}.
\end{aligned}}
\tag{27}
$$

More precisely, if the output is restricted to $b\ge R_*\ge C R_0$, each right side can be replaced by

$$
C\left(R_*^{-1}\|\xi\|
 +R_*^{-3/2}\|\nabla\xi\|\right).
\tag{28}
$$

Here the constant in the exterior estimate is independent of $R_*$.

**Proof.** Work first with a smooth coefficient and one pair of active axes. Pull the $f$ input into the $e$ slice. The exact Gram block has the form

$$
(G_{ef}\xi_f)(c)
=\int_{\mathbb R^{16}}
 H_{ef}(c,t)\xi_f(c+\delta(c,t))\,dt.
\tag{29}
$$

Constant Weyl matrices in the negative-sign patch have been removed using (23). The kernel contains the two scalar weights, two fixed fast gates, both section factors, the exact half-density, and the finite-dimensional gauge spin rotation. The half-space lift factors cancel between its input and output. On the overlap collar (18) makes the leading kernel

$$
H_{ef}^0(c,t)=
\omega_e(c)\omega_f(c)|\chi_e^B(c,t)|^2I_{\mathcal F_s}.
\tag{30}
$$

The fermionic inner product in this leading expression is exactly the identity on the slow fiber. In particular

$$
\int H_{ef}^0(c,t)\,dt
=\omega_e(c)\omega_f(c)I_{\mathcal F_s}.
\tag{31}
$$

The error is bounded, for some fixed integer $m$ and $a>0$, by

$$
\|H_{ef}(c,t)-H_{ef}^0(c,t)\|
\le Cb^{8-3/2}
 (1+|\sqrt b\,t|)^m e^{-ab|t|^2}.
\tag{32}
$$

Here is the scaling of every term in (32). The spin rotation changes by $O(|t|/b)$. The nonlinear transverse-coordinate remainder in (13), inserted into a Gaussian whose logarithmic fast derivative is $O(b|t|)$, gives $O(|t|^3)$ times a Gaussian with a slightly smaller exponent. The changes of $c$, half-density, Gaussian normalization, and fermionic section are bounded by $O(|t|^2/b^2)$, or better. The scalar weights differ from their Cartan values by $O(|t|^2/b^2)$, since $\|X_i\|^2=c_i^2+|t_i|^2$. At $t=b^{-1/2}s$, the two largest terms are $b^{-3/2}|s|$ and $b^{-3/2}|s|^3$. The normalization of the product of the sixteen-dimensional Gaussians is $O(b^8)$. Fixed fast-gate tails are exponentially small and can be absorbed into (32), including the extension of (30) beyond the gated domain.

For completeness these estimates are uniform, rather than merely formal expansions: on the enlarged angular collar all rational transition denominators are at least $c_*b$; on $|t|\le2$ their Taylor remainders have the indicated bounds. The quadratic forms along the interpolation from $L_{ef}t$ to the exact transition remain bounded below by $ab|t|^2$ when $R_*$ is sufficiently large. Outside the fixed gate, decrease $a$ and use its Gaussian tail. The scalar weights and their derivatives extend by zero smoothly across inactive angular regions. In the comparison one can use finitely many larger sign collars covering the supports of the exact and leading kernels.

The connection block is obtained from (29) by inserting

$$
[Q_\alpha,a_e]a_f-a_e[Q_\alpha,a_f]
\tag{33}
$$

before the change of slice. At $t=0$, the derivative of a scalar axis weight has only a Cartan component. Its leading compression is precisely

$$
[D_\alpha,\omega_e]\omega_f
 -\omega_e[D_\alpha,\omega_f]
=(C_{I,\alpha})_{ef}.
\tag{34}
$$

The Cartan derivative has size $O(b^{-1})$, and the normal derivative has size $O(|t|/b^2)$. Combining this with (32), its exact kernel $J_{ef,\alpha}$ and leading kernel

$$
J_{ef,\alpha}^0(c,t)
=(C_{I,\alpha})_{ef}(c)|\chi_e^B(c,t)|^2
$$

satisfy

$$
\|J_{ef,\alpha}-J_{ef,\alpha}^0\|
\le Cb^{8-5/2}
 (1+|\sqrt b\,t|)^m e^{-ab|t|^2}.
\tag{35}
$$

No derivative of $\xi$ has yet been taken. Equations (32) and (35), after the respective output weights in (27), both have integrable amplitude $O(b^{-1})$.

The remaining error is the small translation of the input. Use

$$
\xi(c+\delta)-\xi(c)
=\int_0^1\delta\mathbin{\cdot}
 \nabla\xi(c+\theta\delta)\,d\theta.
\tag{36}
$$

At fixed gated $t$, the map $c\mapsto c+\theta\delta(c,t)$ is a uniformly controlled change of variables on the enlarged cone, with Jacobian $1+O(|t|^2/b^2)$ and comparable input and output radii. One may extend $\delta$ by an angular cutoff before making this change; the added derivative has the same bound. A radial cutoff below the enlarged exterior threshold makes it a global perturbation of the identity with Lipschitz norm less than $1/2$.

The positive Gaussian majorant

$$
p_b(t)=Cb^8(1+|\sqrt b\,t|)^m e^{-ab|t|^2}
$$

has bounded integral, and

$$
\int p_b(t)\,b|\delta(c,t)|^2\,dt
\le Cb^{-3}.
\tag{37}
$$

Indeed (12) gives $b|\delta|^2\le C|t|^4/b$, whose Gaussian average is $O(b^{-3})$. Cauchy--Schwarz in $t$, followed by the preceding change of variables in $c$, bounds the translated Gram term by $CR_*^{-3/2}\|\nabla\xi\|$. For the connection the squared weight is $b^3$ and its leading coefficient contributes $b^{-2}$, giving exactly the same expression (37). The amplitude errors give $CR_*^{-1}\|\xi\|$. Changes of $p_b$ under the same coordinate maps are harmless by radial comparability and a further decrease of $a$.

This proves (28), after summing the fixed nine-axis family. On a fixed output ball all weights are bounded. The actual Gram and connection operators and their free references are bounded on $L^2$. This proves (27) globally. Approximation by smooth equivariant coefficients extends the result to $H^1\cap\mathcal K_f$. $\square$

## Retained core and compatible range

The core is retained throughout. Every core-to-exterior Gram block is

$$
G_{e0}=\mathcal A_e a_ea_0.
\tag{38}
$$

Every core-to-exterior connection block is

$$
K_{e0,\alpha}
=\mathcal A_e\bigl([Q_\alpha,a_e]a_0
 -a_e[Q_\alpha,a_0]\bigr).
\tag{39}
$$

Their physical input lies where $r\le2R_0$. Extraction cannot increase the slow radius, so their exterior output satisfies $b\le2R_0$. Hence

$$
\|b^{1/2}G_{f0}\xi_0\|
 +\|b^{3/2}K_{f0,\alpha}\xi_0\|
\le C_{R_0}\|\xi_0\|
\tag{40}
$$

for every core $L^2$ vector. No compactness claim about the core operator is needed. The actual core coefficient $\eta_0=a_0u$ itself has compact physical radial support.

Let

$$
\Delta_u=(I-F^*F)u.
\tag{41}
$$

The common-frame discarded-vector estimate, together with synthesis by $V^*$, gives

$$
\|(R_0+r)^{1/2}\Delta_u\|
\le C_{R_0}\bigl(q_2[u]^{1/2}+\|u\|\bigr).
\tag{42}
$$

Since $\eta=Fu$,

$$
\eta-G\eta=F\Delta_u.
\tag{43}
$$

Weighted analysis is contractive up to a fixed harmless constant: the gated relation is $r^2=b^2+|t|^2$ and $b\le r$. Thus (40)--(43) imply

$$
\|b^{1/2}(\eta_f-G_{ff}\eta_f)\|
\le C_{R_0}\bigl(q_2[u]^{1/2}+\|u\|\bigr).
\tag{44}
$$

Apply the first kernel estimate to the actual $H^1$ coefficient from (9). Its departure from the exact free-frame range is

$$
z=(I-II^*)\eta_f
 =(\eta_f-G_{ff}\eta_f)
 +(G_{ff}-II^*)\eta_f.
\tag{45}
$$

Therefore

$$
\boxed{
\|b^{1/2}z\|
\le C_{R_0}\bigl(q_2[u]^{1/2}+\|u\|\bigr).
}
\tag{46}
$$

This is the compatible-range step. It neither asserts a lower frame bound on arbitrary coefficients nor assumes a first moment of $\eta_f$.

## Propagation of the actual equation

Fix a unit-spinor physical charge $Q_\alpha$. Suppose first that

$$
Q_\alpha u=qu,
\qquad q\ne0,
\qquad u\in D(q_2).
\tag{47}
$$

The complete common-frame equation is

$$
(D_\alpha^0-K_\alpha)\eta=q\eta+e_\alpha,
\qquad
\|b^{3/2}e_{f,\alpha}\|
\le C_{R_0}\bigl(q_2[u]^{1/2}+\|u\|\bigr).
\tag{48}
$$

The complete source in (48) includes scalar geometry through the discarded vector, fast gates, normal section derivatives, and the actual charge remainder. The common-band diagonal term is zero by (7). Projecting to exterior components and using (25) gives the exact equation

$$
(M_\alpha-q)\eta_f=h_\alpha,
$$

$$
h_\alpha=e_{f,\alpha}
 +(K_{ff,\alpha}-C_{I,\alpha})\eta_f
 +K_{f0,\alpha}\eta_0.
\tag{49}
$$

The second kernel estimate, (9), and (40) now show

$$
\|b^{3/2}h_\alpha\|
\le C_{R_0}\bigl(q_2[u]^{1/2}+\|u\|\bigr).
\tag{50}
$$

All terms also belong to unweighted $L^2$. Set $v=I^*\eta_f$. The exact synthesis identity (26) yields

$$
(D_\alpha-q)v=I^*h_\alpha.
\tag{51}
$$

Here $v\in H^1\cap\mathcal H_W$; in particular it is an actual $L^2$ solution of (51). The free Dirac division theorem in dimension nine therefore gives

$$
\|b^{1/2}v\|
\le C\|b^{3/2}I^*h_\alpha\|
\le C\|b^{3/2}h_\alpha\|.
\tag{52}
$$

The constant is independent of nonzero $q$, and restriction to the Weyl-invariant reducing subspace does not alter the estimate. Since $\eta_f=Iv+z$, equations (46), (50), and (52) prove

$$
\|b^{1/2}\eta_f\|
\le C_{R_0}\bigl(q_2[u]^{1/2}+\|u\|\bigr).
\tag{53}
$$

Finally $u=F^*\eta+\Delta_u$. Weighted synthesis of the exterior coefficients uses $|t|\le2$, so $r\le(b^2+4)^{1/2}$. The actual core has $r\le2R_0$. Equations (42) and (53) consequently give

$$
\|r^{1/2}u\|
\le C_{R_0}\bigl(q_2[u]^{1/2}+\|u\|\bigr).
\tag{54}
$$

For a Hamiltonian eigenstate as in (1), use $Q_\alpha^2=H_2$ on the physical space and write

$$
\psi_\pm=\frac12
 \left(\psi\pm\varepsilon^{-1/2}Q_\alpha\psi\right).
\tag{55}
$$

These are orthogonal physical form vectors, $Q_\alpha\psi_\pm=\pm\sqrt\varepsilon\,\psi_\pm$, and $q_2[\psi_\pm]=\varepsilon\|\psi_\pm\|^2$. Apply (54) to each and add. This proves (1)--(2), with an absorbed absolute constant.

The same proof permits an inhomogeneous right side in (47), provided it is in $L^2$ and has a finite physical three-halves weight. Its weighted norm is added to the right side of (54). This extension follows from the weighted contraction of $F$ and does not require differentiating that source.

## Bounded-energy point multiplicity

**Corollary.** For every finite $E>0$, the actual $SU(2)$ Hamiltonian satisfies

$$
\boxed{
\sum_{\lambda\in\sigma_p(H_2)\cap(0,E]}
 \dim\ker(H_2-\lambda)<\infty.
}
\tag{56}
$$

In particular its positive eigenvalues have finite multiplicity, cannot accumulate at zero, and can accumulate only at infinity. If the positive point spectrum is nonempty, it has a strictly positive minimum. This is a statement about the point spectrum; it asserts no gap in the continuous spectrum and no absence of positive eigenvalues.

**Proof.** Fix $R_0$ once in (2). Every normalized eigenvector $\psi$ with $0<\varepsilon\le E$ satisfies

$$
\int r|\psi|^2\le M_E,
\qquad M_E=C_{R_0}^2(1+\sqrt E)^2.
\tag{57}
$$

Let $\chi_L(X)=\chi(r/L)$ be a smooth gauge-invariant cutoff, equal to one for $r\le L$ and zero for $r\ge2L$. The physical charge product rule and its Clifford symbol give

$$
q_2[\chi_L\psi]
=\|Q_\alpha(\chi_L\psi)\|^2
\le2E+C L^{-2}.
\tag{58}
$$

The cutoff preserves the canonical physical form domain: approximate $\psi$ in its charge form norm by physical smooth core vectors and use the bounded commutator $[Q_\alpha,\chi_L]$ to pass to the limit. At fixed rank the Yukawa multiplier $\mathcal Y(X)$ obeys $\|\mathcal Y(X)\|\le C r$, and the quartic potential $V$ is nonnegative. On the support of $\chi_L$, the canonical form identity therefore implies

$$
\frac12\|\nabla(\chi_L\psi)\|^2
\le q_2[\chi_L\psi]+CL\|\chi_L\psi\|^2
\le2E+C(L+L^{-2}).
\tag{59}
$$

This also proves the local $H^1$ assertion without assuming global kinetic regularity: apply the identity first to the cutoff core approximants. Their form-norm convergence and the bounded Yukawa term on $r\le2L$ make their gradients Cauchy. The closed kinetic form then gives (59) for the limiting cutoff vector.

For fixed $L$, (59) places all these cutoff eigenvectors in a bounded subset of $H^1_0(B_{2L};\mathcal F_2)$. The ambient bosonic dimension is $27$ and the fermion module $\mathcal F_2$ is finite-dimensional. Rellich compactness applies directly in the ambient space; restricting to its closed physical gauge-invariant subspace causes no quotient-boundary issue. Meanwhile (57) yields the uniform tail bound

$$
\|(1-\chi_L)\psi\|^2
\le \int_{r>L}|\psi|^2
\le M_E/L.
\tag{60}
$$

Local compactness and (60) make the family of all such normalized eigenvectors precompact in physical $L^2$. If the sum in (56) were infinite, self-adjointness would supply an infinite orthonormal family of eigenvectors with energies in $(0,E]$. Their mutual distance is $\sqrt2$, contradicting that precompactness. This proves (56). $\square$

## Scope of the forest step

For rank two, the retained core is compact in the only physical radius, every exterior canonical block is free, and the exact transition between any two active charts is the one-pair calculation (11). Those three facts are used separately in (40), (51), and the kernel lemma.

For a higher-rank adaptive forest, stopped cores have unrestricted spectator radius, terminal components can retain interacting child Hamiltonians, and different branches can use different binary trees. Neither the compact core row (40) nor the explicit one-pair overlap formula can be substituted unchanged in that situation. [Adaptive forest frame](adaptive-forest-frame.md) does supply the complete weighted source and weighted reconstruction defect there, but a corresponding actual cross-forest free comparison remains necessary. In particular this note does not turn norm-resolvent comparison or an abstract threshold decomposition into a large-rank point-spectrum exclusion.
