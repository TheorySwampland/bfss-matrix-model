# Joint radius dynamics and center occupation

## Result

The actual ordinary output of the bulk tree can retain a uniform joint radius for all its free centers, even when the number of steps grows. It is enough to propagate a radius second moment through the real filters and then make one scalar cutoff at the end. This avoids repeated cutoff energy costs and their possible amplification by later comparison maps.

The restored physical output has a genuine center-number occupation bound. Its final product target can use one ball in all $9J$ center coordinates, rather than separate boxes for each center. The resulting sum of center capacities over every possible $J$ obeys

$$
\boxed{
\sum_{J\ge0}256^J
\operatorname{Tr}\mathbf1_{[0,E]}
\left(-\frac{h^2}{2}\Delta_{B_R^{9J}}^D\right)
\le \exp\left(\sqrt2e\,256^{1/9}\,\frac{R\sqrt E}{h}\right).
}
\tag{1}
$$

The $J=0$ term is one. At $E=Tm_N$ and fixed $R,T$, the exponent in (1) is $O(N^{1/3})$. This is an actual center-capacity consequence of the restored joint support; it is stronger for a growing number of centers than retaining the separate factor $N^{3J}$. The true output may retain many interacting ordinary child factors. Their native spectra remain in the full energy convolution below. The center theorem neither turns comparison eigenvalues into BFSS point atoms nor bounds those interacting child counts.

The last part of the note examines the actual quadratic block mask. A balanced color-state witness produces a position-dependent center kinetic barrier, and paired color directions give a stronger anisotropic mechanism. Their near-saturation scales are explicit. The known high-Casimir, nonminimal-quadratic and purity restrictions alone do not establish either near-saturation mechanism.

The same-batch [uniform native return](core-quadratic-uniform-native-return.md) now supplies the required actual output maps for $a=h^\gamma$, $0<\gamma<2^{-26}$, with fixed safe and positive terminal radii. It retains every ordinary terminal child. Equations (33a)–(33d) bound all these children on their genuine joint Dirichlet enclosure by $e^{o(N^2)}$, using their full Clifford spaces. Together with the center and label budgets, this leaves the leading capacity problem in the live interacting bulk without requiring a child-kernel reduction. The present interacting bulk heat bound still has a positive exponent in the unresolved regime.

## Actual tree interface

Write

$$
d_N=N^2-1,\qquad h=d_N^{-1},\qquad
a_N=\sqrt{d_N}\,N^{-1/6},\qquad
c_N=(d_NN^{1/3})^{-1},\qquad m=m_N=c_N/N.
\tag{2}
$$

At an ordinary node let $B$ denote every active noncentral matrix coordinate still retained, and let $z=(z_1,\ldots,z_J)$ denote all already produced trace-metric normalized relative centers. The radius used here is

$$
r(B,z)=\left(|B|^2+\sum_{\alpha=1}^J|z_\alpha|^2\right)^{1/2}.
\tag{3}
$$

The active noncentral coordinates in (3) include every terminal child still present in the actual output, as well as the live bulk. Only a factor already subjected to an actual finite-kernel reduction may be omitted from this radius. The same-batch growing native map does not perform such reductions: it retains all ordinary child forms. The remaining coordinates and the center transformation are measured in the ordinary Hilbert–Schmidt kinetic metric. They are not raw block means.

The actual orthogonal block and center decomposition gives a Pythagorean identity before any normal integration. In particular the radius of the retained slow variables is no larger than the original full radius. A normalized normal contraction, a finite-kernel projection on omitted variables, a fiberwise unitary, and a scalar observation row with squared profiles summing to at most one therefore obey

$$
\|r_{\rm out}\mathcal T v\|\le\|r_{\rm in}v\|,
\qquad \|\mathcal T v\|\le\|v\|.
\tag{4}
$$

This is a statement about the actual analysis row, including its normalized discrete and continuous labels. For a normal contraction it follows by Cauchy–Schwarz at each retained coordinate and then integration. The radial inequality is pointwise before integration. A kernel projection acts only on coordinates omitted from $r_{\rm out}$ and commutes with the retained radius. These facts preserve the actual masks in the untouched variables.

The separate operations that can move the retained coordinates are the genuine spectral filters. The full-bulk refresh is a smooth function of an ordinary physical global charge and acts only on the live bulk, leaving existing free centers fixed. The canonical outer output has the form $\chi f(S_{\rm all}/\sigma)\eta$, where $S_{\rm all}$ is the ordinary physical charge of the two blocks and the new relative center, with old spectators allowed. The new quantified outer interface uses a fixed smooth compactly supported profile and $\sigma=\sqrt h/8$. The coefficient $\eta=J^*U\psi$ is a pointwise slow-coordinate normal contraction. The internal ordinary output is $J_0^*\psi$ and has no additional canonical spectral filter. Inverses and return operators used in a proof are not counted as output operations unless they really occur in the map.

For a growing parameter family, the comparison theorem must supply its own uniform Gram, energy and label bounds. The same-batch native theorem supplies those extraction bounds on the explicit range $a=h^\gamma$, $0<\gamma<2^{-26}$; its complete output is the live bulk, all ordinary terminal children, and all centers. The radius argument below gives the additional joint-support requirement using exactly those operations. It does not prove an observation lower bound that is absent from the input interface. For any different spectral width or profile, the width and Fourier constant must be retained in the following formulas.

## A dimension-free radius commutator

Let $S$ be an ordinary physical charge acting on any subset of the retained coordinates, with the rest as spectators. Its principal symbol is the usual constant Clifford action with coefficient $h$. For any real one-Lipschitz invariant multiplication function $r$,

$$
\|[S,r]\|\le v_h,\qquad v_h\le C h.
\tag{5}
$$

The constant comes from the Clifford normalization, not from the number of derivative coordinates. In particular the gradient in the active subset of the joint radius (3) has length at most one. The matrix potential commutes with $r$, and the scalar multiplier preserves the ordinary Gauss condition.

Let $f$ be a fixed real smooth compactly supported profile, $0\le f\le1$, and set $F=f(S/\sigma)$, $\sigma>0$. With the Fourier convention absorbed into $c_f=\int|t\widehat f(t)|dt<\infty$, Duhamel's formula gives

$$
\boxed{
\|[r,F]\|\le c_f\frac{v_h}{\sigma}
\le C_f\frac h\sigma,\qquad
\|rFv\|\le\|rv\|+C_f\frac h\sigma\|v\|.
}
\tag{6}
$$

For bounded smooth truncations of $r$, the unitary commutator is bounded by $|t|v_h/\sigma$. Integrating the Fourier representation proves (6). Letting the truncation increase proves the statement for the closed unbounded radius multiplier. No assertion of finite propagation for a sharp spectral projection is used. The smoothness assumption is necessary for this particular uniform Fourier estimate.

There is also a support-tail statement. If the input is supported in $r\le R$, finite propagation of $e^{itS/\sigma}$ gives, for every fixed integer $M$,

$$
\left\|\mathbf1_{\{r>R+\delta\}}F
\mathbf1_{\{r\le R\}}\right\|
\le C_{f,M}\left(\frac{h}{\sigma\delta}\right)^M.
\tag{7}
$$

It applies fiberwise to a bulk-only refresh and to a charge moving all ordinary slow coordinates. Formula (6) is enough for the principal construction below; repeated support restoration using (7) is unnecessary.

## Radius propagation through the full row

Represent the actual construction as layers of contractions, with each layer equal to the identity on stopped branches. At a filter layer let

$$
\ell_j=\sup_{\lambda\ {\rm live}} C_{f_{j,\lambda}}
\frac h{\sigma_{j,\lambda}}.
\tag{8}
$$

The supremum can be replaced by a sharper actual row bound when available. All nonfilter operations satisfy (4). If $Z_0$ has $\|Z_0\|\le1$ and $\|r_0Z_0u\|\le R_0\|u\|$, iteration of (6) on the direct-sum/direct-integral row gives

$$
\boxed{
\|Z_L\|\le1,\qquad
\|r_LZ_Lu\|\le R_L\|u\|,\qquad
R_L=R_0+\sum_{j=1}^L\ell_j.
}
\tag{9}
$$

At each step the error is at most $\ell_j\|Z_{j-1}u\|\le\ell_j\|u\|$. Stopped branches contribute neither a new error nor a factor equal to their number. The proof uses the original norm and the actual row contraction throughout.

For the global refresh width $\sigma_j=\sqrt{T_jm}$ and the outer width $\sqrt h/8$, (9) becomes

$$
R_L\le R_0+C\frac h{\sqrt m}
\sum_{j\ {\rm refresh}}T_j^{-1/2}
+C\sqrt h\,L_{\rm outer}.
\tag{10}
$$

Exactly $h/\sqrt m=N^{2/3}/\sqrt{d_N}\asymp N^{-1/3}\asymp h^{1/6}$. Thus if the refresh thresholds are bounded below by a fixed positive number, a number of filter layers $L=o(h^{-1/6})$ gives $R_L=R_0+o(1)$. For a geometric depth $L=O(a^{-2}\log(1/a))$ and $a=h^\gamma$, this radius condition holds for $\gamma<1/12$. This is the radius condition alone; it does not replace the more restrictive uniform comparison conditions being proved for the complete map.

The exact sum (10) also allows growing thresholds or a nonuniform sequence of filter widths. It is preferable to an unquantified statement that all filters have a fixed propagation scale.

## One final physical support restoration

Suppose the actual final ordinary row $Z=(Z_\lambda)_\lambda$ obeys

$$
0\le A_0-Z^*Z\le\delta_NI,\qquad A_0\le I,
\qquad \int q_\lambda[Z_\lambda u]\,d\mu\le E_Zm\|u\|^2,
\qquad \|rZ u\|\le R_L\|u\|.
\tag{11}
$$

Each target has the genuine nonnegative ordinary bulk-plus-center form. Take a fixed smooth angle $\vartheta$, zero on $(-\infty,1]$ and $\pi/2$ on $[2,\infty)$. For $R_*>0$ define on every branch

$$
\chi_\lambda=\cos\vartheta(r_\lambda/R_*),\qquad
\widehat\chi_\lambda=\sin\vartheta(r_\lambda/R_*),
\qquad Y_\lambda=\chi_\lambda Z_\lambda.
\tag{12}
$$

Both are real invariant physical form multipliers. Their exact partition and gradient bound are

$$
\chi_\lambda^2+\widehat\chi_\lambda^2=1,\qquad
|\nabla\chi_\lambda|^2+|\nabla\widehat\chi_\lambda|^2
\le C_\vartheta/R_*^2.
\tag{13}
$$

There is no center-dimension factor. Since $1-\chi^2$ vanishes for $r\le R_*$ and is at most $r^2/R_*^2$, the actual original-space defect and exact support are

$$
\boxed{
0\le A_0-Y^*Y\le
\left(\delta_N+\frac{R_L^2}{R_*^2}\right)I,\qquad
\operatorname{supp}Y_\lambda u\subset\{r_\lambda\le2R_*\}.
}
\tag{14}
$$

The full physical IMS identity, followed by nonnegativity of the complementary output form, gives

$$
\boxed{
\int q_\lambda[Y_\lambda u]\,d\mu
\le\left(E_Zm+\frac{C_\vartheta h^2}{2R_*^2}\right)\|u\|^2.
}
\tag{15}
$$

This is an exact scalar partition argument, so no hidden sum of charge cross terms is omitted. There are no later comparison maps whose energy constants could amplify this added cost. Existing scalar masks and the ordinary Gauss domain are preserved. If a constant fermion-Casimir filter has already been applied, it commutes with this scalar multiplication.

For an allocated $0<\varepsilon<1$, choose $R_*=R_L/\sqrt\varepsilon$. When (9) is uniformly bounded, this is a fixed radius and (14) loses at most $\varepsilon$ of the original squared norm. The additional energy in (15) is $o(m)$, because

$$
\frac{h^2}{m}=\frac{N^{4/3}}{d_N}\asymp N^{-2/3}.
\tag{16}
$$

This proves a genuine whole-tree joint-support theorem from its explicit moment budget. No previous fixed-box support is treated as though it already supplied this statement.

## Actual center-number occupation

For one branch let $D_\lambda=9J_\lambda$, let $v=Y_\lambda u$, and write $R=2R_*$. Integration by parts in its actual center coordinates, with every noncentral child and any genuinely removed kernel factor as spectators, gives

$$
D_\lambda\|v\|^2
=-2\operatorname{Re}\int z\cdot\langle v,\nabla_zv\rangle
\le2R\|v\|\|\nabla_zv\|.
\tag{17}
$$

The support in (14) implies $|z|\le R$. Thus

$$
q_{c,\lambda}[v]\ge
\frac{81J_\lambda^2h^2}{8R^2}\|v\|^2.
\tag{18}
$$

The actual bulk form is nonnegative for each center fiber, so $q_c\le q_\lambda$. Summing (18) and using (15) proves the original-space occupation bound

$$
\boxed{
\int J_\lambda^2\|Y_\lambda u\|^2\,d\mu
\le\frac{8R^2}{81h^2}
\left(E_Zm+\frac{C_\vartheta h^2}{2R_*^2}\right)\|u\|^2.
}
\tag{19}
$$

In particular dropping every branch with $J_\lambda>J_*$ costs at most the right side of (19) divided by $J_*^2$. This is a positive original Gram loss, without an individual-fiber Rayleigh quotient. At fixed energy and radius it is of order $N^{2/3}/J_*^2$.

For comparison, before the final cutoff the second-moment bound (9) alone gives only a first center-number moment. Applying Cauchy–Schwarz after summing the uncut branch identities gives

$$
\boxed{
\int J_\lambda\|Z_\lambda u\|^2\,d\mu
\le\frac{2R_L}{9h}\sqrt{2E_Zm}\,\|u\|^2.
}
\tag{20}
$$

It is not valid to upgrade (20) to a second $J$ moment without a conditional radius bound or the support restoration. Keeping this distinction is necessary when many small branches are present.

## A genuine joint center target

After (12), each output belongs to an ordinary product Dirichlet form with center domain $B_R^{9J_\lambda}$, with $R=2R_*$. The live bulk can retain its actual low-domain enclosure; every other active noncentral child has its own native enclosure containing the corresponding projection of the actual support. In particular the joint radius cutoff allows a ball of radius $R$ in each such factor. Multiplication of physical compact-core approximants proves product Dirichlet membership after zero extension. The joint support is stronger than this product domain but does not change its differential expression. Every child Hamiltonian is retained and nonnegative; no child gap or kernel assertion enters this step.

Let $P_\lambda(E)$ be the native spectral projection of the nonnegative product Hamiltonian at energy $E$. The center factor has the actual lower bound

$$
-\frac{h^2}{2}\Delta_{B_R^{9J}}^D
\ge\frac{81J^2h^2}{8R^2}I.
\tag{21}
$$

Consequently the product projection vanishes unless

$$
J\le\frac{\sqrt8R}{9}\frac{\sqrt E}{h}.
\tag{22}
$$

This is an exact vanishing statement for the actual product target projection, and is compatible with the occupation loss (19). Its free-center factor is the real one in the ordinary canonical output. It is not the spectrum of the interacting BFSS bulk or an assertion about exact BFSS atoms. The genuinely coupled joint-domain operator may have a larger gap; its spectrum is not identified with the product convolution.

The previous positive observations may be applied after this scalar support restoration: if a native Casimir or purity multiplier $A$ is close to the identity on $P_\lambda(E)$ in the stated native norm and form graph, the positive map $A P_\lambda(E)A$ has the established original Gram and local trace bounds. The current input to that construction is the actual $Y$ in (12). No commutation of $Y\Pi Y^*$ with the target Hamiltonian is required.

## Center entropy with varying dimension

For $D>0$, the scalar local heat bound and the volume of the actual center ball give

$$
N_D(E,R):=\operatorname{Tr}\mathbf1_{[0,E]}
\left(-\frac{h^2}{2}\Delta_{B_R^D}^D\right)
\le K_D\left(\frac{R\sqrt E}{h}\right)^D,\qquad
K_D=\frac{e^{D/2}}{D^{D/2}\Gamma(D/2+1)}.
\tag{23}
$$

The proof compares the positive Dirichlet heat kernel with the free Gaussian and optimizes its time parameter. It holds for every dimension, not only a fixed $J$. For $D=9J$, $J\ge1$, put $p=D/2\ge9/2$. The elementary lower bound $\Gamma(p+1)\ge(p/e)^p$ gives

$$
N_D(E,R)\le
\left(\frac{\sqrt2e}{D}\frac{R\sqrt E}{h}\right)^D.
\tag{24}
$$

For completeness, the needed gamma bound has a direct integral proof in this range. On $t=p+u$, $|u|\le1$, use $\log(1+u/p)\ge u/p-u^2/p^2$. Then $t^pe^{-t}\ge(p/e)^p e^{-u^2/p}$ and its integral over this interval is at least $2e^{-1/p}(p/e)^p\ge(p/e)^p$. No large-dimension Stirling or Weyl remainder is used.

Put $X=R\sqrt E/h$ and $a_*=\sqrt2e\,256^{1/9}/9$. Including the full center Clifford multiplicity once, (24) implies

$$
256^J N_{9J}(E,R)
\le\left(\frac{a_*X}{J}\right)^{9J}
\le\frac{(a_*X)^{9J}}{(J!)^9}
\qquad(J\ge1).
\tag{25}
$$

The last inequality uses $J!\le J^J$. Expanding the ninth power of the nonnegative exponential series and retaining only its equal-index terms proves

$$
1+\sum_{J\ge1}\frac{(a_*X)^{9J}}{(J!)^9}
\le\left(\sum_{j\ge0}\frac{(a_*X)^j}{j!}\right)^9
=e^{9a_*X}.
\tag{26}
$$

Equations (25)–(26) prove (1). The explicit center-number cutoff (22) is stronger than necessary for summability; it remains available for the actual target support.

At the parent mass scale,

$$
X=R\sqrt T\frac{\sqrt m}{h}
=R\sqrt T\sqrt{d_N}\,N^{-2/3}
\asymp R\sqrt T\,N^{1/3}.
\tag{27}
$$

For a single $J$, the same bound reads

$$
256^J N_{9J}(Tm,R)
\le\left[
256\left(\frac{2e^2R^2T}{81}
\frac{d_NN^{-4/3}}{J^2}\right)^{9/2}
\right]^J.
\tag{28}
$$

Thus the joint position and joint energy allocation supply the factor $J^{-9J}$ that is absent when separate fixed center boxes and independent full energy budgets are used. At $J$ of order $N^{1/3}$, (1) removes an extra $\log N$ from the coarse center exponent. It does not say that the center factor is bounded independently of rank.

## Original counting consequence

For branch $\lambda$, let $H_{\lambda,b}$, $0\le b\le r_\lambda$, be all actual retained ordinary noncentral Dirichlet Hamiltonians, with $b=0$ the live bulk. Write their eigenvalues as $\epsilon_{j,b,\lambda}$ and set $\mu_{\mathbf j,\lambda}=\sum_b\epsilon_{j_b,b,\lambda}$. Let $\mathfrak n^{\rm nc}_\lambda(E)$ count this complete noncentral tensor-sum spectrum below $E$. All forms use the same parent kinetic normalization and their own actual physical Clifford spaces. A multiplicity $g_\lambda$ is included only for kernel factors already removed by a separately justified actual map; for the growing native map that retains all children, $g_\lambda=1$. The exact count of the product comparison target is

$$
g_\lambda256^{J_\lambda}
\sum_{\mathbf j} N_{9J_\lambda}(E-\mu_{\mathbf j,\lambda},R),
\tag{29}
$$

with $N_D(t,R)=0$ for $t<0$ and the zero-dimensional convention $N_0(t,R)=\mathbf1_{\{t\ge0\}}$. The stronger mixed-domain restriction and the masks can remain inside the local observation trace, as can the Casimir/purity weights. For the coarse consequence of the present center theorem, (29) is at most $g_\lambda256^{J_\lambda}N_{9J_\lambda}(E,R)\mathfrak n^{\rm nc}_\lambda(E)$. This follows from the actual tensor-sum spectral theorem; no replacement of a noncentral child by its kernel has occurred.

Define the actual integrated label budget with the retained kernel multiplicity by

$$
\mathcal B_N=\int g_\lambda\|Y_\lambda\|_{\rm op}^2\,d\mu(\lambda).
\tag{30}
$$

This budget is supplied by the true analysis map, with $g_\lambda=1$ when all child factors are retained. It is not replaced by a count of continuous labels. Its growth must be recorded in a growing-depth construction. The bound (1) gives

$$
\boxed{
\int \|Y_\lambda\|_{\rm op}^2
\operatorname{rank}P_\lambda(E)\,d\mu(\lambda)
\le \mathcal B_N e^{\sqrt2e\,256^{1/9}R\sqrt E/h}
\sup_{\lambda\ {\rm occurring}}\mathfrak n^{\rm nc}_\lambda(E).
}
\tag{31}
$$

There is no additional factor equal to the number of possible values of $J$. Its contribution is already bounded by the universal center envelope. A sharper version retains the exact energy convolution (29) and the actual joint mask, instead of the supremum in (31).

The earlier single-bulk expression is a special case: after a genuine reduction of every other child to its kernel, $\mathfrak n^{\rm nc}_\lambda(E)$ becomes the live-bulk count and the removed kernel dimensions enter $g_\lambda$. Applying that special case to a growing family requires a uniform child gap or another actual capture estimate, its original Gram and energy costs, and a multiplicity budget. The same-batch native map proves none of those additional reductions. Keeping an unquantified $g_\lambda$ would not by itself justify discarding the child spectra.

For an original subspace $V$ with $A_0\ge\eta I$, use (14)–(15) and the true native projection at $E=Tm$. If

$$
\eta-\delta_N-\frac{R_L^2}{R_*^2}
-\frac{E_Z+C_\vartheta h^2/(2R_*^2m)}{T}>0,
\tag{32}
$$

the original Gram and bounded-label trace yield a dimension bound with numerator (31) and denominator (32). If the positive Casimir/purity observation is also used, its established native closeness error is subtracted once more from the denominator and its local weights remain in the numerator. These are original-space statements for arbitrary actual output density.

This isolates the useful asymptotic consequence. If $R$ remains bounded and the actual target energy satisfies $E_N\to0$, then

$$
\log\bigl(\hbox{center envelope}\bigr)
=O(R\sqrt{E_N}/h)=o(N^2).
\tag{33}
$$

Therefore any separately proved strict negative $N^2$ exponent for the complete interacting noncentral capacity would not be lost to the centers, provided the actual label/kernel budget is also $e^{o(N^2)}$ and the original Gram denominator has a uniform positive lower bound. More generally its inverse may grow by $e^{o(N^2)}$. Mere positivity of an exponentially small denominator would not suffice. After a separately justified kernel reduction, the required capacity is just the bulk one; before that reduction all other child factors remain. Neither negative exponent nor that reduction is proved here. Formula (33) explains exactly what the new center mechanism can preserve in a growing-depth argument.

## Retained child capacity without a kernel reduction

The growing native output allows a stronger enclosure than separate balls for its terminal children. Let their ranks be $r_j\le K$, let $D_{\rm rem}=\sum_jr_j$, and put

$$
d_{\rm p}=\sum_j(r_j^2-1)\le KD_{\rm rem},
\qquad q_{\rm p}=9d_{\rm p}.
\tag{33a}
$$

Group all their actual traceless coordinates into $B_{\rm p}$. The joint support from (12) lies in the valid product target
$\Omega_{\rm bulk}\times B_R^{q_{\rm p}}\times B_R^{9J}$.
Let $H_{\rm p}^D$ be the sum of all these ordinary child forms on the joint peeled ball, with the complete child Clifford space and physical residual Gauss conditions. It is nonnegative by zero extension into the ordinary global forms. It has compact native Dirichlet resolvent. Its coupled boundary means that its spectrum is not the separate-child convolution in (29); the live bulk, this grouped native operator, and the center operator still have an exact three-factor energy convolution.

The complete child Yukawa lower bound in parent normalization is
$\Phi_j\ge-C\lambda r_j^{3/2}|B_j|$, where $\lambda=hs$.
On the actual joint peeled ball, Cauchy–Schwarz gives

$$
\sum_j\Phi_j\ge-V_{\rm p},\qquad
V_{\rm p}=C\lambda R\Bigl(\sum_jr_j^3\Bigr)^{1/2}
\le C\lambda R K\sqrt{D_{\rm rem}},
\qquad
H_{\rm p}^D\ge-\frac{h^2}{2}\Delta_{B_R^{q_{\rm p}}}^D-V_{\rm p}.
\tag{33b}
$$

The quartic terms are nonnegative. The last inequality is a form inequality on the actual physical subspace. Embedding that subspace into the full Clifford-valued scalar domain and applying min–max retains the full Clifford dimension $2^{8d_{\rm p}}$. For $d_{\rm p}>0$, (24) therefore proves

$$
\begin{aligned}
\nu_{\rm p}(E)
&:=\operatorname{Tr}_{\rm phys}\mathbf1_{[0,E]}(H_{\rm p}^D)\\
&\le 2^{8d_{\rm p}}
\left(\frac{\sqrt2e R\sqrt{E+V_{\rm p}}}{h q_{\rm p}}\right)^{q_{\rm p}}
\\
\log\max\{1,\nu_{\rm p}(E)\}
&\le C d_{\rm p}
\left[1+\log\left(1+\frac{R^2(E+V_{\rm p})}{h^2}\right)\right].
\end{aligned}
\tag{33c}
$$

For the logarithmic version, replace the scalar power by
$[1+2e^2R^2(E+V_{\rm p})/(h^2q_{\rm p}^2)]^{q_{\rm p}/2}$ before taking the logarithm. If $d_{\rm p}=0$, the grouped factor has dimension one and count one for $E\ge0$.

At $a=h^\gamma$, $K=O(a^{-2})$ and $D_{\rm rem}=O(K^2)$ for the fixed terminal-radius ratio of the growing map. A further fixed power of $|\log h|$ in the depth would not change the conclusion. For bounded $E,R$, (33b)–(33c) give

$$
\log\max\{1,\nu_{\rm p}(E)\}
\le C KD_{\rm rem}|\log h|
=O(h^{-6\gamma}|\log h|)
=o(N^2)\qquad(0<\gamma<1/6).
\tag{33d}
$$

The same-batch native exponent is much smaller than this upper limit. Thus its retained peeled children have a sufficient coarse count of size $e^{o(N^2)}$ on this actual bounded native target. For this grouped target, its noncentral count is at most
$\nu_{\rm p}(E)\mathfrak n_{n,N}(E)$
by the genuine bulk–peeled convolution. Apply the proof of (31) to this newly chosen projection $P_{\lambda,\rm group}(E)$, not to the earlier and larger separate-child product projection. With uniform branch upper bounds for $D_{\rm rem}$ and $V_{\rm p}$, it gives

$$
\begin{aligned}
&\int\|Y_\lambda\|_{\rm op}^2
\operatorname{rank}P_{\lambda,\rm group}(E)\,d\mu(\lambda)\\
&\quad\le\mathcal B_N
\exp\left\{
C\frac{R\sqrt E}{h}
+C KD_{\rm rem}\left[1+\log\left(1+\frac{R^2(E+V_{\rm p})}{h^2}\right)\right]
\right\}
\sup_{n\ {\rm occurring}}\mathfrak n_{n,N}(E).
\end{aligned}
\tag{33e}
$$

This reduces the leading $N^2$ capacity question to the live interacting bulk while preserving every child form. Here $g_\lambda=1$ throughout; a kernel gap and a kernel multiplicity estimate are unnecessary. The label budget, original Gram denominator and bulk count still require their separately stated estimates.

This argument uses the physical joint support before enlarging to a product of the bulk, grouped peeled and center domains. It does not claim that any unconfined global child Hamiltonian has discrete spectrum.

## The true quadratic mask

At a one-step split $N=n+k$, the trace-metric normalized relative center has

$$
\alpha^2=\frac{k}{nN},\qquad
B_i^{\rm full}=B_i-\alpha z_iI_n,\qquad
Q_B=\sum_iB_i^2,\qquad x^2=\operatorname{Tr}Q_B.
\tag{34}
$$

Here $B_i$ is traceless and the center kinetic term is exactly $-h^2\Delta_z/2$. The corresponding peeled mean has coefficient $\beta=\sqrt{n/(kN)}$, so the full tuple is traceless and $|X|^2=|A^\circ|^2+|B|^2+|z|^2$.

For a fixed enclosing cap $u=tR_0^2$, the actual mask is

$$
Q_B-2\alpha\sum_i z_iB_i+\alpha^2|z|^2I_n\le uI_n.
\tag{35}
$$

The matrix cross term is essential. For a color density matrix $\omega$, put $b_\omega=(\operatorname{Tr}\omega B_i)_i$ and $q_\omega=\operatorname{Tr}\omega Q_B$. Testing all unit color vectors and completing the square gives the exact slice

$$
\boxed{
\mathcal S_B(u)=\bigcap_\omega
\{z:|\alpha z-b_\omega|^2\le u-q_\omega+|b_\omega|^2\}.
}
\tag{36}
$$

Pure states suffice; allowing all density matrices changes nothing. This is valid without commutation of the $B_i$.

The trace condition and column triangle inequality give respectively

$$
|z|^2\le\frac{u-x^2/n}{\alpha^2},\qquad
B_{(\sqrt u-\|Q_B\|^{1/2})/\alpha}^{\,9}
\subset\mathcal S_B(u)
\quad\text{if }u\ge\|Q_B\|.
\tag{37}
$$

Thus a fixed positive operator margin retains every fixed bounded center ball for large rank at fixed $k$. In a fixed bulk annulus, if $|z|\le Z_0$ and $n\rho(B)^2\ge1+\eta$, the reverse column triangle inequality gives

$$
nu-x^2\ge
\left(\sqrt n\,\|Q_B\|^{1/2}-\sqrt{k/N}\,Z_0\right)^2-x^2
\ge\eta x^2-O(N^{-1/2}).
\tag{38}
$$

The trace slack is therefore bounded below by a fixed positive number for large rank. Nonminimality does not saturate this upper-radius constraint. The bulk Gauss vector fields also do not see the center shift: $[T,B_i-\alpha z_iI]=[T,B_i]$. A fermion-Casimir eigenvalue is not an algebraic bound on the margin in (35).

There is an actual strict-split configuration illustrating this limitation. Choose an even integer $M_n=n/(1+2\eta)+O(1)$ from below, and take $B_1$ diagonal with $M_n/2$ entries $x/\sqrt{M_n}$, $M_n/2$ entries $-x/\sqrt{M_n}$, and all others zero; set the other eight matrices to zero. Then $|B|=x$, $n\rho^2=n/M_n\ge1+2\eta$, and the exact center slice is

$$
\alpha^2|z|^2+
2\alpha\frac{x}{\sqrt{M_n}}|z_1|
\le u-\frac{x^2}{M_n}.
\tag{39}
$$

It contains any fixed center ball when $u>0$ is fixed, and still does so for $u=C/n$ with $C>(1+2\eta)x^2$ and a fixed strict margin. To obtain the actual outer split with a fixed cap, take $A^\circ=0$ and a small fixed ball of centers around $z_*\ne0$. Choose fixed $t>0$ small enough that $\beta^2|z|^2>tR_0^2$ on this ball and $x^2+|z|^2<R_0^2$. The bulk squared column norm tends to zero, while the peeled block lies strictly above the cap. The center volume remains fixed.

For this example, the normalized quadratic purity is $F=1/M_n-1/n\asymp n^{-1}$ and $Z=nF$ tends to a positive constant. Taking $\eta$ sufficiently large relative to the fixed moment threshold also places it in the retained purity alternative. Thus the new purity floor does not repair the geometric implication. This is a configuration argument only. It neither constructs a low-energy physical vector nor licenses attaching an arbitrary high-Casimir spin vector to one configuration.

If the threshold uses the actual variable radius $R^2=|A^\circ|^2+|B|^2+|z|^2$, (35) instead has quadratic coefficient $\alpha^2-t$. For $t>\alpha^2$, its color expectations are exteriors of balls:

$$
(t-\alpha^2)
\left|z+\frac{\alpha b_\omega}{t-\alpha^2}\right|^2
\ge q_\omega-t(|A^\circ|^2+|B|^2)
+\frac{\alpha^2|b_\omega|^2}{t-\alpha^2}.
\tag{40}
$$

They are not upper-radius balls. Replacing the actual radius by a fixed enclosure is allowed only as a weakening of the mask, with its margin recomputed against the enlarged fixed cap.

## Witness-driven confinement

Define the finite-color balanced witness value

$$
q_{\rm bal}(B)=\max\{
\operatorname{Tr}\omega Q_B:
\omega\ge0,\ \operatorname{Tr}\omega=1,\
\operatorname{Tr}\omega B_i=0\ (1\le i\le9)\},
\qquad \delta_{\rm bal}=u-q_{\rm bal}.
\tag{41}
$$

The feasible set is compact and contains $I_n/n$. Thus $x^2/n\le q_{\rm bal}\le\|Q_B\|$. Taking its maximizing expectation in (35) cancels the cross term exactly and gives

$$
\boxed{
\mathcal S_B(u)\subset B_{\sqrt{\delta_{\rm bal}}/\alpha}^{\,9},
\qquad
|\mathcal S_B(u)\cap B_{Z_0}|
\le\omega_9\min\left\{Z_0^9,
\left(\frac{(\delta_{\rm bal})_+}{\alpha^2}\right)^{9/2}\right\}.
}
\tag{42}
$$

A negative margin gives an empty slice; zero margin has no nonzero $L^2$ center fiber. The value is a bounded measurable finite-dimensional variational function of $B$. No derivative of a maximizing witness is needed below.

There is a stronger directional mechanism. Suppose density pairs satisfy $b_{\omega_i^\pm}=\pm v_i$ and $q_{\omega_i^\pm}\ge u-\delta_i$. Then

$$
\alpha^2|z|^2+2\alpha|v_i\cdot z|\le\delta_i.
\tag{43}
$$

For $r$ linearly independent directions, let $V$ have rows $v_i$. The normal Jacobian of $z\mapsto Vz$ is $\sqrt{\det(VV^t)}$, each permitted coordinate interval has length $\delta_i/\alpha$, and the remaining fiber in $B_{Z_0}$ has volume at most $\omega_{9-r}Z_0^{9-r}$. Therefore

$$
|\mathcal S_B(u)\cap B_{Z_0}|
\le\frac{\omega_{9-r}Z_0^{9-r}}{\sqrt{\det(VV^t)}}
\prod_{i=1}^r\frac{\delta_i}{\alpha}.
\tag{44}
$$

Both estimates concern the actual shifted operator mask.

Let $\Psi$ be an actual ordinary product-form vector supported in this mask. At almost every $B$, its center fiber is a Sobolev function supported in the true slice. The ordinary bulk form remains nonnegative at each center value. Fiberwise integration by parts in (42), or one-dimensional Dirichlet Poincaré in (43), gives

$$
\boxed{
q_{\rm prod}[\Psi]\ge
\int\frac{81h^2\alpha^2}{8\delta_{\rm bal}(B)}|\Psi|^2,
\qquad
q_{\rm prod}[\Psi]\ge
\int\frac{\pi^2h^2\alpha^2}{2\lambda_{\max}(S)}
\sum_i\frac{|v_i|^2}{\delta_i^2}|\Psi|^2,
}
$$
$$
S=\sum_i\widehat v_i\widehat v_i^t,\qquad
\widehat v_i=v_i/|v_i|.
\tag{45}
$$

Only center derivatives are used, so measurable dependence of the witnesses on $B$ creates no derivative term. For the directional inequality, the line interval has half-width $\delta_i/(2\alpha|v_i|)$ and $\sum_i|\widehat v_i\cdot\nabla f|^2\le\lambda_{\max}(S)|\nabla f|^2$. This proves the constants and avoids double-counting nonorthogonal directions.

In particular, an actual row with total form at most $E_ZmI$ obeys the near-saturation occupation estimate

$$
\int\|\mathbf1_{\{0<\delta_{\rm bal}\le d_0\}}Z_\lambda u\|^2\,d\mu
\le\frac{8E_Zm\,d_0}{81h^2\alpha^2}\|u\|^2
\tag{46}
$$

for a fixed one-step rank pair; use the least coefficient when several pairs occur. Extremely narrow slices cannot carry an arbitrary fraction of a mass-order physical row. This is a full-form estimate, not one obtained by discarding the negative Yukawa term from a nonpositive surrogate.

These slice volumes can be inserted directly into the genuine local center trace of the preceding batch. For one center and a native bulk eigenbasis $(\lambda_j,\phi_j)$,

$$
\operatorname{Tr}(P W_{\rm mask}^2F_C^2P)
\le256g_{\rm fin}\left(\frac e{9\pi}\right)^{9/2}h^{-9}
\sum_j(E-\lambda_j)_+^{9/2}
\int v_{\rm mask}(B)\|F_C\phi_j(B)\|^2\,dB.
\tag{47}
$$

Use (42) or (44) for $v_{\rm mask}$. The actual interacting bulk spectrum remains in this expression, and no simultaneous bulk/Casimir eigenbasis is assumed.

The relevant mass length is $\ell_m=h/\sqrt m\asymp N^{-1/3}$. The balanced slice cancels the one-center factor $N^3$ only at the genuine margin scale $\delta_{\rm bal}\lesssim\alpha^2\ell_m^2\asymp kN^{-8/3}$. For nine orthogonal paired witnesses of length $b$, the exact diagonal-color example with points $\pm b e_i$ has slice $\alpha^2|z|^2+2\alpha b\|z\|_\infty\le\delta$ and volume of order $(\delta/(\alpha b))^9$ for $\delta\ll b^2$. Its corresponding scale is

$$
\delta\lesssim\alpha b\ell_m
\asymp \sqrt{k}\,b\,N^{-4/3}.
\tag{48}
$$

At either scale the genuine confinement term in (45) is already mass order. If $b\asymp N^{-1/2}$, the paired margin is $O(\sqrt{k}N^{-11/6})$. Neither a high Casimir label nor the current geometric observations supply this margin distribution.

## Ancestor constraints without kinetic overcounting

The witness mechanism is not limited to the last one-step center. For a descendant bulk of rank $n$ inside an ancestor of rank $N_0$, its mean relative to that ancestor is represented in color space by

$$
v_{\rm col}=\frac{P_{\rm bulk}}n-\frac{P_{\rm ancestor}}{N_0},
\qquad
\|v_{\rm col}\|_{\rm HS}^2=\frac1n-\frac1{N_0}.
\tag{49}
$$

Expand this vector in the actual orthonormal relative-center basis, with coefficient vector $c$. Then $|c|^2=1/n-1/N_0$, and the inherited identity shift is $c\cdot z$. Rotating the center coordinates orthogonally gives $w=(c\cdot z)/|c|$ and $9(J-1)$ spectator coordinates. The slice and form arguments above apply with $\alpha_{\rm eff}=|c|$. If the shift is measured relative to an earlier root, its old ancestor mean must be included; one cannot omit those old centers while keeping the coefficient in (49).

For several ancestor constraints with unit center directions $a_\ell=c_\ell/|c_\ell|$, let $V_\ell(B,z_{\perp,\ell})$ be the actual nine-dimensional confinement potential derived from its true slice. The summed directional gradients satisfy the exact frame bound, so

$$
q_{\rm center}[\Psi]\ge
\frac1{\lambda_{\max}(\sum_\ell a_\ell a_\ell^t)}
\sum_\ell\int V_\ell|\Psi|^2.
\tag{50}
$$

The directions are generally not orthogonal. The denominator, or an optimized positive weighting of the same frame inequality, is required. Equation (50) applies only to ancestor masks that remain actual support constraints after the stated contractions; it does not reconstruct a discarded internal coordinate from a kernel image.

## Direct purity entry and growing rank loss

The new [quadratic purity barrier](core-quadratic-purity-barrier.md), equations (34)–(38), supplies a direct form entry useful after (12). In its own-rank normalization, let $Q=\sum_i(B_i/|B|)^2$ and put $Z=n(\operatorname{Tr}Q^2-1/n)$, $W=n^2(\operatorname{Tr}Q^3-(\operatorname{Tr}Q^2)^2)$. Its exact three-member scalar partition has two uniformly gapped discarded images and a retained multiplier $\widehat G$. The derivative sum is at most $Cn^{2/3}$, so it gives

$$
0\le Y^*Y-(\widehat GY)^*(\widehat GY)
\le C_{E_Y}mI,\qquad
q[\widehat GYu]\le(E_Y+C)m\|u\|^2.
\tag{51}
$$

Here $E_Y=E_Z+O(h^2/m)$ is the actual total form constant after (15). The source proof sums the rows before taking the original operator bound; no individual branch Rayleigh quotient is needed. Its retained support satisfies $Z>z_0$ or $W>\eta_0$ and the strict purity floor $\operatorname{Tr}(Q-I/n)^2>\kappa n^{-4/3}$. All existing masks and the restored joint radius are preserved. This particular entry needs no new native spectral projection or $E_Y/T$ payment. The native high-Casimir observation remains a separate operation with its own matched domain.

The same interface is uniform for a growing rank loss provided $n\ge\theta N$ for fixed $\theta>0$. Indeed the exact dilation gives

$$
L_{n,N}=(c_N/c_n)L_{n,n},\qquad
|B_{\rm own}|=(a_N/a_n)|B|,\qquad
(c_N/c_n)m_n=(N/n)m_N.
\tag{52}
$$

The own radii are bounded by $C_\theta R$ and the inherited gap is bounded below by a fixed positive multiple of the own gap. Choose the source buffers and gap for this common largest own radius. Its inherited IMS cost is at most $C_\theta m_N$. This proves (51) uniformly on such a family using the actual ordinary forms. It supplies no growing-parameter canonical map by itself.

## Label cost and the interacting heat input

The new actual quadratic output has a useful integrated squared-operator-norm estimate. At one outer step its normalized threshold row costs at most $CK$; the threshold measure has length $O(a^2)$, its squared profile is $O(a^{-2})$, and splitting the rank target costs at most $K$. One normalized internal single-spectrum row has at most $2^{K-1}$ subset choices and squared profile at most two. Its axis and spin measures are normalized. All remaining normal contractions, unitaries, scalar cutoffs and smooth spectral filters are contractions. A single such row costs at most $C2^K$. To avoid confusing it with the complete peeled recursion, allow up to $O(K)$ internal layers before the next bulk step. Including a conservative finite ordering factor, the full bulk-step budget is then at most $\exp(CK^2\log(2+K))$.

Composition of the actual label integrals, using the product operator-norm bound, yields

$$
\log \mathcal B_{N,{\rm no\ kernel}}
\le C L K^2\log(2+K).
\tag{53}
$$

For the actual native map retaining all children, $g_\lambda=1$ in (30) because no child is removed. A different map that actually removes child kernels must retain their multiplicities there. This estimate concerns the actual output maps and normalized measures, not native inverses that occur only in their proof.

For $K=O(a^{-2})$ and the conservative depth $L=O(a^{-2}\log(1/a))$, (53) is $O(a^{-6}\log^2(1/a))$. At $a=h^\gamma$, it is $o(N^2)$ for $\gamma<1/6$. The radius restriction $\gamma<1/12$ is stronger. The proved native range $0<\gamma<2^{-26}$ satisfies both. With its fixed terminal-radius ratio, the source actually has $L=O(a^{-2})$, giving the sharper $O(a^{-6}\log(1/a))$ bound. Its energy and original Gram conditions, including the full $LK$ internal depth, remain necessary.

The new [coupled Yukawa native count](core-casimir-coupled-dynamics.md) is an actual interacting input for (29)–(31). Its source uses $H_{\rm src}=2L_{n,n}$. For an invariant native domain $\Omega$, its complete heat inequality is

$$
\operatorname{Tr}_{\rm phys}e^{-\beta H_{\rm src}}
\le Z_G(\beta)^{1-1/q}
\left[
(4\pi\beta h_n^2)^{-9d_n/2}
\int_\Omega e^{-2q\beta U}
\operatorname{Tr}_{\mathcal F_n}e^{-2q\beta\Phi}
\right]^{1/q},
\qquad q\ge1.
\tag{54}
$$

The source gives both an explicit complete Gauss factor $Z_G$ and the exact full Clifford factor $\prod_{j=1}^{8d_n}2\cosh(\beta\delta\nu_j)$. It retains all fermion occupations, and its strict concavity estimate includes the actual quadratic moments and the nonnegative commutator contribution. No fermion-compressed Hamiltonian is substituted for the native bulk operator.

For each branch, the ordinary parent cutoff $E_N$ corresponds exactly to source energy $2(c_n/c_N)E_N$, and each own radius is multiplied by $a_N/a_n$. For an individual noncentral factor the heat time correspondingly becomes $\beta_{\rm src}=\beta c_N/(2c_n)$. Thus a full separate-child product target has the genuine estimate

$$
\mathfrak n_\lambda^{\rm nc}(E_N)
\le e^{\beta E_N}
\prod_b\operatorname{Tr}_{\rm phys}
\exp\left[-\frac{\beta c_N}{2c_{n_b}}H_{{\rm src},b}\right].
\tag{54a}
$$

All native domains and own radii in this product are the actual ones; trivial rank-one noncentral factors are omitted from (54a). Alternatively use the grouped peeled target of (33a)–(33e), retain its true energy convolution with the live bulk, and insert (54) only in the remaining live-bulk factor. The grouped count costs $e^{o(N^2)}$ throughout the native power range. This is a justified coarse reduction to a bulk count with all child forms retained. Equation (1) shows that the entire center envelope adds only

$$
C R\sqrt{E_N}/h,
\tag{55}
$$

to the logarithm. Together with (53) and (33d), this accounts for all centers, labels and retained peeled children of the actual uniform native map, subject to its original Gram denominator. If a different map removes kernels, its separate multiplicity budget is still required.

In particular, on the proved native range, if $n=N-o(N)$, $E_N\to0$, $R$ remains bounded and the full observation has the required original Gram lower bound, the centers, labels and retained peeled children do not alter the leading $N^2$ scale of the explicit live-bulk heat exponent. The Gram denominator must be uniformly positive, or its inverse must have logarithm $o(N^2)$. The exact own-rank exponent and radius should still be retained; the rank-loss change in that exponent can exceed a smaller, subleading heat improvement. The new heat input currently has a positive exponent in the unresolved regime, so this transfer is not a uniform finite count or an exclusion result.

## Scope and provenance

The new radius dynamics, one-time physical support restoration, center-number occupation, varying-dimension center entropy, full retained-child capacity, actual joint-mask witness barriers and original counting transfer are fully derived above. The direct purity entry has the growing-rank scope proved in (52). The same-batch uniform native theorem supplies the actual extraction map, energy, original Gram and label interfaces for $a=h^\gamma$, $0<\gamma<2^{-26}$, with fixed safe and positive terminal radii and every ordinary child retained. The overall counting transfer still requires the stated original observation lower bound and a sufficiently strong interacting live-bulk capacity estimate. Neither a kernel reduction nor a uniform finite BFSS point count is claimed.

The exact own-unit entry was read in full. Only the existing helper is used. Its complete new center-mask derivation, including the balanced and paired witnesses and the ancestor-coordinate correction, was read and integrated into (34)–(50). The complete same-batch quadratic purity and coupled Yukawa counting notes were read; their conventions and interfaces are recorded in (51)–(55). The uniform native-return note was read in full, including its frozen full-tree and retained-child scope. The root's new grouped-child argument is derived explicitly in (33a)–(33d), rather than treated as a kernel assumption. The previous accepted positive-Casimir observation and ordinary center factorization are imported at their stated interfaces, without auditing unchanged proofs. In this subtask no external source was opened directly, and no numerical research calculation, other unit, partner-local or partner-linked derivation, excluded material, old-file or index edit, git operation or forum action is used.

## Sixty-sixth-batch continuation

The sixty-sixth-batch [actual localization and capacity](core-low-capacity-localization.md) retains the joint-radius and ordinary-child interfaces here, adds direct sharp Casimir and scalar-potential capture, and combines conditional auxiliary energy with the true weighted Riesz and native heat estimates.
