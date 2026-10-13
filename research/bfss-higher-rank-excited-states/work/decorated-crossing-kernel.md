# Decorated crossing kernel

Date: 2026-10-14. Status: exact finite-fiber splitting, kernel, and Yukawa observability identities, pending independent review. This extends the pure-bosonic source calculation in [the triangle–pair transition](triangle-pair-transition.md) to every Bose/Fermi decoration and the complete Cartan Clifford module. It does not establish a local passage coefficient, radiation positivity, or a BFSS eigenvalue conclusion.

The unit [ENTRY.md](../ENTRY.md) was reread in full. The source authority is unchanged from [input/README.md](../input/README.md). The actual coefficient calculation, including the gauge-spin contribution, is recorded in [the decorated Yukawa vertex](decorated-yukawa-vertex.md); the detailed Clifford defect calculation is in [the internal crossing algebra](internal-crossing-algebra.md). The result below uses these explicit coefficients, not a symmetry dimension count or an extrapolation from a pure-bosonic input.

## Result

Put

$$
c_1=-ae,\qquad c_2=z\eta,\qquad c_3=be,\qquad
s=a+b,\qquad a,b>0,\qquad |\eta|=1,\quad \eta\perp e,
$$

and remove the common factor $hz$ from the first transverse derivative of the actual order-$h$ resonant Hamiltonian. Define

$$
\lambda=\frac{s^3}{2a^3b^3},\qquad
c=\frac ab+\frac ba+1,\qquad
\beta^2=\frac{4\lambda c}{s}
=\frac{2s^2(a^2+ab+b^2)}{a^4b^4}.
\tag{1}
$$

Let $L$ be this derivative from both decorated triangle orientations into all other resonant root occupations. Let $L_D$ be its component into the double-short-pair occupation, and let $Y_T$ be the collinear resonant Cartan–root Yukawa operator on the triangle space.

* The complete derivative has a nonzero kernel:

    $$
    \ker L=\ker L_D,\qquad
    \dim_{\mathbb C}(\ker L\text{ before the Cartan factor})=256.
    \tag{2}
    $$

* The kernel is not preserved by the internal Yukawa operator. More strongly, for every vector in it, with arbitrary entanglement of fast and Cartan variables,

    $$
    \boxed{\|L_DY_T\psi\|^2=\beta^2\|\psi\|^2,\qquad \psi\in\ker L_D.}
    \tag{3}
    $$

    Consequently

    $$
    \boxed{\ker L_D\cap\ker(L_DY_T)=0.}
    \tag{4}
    $$

At equal unit spacing, $\lambda=4$ and $\beta^2=24$. Thus the scalar Gram identity and the Yukawa defect remain nondegenerate at the symmetric event. The one-dimensional fast pure-bosonic remainder found previously is one small intersection with the larger decorated kernel (2).

Equation (3) rules out a nonzero derivative-dark subspace invariant under $Y_T$ alone. It does not identify the complete time-dependent transport generator with $Y_T$ or determine the next nonzero oscillatory passage coefficient.

## Small factor

For an oriented edge $ab$, its one-quantum fiber is

$$
U_{ab}=\mathbb C^8_B\oplus\mathbb C^8_{F,ab},
\qquad \dim_{\mathbb C}U_{ab}=16.
$$

The fermions have the chirality fixed by the signed collinear center difference, as in the preceding transition note. The positive and negative labels in the following factorization refer to root charges, not to the chirality sign:

$$
\begin{aligned}
U_+&=U_{13},& W_+&=U_{12}\widehat\otimes U_{23},\\
U_-&=U_{31},& W_-&=U_{21}\widehat\otimes U_{32}.
\end{aligned}
\tag{5}
$$

Here $\widehat\otimes$ denotes the graded tensor product. The actual splitting derivatives are even maps

$$
K_+:U_+\longrightarrow W_+,\qquad
K_-:U_-\longrightarrow W_-.
\tag{6}
$$

Each is only a $256\times16$ matrix. They act trivially on the Cartan Clifford module $\mathcal F_C$, which is retained throughout. No matrix of size $\dim(\mathcal F_C)$ is needed for the calculation.

The full fast triangle space is

$$
T=T_+\oplus T_-,
\qquad
T_+=W_+\widehat\otimes U_-,
\qquad
T_-=U_+\widehat\otimes W_-,
\tag{7}
$$

of dimension $8192$ before $\mathcal F_C$. The target long pair is $P=U_+\widehat\otimes U_-$, of dimension $256$, and the double short pair is $D=W_+\widehat\otimes W_-$, of dimension $65536$. These dimensions are finite tensor bookkeeping, not an allocation prescription.

## Actual vertex

Choose real gamma matrices and a real bend $\eta$. In the canonical target order, first short root before second short root, the four blocks of either $K_\pm$ are as follows. Restrict gamma products to the appropriate eight-dimensional fast spinor chirality, and set

$$
d=\frac12\left(\frac1a-\frac1b\right),\qquad
q=\frac12\left(\frac1a+\frac1b\right).
$$

For bosonic source $w$,

$$
\begin{aligned}
(K_{BB}w)_{ij}
&=\frac{-\delta_{ij}(\eta\cdot w)+(s/a)\eta_iw_j
 +(s/b)\eta_jw_i}{\sqrt{2abs}},\\
K_{FF}w
&=\frac{-d(\eta\cdot w)I-q\gamma^{\eta,w_\perp}}{\sqrt{2s}},
\qquad w_\perp=w-(\eta\cdot w)\eta .
\end{aligned}
\tag{8}
$$

For fermionic source $\chi$,

$$
\begin{aligned}
(K_{BF}\chi)_{i\nu}
&=\frac1{\sqrt{2a}}
\left[\frac{\eta_i}{a}I+
\frac{\gamma(\eta)\gamma_i}{2b}\right]_{\nu\chi},\\
(K_{FB}\chi)_{\mu j}
&=\frac1{\sqrt{2b}}
\left[\frac{\eta_j}{b}I+
\frac{\gamma(\eta)\gamma_j}{2a}\right]_{\mu\chi}.
\end{aligned}
\tag{9}
$$

The terms $\eta_i/a$ and $\eta_j/b$ include the eliminated longitudinal gauge momentum's spin contribution. A calculation using only the fast Yukawa multiplier misses them and fails the exact Ward identity below. The two charge orientations use the same formulas on their two different spinor chiralities.

These formulas imply the scalar Gram identity

$$
\boxed{K_\pm^*K_\pm=\lambda I_{16}.}
\tag{10}
$$

For example, on a bosonic polarization perpendicular to $\eta$, the $BB$ and $FF$ contributions sum to

$$
\frac{s}{2ab}\left(\frac1{a^2}+\frac1{b^2}\right)
+\frac{s}{a^2b^2}
=\lambda.
$$

The parallel-minus-perpendicular difference in the $BB$ Gram is $4/(abs)$; in the $FF$ Gram it is $-4/(abs)$. They cancel exactly. On every fermionic source, (9) gives

$$
\frac1{2a}\left[\left(\frac1a+\frac1{2b}\right)^2
+\frac7{4b^2}\right]
+\frac1{2b}\left[\left(\frac1b+\frac1{2a}\right)^2
+\frac7{4a^2}\right]
=\lambda.
$$

Even and odd source columns have orthogonal target parities. Thus (10) holds on the whole decorated one-quantum fiber, not only on its bosonic part.

## Graded cancellation

Use the canonical order with all positively oriented excitations before the negatively oriented ones. A triangle in $T_+$ is written as $12,23,31$; a triangle in $T_-$ is written as $13,21,32$. The long pair is ordered $13,31$, and the double short pair $12,23,21,32$.

In these orders the physical derivative maps are exactly

$$
\begin{aligned}
L_D(A,B)&=(I\widehat\otimes K_-)A
 +(K_+\widehat\otimes I)B,\\
L_P(A,B)&=(K_+^*\widehat\otimes I)A
 +(I\widehat\otimes K_-^*)B.
\end{aligned}
\tag{11}
$$

The maps $K_\pm$ are even. For a splitting monomial, the sign from moving its annihilator across the spectator excitations is canceled by the sign from restoring the canonical creation order. For a merging monomial, the analogous two signs cancel as well. These cancellations are why (11) contains ordinary plus signs even on fermionic decorations; treating the tensor product as ungraded before choosing the order would not justify them. A different fixed convention can change the second summand's overall phase, which must then be changed consistently in every formula.

Since $K_\pm$ are injective, the full kernel of $L_D$ is

$$
\boxed{
\psi_C=\bigl((K_+\widehat\otimes I)C,
 -(I\widehat\otimes K_-)C\bigr),
\qquad
C\in U_+\widehat\otimes U_-\widehat\otimes\mathcal F_C .
}
\tag{12}
$$

Its norm is

$$
\|\psi_C\|^2=2\lambda\|C\|^2.
\tag{13}
$$

To see completeness, the two double-pair image spaces intersect in precisely $\operatorname{Ran}K_+\widehat\otimes\operatorname{Ran}K_-$. Thus every cancellation comes from (12). Applying $L_P$ and (10) gives

$$
L_P\psi_C=\lambda C-\lambda C=0.
\tag{14}
$$

This is an actual nonzero decorated cancellation, not a lower bound inferred from the number of rows and columns.

No other resonant occupation receives a direct first-derivative output from a triangle. A three-root cubic or Yukawa monomial changes the occupation on each root by one. At collinearity, resonance forces a long excitation to split into two short excitations, or the reverse. The first produces $D$, the second $P$. Same-root quadratic and Berry terms cannot change the energy by zero while changing that root's occupation by two. Equations (12)–(14) therefore prove (2).

## Clifford identity

Let $P_{\rm f}=\operatorname{diag}(I_8,-I_8)$ be the one-quantum parity. The triality matrices give eight Hermitian odd operators $q_A$ on $U$, with

$$
\{q_A,q_B\}=2\delta_{AB}I,\qquad
\{q_A,P_{\rm f}\}=0.
$$

Explicitly, if $(G_A)_{\mu i}=(\gamma_i)_{\mu A}$ maps the opposite Cartan chirality to the fast chirality,

$$
q_A=i
\begin{pmatrix}
0&-G_A^t\\G_A&0
\end{pmatrix}.
\tag{15}
$$

The lifted short-root operators are $q_A^{(1)}=q_A\otimes I$ and $q_A^{(2)}=P_{\rm f}\otimes q_A$. The actual vertex (8)–(9) satisfies

$$
\boxed{
\left(\sqrt a\,q_A^{(1)}+\sqrt b\,q_A^{(2)}\right)K
=\sqrt s\,Kq_A .
}
\tag{16}
$$

This is an exact algebraic consequence of the coefficient, verified by the [bounded integer certificate](decorated-yukawa-vertex.py). It does not assert that all sixteen BFSS supercharges act within an independently neutral single-root space. It is an identity between the displayed one-quantum tensor factors inside the full neutral fiber.

Define collective and relative Clifford operators by

$$
Q_A=\frac{\sqrt a\,q_A^{(1)}+\sqrt b\,q_A^{(2)}}{\sqrt s},
\qquad
R_A=\frac{\sqrt b\,q_A^{(1)}-\sqrt a\,q_A^{(2)}}{\sqrt s}.
\tag{17}
$$

They obey $\{Q_A,R_B\}=0$, separate Clifford relations, and $Q_AK=Kq_A$. Consequently

$$
\boxed{K^*R_AK=0,\qquad K^*R_AR_BK=\lambda\delta_{AB}I.}
\tag{18}
$$

For the first equality, the compression anticommutes with every irreducible source Clifford generator, so it is proportional to source parity. It is also odd, whereas parity is even, so it is zero. For the second, the compression commutes with every source generator and is scalar. The diagonal case is (10). For $A\ne B$, all $K$ entries are real and $R_AR_B$ is real skew-symmetric. A scalar identity matrix with that property vanishes. This gives (18) without an additional representation-dimension argument.

## Yukawa defect

For a chain of short roots $1,2$ and their long root $0$, let $\eta_{j,A}$ be the Cartan Clifford difference, restricted to the opposite chirality from that chain's fast fermion. This notation is distinct from the spatial bend $\eta$. Its exact algebra is

$$
\eta_0=\eta_1+\eta_2,\qquad
\{\eta_{j,A},\eta_{j,B}\}=2\delta_{AB},\qquad
\{\eta_{1,A},\eta_{2,B}\}=-\delta_{AB}.
\tag{19}
$$

The last coefficient is the inner product of adjacent $A_2$ roots in the source trace metric. The actual resonant Yukawa term on one edge is

$$
Y_j=\frac{i}{\sqrt{2r_j}}\sum_Aq_A\eta_{j,A}.
\tag{20}
$$

The fast and Cartan odd factors anticommute, so this expression is Hermitian. In particular the Cartan variable cannot be replaced by a numerical expectation value.

Write $Y_W=Y_1+Y_2$, $Y_U=Y_0$, and $J=Y_WK-KY_U$. The collective term from (17) cancels by $\eta_0=\eta_1+\eta_2$. The remaining relative term is

$$
J=\frac{i}{\sqrt{2s}}\sum_A R_AK\zeta_A,\qquad
\zeta_A=\sqrt{\frac ba}\eta_{1,A}
-\sqrt{\frac ab}\eta_{2,A},\qquad
\{\zeta_A,\zeta_B\}=2c\delta_{AB}.
\tag{21}
$$

Using (18),

$$
\boxed{K^*J=0,\qquad J^*J=\beta^2 I.}
\tag{22}
$$

Thus the Ward identity does not make internal Yukawa evolution intertwine the splitting map. Its inverse-square-root frequency weights leave an injective relative Clifford defect. Equation (22) retains arbitrary Cartan entanglement.

For $\psi_C$ in (12), the spectator Yukawa terms commute through the even splitting maps. The cancellation in $L_D\psi_C$ leaves

$$
L_DY_T\psi_C=
(J_+\widehat\otimes K_-)C
-(K_+\widehat\otimes J_-)C .
\tag{23}
$$

The two outputs are orthogonal: the first lies in $(\operatorname{Ran}K_+)^\perp\widehat\otimes\operatorname{Ran}K_-$, the second in $\operatorname{Ran}K_+\widehat\otimes(\operatorname{Ran}K_-)^\perp$. Equations (10), (13), and (22) prove

$$
\|L_DY_T\psi_C\|^2
=2\lambda\beta^2\|C\|^2
=\beta^2\|\psi_C\|^2,
$$

which is (3).

## Coercive pair

There is a useful dimension-independent consequence. Let $\Pi$ project onto $\ker L_D$ on the fast–Cartan space. The nonzero singular values of $L_D$ are $\sqrt\lambda$ and $\sqrt{2\lambda}$, from its two intersecting isometric tensor ranges. Hence

$$
\|L_D\psi\|\ge\sqrt\lambda\,\|(1-\Pi)\psi\|,
\qquad
\|L_D\|=\sqrt{2\lambda}.
$$

Combining this with (3) and the triangle inequality gives, for every decorated source,

$$
\boxed{
\|\psi\|^2\le
\left(\frac1\lambda+\frac{4\|Y_T\|^2}{\beta^2}\right)
\|L_D\psi\|^2
+\frac2{\beta^2}\|L_DY_T\psi\|^2.
}
\tag{24}
$$

One elementary bound, retaining the trace-metric normalization, is

$$
\|Y_T\|\le\frac8{\sqrt2}
\left(a^{-1/2}+b^{-1/2}+s^{-1/2}\right).
$$

Thus (24) needs no diagonalization of the Cartan module. It remains uniform on compact subsets of $a,b>0$.

For the finite frozen evolution generated solely by $Y_T$, every nonzero vector is observed by $L_D e^{-itY_T}$ on every interval of positive length: otherwise analyticity gives both $L_D\psi=0$ and $L_DY_T\psi=0$, contradicting (4). This finite algebraic observability does not by itself give a BFSS scattering estimate.

## Exceptional occupation

The same coefficient support gives an additional statement for [the exceptional resonant occupations](resonant-triangle-channel.md). Every actual order-$h$ term in the fixed-$e$ representation either changes the three distinct root occupations by $(\pm1,\pm1,\pm1)$ or changes one root by $0,\pm2$. The orbital Gauss cubic, the three-root Gauss-spin term, and the three-root Yukawa term have the first support; the Cartan–root and slow-momentum terms have the second. The Berry connection is rootwise.

At equal spacing, the extra short-root four-quantum occupation differs from the triangle, double short pair, and long pair by $(3,-1,-1)$, $(2,-2,0)$, and $(4,0,-2)$, up to exchange of the short roots. None is in that support. Therefore all its direct order-$h$ couplings to the three main occupations vanish for every Bose/Fermi decoration. The higher one-short-root occupations at exceptional integer length ratios are excluded by the same support argument. This is stronger than a check of pure bosonic matrix elements, and independent of their Clifford signs.

## Passage limitation

The earlier [subprincipal comparison](regular-band-subprincipal.md) and [dressed dynamics](regular-band-dressed-dynamics.md) concern actual finite-band and tubular operators. The present result identifies a finite algebra within their first-order coefficient. The separate [quadratic wavepacket theorem](quadratic-crossing-wavepacket.md) and [interior propagation theorem](regular-tube-interior-propagation.md) now establish the leading law for prepared full-space packets with nonzero derivative output. The present algebra does not select a parent rotation/parity sector or compute the radiation map, and the leading ray-derivative theorem does not resolve vectors in this kernel. The subsequent [transverse Gram](transverse-crossing-observation.md) and [refined packet theorem](transverse-crossing-wavepacket.md) now resolve their $h^{5/6}$ conversion into the double-short-pair occupation. The leading long-pair coefficient remains zero; [factorized channel transport](factorized-crossing-channel.md) shows why that destination distinction persists beyond one derivative.

An internal connection or another internal term can change the total transport generator. Equation (3) is stated for the actual collinear Yukawa multiplier $Y_T$; the subsequent [collinear internal transport calculation](collinear-internal-transport.md) identifies it with the actual occupation generator at the event in a rootwise parallel frame. Its covariant second-jet formula retains the geometric derivative terms.

Even for an idealized transport model using $Y_T$, (3) must not be interpreted as an automatically nonzero next passage coefficient for derivative-dark data. The crossing coupling starts as $tL$. Internal rotation of a vector in $\ker L$ first produces a term proportional to $t^2LY_T\psi$. At a centered quadratic contact, the canonical cubic-phase integral

$$
\int_{\mathbb R}t^2
\exp\!\left(\frac{i\kappa t^3}{3h}\right)\,dt
$$

has zero stationary contribution: its integrand is a constant multiple of the derivative of the exponential. Centering, cutoff, higher Taylor coefficients, geometric terms, and paths with more than one transition must therefore be resolved before identifying the first surviving passage term. The exact frozen identity (3) rules out Yukawa-invariant derivative cancellation; it supplies neither that passage coefficient nor a positive radiation width.

## Verification

The retained [vertex certificate](decorated-yukawa-vertex.py) constructs real triality matrices, the four blocks (8)–(9), and the eight Clifford generators. It uses bounded integer arithmetic after clearing square-root factors and verifies the homogeneous polynomial Gram and Ward identities in both chiralities. The largest basic vertex has shape $256\times16$; no full decorated triangle–Cartan matrix is allocated.

Run it with:

    uv run --no-project --with numpy python research/bfss-higher-rank-excited-states/work/decorated-yukawa-vertex.py

The exact tensor kernel and the positive defect then follow from (10), (16), and the displayed Clifford algebra. No numerical eigenvalue or propagator claim is used.
