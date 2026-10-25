# Binary quartic mixed scalar

Date: 2026-10-25. Batch: 099. The [entry](../ENTRY.md) was read in full and the current batch-098 status inspected. This note evaluates two omitted scalar contributions in the globally plus-Yukawa, true-normal binary reduction. The normalized frozen quartic/two-Yukawa words give $756/m^5$. The ordinary Born–Huang cross of the pure fast-quartic graph gives $-315/(2m^5)$. Both act as the identity on the complete neutral fiber.

These are specified pieces of the [constant scalar inventory](binary-fifth-order-scalar-source.md), not a complete value of $c_0$. The pure quartic self-return $-945/(4m^5)$ and the separate force-frame scalar $66/m^5$ are accepted batch-098 inputs. The new [exact script](binary-quartic-mixed-scalar.py) and [output](binary-quartic-mixed-scalar.json) use actual four-dimensional color matrices and Gaussian eighth moments. No prior top-level coefficient calculation or full fast Fock representation is run.

## Frozen quartic increment

At $B=0$ write $y=m^{-1/2}z$, let $P$ be the quadratic fast vacuum, $Q=1-P$ and $R=Qh_0^{-1}Q$. Use the accepted unit-mass operators $W=m^{1/2}V_Y$ and $G=m^2V_g$. Denote the pure fast quartic by $m^{-2}\mathcal U(z)$, to distinguish it from the child quartic. Introduce a bookkeeping amplitude $t$ and consider the frozen family

$$
m\left[h_0+\lambda W+\lambda^2(G+t\mathcal U)\right],
\qquad \lambda=m^{-3/2}.
\tag{1}
$$

The [accepted normalized return formula](binary-fifth-order-neutral-quartic-ledger.md#normalized-fourth-return) gives its fourth coefficient. Its $t$-linear part consists of two outer Yukawa/quartic words, the central insertion, the quartic/gauge cross and the change in the positive-Gram fold. The accepted inputs are

$$
PW^2P=192I,\quad RWP=\frac12WP,\quad
M_2=48I,\quad P\mathcal U P=42I,
\quad \mathcal U_2=\frac{21}{4}(|z|^2-16).
\tag{2}
$$

The last expression is the two-boson part of the connected quartic source from [the preceding quartic calculation](binary-fast-quartic-return.md#excitation-split-and-inverse). All 32 real Gaussian coordinates have covariance $1/2$.

For any homogeneous quadratic, possibly neutral-operator-valued polynomial $F(z)$, Gaussian integration gives

$$
\mathbb E\bigl[(|z|^2-16)F(z)\bigr]=\mathbb E F(z).
\tag{3}
$$

Take $F$ to be the fast-fermion-vacuum contraction of $W^2$. Equations (2)–(3) yield the new connected pairing

$$
P\mathcal U_2W^2P=1008I.
\tag{4}
$$

The four-boson part of $\mathcal U P$ is orthogonal to the quadratic polynomial $F$. Also $\mathcal U$ commutes with the multiplication operator $W$. Hence

$$
PW\mathcal U WP=(42\cdot192+1008)I=9072I.
\tag{5}
$$

The two outer words each use inverse energy two on their common two-boson component. Their sum, the central word and the fold are respectively

$$
\begin{aligned}
PWRWR\mathcal UP+P\mathcal URWRWP&=504I,\\
PWR\mathcal URWP&=2268I,\\
-\frac12\{M_2,P\mathcal UP\}&=-2016I.
\end{aligned}
\tag{6}
$$

The frozen $G$ acts only on fast and neutral fermions. Thus $QGP$ has zero bosons, whereas $Q\mathcal UP$ has two or four bosons. Consequently $PGR\mathcal UP=P\mathcal URGP=0$ exactly. This uses the specified physical off-block fermion Gauss square; it is not a statement about every differential gauge source in the full Hamiltonian.

Combining the new terms with the accepted quartic self-return gives the exact frozen-family identity

$$
\boxed{K_{5,\mathrm{fr}}(t)-K_{5,\mathrm{fr}}(0)
=\frac1{m^5}\left(756t-\frac{945}{4}t^2\right)I.}
\tag{7}
$$

In particular the mixed coefficient is $756$, and the increment at $t=1$ is $2079/4$. Omitting the fold would replace the mixed coefficient by $2772$ and would change the normalized operator.

## Ordinary Born–Huang cross

The quartic changes the pointwise static fast column by

$$
X_{\mathcal U}=-m^{-3}RQ\mathcal UP.
\tag{8}
$$

At this order its ordinary kinetic compression contributes

$$
\delta V_{\mathrm{BH},\mathcal U}
=\operatorname{Re}\sum_a(\nabla_aI_0)^*\nabla_aX_{\mathcal U}.
\tag{9}
$$

The sum includes all 27 child and nine canonical-center coordinates. This is the cross term from $\frac12\sum_a\|\nabla_a(I_0+X_{\mathcal U})\|^2$. It is not the norm of an isolated force graph. The true Kato normal derivative is used; a local normal frame with vanishing connection at the scalar point may be chosen for this invariant scalar calculation.

Differentiate before the mass-dependent rescaling. The first derivative of the actual quartic multiplier vanishes at this base: longitudinal variation leaves the normal subspace fixed, and a transverse normal-frame variation adds a longitudinal fast component to a vector whose longitudinal component is zero. The quartic is a sum of squared spatial commutators, so this has no first variation. Let $d_a=m\nabla_aI_0$, and let $H'_a$ denote the unit-mass coefficient of the derivative of the quadratic excitation Hamiltonian. Differentiating its complementary graph equation gives

$$
m^4Q\nabla_aX_{\mathcal U}
=RH'_aRQ\mathcal UP-R\mathcal U d_a+42Rd_a.
\tag{10}
$$

The rescaling derivative of $m^{-3}$ in (8) is included in (10); it must not be differentiated a second time after this physical derivative formula. Each $d_a$ has energy two, hence $d_a^*R=d_a^*/2$.

For a transverse variation, $d_a$ has two fast fermions and no bosons, while $RQ\mathcal UP$ has positive boson number and the fermion vacuum. The first pairing in (10) vanishes by boson number. The other two pairings cancel because $\mathcal U$ has vacuum expectation $42$ on the unchanged boson vacuum. Every transverse contribution to (9) is therefore zero.

For a longitudinal variation, write its centered bosonic frequency quadratic as

$$
q_A(z)=\sum_{I=1}^8z_I^{\mathsf T}Az_I-4\operatorname{tr}A,
\qquad d_a=-\frac12q_A P.
\tag{11}
$$

On the fast fermion vacuum, $H'_a$ is the same multiplication operator $q_A$. The center has $A=\sqrt{3/2}\,I_4$. For a trace-orthonormal child color the actual real frequency matrix can be chosen as

$$
A=\frac1{\sqrt2}\operatorname{diag}(-1,-1,1,1),
\qquad \operatorname{tr}A^2=2.
\tag{12}
$$

It is obtained from $J\,\operatorname{ad}_{\mathbb R}(q)|_{\mathfrak f}$ in the actual four-color basis. Its overall sign has no effect on the following quadratic pairings.

Put $c_2=\mathbb E(q_A^2\mathcal U_2)$ and $c_4=\mathbb E(q_A^2\mathcal U_4)$, with $\mathcal U_4$ the connected four-boson component. Inserting (11) into (10), and using $RQ\mathcal UP=(\mathcal U_2/2+\mathcal U_4/4)P$, gives

$$
\boxed{m^5\operatorname{Re}(\nabla_aI_0)^*\nabla_aX_{\mathcal U}
=-\frac14c_2-\frac3{16}c_4.}
\tag{13}
$$

The scalar $42$ in (10) subtracts the disconnected part of $\mathbb E(q_A^2\mathcal U)$ in this identity.

## New Gaussian contraction

The required eighth moment reduces to two independent four-color vectors $x,y$ of covariance $I/2$. Set

$$
C(x,y)=\|[x,y]_{\mathbb R}\|^2,
\qquad q_A^{\mathrm{pair}}=x^{\mathsf T}Ax+y^{\mathsf T}Ay-\operatorname{tr}A.
\tag{14}
$$

All other spatial vectors have independent centered frequency quadratics. Since $\mathcal U=\frac12\sum_{I<J}C(z_I,z_J)$, the covariance needed in (13) is exactly

$$
c_2+c_4
=14\operatorname{Cov}\bigl((q_A^{\mathrm{pair}})^2,C(x,y)\bigr),
\qquad c_2=\frac{21}{4}\,8\operatorname{tr}A^2.
\tag{15}
$$

The script constructs $C$ from the actual trace-orthonormal off-block matrices and contracts its 22 monomials against $(q_A^{\mathrm{pair}})^2$. Its new exact output is

| Longitudinal direction | $\mathbb E(q_{\mathrm{pair}}^2C)$ | Pair covariance | $c_2$ | $c_4$ | Coefficient in (13) |
| --- | ---: | ---: | ---: | ---: | ---: |
| One child color | $13$ | $7$ | $84$ | $14$ | $-189/8$ |
| Canonical center | $45$ | $27$ | $252$ | $126$ | $-693/8$ |

The subtraction in the covariance uses the accepted $\mathbb EC=3$, together with $\mathbb E(q_{\mathrm{pair}}^2)=2$ and $6$ respectively. Child color invariance supplies the other two longitudinal child directions. Thus the complete ordinary cross (9), with its transverse zero contributions retained, is

$$
\boxed{\delta V_{\mathrm{BH},\mathcal U}
=-\frac1{m^5}\left(3\cdot\frac{189}{8}+\frac{693}{8}\right)I
=-\frac{315}{2m^5}I.}
\tag{16}
$$

## Combination and scope

Equations (7) and (16) are disjoint specified contributions: the first comes from the frozen fast return and positive normalization, and the second from ordinary slow differentiation of its quartic graph. Their combined bookkeeping polynomial is

$$
\frac1{m^5}\left(\frac{1197}{2}t-\frac{945}{4}t^2\right)I,
\tag{17}
$$

whose value at $t=1$ is $1449/(4m^5)$. This subtotal includes the accepted pure quartic self-return but does not include the separate canonical force-frame scalar $66/m^5$.

Equation (16) is written as the direct ordinary Born–Huang term in a pointwise static reduction. A full differential graph computation may distribute it among static/differential returns and folds. It must be counted once when that computation is assembled in the single positive-Gram representative. The present note does not identify the scalar coefficient of the full normal metric, density, gauge-momentum, higher geometric jet, ordinary nonlinear Yukawa derivative, or Weyl lower terms. Their combinations with the remaining scalar sources stay in the existing inventory; no exhaustive claim for all quartic-tagged geometric terms is made.

No value of $c_0$, cancellation against its compatibility offset, improved remainder, or spectral conclusion follows from this subtotal. These new exact contractions and their source placement await independent review.
