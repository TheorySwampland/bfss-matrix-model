# A selected response transfer

Status: exact BFSS identities transfer the signed response in [the selected charge cancellation](selected-charge-cancellation.md) into more specific observables. Two central Clifford Ward identities have only scalar cutoff and inverse-radius sources. Exact Cartan averaging fixes the remaining finite representation coefficients, including a second three-form operator on the 128 branch. A further summed zero-charge Ward identity removes the mixed Yukawa term from a positive weighted sum of all three selected trial energies, without introducing a derivative of the zero state. The replacement retains a nonnegative cubic-invariant square, a signed color-summed fermion polarization, and an explicit cutoff source. Their necessary cancellation at order $N^{-1}$ is not proved. This is a derivation recorded on 2026-10-12, without a separate independent review.

## Convention

Retain the actual BFSS operator, physical zero state $\Omega$, annular real cutoff $\chi$, and selected Cartan multipliers $A_a$ from [the selected charge cancellation](selected-charge-cancellation.md). The three radial Clifford branches have dimensions $j=44,84,128$ and projectors $\Pi_j$. Their Cartan trial dimensions are $n_j=450,1980,3900$. Put

$$
\Gamma=\Pi_{44}+\Pi_{84}-\Pi_{128},\qquad
\mathcal T_j(Z)=\frac1{n_j}\sum_{a=1}^{n_j}A_a^*ZA_a.
\tag{1}
$$

The channel is supported in the $j$ block and satisfies $\mathcal T_j(I)=\Pi_j/j$. Decompose the Yukawa multiplier as $F=F_0+F_2+F_{\rm mix}$ relative to the rank-16 radial fermion coefficient subspace. The first term commutes with the radial Clifford algebra, the second preserves its chirality, and the third reverses it. The selected degree-nine energy response is

$$
\mathscr O_j^{(9)}
=\mathcal T_j(F_2)
-\frac1{2j}\left\{\Pi_j,\,2F_2+\frac32F_{\rm mix}\right\}.
\tag{2}
$$

The complete selected response also includes the explicit degree-six polynomial contribution $\mathscr O_j^{(6)}$, homogeneous of degree $-2$ after the normalization in the preceding note. Its selected energy and Gram mass are

$$
\begin{aligned}
\mathfrak e_j
&=\frac12\int a_j(r)(\chi'-8\chi/r)^2\,dr
+\left\langle\chi^2(\mathscr O_j^{(9)}+\mathscr O_j^{(6)})\right\rangle_\Omega,\\
m_j&=\int\chi^2a_j\,dr,\qquad
m=\|\chi\Omega\|^2=\sum_j j m_j.
\end{aligned}
\tag{3}
$$

Here $\langle B\rangle_\Omega=\int\langle\Omega(X),B(X)\Omega(X)\rangle\,dX$ whenever the displayed cutoff makes the pairing compactly supported. Write $b=\|\chi'\Omega\|$ and $c=\|\chi\Omega/r\|$. All subsequent identities retain the physical gauge constraint and are local; no uncut polynomial times $\Omega$ is placed in a global operator domain.

## Central Ward identity

There are two useful Hermitian Spin(9)-invariant homogeneous Clifford matrices:

$$
A_8=21\Pi_{44}-11\Pi_{84},\qquad
A_{16}=\Gamma.
\tag{4}
$$

The first has pure Clifford degree eight. Indeed, the invariant part of $\operatorname{End}(S_{256})$ has dimension three, with basis the three branch projectors. Degrees zero and sixteen supply $I$ and $\Gamma$. A remaining invariant is paired with degree $16-\ell$ by multiplication by $\Gamma$, so the remaining single copy has degree eight. Orthogonality to $I$ and $\Gamma$ forces its eigenvalue on $128$ to vanish and gives the ratio $84:-44=21:-11$ on $44:84$. The second matrix in (4) has degree sixteen by definition.

For either pair $(A,\ell)=(A_8,8)$ or $(\Gamma,16)$, let $P=r^\ell A$. The same distinct-word argument as in [the preceding note, equations (15)--(18)](selected-charge-cancellation.md) gives

$$
H(P\Omega)=\mathscr R(P)\Omega,
\qquad
\mathscr U_A=\operatorname{Herm}\bigl(r^{-\ell}\mathscr R(P)\bigr).
\tag{5}
$$

The response formulas there apply unchanged with degree eight replaced by the even degree $\ell$: their two parts have degrees $\ell+1$ and $\ell-2$. Define the real slice density

$$
a_A(r)=\langle\Phi(r),A\Phi(r)\rangle,\qquad
\Phi(r)=r^{(D-1)/2}\Omega(r\,\cdot).
$$

Then

$$
\boxed{
\left\langle\chi^2\mathscr U_A\right\rangle_\Omega
=\frac{\ell}{2}\int
\left(\frac{(\chi^2)'}r-\frac{\ell\chi^2}{r^2}\right)a_A(r)\,dr.
}
\tag{6}
$$

In particular,

$$
\left|\left\langle\chi^2\mathscr U_A\right\rangle_\Omega\right|
\leq\|A\|\left(\ell bc+\frac{\ell^2}{2}c^2\right).
\tag{7}
$$

The two slice densities are actual ground-state branch imbalances:

$$
a_{A_8}=924(a_{44}-a_{84}),\qquad
a_\Gamma=44a_{44}+84a_{84}-128a_{128}.
\tag{8}
$$

To prove (6), write the polar Hamiltonian as $-\partial_r^2/2+\mathcal H_{\rm ang}(r)$. The matrix $A$ has no radial dependence. In the angular inner product, the real expectation of $[\mathcal H_{\rm ang}(r),A]$ vanishes, because both operators are Hermitian on the local smooth slice. Using the zero-state equation therefore gives the pointwise identity

$$
\langle\Phi,\mathscr U_A\Phi\rangle
=-\frac{\ell}{2r}a_A'
-\frac{\ell(\ell-1)}{2r^2}a_A.
\tag{9}
$$

Integration against $\chi^2$ proves (6). Alternatively, compact testing of $H\Omega=0$ against $\chi^2r^{-\ell}P\Omega$, followed by integration by parts, yields the same formula without using a global angular operator domain. The estimate (7) follows from $|a_A(r)|\leq\|A\|\|\Phi(r)\|^2$ and Cauchy--Schwarz.

On a fixed natural-radius annulus, $c^2/m=O(N^{-5/3})$. If $b^2/m=O(N^{-1})$, (7) gives $|\langle\chi^2\mathscr U_A\rangle_\Omega|/m=O(N^{-4/3})$. These two particular signed responses are therefore below the requested energy scale under the cutoff premise.

Their degree-one Yukawa parts do not contain $F_{\rm mix}$. For Hermitian $P$, the formula

$$
\mathscr R_{\ell+1}(P)
=\frac32[F,P]-\frac i2\sum_{\alpha,\beta}P_{\alpha\beta}T_{\alpha\beta}
\tag{10}
$$

has an anti-Hermitian first term; its second term uses only the radial coefficient contraction $T_{\alpha\beta}$. For example,

$$
\mathscr U_\Gamma^{(1)}=-2\Gamma F_2.
\tag{11}
$$

This observation limits what these central Hermitian Ward identities alone can remove. It does not limit other zero-charge Ward identities, including the projected-potential identity below.

## Exact Cartan channel

There is no internal $84$ in $\operatorname{End}(44)$, so $\mathcal T_{44}(F_2)=0$. The other channels are

$$
\boxed{
\mathcal T_{84}(F_2)=-\frac1{1680}F_{84,84},
\qquad
\mathcal T_{128}(F_2)
=-\frac1{5376}F_{128,128}
-\frac{\sqrt{55}}{98560}\widetilde F_{2,128},
}
\tag{12}
$$

where $F_{a,b}=\Pi_aF_2\Pi_b$. The additional Hermitian observable $\widetilde F_{2,128}$ is defined next. Its appearance matters: the channel on the $128$ branch is not a scalar multiple of the actual three-form generator.

Realize $128$ as the gamma-traceless vector-spinor,

$$
V_{128}
=\ker\left[(\psi_i)\longmapsto\sum_i\gamma^i\psi_i\right],
\qquad
P_{ij}=\delta_{ij}-\frac19\gamma^i\gamma^j.
\tag{13}
$$

For an increasing triple $q=(a,b,c)$, define Hermitian three-form operator families on this space by

$$
\begin{aligned}
X_q&=P\bigl(i\delta_{ij}\gamma^{abc}\bigr)P,\\
Y_q&=P\left[
i\sum_{\operatorname{cyc}(a,b,c)}
(\delta_{ia}\delta_{jb}-\delta_{ib}\delta_{ja})\gamma^c
\right]P,\\
B_q&=\frac{X_q-2Y_q}{\sqrt8},\qquad
W_q=\frac3{\sqrt{440}}(3X_q+2Y_q).
\end{aligned}
\tag{14}
$$

Choose the compatible Clifford volume convention so that $B_q$ is the actual Hermitian $\mathfrak{so}(16)/\mathfrak{spin}(9)$ generator. A simultaneous overall sign of $B_q,W_q$ changes none of the following identities. These families satisfy

$$
\operatorname{Tr}(B_qB_{q'})
=\operatorname{Tr}(W_qW_{q'})
=32\delta_{qq'},\qquad
\operatorname{Tr}(B_qW_{q'})=0.
\tag{15}
$$

Write the actual multiplier $F_{128,128}=\sum_q v_q(X)B_q$, with its real cubic-over-radius-squared coefficients. Then

$$
\widetilde F_{2,128}=\sum_qv_q(X)W_q.
\tag{16}
$$

This is a defined actual multiplication observable, rather than a freely chosen extra response.

For completeness, the finite representation calculation is as follows. The $84$ occurs once in $\operatorname{End}(84)$, through the invariant nine-index volume tensor, and twice in $\operatorname{End}(128)$. One can see the latter multiplicity from $128=9\otimes16-16$ and $16\otimes16=\bigoplus_{k=0}^4\Lambda^k9$. Its multiplicity is $5-2\cdot2+1=2$.

For the $84$ branch, use orthonormal $\mathfrak{so}(16)$ generators. Their complement to $\mathfrak{spin}(9)$ has square sum $21I$ on $44\oplus84$: the full spinor Casimir is $30$, and the embedded Spin(9) contribution is $18/2=9$. The vanishing $44$-diagonal block consequently gives $\sum_q\operatorname{Tr}_{84}(B_q^2)=21(84-44)=840$. The selected $1980$ component has $\mathfrak{so}(16)$ Casimir $64$ and Spin(9) Casimir $42$, so its complement commutator-square sum is $64-42/2=43$. Expanding the commutator square gives $43=42-2(840)t$, where $\mathcal T_{84}(B_q)=tB_q$. This yields $t=-1/1680$.

For the $128$ branch, the Clifford traces and highest-weight moments in the $X,Y$ basis are

$$
H=\frac19
\begin{pmatrix}
1024&224\\224&544
\end{pmatrix},
\qquad
G=\frac1{84}
\begin{pmatrix}
4&1\\1&1
\end{pmatrix}.
\tag{17}
$$

Here $H$ is the Hilbert--Schmidt Gram matrix for one fixed triple. To obtain $G$, a unit highest-weight vector has nonzero moments only at $q=129,349,569,789$, with $\langle X_q\rangle=1$ for all four and $\langle Y_q\rangle=1,0,0,0$, respectively. The Cartan projector is the group average of the highest-weight rank-one operator. Since both three-form copies are antisymmetric, the corresponding lowest-weight moments have the opposite sign. Schur orthogonality gives the channel matrix $-H^{-1}G$ in this basis. In the equally normalized orthogonal basis $B,W$, it becomes

$$
\left.\mathcal T_{128}\right|_{84\oplus84}
=-\frac1{295680}
\begin{pmatrix}
55&3\sqrt{55}\\
3\sqrt{55}&117
\end{pmatrix}.
\tag{18}
$$

Its first column proves (12). These computations involve fixed representation dimensions and introduce no rank-dependent estimate for the actual ground state.

## Branch transfer

Let $M_{a,b}=\Pi_aF_{\rm mix}\Pi_b$. Substituting (12) into (2) gives, for real weights $w_j$,

$$
\begin{aligned}
\sum_jw_j\mathscr O_j^{(9)}
={}&-\frac{41w_{84}}{1680}F_{84,84}
-\frac{85w_{128}}{5376}F_{128,128}
-\frac{\sqrt{55}w_{128}}{98560}\widetilde F_{2,128}\\
&-\left(\frac{w_{44}}{44}+\frac{w_{84}}{84}\right)
(F_{44,84}+F_{84,44})\\
&-\frac34\sum_{j=44,84}
\left(\frac{w_j}{j}+\frac{w_{128}}{128}\right)
(M_{j,128}+M_{128,j}).
\end{aligned}
\tag{19}
$$

The mixed Yukawa part cancels pointwise precisely for weights proportional to $(44,84,-128)$. For these signed weights the remainder is

$$
\boxed{
-2(F_{44,84}+F_{84,44})
-\frac{41}{20}F_{84,84}
+\frac{85}{42}F_{128,128}
+\frac{\sqrt{55}}{770}\widetilde F_{2,128}.
}
\tag{20}
$$

The companion three-form in (20) is not a central branch reweighting of the original $F_2$. Also, signed weights on trial energies cannot by themselves give the positive weighted average needed for an upper variational estimate.

The restriction on pointwise cancellation is specific to this attempted branch sum. To see it directly, put $D_w=\sum_j(w_j/j)\Pi_j$. Its mixing response is $-3\{D_w,F_{\rm mix}\}/4$. The two relevant coefficients are $w_{44}/44+w_{128}/128$ and $w_{84}/84+w_{128}/128$. Both actual blocks can be nonzero. For example, embed an $\mathfrak{su}(2)$ triple $T_1,T_2,T_3$ in color space and take only $X_1=aT_1$ and $X_2=bT_2$ nonzero. Then every $\tau_{ijk}$ vanishes, so $F_2=0$, but $B_\alpha$ lies in the perpendicular $T_3$ coefficient direction and is nonzero. Thus $F_{\rm mix}\ne0$. The maps $v\mapsto\Pi_{128}C(v)\Pi_j$ are nonzero Spin(9) intertwiners from the irreducible $16$, hence injective, for both $j=44,84$. Both mixing blocks are therefore present as multiplication operators.

It follows that no nonzero nonnegative weights cancel this coefficient pointwise, and the central real identities (6) cannot supply it through their degree-one part. This is not an obstruction to cancellation in its expectation on the actual ground state. The next identity removes the term from a positive branch sum by introducing further actual observables.

## Projected potential Ward identity

Use the unnormalized Clifford generators $c_\alpha=\theta(x_\alpha)$, where

$$
x_\alpha^A=\sum_iX_i^A\gamma^i e_\alpha,\qquad
\langle x_\alpha,x_\beta\rangle=r^2\delta_{\alpha\beta},
\qquad
P_X=\frac1{r^2}\sum_\alpha|x_\alpha\rangle\langle x_\alpha|.
$$

Let $M_X=\sum_i\operatorname{ad}(X_i)\otimes\gamma^i$ on the full fermion coefficient space, so $F=-i\theta^tM_X\theta/2$. The charge potential is $B_\alpha=\theta(b_\alpha)$ with $b_\alpha=-M_Xx_\alpha/2$. Its radial coefficient projection is

$$
B_{\parallel,\alpha}
=\theta(P_Xb_\alpha)
=\frac1{r^2}\sum_\beta T_{\alpha\beta}c_\beta,
\qquad
T_{\alpha\beta}
=3\sum_{i<j<k}(\gamma^{ijk})_{\alpha\beta}\tau_{ijk}.
\tag{21}
$$

Define the Hermitian fermion polarization and nonnegative scalar multiplier

$$
\mathcal Z(X)=\frac i{r^2}\sum_{i<j<k}\tau_{ijk}F_{ijk},
\qquad
\mathcal W(X)=\frac{144}{r^2}\sum_{i<j<k}\tau_{ijk}^2.
\tag{22}
$$

Then there is an exact multiplication identity on the physical annular smooth core:

$$
\boxed{
\sum_{\alpha=1}^{16}\{Q_\alpha,B_{\parallel,\alpha}\}
=19F_2+\frac{21}{2}F_{\rm mix}+9\mathcal Z+\mathcal W.
}
\tag{23}
$$

Every first-order derivative cancels in the sum. For every real compactly supported radial $f$ on $(0,\infty)$, the actual zero-charge equation consequently gives

$$
\boxed{
\left\langle
f\left(19F_2+\frac{21}{2}F_{\rm mix}+9\mathcal Z+\mathcal W\right)
+rf'F_2
\right\rangle_\Omega=0.
}
\tag{24}
$$

Thus this Ward identity exposes $F_{\rm mix}$ itself without introducing a radial or angular derivative of $\Omega$.

Here is the coefficient derivation. Write $I=(l,A)$ and $a_{\alpha I}=\theta(v_{\alpha I})$ with $v_{\alpha I}=e_A\otimes\gamma^l e_\alpha$, so the kinetic charge is $K_\alpha=-i\sum_Ia_{\alpha I}\partial_I$. The coefficient of $\partial_I$ in $\sum_\alpha\{K_\alpha,B_{\parallel,\alpha}\}$ is proportional to

$$
\sum_{\alpha,\beta}T_{\alpha\beta}
\langle v_{\alpha I},x_\beta\rangle=0.
\tag{25}
$$

Indeed, $\langle v_{\alpha I},x_\beta\rangle=\sum_iX_i^A(\gamma^l\gamma^i)_{\alpha\beta}$ has only scalar and two-form Clifford components, orthogonal to the three-form matrix $T$. The remaining multiplier is $-i\theta^tZ_{\rm coef}\theta$, with

$$
\begin{aligned}
Z_{\rm coef}
&=\sum_{\alpha,I}v_{\alpha I}
\bigl(\partial_I(P_Xb_\alpha)\bigr)^t\\
&=-P_XM_XP_X+\frac{21}{2}M_XP_X
-\frac3{r^2}I_{\rm color}\otimes T.
\end{aligned}
\tag{26}
$$

The three terms arise by differentiating $r^{-2}$, $T_{\alpha\beta}$, and $x_\beta$ in (21). For the middle term,

$$
\sum_{\alpha,I}v_{\alpha I}\,\partial_IT_{\alpha\beta}
=21\sum_{i<j}[X_i,X_j]\otimes\gamma^{ij}e_\beta
=-21b_\beta.
\tag{27}
$$

The coefficient $21$ is $3$ times the seven choices of the remaining spatial index in $\sum_l\gamma^l\gamma^{lij}=7\gamma^{ij}$. The last term of (26) uses $\sum_l\gamma^lT\gamma^l=-3T$. The scalar contraction of (26) vanishes. Its skew part is

$$
-P_XM_XP_X+\frac{21}{4}(M_XP_X+P_XM_X)
-\frac3{r^2}I_{\rm color}\otimes T.
$$

Since the symmetrized one-leg radial Yukawa multiplier is $F_{\rm rad}=F_2+F_{\rm mix}/2$, this gives

$$
\sum_\alpha\{K_\alpha,B_{\parallel,\alpha}\}
=-2F_2+21F_{\rm rad}+9\mathcal Z
=19F_2+\frac{21}{2}F_{\rm mix}+9\mathcal Z.
\tag{28}
$$

The potential anticommutator is the scalar

$$
\sum_\alpha\{B_\alpha,B_{\parallel,\alpha}\}
=\sum_\alpha\|P_Xb_\alpha\|^2
=\frac{\|T\|_{\rm HS}^2}{r^2}
=\mathcal W,
\tag{29}
$$

which proves (23). Finally, $[Q_\alpha,f]=-if'c_\alpha/r$ and

$$
\sum_\alpha c_\alpha B_{\parallel,\alpha}=ir^2F_2
$$

give the extra term $rf'F_2$ in $\sum_\alpha\{Q_\alpha,fB_{\parallel,\alpha}\}$. Its expectation vanishes because each $Q_\alpha$ annihilates $\Omega$. The compact products $fB_{\parallel,\alpha}\Omega$ are smooth physical vectors in the charge domain, which justifies this integration by parts. This proves (24) with only the displayed first derivative of $f$.

## Positive weighted trial

Let

$$
\mathscr G_6=\sum_{j=44,84,128}j\,\mathscr O_j^{(6)},\qquad
\mathfrak S_8=\frac12\|(\chi'-8\chi/r)\Omega\|^2.
\tag{30}
$$

For the positive weights $(44,84,128)$, equations (2) and (12) give

$$
\sum_jj\,\mathscr O_j^{(9)}
=-2F_2-\frac32F_{\rm mix}
-\frac1{20}F_{84,84}
-\frac1{42}F_{128,128}
-\frac{\sqrt{55}}{770}\widetilde F_{2,128}.
\tag{31}
$$

Apply (24) with $f=\chi^2$ to remove the mixed term from its ground expectation. Define

$$
\mathscr B
=\mathscr G_6+\frac57F_2
-\frac1{20}F_{84,84}
-\frac1{42}F_{128,128}
-\frac{\sqrt{55}}{770}\widetilde F_{2,128}
+\frac97\mathcal Z+\frac17\mathcal W.
\tag{32}
$$

The exact positive weighted energy identity is

$$
\boxed{
\sum_jj\,\mathfrak e_j
=\mathfrak S_8
+\langle\chi^2\mathscr B\rangle_\Omega
+\frac27\langle r\chi\chi'F_2\rangle_\Omega.
}
\tag{33}
$$

No signed coefficient is used on the left. Consequently, at least one nonzero branch obeys

$$
\boxed{
\lambda_{256}^D(R)
\leq\min_{j:m_j>0}\frac{\mathfrak e_j}{m_j}
\leq
\frac{\mathfrak S_8
+\langle\chi^2\mathscr B\rangle_\Omega
+\frac27\langle r\chi\chi'F_2\rangle_\Omega}{m}.
}
\tag{34}
$$

The second inequality is the weighted-average inequality with weights $jm_j$ and total weight $m$. A branch with $m_j=0$ also has $\mathfrak e_j=0$, since its entire cutoff trial family vanishes. Thus (34) requires neither a lower bound on an individual branch mass nor a constant-rank interval.

The cutoff source in (33) must be retained. A useful bound in terms of the same projected scalar potential is

$$
\|F_2(X)\|\leq\frac{2\sqrt{\mathcal W(X)}}r,
\qquad
\left|\frac27\langle r\chi\chi'F_2\rangle_\Omega\right|
\leq\frac47 b\sqrt{\mathcal W_\chi},
\qquad
\mathcal W_\chi=\langle\chi^2\mathcal W\rangle_\Omega.
\tag{35}
$$

For the first estimate, the radial quadratic fermion matrix has rank at most sixteen and is proportional to $T/r^2$; its trace-norm bound gives $\|F_2\|\leq2\|T\|_{\rm HS}/r^2$. Equation (29) identifies the last expression with $2\sqrt{\mathcal W}/r$. The second estimate is Cauchy--Schwarz.

## Remaining estimate

Equation (33) is a new actual zero-state transfer, not a proof that its right side is small. In particular, the positive term $\mathcal W$ cannot be discarded in an upper bound. The signed term $\mathcal Z$ can cancel it, and the degree-six response remains. The basic coefficient bounds supply only

$$
0\leq\mathcal W\leq32V,\qquad
\|\mathcal Z\|
\leq\frac{2\sqrt{84}}3\,\frac{d}{r}\sqrt{\mathcal W},
\qquad d=N^2-1.
\tag{36}
$$

The first follows from $\sum_\alpha\|P_Xb_\alpha\|^2\leq\sum_\alpha\|b_\alpha\|^2=32V$. The second uses $\|F_{ijk}\|\leq8d$ and Cauchy--Schwarz over the 84 triples. These bounds do not control the signed combination in (32) at order $N^{-1}$. Taking absolute values in (33) can lose even more than the preceding direct $O(N^{1/3})$ response estimate.

At a fixed natural annulus, suppose $b^2/m=O(N^{-1})$. Then $\mathfrak S_8/m=O(N^{-1})$, since $c^2/m=O(N^{-5/3})$. A sufficient remaining premise in the new formulation is the explicit upper bound

$$
\boxed{
\frac1m\left[
\langle\chi^2\mathscr B\rangle_\Omega
+\frac27\langle r\chi\chi'F_2\rangle_\Omega
\right]\leq\frac C N.
}
\tag{37}
$$

It is equivalent, under this cutoff premise, to the positive weighted energy $\sum_jj\mathfrak e_j/m$ being $O(N^{-1})$. It is sufficient for (34), although requiring a small weighted average may be stronger than requiring one selected branch to be small.

The central identities (6) control two signed response combinations below the target scale. The finite channel calculation identifies an additional three-form polarization on the 128 branch. The projected-potential Ward identity (24) then transfers the mixed Yukawa expectation into the explicit scalar and fermion observables in (22), with a recorded cutoff source. What remains unproved is the needed cancellation among these actual ground-state expectations. None of these upper Dirichlet reductions constructs a positive full-space eigenvector or settles finite positive mass accumulation.
