# Actual double-short overlap

Date: 2026-10-14. Batch: 032. Status: an explicit overlap of the actual contact output of a normalized source with the selected higher-pair input, after internal double-short transport. The finite algebra is exact and has an integer-arithmetic certificate; it has not been independently reviewed. The unit [ENTRY](../ENTRY.md) was read in full. This identifies a previously missing internal connection, not a complete BFSS passage or asymptotic radiation map.

Batch 033 continuation: [complete equilateral transfer](complete-equilateral-transfer.md) shows that the selected higher-pair row also sees an orthogonal fermionic input. Its complete contraction with the same transported actual source begins at $v^{-1}$. The bosonic $v^{-3}$ overlap computed here remains correct but does not determine the leading full row.

## Result

At the equal-spacing collinear contact, let the short lengths be $a>0$, the long length $2a$, and the unit bend direction $u$. Use the actual decorated splitting tensor and internal Yukawa operator from [the internal crossing algebra](internal-crossing-algebra.md). The normalized angular source is the highest vector of the fixed $(\lambda,\chi)=((6,6,6,0),-1)$ coefficient from [the angular seed](angular-crossing-seed.md):

$$
C_0=z_{P,+}\otimes z_{P,-}\otimes c_4,
\qquad c_4=z_{C,+,1}\otimes z_{C,+,2}
\otimes z_{C,-,1}\otimes z_{C,-,2},
\qquad \beta(a)=L_{D,u}Y_TJ_uC_0.
\tag{1}
$$

Here $z\perp u$ is a unit highest null vector, all six displayed factors initially lie in their vector summands, and $J_u$ is isometric. Put

$$
w=d_-\otimes c_4,
\qquad
d_-={a_{12}a_{23}-b_{12}b_{23}\over\sqrt2}|0\rangle,
\tag{2}
$$

using the vector/scalar pair convention in [the higher-pair calculation](higher-pair-crossing.md). Transport the scalar oscillator frames horizontally in the fixed center plane. In this convention $w$ is the continuation of that calculation's selected input.

Let $A=Y_D(0)$ and $B=2aY_D'(0)$, where the derivative is with respect to the middle-center displacement $zu$. Then

$$
\|\beta(a)\|^2=24a^{-4},
\qquad
\langle w,A\beta\rangle=\langle w,B\beta\rangle=0,
\tag{3}
$$

but the first allowed ordered cubic moments are

$$
\boxed{
\begin{aligned}
\langle w,AB^2\beta(a)\rangle&=18a^{-7/2},\\
\langle w,BAB\beta(a)\rangle&=-18a^{-7/2},\\
\langle w,B^2A\beta(a)\rangle&=-54a^{-7/2}.
\end{aligned}}
\tag{4}
$$

The common overall sign follows the decorated source convention (1), the negative-root Cartan differences, and the specified $d_-$ phase. Changing the phase of either external vector changes all three signs together. Their relative signs and nonvanishing are intrinsic to these ordered contractions.

The [internal transport calculation](planar-double-pair-transport.md) supplies the ordered integrals along the actual symmetric principal $D$ bend from collinearity to the equilateral shape. With initial bend speed $v>0$, their combination is

$$
\boxed{
\langle w,U_D\beta(a)\rangle
={18i\over\sqrt a\,v^3}
\left[(2\sqrt6-4)\log(2+\sqrt3)-\sqrt2\right]
+O(v^{-5}).}
\tag{5}
$$

The bracket is negative. Indeed $0<2\sqrt6-4<1$ and $\log(2+\sqrt3)<\sqrt2$. Thus the actual contact output has a nonzero overlap with the selected higher-pair input after this internal transport, for sufficiently large fixed $v$. Equation (5) concerns the canonical internal $D$ equation; it does not provide the complete source-to-escape amplitude.

## Collinear obstruction

Group each orientation with the two Cartan Clifford factors whose generator indices have the matching opposite chirality:

$$
\mathcal E_\pm=W_\pm\widehat\otimes U_{\pm,C,1}
\widehat\otimes U_{\pm,C,2}.
\tag{6}
$$

The collinear $Y_D$ commutes with independent $H_+\times H_-$ actions, with $H_\pm=\operatorname{Spin}(7)_u$. The original long factor and its two Cartan factors form the highest vector $z^{\otimes3}$ of type $(3,0,0)$ in each orientation. The splitting tensor and its Yukawa defect are $H_\pm$ equivariant. Hence $\beta$ belongs to $(3,0,0)\boxtimes(3,0,0)$.

The two terms in $w$ have first-weight pairs $(4,2)$ and $(2,4)$: the vector/scalar pattern in the fast factors is respectively $(zz;uu)$ and $(uu;zz)$, while the Cartan factors add $(2,2)$. Consequently

$$
\boxed{\langle w,Y_D(0)^n\beta\rangle=0\quad(n\ge0).}
\tag{7}
$$

The same obstruction holds for arbitrary time-ordered collinear internal evolution with positive varying spacings. It does not extend to the actual bend. The first noncollinear derivative couples a fast factor to the opposite Cartan chirality and transforms as a spinor under each independent $H_\pm$. One such insertion shifts the separate first weights only by $\pm\tfrac12$, so the second vanishing in (3) also follows. Two bend insertions can bridge the integer difference one. Since $\beta$ is odd in fast parity and odd in Cartan parity, an odd total number of internal insertions is necessary to reach $w$. This makes precisely the three words in (4) the first candidates.

## Highest coefficient

For one orientation put

$$
x_\pm=z\otimes z\otimes z,
\quad k_\pm=(K_{\pm,u}\otimes I)x_\pm,
\quad j_\pm=Y_{D,\pm}k_\pm.
$$

The long-root internal term annihilates $x_\pm$: every fast–Cartan Clifford pair contraction annihilates $z\otimes z\in\operatorname{Sym}^2_0V$. The defect formula therefore gives

$$
\beta={j_+\widehat\otimes k_--k_+\widehat\otimes j_-
\over\sqrt{2\lambda}},
\qquad \lambda={4\over a^3}.
\tag{8}
$$

The explicit splitting is

$$
K_\pm z=a^{-3/2}
\left[u\otimes z+z\otimes u
-\frac12\gamma(u)\gamma(z)\big|_{S_\pm}\right],
\tag{9}
$$

where the first two terms are in the $BB$ block and the final matrix is the $FF$ coefficient with the first short root ordered before the second. Thus $k_\pm$ has even fast parity and unchanged Cartan factors; $j_\pm$ has exactly one fast fermion and exactly one Cartan-factor fermion. The exact defect Gram gives $\|k_\pm\|^2=4a^{-3}$ and $\|j_\pm\|^2=24a^{-4}$, proving (3)'s norm without choosing a Cartan expectation value.

## Exterior realization

It suffices to compute at $a=1$. Use the Pin intertwiner along $u$ to identify the negative-orientation module with the positive one. On the vector summand this is $2uu^t-I$; hence it fixes $u$ and sends $z$ to $-z$. On the spinor summand it is $\gamma(u)$. After applying it to all four negative-orientation modules, all eight factors carry the same Clifford matrices.

For the first $H$ weight, a one-factor Clifford module has weight $1-k/2$ with multiplicity $\binom4k$. Choose four fermionic modes $f_\alpha$ so that the highest vector $z$ is the local vacuum. The scalar $u$ lies in the invariant symplectic line at degree two; choose its phase and a common flavor basis so that

$$
u={f_1^\dagger f_2^\dagger+f_3^\dagger f_4^\dagger\over\sqrt2}|0\rangle.
\tag{10}
$$

The entire first-weight-six subspace of the eight-factor tensor product is therefore $\Lambda^4(\mathbb C^8\otimes\mathbb C^4)$, of dimension $\binom{32}4=35960$. The required vectors have much smaller support. The flavor index is a computational Clifford polarization, not a discarded physical Cartan variable.

Number the families

$$
(0,1,2,3,4,5,6,7)
=(12,23,21,32,E_+,C_+,E_-,C_-),
\tag{11}
$$

where $E=\eta_1+\eta_2$, $C=(\eta_1-\eta_2)/\sqrt3$, so $\eta_1=(E+\sqrt3C)/2$ and $\eta_2=(E-\sqrt3C)/2$. Define the Hermitian family hopping operator

$$
h_{ij}=i\sum_{\alpha=1}^4
(f_{i,\alpha}^\dagger f_{j,\alpha}
-f_{j,\alpha}^\dagger f_{i,\alpha}).
\tag{12}
$$

The Clifford identity is $i\sum_Aq_{i,A}q_{j,A}=2h_{ij}$. With all negative-root signs retained, set

$$
\begin{aligned}
Y_+&={h_{04}+h_{14}+\sqrt3h_{05}-\sqrt3h_{15}\over\sqrt2},\\
Y_-&={h_{26}+h_{36}+\sqrt3h_{27}-\sqrt3h_{37}\over\sqrt2}.
\end{aligned}
\tag{13}
$$

These auxiliary $Y_\pm$ use positive Cartan differences. The physical collinear operator is

$$
\boxed{A=Y_+-Y_-.}
\tag{14}
$$

For each actual oriented root, the complete derivative is

$$
Y_\rho'=-{i\over2\sqrt{2a}}
\sum_Aq_{\rho,A}[\gamma(n_\rho')\eta_{\rho,\mathrm{same}}]_A,
\quad
(n_{12}',n_{23}',n_{21}',n_{32}')
=(-u,u,u,-u)/a.
\tag{15}
$$

This includes the Gauss-spin contribution, as derived in [the noncollinear coefficient](short-sector-higher-coupling.md#noncollinear-coefficient). Since $\eta_{21}=-\eta_{12}$ and $\eta_{32}=-\eta_{23}$, the unit-spacing expression in the same unified frame is

$$
\boxed{
B={h_{06}-h_{16}+\sqrt3h_{07}+\sqrt3h_{17}
+h_{24}-h_{34}+\sqrt3h_{25}+\sqrt3h_{35}\over\sqrt2}.}
\tag{16}
$$

All formulas (12)–(16) are operators on the full retained four-hole space, including all Cartan decorations reached from the source.

For a unit family vector $v$, write

$$
P(v)={f^\dagger(v,1)f^\dagger(v,2)
+f^\dagger(v,3)f^\dagger(v,4)\over\sqrt2},
\qquad
v_+={-e_0+e_1\over\sqrt2},
\quad v_-={-e_2+e_3\over\sqrt2}.
\tag{17}
$$

The equal-spacing splitting is the Clifford family rotation $\lambda^{-1/2}Kz=e^{-(\pi/4)G}(z\otimes u)$, with $G=\frac12\sum_Aq_{1,A}q_{2,A}$. This sends the auxiliary scalar to $P(v_\pm)$. It agrees with both the $BB$ and $FF$ blocks of (9), including their relative sign. The Pin map contributes one minus sign to the negative-orientation $Kz$ and two cancelling signs to its Cartan highest factors. Consequently the exact vectors in the unified frame are

$$
\boxed{
\begin{aligned}
\beta(1)&=-\sqrt2(Y_++Y_-)P(v_+)P(v_-)|0\rangle,\\
w&={P(e_2)P(e_3)-P(e_0)P(e_1)\over\sqrt2}|0\rangle.
\end{aligned}}
\tag{18}
$$

The physical minus sign in (14) and the sum in (18) have different origins and must both be retained. Replacing both physical orientations by identical positive Cartan differences would change the contraction.

## Exact contraction

The [integer certificate](actual_double_short_overlap.py) implements creation and annihilation by ordered bit masks. Every coefficient is an integer pair $(p,q)$ representing $p+q\sqrt3$. Common factors of $i$ and $\sqrt2$ are extracted before applying any operator.

More explicitly, write $R_A,R_B,R_S$ for the real antisymmetric hopping sums obtained from $A,B,Y_++Y_-$ by removing $i/\sqrt2$. If $K_{\rm int}=8P(v_+)P(v_-)|0\rangle$ and $w_{\rm int}=2\sqrt2w$, then

$$
\beta=-\frac i8R_SK_{\rm int},
\qquad
\langle w,X_1X_2X_3\beta\rangle
=-{1\over64}
\langle w_{\rm int},R_{X_1}R_{X_2}R_{X_3}R_SK_{\rm int}\rangle.
\tag{19}
$$

The exact final numerators are

| Word | Numerator in (19), including its minus sign | Denominator |
| --- | ---: | ---: |
| $ABB$ | $1152$ | $64$ |
| $BAB$ | $-1152$ | $64$ |
| $BBA$ | $-3456$ | $64$ |
| Other cubic words | $0$ | $64$ |

The coefficient of $\sqrt3$ cancels exactly in every final scalar. The certificate also evaluates both first moments and the source and target norms. Its source has only $128$ nonzero coefficients. No truncation within the invariant weight space or sampled Cartan spinor is used.

Since $\beta(a)=a^{-2}\beta(1)$ and $A(a),B(a)=a^{-1/2}A(1),a^{-1/2}B(1)$, these unit-spacing integers imply (4).

## Scope

The new result supplies a specific missing overlap: the actual leading double-short contact output can reach the already computed higher-pair input under the actual planar internal Yukawa transport. It does not identify the full BFSS double-short propagator with this finite equation, compute a complete coherent transition through the equilateral retained cluster, or continue a four-quantum single-root state to an asymptotic scattering channel. Those remain separate requirements for an escape or spectral conclusion.
