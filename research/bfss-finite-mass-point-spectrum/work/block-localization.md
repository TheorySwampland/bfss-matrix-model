# Internal block localization

## Result

An exact positive-square decomposition of the full BFSS operator controls compression of a fixed rank-$n$ color block. The estimate retains the cross-block interaction and applies to actual full-operator eigenstates. It does not replace the operator by a decoupled channel Hamiltonian.

The subsequent [moving-block comparison](moving-block.md) treats all leaves of an actual spectral tree together. A different curvature allocation retains their full internal quartic forms, while weighted physical estimates control the moving connection. The fixed-projector compression estimate below remains useful independently.

Let $2\le n<N$, $d_n=n^2-1$, and fix a rank-$n$ orthogonal color projector. Write $Y_i$ for the traceless compression of $X_i$ to this block, $T_i$ for the off-block part, and

$$
r_n^2=\sum_i\|Y_i\|_{\mathrm{HS}}^2,\qquad
t^2=\sum_i\|T_i\|_{\mathrm{HS}}^2,\qquad
s_n=\sqrt{d_n}\,n^{-1/6}.
\tag{1}
$$

Define

$$
\begin{aligned}
V_K(T)&=\frac12\sum_{i<j}
  \|P_{\mathfrak{su}(n)}[T_i,T_j]\|_{\mathrm{HS}}^2
  \le\frac{t^4}{4},\\
C_{n,N}&=4\sqrt{\frac{d_n}{n}
  \min\{d_n,2n(N-n)\}}
  \le\frac{4d_n}{\sqrt n},\\
\mathcal W_{n,N}(T)&=V_K(T)+C_{n,N}t,\\
\mathcal A_n(R)&=\frac{81d_n^2}{32R^2}
  -8\sqrt{2nd_n}\,R.
\end{aligned}
\tag{2}
$$

Brackets throughout this note are the real Hermitian Lie bracket $[A,B]=-i(AB-BA)$. Their Hilbert--Schmidt norms agree with those of the matrix commutators.

For an exact normalized physical eigenstate $h_N\Psi=\varepsilon\Psi$ and a real bounded Lipschitz multiplier $\eta$ supported in $r_n\le2R$,

$$
\boxed{
(\mathcal A_n(R)-\varepsilon)\|\eta\Psi\|^2
\le
\frac12\int|\nabla\eta|^2|\Psi|^2
+\int\eta^2\mathcal W_{n,N}(T)|\Psi|^2.
}
\tag{3}
$$

The gradient is the full Cartesian gradient. The coupling integral may be infinite, in which case the assertion is vacuous; adding an off-block cutoff gives a finite, moment-free statement.

In particular, let $\chi_R(r_n)$ equal one below $R$, decrease linearly to zero at $2R$, and vanish beyond $2R$. Then

$$
\boxed{
\Pr_\Psi\{r_n\le R\}
\le
\frac{1/(2R^2)+
 \langle\chi_R^2\mathcal W_{n,N}\rangle_\Psi}
{\mathcal A_n(R)-\varepsilon}.
}
\tag{4}
$$

The denominator is required to be positive. Write

$$
c_*=\left(\frac{81}{256\sqrt2}\right)^{1/3},
\qquad
a_c=\frac{81}{32}-8\sqrt2\,c^3.
\tag{5}
$$

For fixed $0<c<c_*$, $R=cs_n$, $N\ge n$, and $0\le\varepsilon\le b/(2N)$, this gives

$$
\boxed{
\Pr_\Psi\{r_n\le cs_n\}
\le O_{b,c}(n^{-4})
+O_c\!\left(
 n^{-7/3}\langle\chi_R^2t^4\rangle_\Psi
 +n^{-5/6}\langle\chi_R^2t\rangle_\Psi
\right).
}
\tag{6}
$$

A fixed positive small-block probability therefore requires an off-block coupling expectation of order $n^{7/3}$. No large center separation can directly compensate for internal compression in this inequality: all block centers and all outside-block internal matrices disappear from $\mathcal W_{n,N}$.

There is an unconditional joint probability consequence. For sufficiently small fixed $\kappa>0$, depending on $c$,

$$
\boxed{
\Pr_\Psi\{r_n\le cs_n,\ t\le\kappa n^{7/12}\}
=O_{b,c,\kappa}(n^{-7/2}).
}
\tag{7}
$$

This concerns a fixed color projector. The final section explains exactly what is needed to pass to a configuration-selected block. In particular, the [spectral tree construction](tree-localization.md) is not automatically a transfer of (3) to its moving leaves.

The proof is an algebraic and local-form deduction from the canonical operator and the [charge-algebra input](../input/openai/threshold-bound-state/sections/02-algebra.tex). It requires no new external theorem, radius moment, or channel approximation. The result does not decide [Physics Atlas #70](../input/70-bfss-finite-mass-point-spectrum.md). It has not received a separate independent review.

## Fixed color decomposition

Put $\mathfrak h=\mathfrak{su}(n)$ in the chosen block and $\mathfrak m=\mathfrak h^\perp$ for the trace metric. Write

$$
X_i=Y_i+Z_i,\qquad
Y_i\in\mathfrak h,\qquad Z_i\in\mathfrak m.
\tag{8}
$$

The complement splits further into the commutant of $\mathfrak h$ and the off-block color space:

$$
Z_i=C_i+T_i,\qquad
[C_i,\mathfrak h]=0,\qquad
T_i=
\begin{pmatrix}
0&W_i\\ W_i^\dagger&0
\end{pmatrix}.
\tag{9}
$$

Thus

$$
[Y_i,Z_j]=[Y_i,T_j],
\qquad
P_{\mathfrak h}[Z_i,Z_j]=P_{\mathfrak h}[T_i,T_j].
\tag{10}
$$

The $C_i$ include the relative scalar block center and every traceless outside-block matrix. The Cartesian kinetic metric splits orthogonally into the $Y$ and $Z$ variables. The fermion module has the corresponding graded tensor factorization. Entanglement between its factors is unrestricted.

For a real spinor $v$, use the canonical charge

$$
Q_v=
\sum_i\theta(\Gamma^iv)\cdot p_i
-\sum_{i<j}\theta(\Gamma^{ij}v)\cdot[X_i,X_j].
\tag{11}
$$

On the full kinematic smooth compactly supported core, its spinor-averaged square is the canonical differential expression:

$$
\frac1{16}\sum_{\alpha=1}^{16}Q_\alpha^2
=-\frac12\Delta+V+F.
\tag{12}
$$

Indeed, the possible Gauss contribution has coefficient $v^t\Gamma^iv$ and its spinor average is zero because $\operatorname{tr}\Gamma^i=0$. Gauge invariance is needed to identify an individual charge square with $h_N$, but is not needed for (12). The same observation makes the internal averaged form

$$
h_n^{\rm amb}=\frac1{16}\sum_\alpha Q_{\mathfrak h,\alpha}^2
=K_Y+V_Y+F_n(Y)
\tag{13}
$$

nonnegative on the full internal kinematic space, including when the internal factor is not separately gauge invariant.

## Positive remainder

Let $Q_{\mathfrak h,\alpha}$ be the rank-$n$ charge using only $Y$, its conjugate momenta, and the $\mathfrak h$ fermions. Define

$$
R_\alpha=Q_\alpha-Q_{\mathfrak h,\alpha}.
\tag{14}
$$

The remainder has no $Y$ derivative. It contains every complementary kinetic term and every curvature multiplier omitted from the internal charge, including $P_{\mathfrak h}[T_i,T_j]$ with an internal fermion. Its coefficients may depend on $Y$. Its averaged square is nevertheless nonnegative:

$$
q_R(\phi)=\frac1{16}\sum_\alpha\|R_\alpha\phi\|^2\ge0
\tag{15}
$$

on the compact smooth core.

Let $F_{\rm mix}(T)$ denote the part of the full Yukawa operator with one $\mathfrak h$ fermion and one off-block fermion. Direct expansion gives

$$
\boxed{
h_N^{\rm amb}
=h_n^{\rm amb}
+\frac1{16}\sum_\alpha R_\alpha^2
+\sum_{i<j}
  \langle[Y_i,Y_j],P_{\mathfrak h}[T_i,T_j]\rangle
+\frac12F_{\rm mix}(T).
}
\tag{16}
$$

Here and below operator identities on this core also denote the associated form identities.

For completeness, the terms in the averaged anticommutator can be identified individually. The two bracket multipliers give the displayed scalar curvature cross term by orthogonality of the spatial gamma two-forms. The principal $Y$ derivative involving an internal remainder fermion vanishes after the spinor average because

$$
\operatorname{tr}(\Gamma^i\Gamma^{jk})=0.
$$

The principal derivative involving an off-block remainder fermion vanishes by the Clifford anticommutation of distinct color factors. Differentiating the mixed curvature leaves one internal and one off-block fermion. Its coefficient is half the full mixed Yukawa coefficient, because

$$
\sum_i\Gamma^i\Gamma^{ij}=8\Gamma^j,
\qquad \frac8{16}=\frac12.
\tag{17}
$$

The complementary kinetic derivatives do not differentiate the internal bracket multiplier, which depends only on $Y$. These exhaust the cross terms.

If

$$
V_Y=\frac12\sum_{i<j}\|[Y_i,Y_j]\|^2,\qquad
V_K=\frac12\sum_{i<j}\|P_{\mathfrak h}[T_i,T_j]\|^2,
$$

then, for any $\delta>0$,

$$
\sum_{i<j}\langle[Y_i,Y_j],P_{\mathfrak h}[T_i,T_j]\rangle
\ge-\delta V_Y-\delta^{-1}V_K.
\tag{18}
$$

Choosing $\delta=1$ in (16) gives the useful lower bound

$$
h_N^{\rm amb}
\ge K_Y+F_n(Y)-V_K(T)+\frac12F_{\rm mix}(T).
\tag{19}
$$

The large positive terms involving $[Y,T]$ remain inside $q_R$. There is no subtraction proportional to $r_n^2t^2$.

## Fermion norm

Two elementary Clifford norm formulas fix the rank constants. If $M$ is a real rectangular matrix coupling two orthogonal Majorana spaces with $\{\theta_a,\theta_b\}=\delta_{ab}$, singular-value decomposition gives

$$
\|-i\theta_1^TM\theta_2\|
=\frac12\|M\|_*.
\tag{20}
$$

Each singular-value pair contributes a commuting Hermitian operator with eigenvalues $\pm s_j/2$, and all signs occur in the full Clifford module. If $A$ is real skew-symmetric on one Majorana space, its orthogonal two-plane decomposition similarly gives

$$
\left\|-\frac i2\theta^TA\theta\right\|
=\frac14\|A\|_*.
\tag{21}
$$

For the mixed Yukawa term, write $F_{\rm mix}=-i\theta_{\mathfrak h}^TM(T)\theta_{\rm off}$, with the structure constants and spatial gammas included in $M$. The spin trace and the fundamental $\mathfrak{su}(n)$ Casimir give

$$
\|M(T)\|_{\mathrm{HS}}^2
=16\frac{d_n}{n}\,t^2,
\qquad
\operatorname{rank}M(T)
\le16\min\{d_n,2n(N-n)\}.
\tag{22}
$$

In detail, for an orthonormal Hermitian basis $e_a$ of $\mathfrak h$,

$$
\sum_a e_a^2=\frac{d_n}{n}I_n,
\qquad
\sum_a\|[T_i,e_a]\|_{\mathrm{HS}}^2
=\frac{d_n}{n}\|T_i\|_{\mathrm{HS}}^2.
\tag{23}
$$

The cross-spatial terms vanish in the Hilbert--Schmidt norm through $\operatorname{tr}(\Gamma^i\Gamma^j)=16\delta_{ij}$. Applying $\|M\|_*\le\sqrt{\operatorname{rank}M}\|M\|_{\mathrm{HS}}$ to (20) proves

$$
\left\|\frac12F_{\rm mix}(T)\right\|
\le C_{n,N}t.
\tag{24}
$$

The internal Yukawa operator is $F_n(Y)=-(i/2)\theta^TA(Y)\theta$, with the real skew matrix

$$
A(Y)=\sum_i\operatorname{ad}(Y_i)\otimes\Gamma^i.
$$

The adjoint Casimir in the trace normalization is

$$
\|\operatorname{ad}(Y_i)\|_{\mathrm{HS}}^2
=2n\|Y_i\|_{\mathrm{HS}}^2.
$$

Consequently

$$
\|A(Y)\|_{\mathrm{HS}}^2=32n r_n^2,
\qquad
\operatorname{rank}A(Y)\le16d_n.
$$

Formula (21) therefore proves the improved pointwise bound

$$
\boxed{
\|F_n(Y)\|\le4\sqrt{2nd_n}\,r_n.
}
\tag{25}
$$

This improves the sufficient constant $24\sqrt{nd_n}$ used in [interior-escape.md](interior-escape.md). It changes the admissible fixed radius constants, not the rank exponents.

Finally, the upper-left component of $[T_i,T_j]$ is

$$
-i(W_iW_j^\dagger-W_jW_i^\dagger).
$$

Projection to its traceless part decreases its norm. With $w_i=\|W_i\|_F$,

$$
\begin{aligned}
V_K
&\le\frac12\sum_{i<j}
  \|W_iW_j^\dagger-W_jW_i^\dagger\|_F^2\\
&\le2\sum_{i<j}w_i^2w_j^2
\le\left(\sum_iw_i^2\right)^2
=\frac{t^4}{4}.
\end{aligned}
\tag{26}
$$

Combining (19), (24), and (25) yields

$$
\boxed{
h_N^{\rm amb}
\ge K_Y-4\sqrt{2nd_n}\,r_n-\mathcal W_{n,N}(T).
}
\tag{27}
$$

## Local uncertainty

Let $\phi$ be supported in $r_n\le2R$. Integration by parts in the $9d_n$ internal Cartesian coordinates, retaining the other variables as a Hilbert-space-valued fiber, gives

$$
\frac{9d_n}{2}\|\phi\|^2
\le\|r_n\phi\|\|\nabla_Y\phi\|
\le2R\|\phi\|\|\nabla_Y\phi\|.
\tag{28}
$$

Thus

$$
\langle\phi,K_Y\phi\rangle
\ge\frac{81d_n^2}{32R^2}\|\phi\|^2.
\tag{29}
$$

The internal fermion bound on the same support is

$$
F_n(Y)\ge-8\sqrt{2nd_n}\,R.
$$

Equations (19), (24), and (29) prove

$$
q_N^{\rm amb}(\phi)
\ge\mathcal A_n(R)\|\phi\|^2
-\int\mathcal W_{n,N}(T)|\phi|^2.
\tag{30}
$$

This uses the ambient dimension $9d_n$, not a gauge-orbit quotient dimension. Localizing an initially physical vector does not change the Cartesian measure or invalidate the vector-valued uncertainty inequality.

## Exact eigenstate

A physical eigenstate satisfies the ambient differential equation distributionally: average an arbitrary compact test over the gauge group, using equivariance of the differential expression. Local elliptic regularity and the accepted charge product rule therefore justify the exact identity

$$
q_N^{\rm amb}(\eta\Psi)
=\varepsilon\|\eta\Psi\|^2
+\frac12\int|\nabla\eta|^2|\Psi|^2
\tag{31}
$$

even when $\eta$ is not gauge invariant. Combining (30) and (31) proves (3).

For noncompact cutoffs, first multiply by a smooth total-coordinate cutoff supported in a ball of radius $2L$ and equal to one below $L$. Its charge commutator is bounded by $C/L$, so the full-charge form converges to that of $\eta\Psi$. The internal kinetic energy passes by lower semicontinuity. The retained negative terms are bounded when $r_n$ and $t$ are bounded. More generally they pass by dominated convergence when the coupling integral in (3) is finite. No global internal or complementary kinetic expectation is assumed before this argument.

For the triangular $\chi_R$, the precise shell version is

$$
(\mathcal A_n(R)-\varepsilon)\|\chi_R\Psi\|^2
\le
\frac{\Pr_\Psi\{R<r_n<2R\}}{2R^2}
+\langle\chi_R^2\mathcal W_{n,N}\rangle_\Psi.
\tag{32}
$$

This proves (4). At $R=cs_n$, direct substitution gives

$$
R^2\mathcal A_n(R)=a_cd_n^2.
$$

Hence the exact natural-scale bound is

$$
\Pr_\Psi\{r_n\le cs_n\}
\le
\frac{\frac12+c^2d_n n^{-1/3}
  \langle\chi_R^2\mathcal W_{n,N}\rangle_\Psi}
{a_cd_n^2-\varepsilon c^2d_n n^{-1/3}}.
\tag{33}
$$

In the finite-mass window $\varepsilon\le b/(2N)$, the denominator is positive for all sufficiently large $n$, uniformly over $N\ge n$. Using (2) gives (6).

For any fixed $p_0>0$, if $\Pr\{r_n\le cs_n\}\ge p_0$, (32) forces

$$
\langle\chi_R^2\mathcal W_{n,N}\rangle_\Psi
\ge p_0(\mathcal A_n(R)-\varepsilon)-\frac1{2R^2}
\asymp_{c,p_0}n^{7/3}.
\tag{34}
$$

At the deeper radius $R=L\sqrt n$, $\mathcal A_n(R)\asymp_L n^3$ for large $n$. The analogous fixed-probability coupling cost is then of order $n^3$, while the bare cutoff probability term remains $O_L(n^{-4})$.

## Off-block cutoff

Use the product

$$
\eta=\chi_R(r_n)\chi_T(t).
$$

Since the internal and off-block variables are orthogonal Cartesian coordinates,

$$
|\nabla\eta|^2
=\chi_T^2|\nabla\chi_R|^2
+\chi_R^2|\nabla\chi_T|^2
\le R^{-2}+T^{-2}.
\tag{35}
$$

On its support, $t\le2T$ and

$$
\mathcal W_{n,N}(T_i)\le4T^4+2C_{n,N}T.
$$

Absorb this bound into the left side of (3). Whenever the denominator is positive,

$$
\boxed{
\Pr_\Psi\{r_n\le R,\ t\le T\}
\le
\frac{R^{-2}+T^{-2}}
{2\{\mathcal A_n(R)-\varepsilon-4T^4-2C_{n,N}T\}}.
}
\tag{36}
$$

To obtain (7), write

$$
\alpha_c=\frac{a_c}{c^2}
=\frac{81}{32c^2}-8\sqrt2\,c>0.
$$

Then $\mathcal A_n(cs_n)=\alpha_cd_n n^{1/3}$. Choose $\kappa>0$ with $4\kappa^4<\alpha_c$ and put $T=\kappa n^{7/12}$. The quartic subtraction is $4\kappa^4 n^{7/3}$, whereas

$$
2C_{n,N}T\le8\kappa d_n n^{1/12}
=O_\kappa(n^{25/12})=o(n^{7/3}).
$$

The denominator of (36) is therefore bounded below by a positive multiple of $n^{7/3}$ for large $n$. Its numerator is $O_{c,\kappa}(n^{-7/6})$, proving (7).

## Direct-sum extension

For a fixed orthogonal partition into blocks of ranks $n_a$, let

$$
\mathfrak h=\bigoplus_a\mathfrak{su}(n_a),\qquad
d_a=n_a^2-1,\qquad
d_{\mathfrak h}=\sum_a d_a,\qquad
d_{\rm off}=2\sum_{a<b}n_an_b.
\tag{37}
$$

Rank-one blocks have no internal coordinates or internal charge. Let $T^{ab}$ denote the off-block pair between blocks $a,b$, with

$$
t_{ab}^2=\sum_i\|T_i^{ab}\|_{\mathrm{HS}}^2,\qquad
t^2=\sum_{a<b}t_{ab}^2,\qquad
c_a=\frac{d_a}{n_a}.
$$

Use the single split $Q=\sum_aQ_a+R$. The independent internal odd charges anticommute. Repeating (16)--(19) gives

$$
h_N^{\rm amb}
\ge\sum_a(K_a+F_a)-V_K-\mathcal C(T),
\tag{38}
$$

where

$$
\begin{aligned}
V_K&=\frac12\sum_{i<j}
  \|P_{\mathfrak h}[T_i,T_j]\|^2\le\frac{t^4}{2},\\
\mathcal C(T)
&=4\sqrt{k\sum_{a<b}(c_a+c_b)t_{ab}^2},\\
k&=\min(d_{\mathfrak h},d_{\rm off}).
\end{aligned}
\tag{39}
$$

For the mixed fermion constant, the Hilbert--Schmidt identity (22) becomes

$$
\|M(T)\|_{\mathrm{HS}}^2
=16\sum_{a<b}(c_a+c_b)t_{ab}^2,
\qquad
\operatorname{rank}M\le16k.
$$

Both adjacent internal algebras act on each off-block pair, which explains the two Casimir constants. In particular,

$$
\mathcal C(T)\le4\sqrt{2n_{\max}k}\,t.
\tag{40}
$$

The quartic estimate in (39) follows from the elementary Hermitian-matrix inequality $\|[A,B]\|_{\mathrm{HS}}^2\le2\|A\|_{\mathrm{HS}}^2\|B\|_{\mathrm{HS}}^2$, followed by $\sum_{i<j}t_i^2t_j^2\le t^4/2$.

If $\phi$ is supported in every $r_a\le2R_a$, applying internal uncertainty separately yields

$$
q_N^{\rm amb}(\phi)
\ge
\left(\sum_a\mathcal A_{n_a}(R_a)\right)\|\phi\|^2
-\int(V_K+\mathcal C(T))|\phi|^2.
\tag{41}
$$

All sums over internal radii omit rank-one blocks. For an exact eigenstate and $\eta=\prod_a\chi_{R_a}(r_a)$, the gradients of the different factors are orthogonal and

$$
|\nabla\eta|^2\le\sum_aR_a^{-2}.
$$

Consequently

$$
\boxed{
\Pr_\Psi\{\text{every }r_a\le R_a\}
\le
\frac{\frac12\sum_aR_a^{-2}
 +\langle\eta^2(V_K+\mathcal C(T))\rangle_\Psi}
{\sum_a\mathcal A_{n_a}(R_a)-\varepsilon}.
}
\tag{42}
$$

This is one decomposition with one positive remainder. It does not count the full Hamiltonian energy once for each block. The inequality applies when there is at least one nontrivial internal block and its displayed denominator is positive.

## Independent-factor split

A complementary exact estimate can be useful when control of the internal form itself is needed. Define $Q_{\mathfrak m}^0(Z)$ using the complementary kinetic term and only the $\mathfrak m$-fermion component of $[Z_i,Z_j]$. The space $\mathfrak m$ need not be a Lie algebra. Its charge-square form is nonnegative by definition. It anticommutes with $Q_{\mathfrak h}(Y)$ because the two factors use independent coordinates and orthogonal fermions.

The error $B_\alpha=Q_\alpha-Q_{\mathfrak h,\alpha}-Q_{\mathfrak m,\alpha}^0$ is a multiplication operator whose curvature is

$$
\mathcal D_{ij}
=P_{\mathfrak h}[T_i,T_j]
+[Y_i,T_j]+[T_i,Y_j].
$$

The two displayed color components are orthogonal. Gamma trace orthogonality gives the exact scalar identity

$$
\frac1{16}\sum_\alpha B_\alpha^2
=\Gamma(Y,T)I,\qquad
\Gamma=\frac12\sum_{i<j}\|\mathcal D_{ij}\|^2.
\tag{43}
$$

The triangle inequality in the direct sum of sixteen charge spaces yields

$$
\boxed{
q_n^{\rm amb}(\phi)^{1/2}
\le q_N^{\rm amb}(\phi)^{1/2}
+\left(\int\Gamma|\phi|^2\right)^{1/2}.
}
\tag{44}
$$

For $a^2=\sum_i\|Y_i\|_{\rm op}^2$, the explicit off-block form gives

$$
\Gamma
=V_K+\sum_{i<j}\|Y_iW_j-Y_jW_i\|_F^2
\le\frac{t^4}{4}+a^2t^2.
\tag{45}
$$

Thus (44) supplies an internal-form estimate, while the direct positive-remainder argument (27) is stronger for radius localization because it avoids the mixed $a^2t^2$ loss.

As a scale illustration only, in the collinear scalar fast Gaussian with eight independent matrices $W_1,\ldots,W_8$ having circular complex entry variance $1/(2\rho)$ and $W_9=0$, Wick contraction gives

$$
\begin{aligned}
\mathbb E V_K&=\frac{7(N-n)d_n}{\rho^2},\\
\mathbb E(\Gamma-V_K)
&=\frac{N-n}{2\rho}
\left(7\sum_{i\le8}\|Y_i\|_F^2+8\|Y_9\|_F^2\right).
\end{aligned}
\tag{46}
$$

For the first identity, each independent pair has

$$
\mathbb E\|
 (-i(W_iW_j^\dagger-W_jW_i^\dagger))_0
\|_F^2
=\frac{(N-n)d_n}{2\rho^2},
$$

and there are 28 pairs, each entering $V_K$ with coefficient $1/2$. These Gaussian expectations are not assumptions about an actual eigenstate.

## Selection scope

Every estimate above uses a fixed color embedding. Its scalar cutoff need not preserve gauge invariance, since the ambient equation and averaged charge form justify the argument. Haar averaging over fixed rank-$n$ projectors produces a gauge-invariant random-subspace observable. It does not bound the probability that some specially selected projector has a small compressed radius.

There is an exact way to expose a smooth selection cost. Let $P$ range over the rank-$n$ Grassmannian with normalized Haar measure, and let real weights $\zeta_P(X)$ satisfy

$$
\int\zeta_P(X)^2\,dP=1.
$$

Assume enough Lipschitz regularity and integrability to apply the cutoff argument, and define

$$
\begin{aligned}
p_{\rm sel}
&=\int dP\int dX\,
  \zeta_P(X)^2\mathbf1_{\{r_P\le R\}}|\Psi(X)|^2,\\
\mathcal E_{\rm sel}
&=\int dP\int dX\,|\nabla_X\zeta_P(X)|^2|\Psi(X)|^2.
\end{aligned}
$$

Apply (3) to each fixed $P$ with $\eta_P=\chi_R(r_P)\zeta_P$. Using $|\nabla(fg)|^2\le2g^2|\nabla f|^2+2f^2|\nabla g|^2$ and then integrating gives

$$
\boxed{
(\mathcal A_n(R)-\varepsilon)p_{\rm sel}
\le R^{-2}+\mathcal E_{\rm sel}
+\int dP\,dX\,
  \chi_R(r_P)^2\zeta_P(X)^2
  \mathcal W_{n,N}(T_P)|\Psi(X)|^2.
}
\tag{47}
$$

Gauge-equivariant weights make all the integrated observables gauge invariant. Concentrating them near a configuration-selected spectral projector requires control of $\mathcal E_{\rm sel}$. A deterministic moving projector cannot simply be substituted into the fixed-coordinate proof.

The [spectral tree construction](tree-localization.md) controls a scalar gauge-invariant partition and retains norm already present at sufficiently large radius. Its leaves move with the configuration. It does not by itself identify its internal derivatives with the fixed Cartesian derivatives used in (28), or provide the frame/selection estimate needed for (47). The [angular localization identity](angular-localization.md) controls the summed corrected-dilation source inside an already established scalar chart; it does not remove this internal-frame issue.

Finally, the [radial barrier](radial-barrier.md) makes the full natural scale $s_N\asymp N^{5/6}$ available to exact low-energy eigenstates and suppresses smaller radii. The present result adds a local dynamical constraint at the corresponding proper-block scale $s_n\asymp n^{5/6}$. It neither forces norm into the much farther region required by the current tree partition estimates nor proves that the tree's coupling cost is negligible. A global exclusion argument still needs those transfers. The exact inequalities above identify the coupling and selection quantities that such a transfer must control.
