# Spin(7) neutral oscillator

Date: 2026-10-12. Status: exact finite representation calculation and all-occupation character formula, pending independent review. The unit [ENTRY.md](../ENTRY.md) was read in full. This note concerns the scalar fast oscillator at a generic regular SU(3) Cartan configuration whose center vectors span a two-plane. It does not identify a fast occupation projection with the actual normalized-charge superspin projection.

## Fiber

Let $K=\operatorname{Spin}(7)$ be the pointwise stabilizer of the center two-plane. Write $V_7$ and $S_8$ for its vector and spinor representations. For every oriented root, the one-quantum graded module is

$$
A=B_{\rm even}\oplus S_{\rm odd},
\qquad B=\mathbf1\oplus V_7,
\qquad S=S_8.
\tag{1}
$$

Indeed the eight transverse bosonic directions restrict as $8_v\downarrow_K=\mathbf1\oplus7$. Both Spin(8) chiral spinors restrict as the same Spin(7) spinor $8$, so particle and hole creators have the same $K$ module. The scalar fast ground is even, neutral and a $K$ scalar. These assertions use the actual root oscillator described in [regular singleton occupation](regular-singleton-occupation.md#intrinsic-normal-bundle) and the particle/hole convention of [occupied fast fiber](occupied-fast-fiber.md).

Choose cyclic roots

$$
\alpha_1=\alpha_{12},\qquad
\alpha_2=\alpha_{23},\qquad
\alpha_3=\alpha_{31},\qquad
\alpha_1+\alpha_2+\alpha_3=0,
$$

and write $r_i=|d_i|>0$ for their frequencies. One creator of either orientation on root $i$ has energy $r_i$. The six oriented root spaces are distinct. Tensoring states from different orientations imposes no additional symmetric or exterior projection; statistics within a repeated orientation must still be imposed.

## Pair

At total supersymmetric occupation two, neutrality permits exactly one creator on $\alpha_i$ and one on $-\alpha_i$, for one of the three roots. Each such summand is

$$
\mathscr P_i=A\widehat\otimes A,
\qquad E_i=2r_i.
\tag{2}
$$

The hat denotes the graded tensor product. Using

$$
7\otimes7=1\oplus21\oplus27,\qquad
8\otimes8=1\oplus7\oplus21\oplus35,\qquad
7\otimes8=8\oplus48,
$$

gives

$$
\begin{aligned}
(A^2)_{\rm even}&=3\cdot1\oplus3\cdot7\oplus2\cdot21\oplus27\oplus35,\\
(A^2)_{\rm odd}&=4\cdot8\oplus2\cdot48.
\end{aligned}
\tag{3}
$$

The even and odd dimensions are each 128.

Let $F_{256}$ be the BFSS Clifford rotation module, with even part $44\oplus84$ and odd part $128$. For the standard subgroup fixing two vector axes,

$$
9\downarrow_K=7\oplus2\cdot1,
\qquad16\downarrow_K=2\cdot8.
$$

Consequently

$$
\begin{aligned}
44\downarrow_K
&=\operatorname{Sym}^2(7\oplus2\cdot1)-1
=27\oplus2\cdot7\oplus3\cdot1,\\
84\downarrow_K
&=\Lambda^3(7\oplus2\cdot1)
=35\oplus2\cdot21\oplus7,\\
128\downarrow_K
&=(7\oplus2\cdot1)\otimes(2\cdot8)-2\cdot8
=2\cdot48\oplus4\cdot8.
\end{aligned}
\tag{4}
$$

Thus there is an exact graded identity

$$
\boxed{A\widehat\otimes A\cong F_{256}\downarrow_K.}
\tag{5}
$$

This identifies the spatial module and its parity. It does not assign the action of a root exchange to the two abstract $A$ factors.

## Triangle

At occupation three, neutrality permits precisely the two oriented cycles: one creator on each of $\alpha_1,\alpha_2,\alpha_3$, or one creator on each opposite root. Each orientation gives

$$
\mathscr T_\pm=A\widehat\otimes A\widehat\otimes A,
\qquad E_\triangle=r_1+r_2+r_3,
\tag{6}
$$

with even and odd dimensions each 2048. In particular

$$
\boxed{\mathscr T_\pm\cong(F_{256}\downarrow_K)\widehat\otimes A.}
\tag{7}
$$

The complete irreducible table uses ordered orthogonal highest weights $(\nu_1,\nu_2,\nu_3)$ for Spin(7). The two representations of dimension 112 are distinct.

| Parity | Highest weight | Dimension | Multiplicity in one pair | Multiplicity in one triangle |
| --- | --- | ---: | ---: | ---: |
| Even | $(0,0,0)$ | 1 | 3 | 10 |
| Even | $(1,0,0)$ | 7 | 3 | 15 |
| Even | $(1,1,0)$ | 21 | 2 | 12 |
| Even | $(1,1,1)$ | 35 | 1 | 10 |
| Even | $(2,0,0)$ | 27 | 1 | 6 |
| Even | $(2,1,0)$ | 105 | 0 | 5 |
| Even | $(2,1,1)$ | 189 | 0 | 3 |
| Even | $(3,0,0)$ | 77 | 0 | 1 |
| Odd | $(\tfrac12,\tfrac12,\tfrac12)$ | 8 | 4 | 19 |
| Odd | $(\tfrac32,\tfrac12,\tfrac12)$ | 48 | 2 | 15 |
| Odd | $(\tfrac32,\tfrac32,\tfrac12)$ | 112 | 0 | 5 |
| Odd | $(\tfrac32,\tfrac32,\tfrac32)$ | 112 | 0 | 1 |
| Odd | $(\tfrac52,\tfrac12,\tfrac12)$ | 168 | 0 | 3 |

Thus a triangle contains every irreducible type of an elementary pair, and adds exactly the six types in the table whose pair multiplicity is zero. These are absent from the occupation-two single-pair sector. This does not assert their absence from higher occupations on a single root pair.

The largest first coordinate is two in a pair and three in a triangle. In odd parity, the corresponding maxima are $3/2$ and $5/2$. Factoring the common Clifford module leaves a scalar multiplicity for an elementary pair and the module $(1\oplus7)_{\rm even}\oplus8_{\rm odd}$ for one oriented triangle.

## Repeated orientation

For $m$ creators on one fixed oriented root, the correct module is the graded symmetric power

$$
\boxed{
H_m=\bigoplus_{p=0}^{\min(8,m)}
\operatorname{Sym}^{m-p}B\otimes\Lambda^pS,
\qquad\text{parity }p\bmod2.
}
\tag{8}
$$

In particular $H_0=1$, $H_1=A$, and

$$
\begin{aligned}
(H_2)_{\rm even}&=2\cdot1\oplus2\cdot7\oplus21\oplus27,\\
(H_2)_{\rm odd}&=2\cdot8\oplus48.
\end{aligned}
\tag{9}
$$

Both dimensions in (9) are 64. Thus two positive and two negative creators on the same root give $H_2\widehat\otimes H_2$, rather than $A^{\widehat\otimes4}$. Two elementary pairs on distinct roots do give $A^{\widehat\otimes4}$.

## Neutral character

Let $m_i^\pm$ be the total bosonic plus fermionic occupation of orientation $\pm\alpha_i$. Exact $U(1)^2$ neutrality is equivalent to

$$
m_1^+-m_1^-=m_2^+-m_2^-=m_3^+-m_3^-=h\in\mathbb Z.
\tag{10}
$$

Writing $h_+=\max(h,0)$ and $h_-=\max(-h,0)$, every neutral pattern is uniquely

$$
m_i^+=p_i+h_+,\qquad m_i^-=p_i+h_-,\qquad p_i\in\mathbb Z_{\ge0}.
$$

Its graded module, occupation and energy are exactly

$$
\boxed{
\begin{aligned}
\mathscr F_{h,p}
&=\widehat\bigotimes_{i=1}^3
\left(H_{p_i+h_+}\widehat\otimes H_{p_i+h_-}\right),\\
N(h,p)&=2(p_1+p_2+p_3)+3|h|,\\
E(h,p)&=2\sum_i r_i p_i+|h|(r_1+r_2+r_3).
\end{aligned}}
\tag{11}
$$

The entire neutral Fock space is the orthogonal sum over these patterns. Formula (11) handles coincidences among the oscillator frequencies by retaining the distinct occupation summands. The two signs of nonzero $h$ give isomorphic graded Spin(7) modules; they remain separate summands before any discrete symmetry is imposed.

An equivalent generating formula retains the complete weight and energy information. Let $x_i$ be Spin(7) torus variables and let $\eta$ mark fermion parity, with $\eta^2=1$. The one-orientation series is

$$
\begin{aligned}
\Phi(y;x,\eta)
&=\sum_{m\ge0}y^m\operatorname{ch}_\eta H_m\\
&=\frac{
\displaystyle\prod_{\epsilon\in\{\pm1\}^3}
\left(1+\eta y\,x_1^{\epsilon_1/2}x_2^{\epsilon_2/2}x_3^{\epsilon_3/2}\right)
}{
\displaystyle(1-y)^2\prod_{j=1}^3(1-yx_j)(1-yx_j^{-1})
}.
\end{aligned}
\tag{12}
$$

The two zero weights in the denominator are the scalar in $B$ and the zero weight of $7$. Set $z_3=(z_1z_2)^{-1}$. With $q_i$ tracking root-$i$ energy units, the exact neutral series is

$$
\boxed{
\mathcal Z(t;q;x,\eta)
=\operatorname{CT}_{z_1,z_2}
\prod_{i=1}^3
\Phi(tq_i z_i;x,\eta)\,
\Phi(tq_i z_i^{-1};x,\eta).
}
\tag{13}
$$

Here $t$ tracks total supersymmetric occupation; substituting $q_i=e^{-\beta r_i}$ records physical oscillator energy. The formula is a formal power series in $t$, so each coefficient is a finite character. Setting $\eta=1$ gives the ungraded character, and setting $\eta=-1$ gives the supercharacter. Equation (8), or equivalently the numerator of (12), enforces fermionic exclusion separately on every oriented root.

In particular

$$
[t^0]\mathcal Z=1,\qquad
[t^1]\mathcal Z=0,
$$

$$
[t^2]\mathcal Z=(q_1^2+q_2^2+q_3^2)\operatorname{ch}_\eta A^2,
\qquad
[t^3]\mathcal Z=2q_1q_2q_3\operatorname{ch}_\eta A^3.
\tag{14}
$$

## Angular support

Every bosonic one-quantum weight has first coordinate at most one, and every fermionic one-quantum weight has first coordinate at most one half. A state at total occupation $N$ and fermion number $f$ therefore has every highest first coordinate bounded by $N-f/2$. Consequently

$$
\nu_1\le N\quad\text{in even parity},
\qquad
\nu_1\le N-\tfrac12\quad\text{in odd parity}.
\tag{15}
$$

For every neutral pattern with $N>0$, both bounds are attained. Choose highest vector bosons in all occupied orientations to obtain $(N,0,0)$. Replacing one of these bosons by a highest spinor produces the Cartan highest weight $(N-\tfrac12,\tfrac12,\tfrac12)$. The repeated-orientation constraint in (8) permits this replacement because it uses only one fermion in that orientation. Thus neutral occupations occur at $N=0$ and every $N\ge2$, and the maximal first coordinate on the fast level is exactly $N$.

The ordinary regular coefficient also contains two slow Cartan Clifford factors. Each is $F_{256}\downarrow_K$ and has maximal first coordinate two. The full ordinary fiber at occupation $N$ therefore has maximal first coordinate $N+4$, attained in even parity. By the two interlacing restrictions recalled in [regular singleton occupation](regular-singleton-occupation.md#angular-exclusion), every Spin(7) constituent of an ordinary Spin(9) target $\lambda$ has first coordinate at least $\lambda_3$. Hence the scalar regular occupation band has the necessary support condition

$$
\boxed{\lambda_3\le N+4.}
\tag{16}
$$

This is a representation statement for the supersymmetric scalar number operator and includes the entire finite slow fermion fiber. It makes no claim that inserting a growing occupation projection into the actual Hamiltonian preserves the required form estimates.

## Verification and scope

The finite table was computed by the exact integer-character script [spin7_graded_tensor.py](../temp/spin7_graded_tensor.py). It stores doubled orthogonal weights, multiplies by the nine positive-root Weyl denominator factors, and extracts dominant highest weights. It reconstructs the entire resulting Weyl numerator from signed 48-element Weyl orbits and verifies all dimensions with rational Weyl products. All six checks for the two parities of $A$, $A^2$ and $A^3$ passed. The Clifford restriction (4) is a separate direct branching derivation of the pair identity.

The table, (8), (11), and (13) are exact finite or formal character results. They concern the frozen regular oscillator with its residual torus neutrality. Global Weyl or conjugation actions, exact normalized-charge superspin transfer, actual Hamiltonian mixing between occupations, and propagation through a cluster collision require their respective geometric or analytic arguments. In particular, the occurrence of a triangle-only elementary type does not prove a distinct physical spectral threshold or a normalizable excited state.
