# Mixed graph of the complete binary response row

## Result

The mixed graph premise left in [the physical square-column calculation](binary-square-column.md#form-control-of-the-reconstructed-metric) holds for the complete ordered finite Schur row. No finite-excitation assumption on an inverse response and no slow derivative of the retained test vector are needed.

Retain

$$
\begin{gathered}
P=JJ^*,\quad Q=1-P,\quad
C=Q\mathcal QP,\quad G=C^*,\\
B=E+QsQ,\quad R=B^{-1},\quad
V=Q(R_0+R_1)Q,
\end{gathered}
\tag{1}
$$

with the completed moving inverse of the preceding work. Here $R$ means the inverse, while $R_0+R_1$ is the physical charge remainder. The slow charge $s$ is complete, including its child curvature and its action on intermediate non-singlets. The finite Schur operator is exactly

$$
W_\chi=\chi_1R^2-\chi_2RV\chi_1R^2-\chi_2R^2V\chi_1R.
\tag{2}
$$

For every retained physical $v\in PL^2$, the formal expression $W_\chi^*Cv$ has a canonical bounded extension $\phi_v$. At singleton separation $d\asymp N^{5/6}$, with $M=N-1$, $t=\sqrt{NM}/d$, and $\delta=t/\sqrt d=O(N^{-1/4})$, it satisfies

$$
\boxed{
\begin{aligned}
\|\phi_v\|_{X_{k+1/2}}&\le C_kd^{-1/2}\delta\|v\|,\\
\|EW_k\phi_v\|+\|sW_k\phi_v\|&\le C_k\delta\|v\|,\\
\|(\mathcal N_B+1)^{1/2}p_*(\chi_0\phi_v)\|
&\le CN^{3/4}\delta\|v\|.
\end{aligned}}
\tag{3}
$$

The cutoff $\chi_0$ is supported inside the physical tube and natural child ball and equals one near the initial slow support. The first two estimates hold for every prescribed fixed nonnegative excitation weight $k$, once $N$ is sufficiently large for the finite collection of weights being used. The third is the actual local mixed derivative, with singleton weight one on child momenta and weight $N$ on normalized center momenta. All moving-coefficient and residual Gauss terms remain in its proof.

Let $\mathbf M\psi=(M_A\psi)_A$ be the reconstructed scalar momentum column in the preceding note. For natural compact data $f=Ju$ satisfying $\|u\|=O(1)$ and $\|p_*u\|^2\le CN^{7/3}$, the complete reconstructed metric contribution has the form extension

$$
\boxed{
\left\|GW_\chi Q\frac12\mathbf M^*\mathbf MJu\right\|
\le CN^{-5/6}.
}
\tag{4}
$$

The displayed expression is defined by form duality when its uncontracted second-order column is only a distribution. Its two finite Schur corrections beyond $G\chi_1R^2$ have total norm $O(N^{-13/12})$. Thus the full metric term is below the target charge error without a second derivative of $u$ or a small-charge premise on $u$.

This is thirty-ninth-batch exploration, pending independent review. [ENTRY.md](../ENTRY.md) was reread in full. A focused helper supplied the signed-weight domain and duality argument. The factorization of the complete adjoint row and its physical form consequence are developed here. The previous positive-weight inverse, physical local graph, and finite-output retained-row results are inputs, not reaudited proofs. The nonmetric part of the complete square column and the original positive point-spectrum question remain unresolved.

## Signed excitation space

Let $\mathcal H=QL^2$ be the residual-gauge-equivariant normal Hilbert space of the completed moving problem. Write

$$
\mathscr N=\mathcal N_B+\mathcal N_F,
\qquad W_a=(1+\mathscr N)^a,
\qquad a\in\mathbb R.
\tag{5}
$$

For $a\ge0$, $X_a$ is the domain of $W_a$ with norm $\|W_a\cdot\|$. For $a<0$, it is the completion of $\mathcal H$ in that norm. The pivot pairing on $\mathcal H$ identifies

$$
X_a'=X_{-a}.
\tag{6}
$$

These are excitation spaces, not slow Sobolev spaces. Negative $a$ allows distributions in the fast variables; it does not by itself provide a slow derivative. The moving weights commute with $Q$, $E$, scalar slow cutoffs, and the residual gauge action. We use the common smooth physical core first and take its weighted closures afterward.

The positive-weight commutator from [the excitation hierarchy](binary-retained-charge.md#weighted-inverse) extends to every fixed real exponent:

$$
\|[B,W_a]W_{-a}\|+\|[s,W_a]W_{-a}\|
\le C_at.
\tag{7}
$$

There are two direct ways to see the negative extension. The existing occupation-block proof uses only shifts $m=n\pm2$ and bounded divided differences of $(n+1)^a$, which hold for real $a$. Alternatively, for $p>0$ put $D_p=[B,W_p]W_{-p}$. Formal symmetry gives the exact core identity

$$
[B,W_{-p}]W_p=D_p^*,
\qquad [B,W_{-p}]=D_p^*W_{-p}.
\tag{8}
$$

The same identity holds with $s$. Thus the bounded multiplier $W_{-p}$ has a bounded commutator and preserves the corresponding closed graph domain. This supplies the domain statement needed to use a negative weight; it is not an adjunction of an unbounded positive-weight estimate without its domain.

For an initial smooth source $r$, write $\eta=Rr$. Since the weights commute with $Q$ and $E$,

$$
BW_a\eta=W_ar+[B,W_a]\eta.
\tag{9}
$$

Apply the unweighted inverse and absorb $C_at\|R\|\le C_a\delta$. The accepted unweighted $E,s$ graph then gives

$$
\boxed{
\begin{aligned}
\|Rr\|_{X_{a+1/2}}&\le C_ad^{-1/2}\|r\|_{X_a},\\
\|EW_aRr\|+\|sW_aRr\|&\le C_a\|r\|_{X_a},
\qquad a\in\mathbb R.
\end{aligned}}
\tag{10}
$$

The half-weight gain follows from $E^2\ge cd\mathscr N$ on $Q$. The complete $s$ graph includes its moving $P$ component; the already bounded off-diagonal connection is absorbed by the same parameter. For negative $a$, approximation of a source in the $X_a$ norm makes $W_aRr$ Cauchy in the stated closed graphs and defines the extension of $R$. For positive $a$, the accepted bounded weight truncations give the corresponding argument. These extensions agree on overlapping source spaces by density.

Only a finite range of exponents is ever used in a given estimate. No uniform threshold in $N$ over an unbounded set of exponents is asserted.

## Signed local map

Let $\chi$ be a real residual-gauge-invariant slow cutoff with support in the physical tube and natural child ball and $\|\nabla\chi\|_\infty\le C/d$. The local physical remainder $V$ is formally symmetric there. Its exact excitation bandwidth is four:

$$
\Pi_mV\Pi_n=0\quad\text{for }|m-n|>4,
\qquad \Pi_n=\mathbf1_{\{n\}}(\mathscr N).
\tag{11}
$$

This is the bandwidth of the moving differential operator; it already includes derivatives of its occupation projections. For any real $a$, ratios $(m+1)^a/(n+1)^a$ stay bounded on the shifts in (11). Consequently the finite-band comparison used for positive weights remains valid:

$$
\|W_aV\psi\|
\le C_a\sup_{\theta\in[0,2\pi]}
       \|V U_\theta W_a\psi\|,
\qquad U_\theta=e^{i\theta\mathscr N}.
\tag{12}
$$

Apply (12) to $\psi=\chi Rr$, initially with a smooth source. All graph estimates for $U_\theta W_a\chi Rr$ in the previous positive-weight proof follow from (10) for the finite list of shifted real exponents. In particular the changing phase is still differentiated:

$$
\|[s,U_\theta]\zeta\|\le Ct\|W_1\zeta\|.
\tag{13}
$$

Its largest annihilator-graph contribution uses $W_{a+3/2}Rr$, which is bounded by (10) with source exponent $a+1$. Neither the sign of $a$ nor the sign of $a+1$ changes this calculation. The local Gauss-preserving kinetic argument therefore gives the same reconstructed derivative allowance $N^{-1/2}$ and the same multiplier allowance $\delta$ as before. Thus

$$
\boxed{
\|V\chi Rr\|_{X_a}
\le C_a\delta\|r\|_{X_{a+1}},
\qquad a\in\mathbb R.
}
\tag{14}
$$

For negative source exponents, (14) defines the continuous map by density. The proof is applied to ordinary smooth physical vectors before taking that closure, so no Gauss identity is applied directly to an unspecified distribution.

The opposite cutoff order has the same estimate, with its actual commutator retained. Only the reconstructed derivative differentiates $\chi$:

$$
[V,\chi]
=Q\,i\theta_f(\Gamma^ev)\cdot K_e^{-1}
       \sum_{r\ne e}[z_r,\partial_r\chi]\,Q.
\tag{15}
$$

The overall sign in (15) follows $p=-i\partial$ and has no role in its norm. This is a multiplier. Its scalar reconstructed components commute, so the Clifford relation followed by the singleton trace Gram gives

$$
\|[V,\chi]\psi\|_{X_a}
\le C_ad^{-3/2}\|\nabla_*\chi\|_\infty
             \|\psi\|_{X_{a+1/2}}.
\tag{16}
$$

The finite-band comparison extends (16) to real $a$ without differentiating a moving frame. There is no coefficient-derivative remainder because (15) is already multiplication. Combining (16) and (10) gives

$$
\|[V,\chi]Rr\|_{X_a}
\le C_ad^{-2}\|\nabla_*\chi\|_\infty\|r\|_{X_a}.
\tag{17}
$$

The prescribed cutoff has $\|\nabla_*\chi\|_\infty\le C\sqrt N/d$, so the coefficient in (17) is $O(\sqrt N\,d^{-3})=O(N^{-2})$. It is smaller than $\delta$. The identity $\chi VR=V\chi R-[V,\chi]R$ therefore proves

$$
\|\chi VRr\|_{X_a}\le C_a\delta\|r\|_{X_{a+1}}
\qquad(a\in\mathbb R).
\tag{18}
$$

Every operator in (14)–(18) preserves residual gauge equivariance. The local square used in obtaining (14) retains $G_s(h_v)=-G_f(h_v)$; after applying an annihilator it includes the generator on its additional fast coordinate index. The complete slow charge is never replaced by a separate child-singlet Hamiltonian.

## Dual map without finite occupation

Use (14) with $a=-k-1$. It gives

$$
V\chi R:X_{-k}\longrightarrow X_{-k-1},
\qquad \|V\chi R\|\le C_k\delta.
\tag{19}
$$

Taking the pivot adjoint using (6), formal symmetry of $V$ on the physical region, reality of $\chi$, and self-adjointness of the completed $R$ yields

$$
\boxed{
R\chi V:X_{k+1}\longrightarrow X_k,
\qquad \|R\chi Vg\|_{X_k}\le C_k\delta\|g\|_{X_{k+1}}.
}
\tag{20}
$$

This holds for every fixed real $k$; nonnegative $k$ is what the row construction uses. It has one excitation-weight loss, no slow-derivative requirement on $g$, and no occupation cutoff. It is first the common-core adjoint identity and then the unique bounded extension. When $Vg$ is only a slow distribution, (20) defines the composition $R\chi Vg$ by its pairing with the forward map in (19).

The distinction between this composition and its factors matters. Equation (20) does not assert that $Vg\in L^2$, nor that $R\chi Vg\in\operatorname{Dom}B$. It asserts that the combined expression is an actual $X_k$ vector. An additional outer inverse can then put this vector in the required $E,s$ graph. That is exactly the order present in the previously problematic term.

Likewise, adjunction of (18) gives $RV\chi:X_{k+1}\to X_k$ with the same bound. No cutoff has been commuted through $R$.

## Ordered source factorization

For arbitrary retained $v\in PL^2$, define

$$
y_j(v)=R\chi_jCv,
\qquad j=1,2.
\tag{21}
$$

This definition uses the finite-output retained-row adjunction from [the finite Schur algebra](binary-schur-algebra.md#finite-output-graph-consequence). More explicitly, $y_j=(G\chi_jR)^*v$, and for each prescribed fixed weight

$$
\|y_j(v)\|_{X_k}\le C_k\delta\|v\|.
\tag{22}
$$

The column $Cv$ itself can be a first slow derivative of an $L^2$ section and need not lie in $L^2$. The operator $G\chi_jR$ includes the derivative of $\chi_j$ when $G$ acts. Thus (21) keeps the actual order $R\chi_jC$, rather than replacing it by $RC\chi_j$. The finite-excitation fact used in this input result concerns the retained output row of $G$, not the inverse response $y_j$.

The exact adjoint order in (2) is

$$
W_\chi^*C
=R^2\chi_1C-R^2\chi_1VR\chi_2C-R\chi_1VR^2\chi_2C.
\tag{23}
$$

Define a genuine positive-weight source by

$$
\boxed{
z_v=y_1(v)-(R\chi_1V)y_2(v)-\chi_1VR\,y_2(v).
}
\tag{24}
$$

The middle term is covered by the new dual map (20). The last is covered by (18). Equations (20), (22), and (18), with the input weight raised by one, prove

$$
\|z_v\|_{X_k}\le C_k(\delta+\delta^2)\|v\|,
\qquad
\|z_v-y_1(v)\|_{X_k}\le C_k\delta^2\|v\|.
\tag{25}
$$

The source $z_v$ generally has neither finite occupation nor compact slow support. Both properties are unnecessary. The canonical extension of (23) is now simply

$$
\boxed{\quad \phi_v=Rz_v.\quad}
\tag{26}
$$

This equality is exact on the common core, with the original cutoff and inverse order unchanged. Its right side defines the bounded extension for all retained $L^2$ test vectors. Equations (10) and (25) give the first two lines of (3). They also show that the difference from the leading response $R^2\chi_1Cv=Ry_1(v)$ obeys the same graph bounds with $\delta$ replaced by $\delta^2$.

No slow derivative of $Cv$ or of $v$ has entered this argument. In particular the problematic second term in (23) is handled as

$$
R\bigl[(R\chi_1V)y_2(v)\bigr].
\tag{27}
$$

The bracket is the genuine $X_k$ source furnished by duality; the remaining outer inverse supplies its closed graph.

## Local physical mixed graph

Let $\chi_0$ be a compact physical slow cutoff equal to one near the support of $Ju$. The established local graph applies to $Rz_v$, since (25) provides every weight in the finite hierarchy it consumes. One useful stronger formulation keeps the moving phase and excitation weight visible. For each prescribed fixed $k\ge0$ put

$$
\psi_{\theta,k}=U_\theta W_k\chi_0\phi_v.
\tag{28}
$$

Uniformly in $\theta\in[0,2\pi]$,

$$
\begin{aligned}
\|\psi_{\theta,k}\|+\|a\psi_{\theta,k}\|_{\ell^2}
&\le C_kd^{-1/2}\delta\|v\|,\\
\|E\psi_{\theta,k}\|+\|s\psi_{\theta,k}\|
 +\|Ea\psi_{\theta,k}\|_{\ell^2}
 +\|sa\psi_{\theta,k}\|_{\ell^2}
&\le C_k\delta\|v\|.
\end{aligned}
\tag{29}
$$

These are the actual graph estimates for changing coefficients. They use $[s,U_\theta]$ in (13), the weighted inverse, the established annihilator commutator, and the scalar cutoff commutator; they do not regard $U_\theta$ or $W_k$ as slow-constant.

Each $\psi_{\theta,k}$ is residual-gauge-equivariant. In the local slow-square estimate its fast Gauss substitution remains $G_s(h_v)\psi=-G_f(h_v)\psi$. On $a\psi$, the additional fast coordinate index contributes its own generator. With the natural local allowances $\Lambda=O(N^{7/3})$ and $\beta=O(d)$, this full square gives

$$
\boxed{
\|(\mathcal N_B+1)^{1/2}p_*\psi_{\theta,k}\|
\le C_kN^{3/4}\delta\|v\|.
}
\tag{30}
$$

The relative-center component uses the exact positive decomposition $s^2=s_{\rm child}^2+p_c^2/2$ and costs no more. Equation (30) at $k=0$, $\theta=0$ is the third line of (3). The same proof for $z_v-y_1(v)$ replaces its factor $\delta$ by $\delta^2$.

All local statements are made after $\chi_0$. The completed inverse responses are not assumed to remain inside the physical tube. Their lack of compact support is handled by localization of the graph estimate, not by setting their tails to zero.

## Full metric form

In the exact Hamiltonian of [the square-column calculation](binary-square-column.md#exact-reduced-hamiltonian),

$$
M_A=-\sum_{r\ne e}\langle[w_A,z_r],p_{b_r}\rangle,
\qquad \mathbf M\psi=(M_A\psi)_A.
\tag{31}
$$

These scalar operators are symmetric on the local core. Their coefficients depend on $b_e,z$, while their slow derivatives are transverse. The complete reconstructed metric is $\frac12\mathbf M^*\mathbf M$, including every term generated when the derivative acts on the moving vacuum.

The exact Clifford reduction and moving-coefficient estimate give

$$
\begin{aligned}
\|\mathbf M\psi\|^2&=2\|R_\partial\psi\|^2,\\
\|\mathbf M\psi\|
&\le Cd^{-3/2}\|(\mathcal N_B+1)^{1/2}p_*\psi\|
 +CNd^{-5/2}\left(\|a\psi\|_{\ell^2}+\sqrt M\|\psi\|\right).
\end{aligned}
\tag{32}
$$

Equations (29)–(32) imply, near the support of $f=Ju$,

$$
\|\mathbf M\phi_v\|_{\operatorname{supp}f}
\le CN^{-1/2}\delta\|v\|
=CN^{-3/4}\|v\|.
\tag{33}
$$

To make this localization literal, use $\mathbf M(\chi_0\phi_v)$ and subtract $[\mathbf M,\chi_0]\phi_v$. The latter is the scalar reconstructed cutoff multiplier underlying (15) and is smaller by (16) and (3). For the two correction terms in (23), the right side of (33) improves to $CN^{-1/2}\delta^2\|v\|=CN^{-1}\|v\|$.

On the input, the stated first kinetic premise and the actual differentiated-vacuum bound give

$$
\begin{aligned}
\|\mathbf MJu\|
&\le Cd^{-3/2}\bigl(\|p_*u\|+t\|u\|\bigr)
 +CN\sqrt M\,d^{-5/2}\|u\|\\
&\le CN^{-1/12}.
\end{aligned}
\tag{34}
$$

For smooth physical inputs, the actual adjoint order and integration by parts yield

$$
\left\langle v,GW_\chi Q\frac12\mathbf M^*\mathbf MJu\right\rangle
=\frac12\langle\mathbf M\phi_v,\mathbf MJu\rangle.
\tag{35}
$$

Here $Q\phi_v=\phi_v$. The right side is bounded on all retained $L^2$ test vectors by (33)–(34). It therefore defines a retained $L^2$ vector by Riesz representation even when $\mathbf M^*\mathbf MJu$ is only a distribution. Explicitly,

$$
\frac12|\langle\mathbf M\phi_v,\mathbf MJu\rangle|
\le CN^{-5/6}\|v\|.
\tag{36}
$$

This proves (4) for the full ordered $W_\chi$. Using the improved correction version of (33) gives $N^{-1}N^{-1/12}=N^{-13/12}$ for its two additional terms. Approximation in the natural first-derivative input norm extends (35) to compact physical data with only the stated kinetic regularity. No uncontracted $L^2$ square column is inferred.

## Remaining column

The full-row mixed graph condition in the preceding note is closed. The physical second slow derivative has not vanished; its entire contribution is controlled through the actual Schur row as a form, below the target charge error. The signed-weight lemma also supplies a reusable ordered $R\chi V$ map for nonpolynomial responses with one excitation-weight loss.

What remains in the square-column approach is the combined Schur contraction of the nonmetric terms: the changing-vacuum kinetic column, the physical fast quadratic column, the ordered $\{L_A,M_A\}$ term, orbit spin, bosonic interactions, and the mixed Yukawa column. The new graph alone supplies no additional cancellation among them. The retained compression and the finite Schur remainder keep their previously proved sizes, and the compact child probability premise remains separate. No full target lift or exact positive spectral atom follows from (4).
