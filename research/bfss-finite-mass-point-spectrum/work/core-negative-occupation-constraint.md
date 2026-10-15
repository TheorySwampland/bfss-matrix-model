# Cubic, angular, and occupation constraints on the negative branch

## Result

Three new constraints follow from the accepted actual native Clifford response and finite creation ladder.

First, the complete cubic cross-frame matrix must vanish in the original observation norm:

$$
\boxed{
\sum_{\ell}\|8sI_\ell\,\chi u\|^2=o(1),
\qquad
\langle\chi u,\|M\|_{\rm HS}^2\chi u\rangle=o(1).
}
\tag{1}
$$

This follows by evaluating one weighted antisymmetric response Gram in the physical multiplication algebra and in the native charge algebra. The two answers have opposite signs. No pointwise assertion $M(y)=0$ is made.

Second, actual physical spin and orbital angular momentum have a nonzero intermediate-scale cost. For nested observations $\chi\prec\eta$, with $\eta=1$ near the support of $\chi$,

$$
\boxed{
\begin{aligned}
\liminf\left[
h\sum_{m<n}\|\eta J_{mn}u\|^2
-\frac{16}{3}\langle\chi u,x\nu_y\chi u\rangle
\right]&\ge0,\\
\liminf\left[
h\sum_{m<n}\|\eta L_{mn}u\|^2
-\frac{4}{3}\langle\chi u,x\nu_y\chi u\rangle
\right]&\ge0.
\end{aligned}
}
\tag{2}
$$

When the enclosing intermediate spin norm is bounded, the spin and orbital responses have an explicit common positive-energy component, with opposite signs, while the total-rotation response has vanishing scaled form energy. The full spectral statement is given below. This retains $32L_{\rm total}-36J$ and does not set either physical generator to zero.

Third, consider any bounded native form family $z$ in the same region for which $\|\,\|M\|_{\rm HS}z\|=o(1)$. Put

$$
\mu_z=\langle z,Wz\rangle,
\qquad
\rho_{ij}(z)
=\frac{\operatorname{Re}\langle a_i z,W a_jz\rangle}{4\mu_z},
\qquad W=6\nu_y/x.
\tag{3}
$$

If $\mu_z$ is bounded below, the real occupation matrix satisfies $0\le\rho\le I$ and the actual energy inequality

$$
\boxed{
\operatorname{Tr}(2\rho-I)_+
\le\frac{q_{L/h}[z]}{\mu_z}+o(1).
}
\tag{4}
$$

On an actual weak $mW$ family, the right side is $m+o(1)$. In particular, $k$ real modes whose weighted occupation approaches one require $k\le m$. This is an occupation-dependent form bound, not a count obtained solely from the finite input family.

All hypotheses and native form realizations are those of [the finite creation ladder](core-negative-second-creation.md). The new statements concern the actual $h$ energy scale. They do not imply a contradiction with the original $h^{5/3}$ mass window. These fifty-seventh-batch analytic results are pending independent review; no new external source or numerical computation is used.

## Convention and the cubic sign

Retain

$$
\begin{gathered}
\mathsf A=L/h,\qquad t=\chi u,\qquad
\|z\|_{\mathcal H}^2=\|z\|^2+q_{\mathsf A}[z],\\
G_\ell=hJ_\ell-g_\ell,
\qquad g_\ell=8sI_\ell,
\qquad v_\ell=G_\ell t/\sqrt h,\\
J_\ell=\mathcal J(I_{\rm color}\otimes\ell),
\qquad \ell\in\{\gamma^{ijk}:i<j<k\}.
\end{gathered}
\tag{5}
$$

The scalar cubic $I_{ijk}=\langle y_i,[y_j,y_k]\rangle$ is extended to oriented triples by antisymmetry. The accepted coefficient convention fixes its sign relative to $M$ without a choice of fermion state. Indeed

$$
2B=-sA_yE_y,
\qquad
E_y^TA_yE_y
=6\sum_{i<j<k}I_{ijk}\gamma^{ijk}.
\tag{6}
$$

The second identity follows by expanding the three spatial indices; each increasing triple occurs six times with the same sign. Consequently

$$
\boxed{
M=\frac{E_y^TB}{x\nu_y}
=-\frac3{8x\nu_y}\sum_\ell g_\ell\ell.
}
\tag{7}
$$

The complete scalar row $g_\ell$ and its first derivatives are bounded on the balanced observation. All matrices and scalar functions below preserve the physical gauge condition.

For a constant external skew matrix $K$, write

$$
\widehat J(K)
=-\frac i4\sum_{\alpha,\beta}
K_{\alpha\beta}\Gamma_\alpha\Gamma_\beta.
\tag{8}
$$

The accepted actual companion relations are

$$
v_\ell=-\frac23\widehat J(\ell)r+o_{L^2}(1),
\qquad
\langle\Gamma_\alpha r,w\Gamma_\beta r\rangle
=\frac32\langle t,x\nu_y wH_{\alpha\beta}t\rangle+o(1),
\tag{9}
$$

where $H=I+iM$. Here $w$ may be any of the fixed smooth bounded physical scalar weights used below. The normalized native charges commute with such weights asymptotically; their symmetry is used only on the constructed finite family.

Gamma-grade-three matrices have squared Hilbert--Schmidt norm sixteen and are mutually orthogonal. Contracting (9), using (7), gives

$$
\boxed{
\langle r,w\widehat J(K)r\rangle
=-\frac94\langle t,wg(K)t\rangle+o(1),
\qquad K\text{ of gamma grade three}.
}
\tag{10}
$$

The notation $g(K)$ denotes the same linear combination of the scalars $g_\ell$ as the expansion of $K$ in the triple-gamma basis.

## One response Gram forces the cubic constraint

Fix a target triple $C$. Split its six-index complement into two disjoint triples $A,B$. Their gamma commutator is

$$
K=[\gamma^A,\gamma^B]
=2\gamma^A\gamma^B=\pm2\gamma^C.
\tag{11}
$$

The last equality uses the nine-dimensional Clifford volume element, which is $\pm I$ in the real irreducible spinor representation. The sign will not matter.

For a bounded scalar weight $w$, define the actual antisymmetric Gram

$$
\mathcal D_w
=\langle v_A,wv_B\rangle-\langle v_B,wv_A\rangle.
\tag{12}
$$

Since every $G_\ell$ is a Hermitian multiplication operator and commutes with $w$, the physical expression is exact:

$$
\begin{aligned}
\mathcal D_w
&=h^{-1}\langle t,w[G_A,G_B]t\rangle\\
&=-i\langle t,w hJ(K)t\rangle\\
&=-i\langle t,wg(K)t\rangle+O(\sqrt h).
\end{aligned}
\tag{13}
$$

Here $[\mathcal J(A),\mathcal J(B)]=-i\mathcal J([A,B])$ and $G(K)t=O(\sqrt h)$ are retained. No differential domain or cutoff commutator enters (13).

Evaluate the same Gram using the actual native comparison (9). The finite charge algebra has the same quadratic-lift commutator, so

$$
\begin{aligned}
\mathcal D_w
&=\frac49\langle r,w
[\widehat J(\gamma^A),\widehat J(\gamma^B)]r\rangle+o(1)\\
&=-\frac{4i}{9}\langle r,w\widehat J(K)r\rangle+o(1)\\
&=+i\langle t,wg(K)t\rangle+o(1).
\end{aligned}
\tag{14}
$$

Comparison of (13) and (14), with $w=g(K)$, yields
$\|g(K)t\|^2=o(1)$. Every target triple has the required six-index complement. There are only eighty-four target triples, hence

$$
\sum_\ell\|g_\ell t\|^2=o(1).
\tag{15}
$$

Finally, (7) gives the pointwise scalar identity

$$
\|M\|_{\rm HS}^2
=\frac9{4x^2\nu_y^2}\sum_\ell g_\ell^2.
\tag{16}
$$

This proves (1). The lower bounds on $x,\nu_y$ are part of the observation hypotheses.

The angular version of this new identity also displays why the physical spin term must remain. For distinct oriented indices $i,r,j,k$, put $a=(i,r)$, $\ell=(r,j,k)$, and $c=(i,j,k)$. With $B_a=h(32L_a-20J_a)$,

$$
\frac1h[B_a,G_\ell]=72i g_c+40iG_c.
\tag{17}
$$

The physical weighted cross-Gram of $B_at/\sqrt h$ and $G_\ell t/\sqrt h$ is therefore $72i\langle t,wg_ct\rangle+o(1)$. The native comparisons $b_a=-8\widehat J_a r+o(1)$ and (9) give $24i\langle t,wg_ct\rangle+o(1)$. For $w=g_c$, the scalar commutator $[B_a,w]=O(h)$ contributes only $O(\sqrt h)$ because $G_\ell t=O(\sqrt h)$. This is a second new Ward identity with the same conclusion; its coefficient $72$ includes the retained physical fermion spin.

## Consequence for the actual creation family

The preceding batch proves the complete spectral Gram of $p_I=a_{i_1}^*\cdots a_{i_m}^*t$. Since $H=I+iM$ remains bounded and $Mt$ tends to zero in the scalar matrix norm, every fixed minor satisfies

$$
\langle t,|\det H_{I,J}-\delta_{IJ}|t\rangle=o(1).
\tag{18}
$$

Thus, for increasing subsets $I\subset\{1,\ldots,16\}$, define the actual raw normalized words

$$
\psi_I=2^{-|I|}a_{i_1}^*\cdots a_{i_m}^*t.
\tag{19}
$$

Their full spectral Gram simplifies to

$$
\boxed{
\langle\psi_I,F(\mathsf A)\psi_J\rangle
=\delta_{IJ}\langle t,F(|I|W)t\rangle+o(1).
}
\tag{20}
$$

This holds for every fixed bounded continuous real $F$ and retains the entire original observed configuration measure. No principal-minor patch or inverse Gram is needed. The $65536$ words have degrees $0,\ldots,16$ and multiplicities $\binom{16}{m}$. This finite count is a consequence of the new cubic constraint, not an additional rank-growing exclusion argument.

The observation also satisfies $hJ_\ell t=o(1)$ for every grade-three generator, because $hJ_\ell t=g_\ell t+G_\ell t$. Together with the preceding batch's grade-two result, all $120$ collective spinor rotations have vanishing order-$h$ norm on the original observation. This is still a macroscopic statement, not a singlet assertion.

The scalar $M$ constraint passes through every fixed physical multiplication word. It also passes through the fixed native charge families: scalar multiplication by each entry of $M$ has a small form commutator, the coordinate companions have small $M$ norm by (1), and the companion relation plus normalized Clifford isometry transfers that smallness to $r$. It then propagates through each fixed normalized charge word. All these families are therefore eligible for the occupation estimate below.

## The intermediate angular response

Use the physical generators

$$
T_a=L_a+\frac12J_a,\qquad
B_a=h(32T_a-36J_a)=h(32L_a-20J_a),
\qquad b_a=\frac\chi{\sqrt h}B_au.
\tag{21}
$$

The accepted actual angular row is bounded in $\mathcal H$, satisfies the weak $W$ equation, and has spectral intensity

$$
\sum_a\langle b_a,F(\mathsf A)b_a\rangle
=6912\langle t,x\nu_yF(W)t\rangle+o(1).
\tag{22}
$$

Choose an enclosing cutoff $\eta$ equal to one near the support and transition of $\chi$, with any further enclosing observations required by the accepted estimates. First work along a subsequence on which

$$
\sum_a\|\eta\sqrt h J_au\|^2\le C.
\tag{23}
$$

The identity in (21) and the enclosing version of (22) give the same bound for $\eta\sqrt h T_au$. Set

$$
\tau_a=\chi\sqrt h T_au,
\qquad j_a=\chi\sqrt h J_au,
\qquad \lambda_a=\chi\sqrt h L_au.
\tag{24}
$$

The total rotation commutes with the interior Hamiltonian. The universal compact estimate for $B_a$, applied to an enclosing observation of $Lu$, gives

$$
\|\chi_{\rm out}\sqrt h T_aLu\|
\le C\varepsilon/\sqrt h.
\tag{25}
$$

Indeed $32hT_a=B_a+36hJ_a$, the first term has the accepted compact anticommutator form bound, and $\|J_a\|\le4/h$. Scalar IMS on the differential expression $\sqrt h T_au$, justified by fixed-rank interior regularity, consequently yields

$$
\boxed{
q_{\mathsf A}[\tau_a]
\le C\varepsilon h^{-3/2}+Chs^2=o(1).
}
\tag{26}
$$

Here $\varepsilon=O(h^{5/3})$ and $hs^2=O(h^{1/2})$. The bounded enclosing norm in (23) controls the actual scalar IMS collar. No assertion that an individual charge preserves the native operator domain is used.

The exact physical decomposition is

$$
\boxed{
j_a=\frac89\tau_a-\frac1{36}b_a,
\qquad
\lambda_a=\frac59\tau_a+\frac1{72}b_a.
}
\tag{27}
$$

The $\tau$ row has zero scaled form energy, while the $b$ row has its actual positive $W$ band with $W\ge w_->0$. Their spectral cross-Gram is therefore $o(1)$ for every bounded continuous weight. Put
$T_0=\sum_a\|\tau_a\|^2$ and
$X_F=\langle t,x\nu_yF(W)t\rangle$. Equations (22), (26), and (27) give the full two-row spectral matrix

$$
\boxed{
\sum_a
\begin{pmatrix}
\langle j_a,F(\mathsf A)j_a\rangle&
\langle j_a,F(\mathsf A)\lambda_a\rangle\\
\langle\lambda_a,F(\mathsf A)j_a\rangle&
\langle\lambda_a,F(\mathsf A)\lambda_a\rangle
\end{pmatrix}
=\frac{F(0)T_0}{81}
\begin{pmatrix}64&40\\40&25\end{pmatrix}
+\frac43X_F
\begin{pmatrix}4&-2\\-2&1\end{pmatrix}
+o(1).
}
\tag{28}
$$

The positive-energy matrix annihilates the combination $j/2+\lambda=\tau$. Thus the nonzero spin and orbital responses cancel in the conserved total rotation, without either response being zero.

The [fifty-eighth-batch continuation](core-negative-angular-compatibility.md) corrects the original zero-energy coefficient here: $\lambda=\tau-j/2$ gives $5\tau/9$, so the zero-energy matrix in (28) is $(64,40;40,25)/81$. The positive-energy matrix, the lower bounds (2), and the first-charge Gram (30) are unaffected.

At $F=1$, its diagonal gives the coefficients in (2) on the inner observation. To remove assumption (23) from those lower bounds, take any subsequence on which the enclosing spin norm is bounded and use (28); on subsequences where it tends to infinity, the spin lower bound is automatic. For the orbital statement, a bounded enclosing orbital norm also bounds the enclosing spin norm by $b=32\lambda-20j$, while an unbounded orbital norm again makes its lower bound automatic. This proves the two liminf assertions in (2).

## Actual first-charge angular Gram

Under the bounded intermediate hypothesis (23), (26) also gives $S_\alpha\tau_a=o(1)$ in $L^2$. Applying an actual compact interior charge to (27), rather than differentiating an uncontrolled comparison error, yields

$$
Q_\alpha(\chi J_au)
=-\frac1{36}S_\alpha b_a+o(1),
\qquad
Q_\alpha(\chi L_au)
=\frac1{72}S_\alpha b_a+o(1).
\tag{29}
$$

The preceding batch's complete raw angular first-charge Gram has coefficients $41472$ and $20736$. Its imaginary term now vanishes by (1). Therefore, with
$E_F=\langle t,\nu_y^2F(W)t\rangle$,

$$
\boxed{
\sum_a
\begin{pmatrix}
\langle Q_\alpha(\chi J_au),F(\mathsf A)Q_\beta(\chi J_au)\rangle&
\langle Q_\alpha(\chi J_au),F(\mathsf A)Q_\beta(\chi L_au)\rangle\\
\langle Q_\alpha(\chi L_au),F(\mathsf A)Q_\beta(\chi J_au)\rangle&
\langle Q_\alpha(\chi L_au),F(\mathsf A)Q_\beta(\chi L_au)\rangle
\end{pmatrix}
=\delta_{\alpha\beta}E_F
\begin{pmatrix}32&-16\\-16&8\end{pmatrix}
+o(1).
}
\tag{30}
$$

This is a conditional actual differential Gram. Without the bounded intermediate hypothesis, the unconditional conclusion retained here is (2), not (28) or (30).

## An occupation-dependent positive form

Return to the normalized multiplication operators
$e_i=C_i/x$, $f_i=T_i/\nu_y$, and $a_i=e_i-if_i$. The preceding batch supplies the uniform compact form identity

$$
[\mathsf A,e_i]=iWf_i+o_{\mathcal H\to\mathcal H'}(1).
\tag{31}
$$

For a real unit vector $v\in\mathbb R^{16}$, put $e_v=\sum_i v_ie_i$, and similarly for $f_v,a_v$. Then $e_v$ is a self-adjoint unitary and

$$
n_v=\frac14a_v^*a_v
=\frac{1-ie_vf_v}{2}
\tag{32}
$$

is an exact projection. These facts do not require $M$ to be zero: $v^TMv=0$ implies $\{e_v,f_v\}=0$, while $e_v^2=f_v^2=1$.

Choose any constant real orthonormal frame $v_1,\ldots,v_k$, with $0\le k\le16$, and let

$$
U_V=e_{v_1}\cdots e_{v_k},\qquad
N_V=\sum_{j=1}^k n_{v_j}.
\tag{33}
$$

All such $U_V$ preserve the local form space uniformly. Telescoping (31) through this finite unitary product gives

$$
\begin{aligned}
q_{\mathsf A}[U_Vz]
={}&q_{\mathsf A}[z]+k\langle z,Wz\rangle
-2\langle z,WN_Vz\rangle\\
&+O\bigl(\|\,\|M\|_{\rm HS}z\|\,\|z\|\bigr)
+o(1)\|z\|_{\mathcal H}^2.
\end{aligned}
\tag{34}
$$

One can track the finite algebraic correction exactly. Define the Hermitian multiplication operator

$$
K=-\frac i2\sum_i e_if_i
-\frac i4\sum_{i,j}e_iM_{ij}e_j.
\tag{35}
$$

It satisfies $[K,e_v]=if_v$. Direct Clifford conjugation gives

$$
U_V^*KU_V-K
=k-2N_V
+2i\sum_{j<l}(v_j^TMv_l)e_{v_j}e_{v_l}.
\tag{36}
$$

Equations (31) and (36) give (34), with only scalar commutators for $W$. The error is uniform over all constant orthonormal frames, since their dimension is fixed and all coefficients lie in a compact orthogonal group.

Positivity of the actual Hamiltonian applied to $U_Vz$ therefore proves

$$
\boxed{
q_{\mathsf A}[z]
\ge2\langle z,WN_Vz\rangle-k\langle z,Wz\rangle-o(1)
}
\tag{37}
$$

for every bounded-form $M$-small family. It does not assert the stronger global inequality $\mathsf A\ge W\mathcal N$ for a full active number operator.

## The occupation matrix and saturation

For the real symmetric matrix in (3),

$$
v^T\rho v
=\frac{\langle z,W n_vz\rangle}{\mu_z}
\qquad(|v|=1).
\tag{38}
$$

Since $n_v$ is a projection and $W$ is scalar positive, $0\le\rho\le I$ exactly. Equation (37), divided by $\mu_z$, holds for every real projection $P$ onto the span of $v_1,\ldots,v_k$:

$$
2\operatorname{Tr}(P\rho)-\operatorname{rank}P
\le q_{\mathsf A}[z]/\mu_z+o(1).
\tag{39}
$$

Maximize over the rank and choose the eigenspaces of the integrated matrix $\rho$ with eigenvalue greater than $1/2$. This proves (4). The optimizing frame may vary with the sequence, but is constant in configuration space; no derivative of an eigenvector field is taken.

If $(\mathsf A-mW)z=o_{\mathcal H'}(1)$ and $z$ is form bounded, testing with $z$ gives $q_{\mathsf A}[z]=m\mu_z+o(1)$. Thus

$$
\boxed{
\sum_{j=1}^{16}(2\lambda_j(\rho)-1)_+\le m+o(1).
}
\tag{40}
$$

For example, $k$ modes with weighted occupation at least $1-\epsilon$ require $k(1-2\epsilon)\le m+o(1)$. The real basis Slater words of degree $m$ in (19) attain equality asymptotically: their occupation matrix is the rank-$m$ coordinate projection, and their actual energy is $mW$.

The equality case has an actual energy consequence. For the maximizing projection $P$ and its product $U_P$, equation (34) reads

$$
\frac{q_{\mathsf A}[U_Pz]}{\mu_z}
=\frac{q_{\mathsf A}[z]}{\mu_z}
-\operatorname{Tr}(2\rho-I)_++o(1).
\tag{41}
$$

Saturation therefore supplies another actual vector with $q_{\mathsf A}[U_Pz]=o(1)$. This is energy $o(h)$; it is not the original quantitative $O(h^{5/3})$ mass-window assertion.

The new constraints leave a definite remaining possibility: the observed geometry can have nonzero quartic potential while all cubic traces are small, the physical spin and orbital responses can cancel in the conserved total rotation at the intermediate scale, and positive-energy native families can distribute their occupations subject to (40). Excluding that combined possibility still requires additional BFSS information.

## Scope

The full exact unit `ENTRY.md` was read before this batch. Work stayed within this research unit, using two existing helpers and no additional helper. Earlier published results were treated as accepted inputs; unchanged proofs were not independently audited. This branch wrote only this new note and did not edit an earlier note or `STATUS`, commit, or post to the forum. There was no new external search, source, snippet, download, or numerical computation.

## Fifty-eighth-batch continuation

The [radial and angular continuation](core-negative-angular-compatibility.md) derives a conditional radial kernel, its Gamma density, the actual leading variance and a fixed finite oscillator row. It also isolates the retained angular charge source and records the local coefficient correction above. The angular amplitude and its derivative cost remain uncontrolled; neither a global radial law nor an original mass-window count follows.
