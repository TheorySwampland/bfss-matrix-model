# Near-unit two-block heat bound

The actual local two-block heat comparison can retain any internal coefficient of the form \(1-3\delta\), with \(0<\delta\le1/6\), provided the separation satisfies \(\delta r^3\ge2^{24}\). Its scalar allowance is \(222000d/(\delta r^2)\). The estimate holds uniformly for arbitrary external gauge representations and retains all fast excitation and fermion states. The charged heat bound consequently uses internal inverse temperature \(\beta(1-3\delta)\).

The complete [entry](../ENTRY.md) and [problem](../input/problem.md) were reread for this continuation. The proof uses the exact [external-charge geometry](two-block-external-charge-heat.md), the [canonical connection calculation](two-block-canonical-connection.md), the [bosonic squeeze](two-block-bosonic-squeeze.md), its [physical derivative estimate](two-block-squeeze-derivative.md), and the [fermionic dressing](block-fermion-dressing.md). The new estimates below are obtained from the derivative formulas before the earlier fixed coefficient losses are imposed.

All thirty-three equations passed the [complete independent review](near-unit-two-block-heat-review.md), including a separate full-source audit of the constants, projected charged heat bound, domain passage, and ambient dilation.

## Domain and statement

Fix

\[
N=n_1+n_2,\qquad d=N^2-1,\qquad h=n_1n_2,\qquad
H=S(U(n_1)\times U(n_2)).
\tag{1}
\]

Let \(C=\operatorname{diag}(c_1 1_{n_1},c_2 1_{n_2})\), where \(n_1c_1+n_2c_2=0\), and let each block of every internal \(A_I\) be traceless. Use the same actual gauge-invariant Dirichlet tube as in the external-charge theorem: a selected two-block branch and an injective normal patch, with

\[
r_0=|c_1-c_2|\ge R_0,\qquad
\max_I\|A_I\|_{\rm op}<M\le R_0/64,\qquad
r=R_0-6M\ge256,
\]
\[
L_{C+A}^*Y=0,\qquad
a_Y:=\max_I\|Y_I\|_{\rm op}<r^{-1/2}.
\tag{2}
\]

The selected branch and normal-map injectivity are hypotheses. Define

\[
0<\delta\le\frac16,\qquad
\delta r^3\ge2^{24},\qquad
\eta=\frac{36}{r^3},\qquad
c=1-\eta,\qquad
p_\delta=1-3\delta.
\tag{3}
\]

In fact (3) implies \(r>256\), so the displayed lower gap in (2) is redundant. It is retained to make the earlier domain assumptions explicit. Both \(\delta\) and \(r\) are constants on the whole patch, not functions of the internal coordinates.

Let \(R\) be any finite-dimensional unitary representation of \(SU(N)\). As in the external-charge source, use the canonical ambient Dirichlet Friedrichs operator before gauge projection and define the external multiplicity trace by

\[
Z_{\Omega,R}(\beta)
=\operatorname{Tr}_{(V_R^*\otimes\mathcal H_\Omega)^{SU(N)}}
e^{-\beta(1\otimes H_{N,m}^{D,\Omega})},
\qquad \beta,m>0.
\tag{4}
\]

For irreducible \(R\), this omits the physical isotypic dimension \(\dim R\). The finite auxiliary factor carries no new kinetic or potential term. All block operators have ambient coefficient \(N\).

After the physical Jacobian, radial normal frame, and complete bosonic and fermionic dressing transformations, the local form bound is

\[
\boxed{
\widehat H_{\Omega,R}\ge
cT_C^{\rm dressed}+M_m(C)
+p_\delta H_{{\rm int},m}^{\rm can}
+\frac r{16}Q_{\rm ref}(C)
-\frac{222000d}{\delta r^2}.
}
\tag{5}
\]

The canonical internal Hamiltonian contains both complete internal BFSS operators and their scalar masses. It is nonnegative on the full internal space before internal gauge projection. The reference excitation operator is \(Q_{\rm ref}=Q_{\rm b}^0+\mathsf n_{\rm ex}^0\). Both reference vacua are residual-trivial, including the relative \(U(1)\). The center connection in (5) remains unitary and can mix reference occupations.

## Geometric starting point

The two-block shape matrix and the exact orbital Schur complement give

\[
S_Y=\begin{pmatrix}0&B\\B^*&0\end{pmatrix},\qquad
\|B\|^2\le\frac{36}{r^3},
\]
\[
(1-S_Y)^{-2}
\ge\operatorname{diag}((1+BB^*)^{-1},0)
\ge\operatorname{diag}(c,0).
\tag{6}
\]

This is an inequality for arbitrary orbital covectors, including the complete external generator. Hence no external Casimir is estimated. Choose the local gauge section as a function of the coset coordinate alone: internal block derivatives act trivially on \(V_R^*\), and their normal connection is the previously audited Kato connection.

Flattening \(wJ\) and retaining its complete real drift costs at most \(14d/r^2=11d/r^2+3d/r^2\). Adding the frozen normal-fiber comparison costs another \(480d/r^2\). Its relative internal quartic loss is
\(\varepsilon=2(1+2\sqrt2)/r^3\le\eta\). Thus the internal expression is bounded as follows:

\[
\begin{aligned}
&cT_A^\nabla+(1-\varepsilon)V_{\rm int}
+F_{\rm int}+M_m(A)\\
&\quad=cH_{{\rm int},m}^{\nabla}
+(\eta-\varepsilon)V_{\rm int}
+\eta F_{\rm int}+\eta M_m(A)
\ge cH_{{\rm int},m}^{\nabla}-\frac{45d}{r^2}.
\end{aligned}
\tag{7}
\]

Indeed, \(\|F_{\rm int}\|\le72M d_{\rm int}\), \(d_{\rm int}\le d\), and \(M\le r/58\), so \(72\eta Md_{\rm int}\le(2592/58)d/r^2<45d/r^2\). Consequently, before either coherent supercharge comparison,

\[
\widetilde H_{\Omega,R}\ge
cT_C^\nabla+M_m(C)
+cH_{{\rm int},m}^{\nabla}
+\frac12N_{\rm b}+F_{\rm exc}
-\frac{539d}{r^2}.
\tag{8}
\]

Here \(539=480+14+45\). The positive normal mass has been dropped. The actual normal oscillator excitation \(N_{\rm b}\) and actual cross-fermion excitation \(F_{\rm exc}\) remain. This repeats the external-charge geometric argument before its fixed one-half canonical comparison; starting from its final one-eighth result would not recover (5).

## Narrow-cone connection estimate

At each fixed center put \(\rho=r_0-6M\ge r\). Let
\(\mathcal E_\omega=\frac1{16}\sum_\alpha\|\mathcal L_{\omega,\alpha}\,\cdot\,\|^2\)
be the averaged square of the difference between the covariant and canonical complete internal supercharges in the radial frame. The canonical connection source proves the uniform row bound

\[
v_\omega
\le\frac{90M}{r_0^2\sqrt r},\qquad
v_\omega^2
\le\frac{8100}{4096\,r r_0^2}<\frac2{r^3}.
\tag{9}
\]

This uses \(M\le r_0/64\) and the actual physical endpoint cap in (2). It is a constant bound on the whole internal and fast domain at each center. It is not a pointwise amplitude inserted beside a differential form.

Equation (16) of the canonical connection source bounds the remaining excitation coefficient in \(\mathcal E_\omega\) by \(1/\rho^3\), and its scalar term by \(4d/\rho^2\). More explicitly, its frequency bounds \(w/r_{\rm f}\le2\), \(r_{\rm f}\ge\rho/\sqrt2\), \(M/\rho\le1/58\), and \(n_{\rm f}\le8d\) give

\[
\left(\frac{288w}{r_{\rm f}^2}+\frac{1296}{r_{\rm f}}\right)
\frac{M^2}{\rho^4}
\le\frac{1872\sqrt2}{58^2\rho^3}<\frac1{\rho^3},
\qquad
\frac{792w M^2 n_{\rm f}}{\rho^4r_{\rm f}}
<\frac{4d}{\rho^2}.
\tag{10}
\]

Combining (9) and (10) proves the strengthened connection estimate

\[
\boxed{\mathcal E_\omega\le\frac3{r^3}N_{\rm b}
+\frac{4d}{r^2}.}
\tag{11}
\]

The same covariant supercharge calculation has the two-sided curvature allowance

\[
\pm\mathcal C_\omega
\le\frac{36\sqrt2}{r^3}N_{\rm b}
+\frac{288d}{r^2}
\le\frac{51}{r^3}N_{\rm b}+\frac{288d}{r^2},
\tag{12}
\]

where \(H_{{\rm int},0}^{\nabla}=\frac1{16}\sum_\alpha(Q_\alpha^\nabla)^2+\mathcal C_\omega\), with the common connection-sign convention absorbed into \(\mathcal C_\omega\). The absolute-value bound makes that sign immaterial.

## First coherent comparison

For any vectors \(x,z\) and \(0<\delta<1\),

\[
\|x+z\|^2
\ge(1-\delta)\|x\|^2
-\frac{1-\delta}{\delta}\|z\|^2
\ge(1-\delta)\|x\|^2-\frac1\delta\|z\|^2.
\tag{13}
\]

Apply the final, weaker inequality to all sixteen complete internal supercharges, with \(Q_\alpha^\nabla=Q_\alpha^0+\mathcal L_{\omega,\alpha}\). Adding the nonnegative internal mass, then using (11) and (12), yields

\[
H_{{\rm int},m}^{\nabla}
\ge(1-\delta)H_{{\rm int},m}^{\rm can}
-\frac{3/\delta+51}{r^3}N_{\rm b}
-\frac{288+4/\delta}{r^2}d.
\tag{14}
\]

The comparison concerns complete Hamiltonians. The only isolated Yukawa remainder was the small \(\eta\)-weighted term already repaired in (7). Combining (8) and (14), and using \(0<c\le1\), gives

\[
\begin{aligned}
\widetilde H_{\Omega,R}\ge{}&
cT_C^\nabla+M_m(C)
+a_\delta H_{{\rm int},m}^{\rm can}
+b_\delta N_{\rm b}+F_{\rm exc}
-\frac{827+4/\delta}{r^2}d,\\
a_\delta&=c(1-\delta),\qquad
b_\delta=\frac12-\frac{3/\delta+51}{r^3}.
\end{aligned}
\tag{15}
\]

The constants in (3) imply

\[
b_\delta
\ge\frac12-\frac{3+51/6}{2^{24}}
>\frac38.
\tag{16}
\]

No external generator enters (9)–(16), because the normal connection and internal supercharges act as the identity on the auxiliary factor.

## Dressing estimate on the narrow cone

Let \(\mathscr D=\mathcal U_B\mathcal U_F^*\) be the exact combined dressing of the Gauss heat theorem. Let \(\mathcal E_B,\mathcal E_F\) denote its bosonic and fermionic internal connection-square contributions, and put
\(\mathcal E_D=\frac1{16}\sum_\alpha\|(\mathcal L_{B,\alpha}+\mathcal L_{F,\alpha})\,\cdot\,\|^2\).
The bosonic squeeze derivative row is \(720a_Y/r_0\), so its narrow-cone constant has square at most \(720^2/(r r_0^2)\). The full bosonic and fermionic source bounds therefore give

\[
\begin{aligned}
\mathcal E_B
&\le\left(\frac{518400}{r r_0^2}
+\frac{143}{2r_0^3}\right)N_0+\frac{286d}{r_0^2}
\le\frac{1036943}{2r^3}N_0+\frac{286d}{r^2},\\
\mathcal E_F&\le\frac{110000d}{r_0^2},\qquad
N_0=r_0Q_{\rm b}^0.
\end{aligned}
\tag{17}
\]

The two fast dressings act on independent fast factors and commute with the internal Clifford coefficients and superpotential. Their connection-only supercharge differences obey the elementary norm-square inequality, which gives

\[
\boxed{
\mathcal E_D\le2\mathcal E_B+2\mathcal E_F
\le\frac{1036943}{r^3}N_0+\frac{220572d}{r^2}
\le\frac{1037000}{r^3}N_0+\frac{220572d}{r^2}.
}
\tag{18}
\]

The row constants in (9) and (17) are bounds on the transformed physical cone. The estimates are established there before any enlargement of the Dirichlet domain.

The combined internal connection is pure gauge on the full fast space. Applying (13) to the complete dressed internal supercharges, including the commuting positive mass, gives

\[
a_\delta\mathscr D H_{{\rm int},m}^{\rm can}\mathscr D^*
\ge c(1-\delta)^2H_{{\rm int},m}^{\rm can}
-\frac{a_\delta}{\delta}\mathcal E_D
\ge c(1-\delta)^2H_{{\rm int},m}^{\rm can}
-\frac1\delta\mathcal E_D.
\tag{19}
\]

The first displayed error coefficient uses the weaker form of (13); it is not claimed optimal. In particular the loss cannot be omitted merely because \(a_\delta<1\). No new curvature term is present for a full-unitary conjugation.

The exact dressed excitation gaps are

\[
\mathscr DN_{\rm b}\mathscr D^*
\ge\frac{29}{32\sqrt2}N_0,\qquad
\mathscr DF_{\rm exc}\mathscr D^*
\ge\frac{23r_0}{32}\mathsf n_{\rm ex}^0.
\tag{20}
\]

After (16), (18), and (19), the coefficient of \(N_0\) is at least

\[
\frac38\frac{29}{32\sqrt2}
-\frac{1037000}{\delta r^3}
\ge\frac{87}{256\sqrt2}-\frac{1037000}{2^{24}}
>\frac1{16}.
\tag{21}
\]

For a purely rational check of the final margin, use \(\sqrt2<3/2\), which gives a lower bound \(29/128-1037000/2^{24}>1/16\). The coefficient of the fermionic excitation is already larger than \(r/16\). Also

\[
\eta=\frac{36}{r^3}\le\frac{36\delta}{2^{24}}\le\delta,
\qquad
c(1-\delta)^2\ge1-\eta-2\delta\ge1-3\delta=p_\delta.
\tag{22}
\]

Since the canonical internal Hamiltonian is nonnegative, it may be reduced to this common coefficient. Finally,

\[
827+\frac4\delta+\frac{220572}{\delta}
=\frac{827\delta+220576}{\delta}
\le\frac{220576+827/6}{\delta}
<\frac{222000}{\delta}.
\tag{23}
\]

Equations (15)–(23) prove (5), retaining the conjugated center kinetic form with coefficient \(c\).

## Exact charged heat bound

Let \(\mathcal A_M=\{A:\max_I\|A_I\|_{\rm op}<M\}\), the product of the two internal domains. Establish (5) first on the actual transformed Dirichlet domain, then extend sections by zero into the comparison product domain with the complete fast fiber. This enlargement is a comparison of forms; it does not assert physical normal-map injectivity on the larger set.

More generally, throughout (24)–(33) one may retain any fixed product \(\mathcal D_1\times\mathcal D_2\subset\mathcal A_M\) of gauge-invariant open internal Dirichlet domains, provided it contains the internal-coordinate projection of the actual parent tube at every center. Here the product is independent of the center and fast coordinates. Use that product in place of \(\mathcal A_M\) in the comparison space, and use the canonical Dirichlet operators on the individual \(\mathcal D_i\) in all internal multiplicity traces and envelopes. Both coherent comparisons are first proved on compact cores with this internal support; the canonical internal Dirichlet Hamiltonians remain nonnegative before gauge projection. The normal frame and dressing coefficients are defined on the whole amplitude cap, so the domains need not be star-shaped. The Kato change, bosonic squeeze, and fermionic dressing preserve the internal coordinate \(A\). Thus zero extension enlarges the remaining physical constraints only into the chosen product comparison space and does not replace either \(\mathcal D_i\) by the full amplitude ball. Internal factorization, residual projection, and the finite-Hermite heat argument are unchanged. Under the ambient dilation below, the unit-ambient internal domains are \(\gamma^{-1}\mathcal D_i\), and undoing that dilation returns the same physical Dirichlet domains \(\mathcal D_i\).

Decompose the canonical internal space into its residual central-trivial types and the reference fast space into degrees:

\[
\mathcal I_M=\bigoplus_{\lambda\in\widehat H_0}
V_\lambda\otimes\mathcal M_\lambda,\qquad
Z_\lambda(u)=\operatorname{Tr}_{\mathcal M_\lambda}e^{-u h_\lambda},
\qquad
\mathcal F=\bigoplus_{j\ge0}\mathcal F_j.
\tag{24}
\]

Frobenius reciprocity identifies the physical external multiplicity space with the residual equivariant space on its actual sliced domain. Its zero extension lies in the larger comparison space. At a fixed center the exact projected internal-fast trace of that comparison operator is

\[
\begin{aligned}
\mathcal Z_{R,M}^{H}(u,s)
&=\sum_{\lambda\in\widehat H_0}Z_\lambda(u)
\sum_{j\ge0}e^{-sj}
\dim\operatorname{Inv}_H
(V_R^*|_H\otimes V_\lambda\otimes\mathcal F_j),\\
u_\delta&=\beta p_\delta=\beta(1-3\delta),\qquad
s=\frac{\beta r}{16}.
\end{aligned}
\tag{25}
\]

There is no representation dimension factor in this exact invariant multiplicity. The fast vacuum contribution is weighted by
\(\dim\operatorname{Hom}_H(V_R|_H,V_\lambda)\), so external charge can be supplied internally without a positive fast degree. Odd degrees can occur in the presence of external relative central charge.

The projected Golden--Thompson and positive-diagonal-kernel argument from the [Gauss heat theorem](two-block-gauss-heat.md#residual-projected-heat-lemma) applies with coefficient \(p_\delta\) on the internal Hamiltonian. Its center scalar oscillator has frequency \(m\sqrt c\). Thus

\[
\boxed{
Z_{\Omega,R}(\beta)
\le e^{222000\beta d/(\delta r^2)}
\frac{256}{[2\sinh(\beta m\sqrt c/2)]^9}
\mathcal Z_{R,M}^{H}\left(\beta(1-3\delta),\frac{\beta r}{16}\right).
}
\tag{26}
\]

This is the charged heat bound before an internal envelope is chosen. The factor \(256\) is the relative-center fermion multiplicity. The center connection is kept as a whole; it need not commute with \(Q_{\rm ref}\). Exact restriction to a finite reference Hermite bundle gives a unitary compressed connection plus a nonnegative off-compression square. Dropping that square gives the finite-bundle heat estimate, and the same compact exhaustion and form-core approximation as in the external-charge source passes it to the full fiber. The additional finite external factor affects neither this passage nor its constants. Only the projected positive operator's diagonal kernel is used; no gauge-twisted fermion kernel is presumed positive.

Suppose the canonical internal multiplicity traces with ambient coefficient \(N\) satisfy

\[
Z_{i,\lambda_i}^{(N),M}(u_\delta)
\le(\dim V_{\lambda_i})B_i(u_\delta)
\quad\text{for every occurring internal type},\qquad i=1,2.
\tag{27}
\]

For rank one take \(B_i=1\). For any finite-dimensional residual representation \(W\), its irreducible dimension decomposition gives

\[
\sum_{\lambda\in\widehat H_0}
(\dim V_\lambda)\dim\operatorname{Inv}_H(V_\lambda\otimes W)
\le\dim W.
\tag{28}
\]

Apply (28) degree by degree to \(W=V_R^*|_H\otimes\mathcal F_j\), using the product internal domain and \(Z_\lambda=Z_{1,\lambda_1}Z_{2,\lambda_2}\). The complete fast trace is
\(\sum_j e^{-sj}\dim\mathcal F_j=\coth(s/2)^{16n_1n_2}\). Consequently

\[
\boxed{
\frac{Z_{\Omega,R}(\beta)}{\dim R}
\le e^{222000\beta d/(\delta r^2)}
\frac{256\,\coth(\beta r/32)^{16n_1n_2}}
{[2\sinh(\beta m\sqrt{1-36/r^3}/2)]^9}
B_1\!\left(\beta(1-3\delta)\right)
B_2\!\left(\beta(1-3\delta)\right).
}
\tag{29}
\]

The hypothesis (27) is a common bound for normalized multiplicity traces. It is not a replacement by singlet traces. All constants in (26) and (29) are independent of the highest weight and dimension of \(R\). Reducible \(R\) is allowed by additivity. For an irreducible \(R\), the physical isotypic trace is \(\dim R\) times the multiplicity trace used here.

## Ambient coefficient by dilation

Let the total block rank now be \(n=n_1+n_2\), with fixed ambient coefficient \(K\ge n\). Put

\[
\gamma=(n/K)^{1/3},\qquad X=\gamma Z,\qquad
H_{n\mid K,m}\simeq\gamma H_{n\mid n,m/\gamma}.
\tag{30}
\]

This unitary coordinate dilation commutes with gauge projection. Its kinetic, quartic, Yukawa, and mass coefficients agree separately with the displayed equivalence. Keep \(M\le R_0/64\) and \(r=R_0-6M\), and impose the precisely scaled conditions

\[
0<\delta\le\frac16,\qquad
\delta r^3\ge2^{24}\gamma^3,\qquad
r\ge256\gamma,\qquad
a_Y<\frac{\gamma^{3/2}}{\sqrt r},\qquad
c_\gamma=1-\frac{36\gamma^3}{r^3}.
\tag{31}
\]

The scaled lower gap is again redundant but displayed. The unit-ambient coordinates have \(r_Z=r/\gamma\), \(M_Z=M/\gamma\), and \(a_{Y,Z}=a_Y/\gamma\), so (31) is exactly (2)–(3) in those coordinates. In particular the factor \(\gamma^{3/2}\) in the physical cone cannot be omitted when deriving the result by dilation.

The form and exact projected heat bounds become

\[
\boxed{
\widehat H_{\Omega,R}^{(K)}
\ge c_\gamma T_C^{(K),{\rm dressed}}+M_m^{(K)}(C)
+p_\delta H_{{\rm int},m}^{(K),{\rm can}}
+\frac r{16}Q_{\rm ref}
-\frac{222000\gamma^3(n^2-1)}{\delta r^2},
}
\]
\[
\boxed{
Z_{\Omega,R}^{(K)}(\beta)
\le e^{222000\beta\gamma^3(n^2-1)/(\delta r^2)}
\frac{256}{[2\sinh(\beta m\sqrt{c_\gamma}/2)]^9}
\mathcal Z_{R,M}^{H,(K)}
\left(\beta(1-3\delta),\frac{\beta r}{16}\right).
}
\tag{32}
\]

Indeed, apply the rank-\(n\) theorem at inverse temperature \(\beta\gamma\) and mass \(m/\gamma\). The scalar exponent becomes \(\gamma^3\) times its physical-gap expression, whereas the fast argument remains \(\beta r/16\) and the center argument becomes \(\beta m\sqrt{c_\gamma}/2\). Undoing the same dilation in each internal block changes its inherited ambient coefficient from \(n\) to \(K\), leaving physical inverse temperature \(\beta p_\delta\).

If \(B_i\) now bound the internal normalized multiplicity traces with that common ambient coefficient \(K\), the consequence is

\[
\boxed{
\frac{Z_{\Omega,R}^{(K)}(\beta)}{\dim R}
\le e^{222000\beta\gamma^3(n^2-1)/(\delta r^2)}
\frac{256\,\coth(\beta r/32)^{16n_1n_2}}
{[2\sinh(\beta m\sqrt{c_\gamma}/2)]^9}
B_1\!\left(\beta(1-3\delta)\right)
B_2\!\left(\beta(1-3\delta)\right).
}
\tag{33}
\]

## Scope

The improvement is a tunable internal coefficient for an actual local tube with arbitrary external charge. The scalar allowance grows as \(1/\delta\), and the separation condition controls the fast excitation absorbed by the two coherent comparisons. The estimate retains the physical Hamiltonian, every excitation sector, the residual Gauss condition, and a definite narrower cone under ambient dilation.

No collision cover, complementary-region control, accumulated localization estimate, or global internal-envelope bound is established here. In particular, the formulas do not themselves justify a cluster-tree recurrence on the full configuration space, any complete rank-first limit, or the prescribed low-temperature coefficient.
