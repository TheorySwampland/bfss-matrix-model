# The actual Clifford response of the negative branch

## Result

The imaginary part of the first-charge Gram from [the charge-transfer theorem](core-negative-charge-transfer.md) is fixed by an actual BFSS companion relation. Let $M(y)=E(n)^TF(n)$ be the real skew mixed-frame matrix, and retain
$W=6\nu_y/x$, $\mathsf A=L/h$, and
$w_{\alpha\ell}=Q_\alpha(\chi G_\ell u)/h$.
For every fixed bounded continuous real $f$,

$$
\boxed{
\begin{aligned}
\sum_\ell\langle w_{\alpha\ell},f(L/h)w_{\beta\ell}\rangle
={}&672\delta_{\alpha\beta}
\langle u,\chi^2\nu_y^2f(W)u\rangle\\
&+368i\,
\langle u,\chi^2\nu_y^2f(W)M_{\alpha\beta}u\rangle
+o(1).
\end{aligned}
}
\tag{1}
$$

In particular, for $f\ge0$, the complete complex Gram matrix has the lower bound

$$
\boxed{
\mathcal G_f
\ge304\langle u,\chi^2\nu_y^2f(W)u\rangle I_{16}
+o(1).
}
\tag{2}
$$

No endpoint Gram gap is required. When the displayed scalar weight stays positive, the sixteen charge rows, viewed in the direct sum over the eighty-four labels, are uniformly linearly independent over $\mathbb C$.

The new mechanism is a single actual dilation seed. Its sixteen coordinate-fermion companions determine its Clifford covariance, and the eighty-four previous descendants are its internal grade-three responses. The corresponding thirty-six grade-two responses have a nonzero exact spectral intensity as well. Their BFSS formula retains a fermion-spin term, so this does not give a negative-branch contradiction.

All statements concern the actual global Hamiltonian and its native full Dirichlet realization. They use the balanced interior observation and negative-endpoint hypotheses of the [finite hierarchy](core-negative-iterated-charge.md). No original mass-window membership is asserted for the new rows.

These are fifty-fourth-batch analytic derivations, pending independent review. A primary Fierz reference was newly consulted and is identified below. No numerical computation is used.

## Setup and the dilation seed

Write

$$
\begin{gathered}
h=d^{-1},\qquad s=\sqrt{d/N},\qquad
\varepsilon\le C_0h^{5/3},\qquad
u\in\operatorname{Ran}\mathbf1_{[0,\varepsilon]}(L),\quad
\|u\|\le1,\\
S_\alpha=Q_\alpha/\sqrt h,\qquad
a_\beta=x^{-1}C_\beta-i\nu_y^{-1}T_\beta,\qquad
C_\beta=c(E_y e_\beta),\\
0<x_-\le x\le x_+,\qquad
\nu_y\ge\nu_0,\qquad s\|A(y)\|\le K.
\end{gathered}
\tag{3}
$$

The cutoff $\chi$ and all enclosing observations are physical scalar multipliers with compact interior support and first derivatives $O(s)$. The negative-endpoint defect on an enclosing observation is $D=o(1)$. Set

$$
D_0=y\cdot\nabla+\frac{9d}{2},\qquad
\mathcal D=hD_0,\qquad
r=\frac{\chi\mathcal D u}{\sqrt h},\qquad
e_\beta=\chi C_\beta u.
\tag{4}
$$

Here $\mathcal D$ is the skew-adjoint dilation differential expression. In the radially flattened realization it is $h(x\partial_x+1/2)$.

The exact diagonal anticommutator and homogeneity identity are

$$
\{Q_\alpha,C_\alpha\}=-2i\mathcal D,
\qquad
[Q_\alpha,\mathcal D]=hQ_\alpha-3hT_\alpha .
\tag{5}
$$

The first identity also supplies a compact form estimate:

$$
\boxed{
\|\mathcal Dz\|
\le C\bigl(q_L[z]+h\|z\|^2\bigr)^{1/2}.
}
\tag{6}
$$

Indeed the accepted compact estimate
$q_L[C_\alpha z]\le C(q_L[z]+h\|z\|^2)$ bounds the two terms in the anticommutator. All identities begin on compact physical smooth vectors and extend by the established form approximation.

For an enclosing cutoff $\eta$, the true interior square gives

$$
q_L[\eta Q_\alpha u]
=\|\eta Lu+[Q_\alpha,\eta]Q_\alpha u\|^2
\le C(\varepsilon^2+h^2s^2\varepsilon).
\tag{7}
$$

Equations (6) and (7) therefore control the dilation of the charge source:

$$
h^{-1}\|\chi\mathcal DQ_\alpha u\|
\le C\sqrt{\varepsilon/h}+o(1).
\tag{8}
$$

Moving the enclosing cutoff through $\mathcal D$ only introduces its first derivative. Likewise
$\|\chi_{\rm out}\mathcal Du\|=O(\sqrt h)$, so the charge-cutoff term in $S_\alpha r$ costs $O(\sqrt h\,s)$.

The negative-endpoint equation is
$T_\alpha u=-i(\nu_y/x)C_\alpha u+i\nu_y a_\alpha u$.
Combining it with (5)--(8) proves the two actual companion relations

$$
\boxed{
S_\alpha r=\frac i2We_\alpha+o_{L^2}(1),
\qquad
S_\alpha e_\alpha=-2ir+o_{L^2}(1).
}
\tag{9}
$$

The errors are bounded by
$C(D+\sqrt{\varepsilon/h}+\sqrt h\,s)$ on the enclosing observation. No summation over $\alpha$ is used in the second formula.

## A native companion equation

The accepted exact position-charge commutator is

$$
[L,C_\beta]=-2ihQ_\beta+6ihT_\beta.
\tag{10}
$$

It gives the exact local weak equation

$$
\begin{aligned}
(\mathsf A-W)e_\beta
={}&\chi C_\beta\mathsf Au
-2i\chi Q_\beta u
-6\chi\nu_y a_\beta u\\
&+[\mathsf A,\chi]C_\beta u.
\end{aligned}
\tag{11}
$$

The compact coordinate-form estimate gives
$\|e_\beta\|_{\mathcal H}\le C$, where
$\|z\|_{\mathcal H}^2=\|z\|^2+q_L[z]/h$.
The first three terms in (11) tend to zero in $L^2$. The last is
$O(\sqrt h\,s)$ in $\mathcal H'$ by the scalar charge-form commutator, with an enclosing compact coordinate image inserted. Thus

$$
(\mathsf A-W)e_\beta=o_{\mathcal H'}(1).
\tag{12}
$$

The first relation in (9) makes $r$ a bounded form vector. Apply $S_\alpha$ to it only as a map $L^2\to\mathcal H'$, retain $[S_\alpha,W]=O(\sqrt h\,s)$, and use the second relation:

$$
\boxed{
\|r\|_{\mathcal H}\le C,\qquad
(\mathsf A-W)r=o_{\mathcal H'}(1).
}
\tag{13}
$$

All these are interior identities for the actual native operator. They do not require a self-adjoint Dirichlet charge or charge spectral invariance.

The dilation seed also retains the negative endpoint. Each $a_\beta$ is homogeneous of degree zero, so $[\mathcal D,a_\beta]=0$. Apply (6) to an enclosing compact image $a_\beta u$, using the accepted actual endpoint IMS estimate
$q_L[\eta a_\beta u]\le C(h+\varepsilon)D+Ch^2s^2$.
After division by $\sqrt h$, this gives
$\sum_\beta\|a_\beta r\|^2=o(1)$; the cutoff correction uses only $h\,y\cdot\nabla\eta$.

The joint constraint is inherited. The original bound
$\|\chi\mathscr Cu\|=O(\sqrt h)$ and the balanced Clifford commutator
$[\mathscr C,C_\beta]=O(h)$ give $\mathscr Ce_\beta=O(\sqrt h)$.
The $\mathscr C^2$ test from the preceding batch gives
$\mathscr CS_\alpha e_\beta=o(1)$. Equation (9) then yields
$\mathscr Cr=o(1)$.

## The actual coordinate Gram

Let $E(n)$ and $F(n)$ be the normalized position and potential frames. Their mixed matrix is

$$
M=E(n)^TF(n),\qquad M^T=-M,\qquad \|M\|\le1.
\tag{14}
$$

For the negative annihilators,

$$
\{a_\beta,a_\gamma^*\}=4H_{\beta\gamma},
\qquad H=I+iM,\qquad
C_\beta=\frac x2(a_\beta+a_\beta^*).
\tag{15}
$$

Consequently the endpoint defect and the CAR give, for every bounded scalar $b$ on the observation,

$$
\boxed{
\langle e_\beta,b\,e_\gamma\rangle
=\langle u,\chi^2x^2b\,H_{\beta\gamma}u\rangle+o(1).
}
\tag{16}
$$

For a fixed family of bounded $b$ this error is controlled by $D$. Thus the imaginary coordinate-fermion Gram is determined by the actual geometry, including when $H$ is singular.

The matrix $M$ lies in the grade-three subspace
$\operatorname{span}\{\gamma^{pqr}\}$. In the expression $E^TB$, the color coefficient is the fully antisymmetric cubic invariant
$\langle y_p,[y_q,y_r]\rangle$. The one-gamma contractions in
$\gamma^p\gamma^{qr}$ therefore vanish, leaving only the three-gamma part.

## One seed for the eighty-four descendants

Apply the actual filtered Clifford hierarchy from the preceding batch to the finite union of seeds $r,e_1,\ldots,e_{16}$ and the previous $v_\ell=\chi G_\ell u/\sqrt h$. Use common nested cutoffs and the same fixed spectral filter, and write $\Gamma_\alpha$ for the resulting normalized operations. All equalities involving $\Gamma$ below are finite-family $L^2$ statements with an $o(1)$ error.

Equation (9) and the form-small filter comparison give

$$
\Gamma_\alpha r=\frac i2\sqrt W\,e_\alpha+o(1).
\tag{17}
$$

Hence, for every fixed bounded continuous $b$,

$$
\boxed{
\langle\Gamma_\alpha r,b(\mathsf A)\Gamma_\beta r\rangle
=\frac32
\langle u,\chi^2x\nu_y b(W)H_{\alpha\beta}u\rangle+o(1).
}
\tag{18}
$$

In particular, normalized Clifford isometry gives the seed's actual spectral intensity

$$
\boxed{
\langle r,b(L/h)r\rangle
=\frac32\langle u,\chi^2x\nu_y b(W)u\rangle+o(1).
}
\tag{19}
$$

The exact grade-three contraction is
$12G_\ell=\sum_{\alpha,\beta}\ell_{\beta\alpha}\{Q_\alpha,C_\beta\}$.
The original charge and cutoff errors are
$O(\sqrt{\varepsilon/h}+\sqrt h\,s)$, so

$$
12v_\ell
=\sum_{\alpha,\beta}\ell_{\beta\alpha}S_\alpha e_\beta+o(1).
\tag{20}
$$

Define the internal quadratic lift on the finite normalized family by

$$
\widehat J(K)
=-\frac i4\sum_{\alpha,\beta}
K_{\alpha\beta}\Gamma_\alpha\Gamma_\beta,
\qquad K^T=-K.
\tag{21}
$$

To substitute (17) into (20), first replace each charge by its bounded filtered operation. This permits transporting the $L^2$ companion error without differentiating it. The scalar $W$ commutators are retained by the finite-hierarchy calculus. It follows that

$$
\boxed{
v_\ell=-\frac23\widehat J(\ell)r+o(1),
\qquad
w_{\alpha\ell}
=-\frac23\sqrt W\,\Gamma_\alpha\widehat J(\ell)r+o(1).
}
\tag{22}
$$

The second formula also uses the accepted form-small filtering of the actual $v_\ell$ before applying its next charge. Thus it applies to the original actual first-charge row, not just to a newly chosen filtered surrogate.

## A finite Clifford certificate

The following identities are identities of the ordinary sixteen-generator Clifford algebra and therefore apply to the finite approximate family with $o(1)$ errors:

$$
\boxed{
\sum_{i<j}\widehat J(\gamma^{ij})^2=72I,
\qquad
\sum_{p<q<r}\widehat J(\gamma^{pqr})^2=168I.
}
\tag{23}
$$

Here is a direct analytic certificate for the first constant. The real Spin(9) spinor has eight pairs of weights $\pm w_\epsilon$, with
$w_\epsilon=\tfrac12(e_1+\epsilon_2e_2+\epsilon_3e_3+\epsilon_4e_4)$.
The $256$-dimensional Clifford module has weights
$\tfrac12\sum_\epsilon\sigma_\epsilon w_\epsilon$.
Its highest weights include

$$
2e_1,\qquad
(3/2,1/2,1/2,1/2),\qquad
(1,1,1,0).
\tag{24}
$$

They arise from zero, one, and two suitable sign flips. Each is highest by inspection of the allowed remaining coordinates at its fixed first coordinate: respectively they are all zero, all $\pm1/2$, or lie in $\{-1,0,1\}$ with at least one zero. Adding any simple positive $B_4$ root therefore gives no weight.

With $\rho=(7/2,5/2,3/2,1/2)$, the Weyl dimension product gives dimensions $44,128,84$, which sum to $256$. For each weight in (24),
$\lambda\cdot(\lambda+2\rho)=18$. The conventional Spin(9) generator is $\widehat J(\gamma^{ij})/2$, yielding $4\cdot18=72$.

For an explicit dimension check, the two factors

$$
\prod_i\frac{\lambda_i+\rho_i}{\rho_i},
\qquad
\prod_{i<j}
\frac{(\lambda_i+\rho_i)^2-(\lambda_j+\rho_j)^2}
{\rho_i^2-\rho_j^2}
\tag{25}
$$

are respectively $(11/7,28)$, $(32/7,28)$, and $(3,28)$.

The grade-two and grade-three matrices form an orthogonal basis of all real skew $16\times16$ matrices, each with squared Hilbert--Schmidt norm $16$. The full quadratic-lift Casimir is $240I$: the elementary skew basis gives $120$ terms of square $1/4$, and the gamma basis has the additional factor eight. Subtracting $72I$ proves the second identity in (23).

Equivalently, the first identity follows from the Spin(9) Fierz polynomial
$\sum_{i<j}\gamma^{ij}_{[\alpha\beta}\gamma^{ij}_{\gamma\delta]}=0$:
it cancels the quartic term, while each of the thirty-six generators contributes scalar two. A primary derivation of this polynomial is in de Wit, Tollstén, and Nicolai, [*Locally supersymmetric D=3 non-linear sigma models*](https://arxiv.org/pdf/hep-th/9208074), Appendix (A.1), (A.15), printed page 32. Their grade-six basis is dual to the grade-three basis used here. This reference was newly consulted; the weight calculation above provides an independent finite-dimensional certificate.

For a constant skew matrix $K$ of gamma grade two or three, the grade-three sandwich satisfies

$$
\boxed{
\sum_{\ell\ {\rm grade}\ 3}\widehat J(\ell)\widehat J(K)\widehat J(\ell)
=
\begin{cases}
84\,\widehat J(K),&K\text{ of grade two},\\
92\,\widehat J(K),&K\text{ of grade three}.
\end{cases}
}
\tag{26}
$$

This needs only a finite conjugation count. For $K=\gamma^I$, $|I|=q$, define

$$
p_q=\sum_j(-1)^{q-j}
\binom qj\binom{9-q}{3-j}.
\tag{27}
$$

Then $\sum_\ell\ell K\ell^T=p_qK$, with
$p_2=35-42+7=0$ and $p_3=-20+45-18+1=8$.
Because $\ell^2=-I$,
$\sum_\ell[\ell,[\ell,K]]=-(168-2p_q)K$.
The quadratic lift reverses the sign of this double commutator. Subtracting half of it from the scalar Casimir $168$ gives $84+p_q$, proving (26).

## The complete first-charge Gram

Use (22), asymptotic scalar commutation, and actual spectral matching. For smooth real $f$ first,

$$
\begin{aligned}
\sum_\ell\langle w_{\alpha\ell},f(\mathsf A)w_{\beta\ell}\rangle
=\frac49
\left\langle r,Wf(W)
\sum_\ell\widehat J(\ell)\Gamma_\alpha\Gamma_\beta
\widehat J(\ell)r\right\rangle+o(1).
\end{aligned}
\tag{28}
$$

The scalar part of $\Gamma_\alpha\Gamma_\beta$ is
$\delta_{\alpha\beta}I$. Its quadratic part decomposes into the grade-two and grade-three label sectors. Equation (18) and the fact that $M$ is purely grade three show that the seed expectation of the grade-two part vanishes asymptotically, for every scalar weight $b(W)$.

The scalar sandwich coefficient is $168$, while the surviving imaginary coefficient is $92$. Applying (18) with $b= Wf$ gives

$$
\frac49\cdot168\cdot9=672,\qquad
\frac49\cdot92\cdot9=368.
\tag{29}
$$

This proves (1). Uniform approximation on the compact range of $W$, together with the actual spectral matching, extends it to every fixed bounded continuous real $f$.

For $f\ge0$, put
$a_f=\langle u,\chi^2\nu_y^2f(W)u\rangle$ and
$B_f=(\langle u,\chi^2\nu_y^2f(W)M_{\alpha\beta}u\rangle)_{\alpha\beta}$.
Since $iM$ is Hermitian and $\|M\|\le1$, one has $\|iB_f\|\le a_f$. Therefore

$$
304a_f I_{16}+o(1)
\le\mathcal G_f
\le1040a_f I_{16}+o(1),
\tag{30}
$$

which includes (2). This controls the aggregate complex Gram. It does not assert independence for each fixed descendant label, for the projected one-active-occupation part alone, or for all eighty-four individual labels. It does not identify an original point-spectrum multiplicity.

## The retained angular response

The full coordinate anticommutator contains a separate grade-two term. Let

$$
L_{mn}=-i\sum_a
(y_m^a\partial_{na}-y_n^a\partial_{ma}),\qquad
J_{mn}=\mathcal J(I_{\rm color}\otimes\gamma^{mn}).
\tag{31}
$$

Direct differentiation and
$\sum_i\gamma^i\gamma^{mn}\gamma^i=5\gamma^{mn}$
give

$$
\boxed{
\sum_{\alpha,\beta}(\gamma^{mn})_{\beta\alpha}
\{Q_\alpha,C_\beta\}
=32hL_{mn}-20hJ_{mn}
=32hL_{{\rm total},mn}-36hJ_{mn},
}
\tag{32}
$$

where $L_{\rm total}=L+J/2$ is the physical simultaneous rotation generator. The cubic potential contributes only grade three. The same differentiation for a grade-three matrix uses
$\sum_i\gamma^i\ell\gamma^i=-3\ell$ and reproduces $12G_\ell$, fixing the relative normalization.

Define the actual angular-response row

$$
b_{mn}
=\frac{\chi}{\sqrt h}(32hL_{mn}-20hJ_{mn})u.
\tag{33}
$$

The source estimate used in (20) and the same bounded-filter substitution give

$$
b_{mn}=-8\widehat J(\gamma^{mn})r+o_{L^2}(1).
\tag{34}
$$

Consequently (19) and (23) imply the explicit spectral response

$$
\boxed{
\sum_{m<n}\langle b_{mn},f(L/h)b_{mn}\rangle
=6912\langle u,\chi^2x\nu_y f(W)u\rangle+o(1).
}
\tag{35}
$$

This is a statement for the actual differential row in (33); its transfer uses $L^2$ approximation by the controlled finite family. No unproved form-energy bound for that raw row is needed.

The right side is positive under nonvanishing observation. It cannot be discarded by angular conservation: (32) is not a multiple of the conserved total rotation generator. In particular, the universal compact anticommutator estimate controls
$h(L-5J/8)$, not $hL_{\rm total}$. The remaining fermion-spin response is an explicit obstruction to an internal-singlet argument.

## A conditional native multiplet

The new seed also gives a finite multiplet with controlled actual energy distribution. On its normalized Clifford family define

$$
K_j=i\Gamma_{2j-1}\Gamma_{2j},\qquad
P_\epsilon=2^{-8}\prod_{j=1}^8(1+\epsilon_jK_j),
\qquad \epsilon\in\{\pm1\}^8.
\tag{36}
$$

These are approximate orthogonal projectors in the finite-family sense, commute with scalar functions of $W$ asymptotically, and satisfy
$\sum_\epsilon\|P_\epsilon r\|^2=\|r\|^2+o(1)$.
If the original observation stays nonzero, select a sector with
$\|P_\epsilon r\|^2\ge\|r\|^2/256+o(1)$.

Flip its eight Cartan signs with the corresponding odd generators. The resulting $256$ vectors have equal conditional $W$ spectral measure and vanishing weighted off-diagonal Gram:

$$
\langle\phi_\delta,f(L/h)\phi_{\delta'}\rangle
=\delta_{\delta\delta'}
\langle P_\epsilon r,f(W)P_\epsilon r\rangle+o(1).
\tag{37}
$$

Their ordinary Gram is uniformly positive. A bounded finite Gram correction therefore makes them exactly orthonormal, while preserving bounded form energy, the actual weak equation $(L/h-W)\phi=o(\mathcal H')$, the joint constraint, and their common conditional spectral distribution.

One selected pure multiplet carries the selected sector's distribution. Summing the sector measures, or equivalently keeping the full Clifford average as a mixed family, recovers the original seed distribution (19). Neither construction puts these vectors in the original $O(h^{5/3})$ mass window.

The BFSS companion relation therefore fixes a previously undetermined imaginary Gram, forces a nonzero angular response, and gives a concrete finite native multiplet. The retained fermion-spin term and the remaining higher Clifford moments still prevent a negative-endpoint exclusion.

## Fifty-fifth-batch continuation

The fifty-fifth-batch [mixed ladder](core-negative-mixed-ladder.md) combines the native charge with the actual multiplication annihilator, proving a lowering and reverse creation step, eight creations without a full Gram gap, and native energy for the raw angular row. A second creation step retains an explicit non-smallness question.
