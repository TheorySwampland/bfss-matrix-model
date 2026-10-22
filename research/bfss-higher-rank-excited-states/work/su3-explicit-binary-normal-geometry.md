# SU(3) explicit binary normal geometry

Date: 2026-10-22. Batch: 074. This note makes the local \(2+1\) normal geometry, density comparison and potential collar constants numerical on the specified relative cone. The SU(2) child remains arbitrary and may be noncommuting. The note also records a separate comparison-oscillator gap; it does not assert an actual full SU(3) complementary Hamiltonian or charge gap.

The geometric inputs are [fixed-rank cluster cover](fixed-rank-cluster-cover.md), equations (1)–(5), and the exact associated-bundle differential in [multi-child ungauged normal form](multi-child-ungauged-normal-form.md), equations (6)–(18). The comparison oscillator is the one in [fixed-rank vacuum reduction](fixed-rank-vacuum-reduction.md). The research [entry](../ENTRY.md) was read fully. This is a new numerical specialization of those formulas, with no previous calculation rerun.

## Relative cone

Use the trace metric on traceless Hermitian \(3\times3\) matrices and the real bracket \([A,B]_{\mathbb R}=(AB-BA)/i\). Write
\[
C_i=\operatorname{diag}(c_iI_2,-2c_i),\qquad
b_i=C_i+\operatorname{diag}(B_i,0),\qquad
B_i\in\mathfrak{su}(2),
\]
\[
r=|C|=\sqrt6\,|c|,\qquad
\mathfrak b=|B|,\qquad d_i=3c_i,\qquad |d|=\sqrt{3/2}\,r.
\tag{1}
\]
The scalar \(\mathfrak b\) denotes the child radius, whereas \(b=(b_i)\) is the full block-diagonal base. Let \(\mathfrak n\) be the off-block color space, of real dimension four. In its complex two-component realization, define
\[
D_i=d_iI_2+B_i,\qquad
Lw=(-iD_iw)_i,\qquad S=L^*L=\sum_iD_i^2.
\tag{2}
\]
The true normal fiber is \(N_b=\ker L^*\), of real dimension thirty-two. Thus an off-block tuple
\[
Y_i=\begin{pmatrix}0&y_i\\y_i^*&0\end{pmatrix}
\]
belongs to \(N_b\) exactly when
\[
\sum_iD_i y_i=0.
\tag{3}
\]
Work on the explicit cone
\[
\boxed{\quad \mathfrak b\le r/32,\qquad |Y|\le r/32,\qquad r>0.\quad}
\tag{4}
\]
Gauge conjugation is understood. Orthogonality of the block-diagonal and off-block spaces gives
\[
\rho^2:=|X|^2=|b+Y|^2=r^2+\mathfrak b^2+|Y|^2
\le\frac{513}{512}r^2.
\tag{5}
\]
In particular a fixed fast tube \(|Y|<1\) is within the second condition of (4) once \(r\ge32\).

## External Gram matrix

Every traceless Hermitian \(2\times2\) matrix obeys
\[
B_i^2=\tfrac12\|B_i\|_{\mathrm{HS}}^2I_2.
\]
Consequently
\[
\sum_iB_i^2=\tfrac12\mathfrak b^2I_2,\qquad
S=\left(|d|^2+\tfrac12\mathfrak b^2\right)I_2
+2\sum_i d_iB_i.
\tag{6}
\]
The child perturbation \(w\mapsto(B_iw)_i\) has operator norm exactly \(\mathfrak b/\sqrt2\). Since the scalar-center map has every singular value equal to \(|d|\), (6), or the singular-value triangle inequality, gives
\[
\left(|d|-\frac{\mathfrak b}{\sqrt2}\right)^2I
\le S\le
\left(|d|+\frac{\mathfrak b}{\sqrt2}\right)^2I.
\]
On (4), these bounds imply
\[
\boxed{\displaystyle
\frac{36}{25}r^2I\le S\le\frac{25}{16}r^2I,\qquad
\|S^{-1}\|\le\frac{25}{36r^2},\qquad
\|S^{-1/2}\|\le\frac5{6r}.}
\tag{7}
\]
For a direct rational check, \(\sqrt3\le7/4\) gives
\[
(\sqrt3-1/32)^2\ge2961/1024>72/25,\qquad
(\sqrt3+1/32)^2\le3185/1024<25/8.
\]
These are exactly the lower \(6r/5\) and upper \(5r/4\) singular-value bounds in (7).

Let \(\Pi_b=1-LS^{-1}L^*\), and let \(\Pi_C\) be its scalar-center counterpart. The two orbit ranges have equal dimension. Projection of the scalar orbit range onto \(N_b\), using \(L=L_C+L_B\), therefore gives
\[
\|\Pi_b-\Pi_C\|
\le\frac{\|L_B\|}{|d|}
=\frac{\mathfrak b}{\sqrt3\,r}
\le\frac1{32\sqrt3}<\frac1{50}.
\tag{8}
\]
The canonical normal isometry
\[
T_b=\Pi_b|_{N_C}
\left[(\Pi_C\Pi_b\Pi_C)|_{N_C}\right]^{-1/2}:N_C\longrightarrow N_b
\]
is consequently defined throughout this cone and satisfies
\[
\|T_b-I\|\le\frac1{25}.
\tag{9}
\]
Indeed, if \(\varepsilon=\|\Pi_b-\Pi_C\|\le1/50\), its defining formula gives
\(\|T_b-I\|\le\sqrt{(1+\varepsilon)/(1-\varepsilon)}-1\le2\varepsilon\).
The fiber Jacobian of \(T_b\) is one exactly.

## Actual potential collar

For the moment use the complex off-block coordinate \(y=(y_i)\). Scalar exterior differentiation has the exact identity
\[
\sum_{i<j}|d_i y_j-d_j y_i|^2
=|d|^2|y|^2-\left|\sum_i d_i y_i\right|^2.
\]
By true normality (3), the last term is bounded by
\[
\left|\sum_iB_i y_i\right|^2\le\tfrac12\mathfrak b^2|y|^2.
\]
Also
\[
\begin{aligned}
\sum_{i<j}|B_i y_j-B_j y_i|^2
&\le2\sum_{i,j}|B_i y_j|^2\\
&=\mathfrak b^2|y|^2.
\end{aligned}
\]
The same inequalities hold in the real trace norm: both sides acquire the same factor two. Thus, with
\((J_bY)_{ij}=[b_i,Y_j]_{\mathbb R}-[b_j,Y_i]_{\mathbb R}\),
\[
\|J_bY\|
\ge\left(\sqrt{|d|^2-\mathfrak b^2/2}-\mathfrak b\right)|Y|
\ge\frac{19}{16}r|Y|.
\tag{10}
\]
For the last step, the extremal cone value satisfies
\[
\sqrt{\frac32-\frac1{2048}}-\frac1{32}\ge\frac{19}{16},
\]
because \(3071/2048\ge(39/32)^2=3042/2048\).

For two blocks, the commutator of two off-block matrices is block diagonal. Therefore \(\Pi_{\mathfrak n}[Y,Y]=0\) exactly, including for this \(2+1\) block size. The off-block part of the full curvature is exactly \(J_bY\). The diagonal child curvature cannot cancel it. With
\[
V_3(X)=\tfrac12\sum_{i<j}\|[X_i,X_j]_{\mathbb R}\|^2,
\]
equations (5) and (10) give the actual physical bound
\[
\boxed{\displaystyle
V_3(X)\ge\frac{361}{512}r^2|Y|^2
\ge\frac{361}{513}\rho^2|Y|^2
\ge\frac7{10}\rho^2|Y|^2.}
\tag{11}
\]
No commutativity assumption on \(B\) enters this estimate.

For the fixed fast collar \(|Y|\ge1/2\), it follows that
\[
V_3(X)\ge\frac7{40}|X|^2.
\]
If also \(r\ge32\), then \(|X|^2\ge1024\), so the inhomogeneous physical radius obeys
\[
\boxed{\displaystyle
V_3(X)\ge\frac{17}{100}\langle X\rangle^2
\quad\text{on }|Y|\ge\tfrac12.}
\tag{12}
\]
Here \( (7/40)(1024/1025)>17/100\). Within the same relative chart, the explicit low-potential condition
\[
V_3(X)\le\tfrac1{10}\langle X\rangle^2
\tag{13}
\]
therefore lies in the fast plateau \(|Y|<1/2\). This is a binary-chart component of a potential gate, not a claimed global SU(3) cover.

The diagonal curvature also gives a numerical child-potential comparison. The elementary commutator inequality
\(\|[A,B]\|_{\mathrm{HS}}\le\sqrt2\|A\|_{\mathrm{HS}}\|B\|_{\mathrm{HS}}\) implies
\(\|[Y,Y]\|^2\le|Y|^4\). Since the diagonal full curvature is \([B,B]+[Y,Y]\),
\[
V_2(B)\le2V_3(X)+|Y|^4.
\]
Combining (4) and (11),
\[
|Y|^4\le\frac{\rho^2|Y|^2}{1024}
\le\frac5{3584}V_3(X).
\]
Consequently,
\[
\boxed{\displaystyle
V_2(B)\le\left(2+\frac5{3584}\right)V_3(X)
<\frac{201}{100}V_3(X).}
\tag{14}
\]

## Exact differential and density

Use the associated-bundle differential of the actual normal form, retaining the full coarse orbit covector. The off-block orbit variable has real dimension four. For \(w\in\mathfrak n\), define
\[
\mathcal A_0w=\Pi_{\mathfrak k}[Y,w]_{\mathbb R},\qquad
C_\ell\delta b=-S^{-1/2}(dL[\delta b])^*Y.
\]
Because there are only two blocks, the quantities called \(\mathsf D_Y\) and \(\mathcal A_\ell\) in the general normal form vanish exactly. The differential is
\[
\begin{pmatrix}
I&0&\mathcal A_0\\
C_t&I&0\\
C_\ell&0&S^{1/2}
\end{pmatrix},
\qquad
\mathsf H=S^{1/2}-C_\ell\mathcal A_0.
\tag{15}
\]
Here \(C_t\) is the normal connection in the chosen scalar-normal identification. It is retained, not replaced by zero.

The same commutator inequality used above gives
\[
\|\mathcal A_0\|\le\sqrt2|Y|,\qquad
\|dL[\delta b]\|\le\sqrt2|\delta b|.
\]
Together with (7),
\[
\boxed{\displaystyle
\|C_\ell\|\le\frac{5\sqrt2}{6r}|Y|,\qquad
\|C_\ell\mathcal A_0\|\le\frac5{3r}|Y|^2.}
\tag{16}
\]
Thus on (4),
\[
\boxed{\displaystyle
s_{\min}(\mathsf H)\ge\frac{19}{16}r,\qquad
\|\mathsf H\|\le\frac43r,\qquad
\|\mathsf H^{-1}\|\le\frac{16}{19r}.}
\tag{17}
\]
The lower bound follows from \(6/5-5/3072>19/16\); the upper follows from \(5/4+5/3072<4/3\).

The exact density is
\[
j=|\det_{\mathbb R}\mathsf H|,\qquad
j_0=\det_{\mathbb R}S^{1/2}.
\]
The relative perturbation has the numerical bound
\[
\|S^{-1/2}C_\ell\mathcal A_0\|
\le\frac{25}{18}\frac{|Y|^2}{r^2}
\le\frac{25}{18432}<\frac1{700}.
\tag{18}
\]
There are four real determinant factors. The singular-value bounds and
\((1-\varepsilon)^4\ge1-4\varepsilon\),
\((1+\varepsilon)^4\le(1-4\varepsilon)^{-1}\)
therefore prove
\[
\boxed{\displaystyle
\frac{174}{175}\le\frac j{j_0}\le\frac{175}{174}.}
\tag{19}
\]
In particular the actual density is nonzero with an explicit margin. These statements use the given true-normal chart; they do not assert global injectivity or a numerical global covering theorem.

## Covariant metric

Let
\[
p_h=p_b-C_t^*p_y,\qquad k=S^{-1/2}\eta,
\]
where \(\eta\) is the full coarse orbit covector. The exact ambient covectors obtained from (15) are
\[
\xi_t=p_y,\qquad
\xi_\ell=\mathsf H^{-*}(S^{1/2}k-\mathcal A_0^*p_h),\qquad
\xi_s=p_h-C_\ell^*\xi_\ell.
\tag{20}
\]
This is the actual ungauged metric inversion; it remains valid on the physical invariant subspace. No bounded spin matrix is substituted for the orbital covector.

On (4), (16)–(18) imply
\[
\|C_\ell\|<\frac1{25},\qquad
\|\mathsf H^{-*}\mathcal A_0^*\|<\frac1{25},\qquad
\|\mathsf H^{-*}S^{1/2}-I\|\le\frac1{699}.
\]
Consequently the componentwise errors satisfy
\[
\begin{pmatrix}
|\xi_s-p_h|\\
|\xi_\ell-k|
\end{pmatrix}
\le
\begin{pmatrix}
1/625&1/24\\
1/25&1/699
\end{pmatrix}
\begin{pmatrix}|p_h|\\|k|\end{pmatrix}.
\tag{21}
\]
Every row and column sum of the nonnegative matrix is below \(1/20\), so its operator norm is at most \(1/20\). Since \(\xi_t=p_y\), this proves the explicit principal-metric comparison
\[
\boxed{\displaystyle
\frac9{10}\bigl(|p_h|^2+|p_y|^2+|k|^2\bigr)
\le|\xi_s|^2+|\xi_t|^2+|\xi_\ell|^2
\le\frac98\bigl(|p_h|^2+|p_y|^2+|k|^2\bigr).}
\tag{22}
\]
The sharper constants from the same argument are \(361/400\) and \(441/400\). Equation (22) is a form/principal-metric statement in the actual density measure. It does not remove the connection \(C_t\), or supply the complete scalar correction after half-density conjugation.

## Fast density derivative

At fixed base \(b\), \(\mathcal A_0\) and \(C_\ell\) are linear in \(Y\), and \(S\) is independent of \(Y\). Equations (15)–(16) yield
\[
\|D_Y\mathsf H\|\le\frac{10}{3r}|Y|,\qquad
\|D_Y^2\mathsf H\|\le\frac{10}{3r}.
\]
Differentiating the four-dimensional real determinant and using (17),
\[
|\nabla_Y\log j|
\le4\|\mathsf H^{-1}\|\|D_Y\mathsf H\|
\le\frac{640}{57}\frac{|Y|}{r^2},
\]
\[
\begin{aligned}
\|D_Y^2\log j\|
&\le4\left(\|\mathsf H^{-1}\|\|D_Y^2\mathsf H\|
+\|\mathsf H^{-1}\|^2\|D_Y\mathsf H\|^2\right)\\
&\le\frac{640}{57r^2}
+\frac{102400}{3249}\frac{|Y|^2}{r^4}
<\frac{12}{r^2}.
\end{aligned}
\]
Thus the convenient recorded constants are
\[
\boxed{\displaystyle
|\nabla_Y\log j|\le12|Y|/r^2,\qquad
\|D_Y^2\log j\|\le12/r^2.}
\tag{23}
\]
The canonical \(Y=T_by\) isometry is fixed during these derivatives, so the same bounds hold in the scalar-normal fast coordinate \(y\). They do not quantify the remaining slow derivatives of \(j\) or of the connection.

## Comparison oscillator

For clarity, the numerical frozen comparison is distinct from an actual full Hamiltonian gap. Define
\[
\Omega=\left.\Pi_b(I_9\otimes S^{1/2})\Pi_b\right|_{N_b},\qquad
\mathcal D=\sum_iK_i\otimes\gamma^i,\qquad K_i=-iD_i.
\]
Compression of (7) gives
\[
\frac65r\le\Omega\le\frac54r.
\]
The scalar-center \(\mathcal D_C\) has every singular value equal to \(|d|\). The child perturbation satisfies
\[
\|\mathcal D-\mathcal D_C\|
\le\sum_i\|B_i\|_{\mathrm{op}}
\le\frac3{\sqrt2}\mathfrak b.
\]
On (4), the resulting bounds are
\[
\boxed{\displaystyle
\frac98r\le|\mathcal D|\le\frac43r,\qquad
\frac65r\le\Omega\le\frac54r.}
\tag{24}
\]
The comparison operator from the vacuum reduction is
\[
H_{\mathrm{app}}
=\tfrac12p_Y^2+\tfrac12Y^T\Omega^2Y-\tfrac12\operatorname{tr}_{N_b}\Omega
+V_{F,f}(b)+\tfrac14\operatorname{tr}_f|\mathcal D|.
\tag{25}
\]
It has its normalized Gaussian/fermion vacuum as a unique fast ground line, and its uncut gap is at least \(9r/8\).

For the same explicit cut \(\kappa(Y)=1-\theta(4|Y|-1)\) used in [the SU(2) active complement gap](su2-explicit-active-complement-gap.md), the thirty-two-dimensional Gaussian with density proportional to \(e^{-Y^T\Omega Y}\) has
\[
\Pr(|Y|>1/2)\le2^{16}e^{-3r/20}.
\]
Indeed its exponential moment at exponent \((3r/5)|Y|^2\) is at most \(2^{16}\), by \(\Omega\ge6r/5\). For \(r\ge112\), the tail is at most \(1/256\), since \(3\cdot112/20=24\cdot(7/10)>24\log2\). Normalizing the cut vacuum and using the same angle argument as in the SU(2) note gives
\[
\boxed{\displaystyle
H_{\mathrm{app}}\big|_{\text{cut-vacuum complement}}
\ge\frac{255}{256}\frac98r,\qquad r\ge112.}
\tag{26}
\]
The displayed inequality is a form bound. The fast cutoff is one on \(|Y|\le1/2\), supported in \(|Y|<3/4\), and lies strictly inside the fast boundary \(|Y|=1\).

## Remaining physical input

The local geometric onset for fixed fast width one is \(r\ge32\); the additional onset \(112\) in (26) pays only the comparison-vacuum tail. Equations (11)–(14), (17), (19), (22) and (23) concern actual coordinates, density, metric and the full physical potential. They retain arbitrary noncommuting SU(2) child variables inside \(|B|\le r/32\).

The actual full SU(3) fast-complement gap still requires the child-curvature and fermion corrections to (25), together with the slow connection, the remaining half-density derivatives and the complete physical charge coefficients. A comparison-oscillator gap cannot be substituted for those estimates. Likewise, these local numbers do not specify the number or derivative bounds of a global normalized cover, or the complete incidence and current-source budget. Those inputs remain separate from the numerical binary component proved here.
