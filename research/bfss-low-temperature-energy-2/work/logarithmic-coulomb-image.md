# Logarithmic Coulomb image

A commuting reference with separated nonzero center gaps admits an operator-norm Coulomb chart image of radius
\(cg/\log(2+D/g)\), where \(g\) is its smallest nonzero gap and \(D\) bounds its matrix operator norms. Both the radius and the inverse-map bounds are independent of rank and collision-block multiplicity. Thus one logarithmic loss suffices; a second logarithm is not required by the nonlinear gauge-solving step.

The result also applies to a selected strong-root slice when weak and strong gaps are separated by an empty annulus. It does not handle an arbitrary sharp cutoff through a dense root spectrum or an arbitrary noncommuting reference. The [entry](../ENTRY.md) was read in full, and the Markdown style skill was applied. This develops the positive spectral-spread-dependent alternative left by the [operator slice image obstruction](operator-slice-image-obstruction.md). The argument is elementary and has not undergone independent review.

## Separated center

Let \(C\in(\operatorname{Herm}_0(N))^9\) be commuting, with joint centers \(c_a\in\mathbb R^9\), and suppose

\[
M(C):=\max_I\|C_I\|_{\rm op}\le D.
\tag{1}
\]

First assume every root difference \(k_{ab}=c_a-c_b\) is either zero or satisfies \(|k_{ab}|\ge g>0\). Repeated centers are allowed. Let \(E\) be the real color space between distinct centers, and put

\[
I=\mathcal G_C^*\mathcal G_C|_E,
\qquad
R=I^{-1}P_E\mathcal G_C^*,
\qquad
P=\mathcal G_CR,
\qquad S=\ker R.
\tag{2}
\]

The map \(R:V\to E\) is the inverse gauge map, and \(P\) is the Euclidean orthogonal projection onto \(\mathcal G_CE\). In particular,

\[
R\mathcal G_C|_E=1_E,
\qquad P_S=1-P.
\tag{3}
\]

Use anti-Hermitian gauge generators and the tuple norm \(M(Y)=\max_I\|Y_I\|_{\rm op}\). Define

\[
L=1+\log(2+D/g).
\tag{4}
\]

There are numerical constants \(a,b\ge1\), depending only on the fixed spatial dimension nine, such that

\[
\boxed{
\|RY\|_{\rm op}\le\frac a g M(Y),
\qquad M(PY)\le B M(Y),
\quad B=bL\ge1.}
\tag{5}
\]

The constants do not depend on the number or multiplicity of centers. The next section proves (5) directly.

## Dyadic Fourier bound

Choose a smooth radial function \(\phi\) on \(\mathbb R^9\), equal to one on the unit ball and zero outside the ball of radius two. Put

\[
a_j=2^j g/2,
\qquad \psi(z)=\phi(z/2)-\phi(z),
\]

and choose \(J\) so that \(a_J\ge6D\). The diameter bound \(|k_{ab}|\le6D\) follows from (1). Telescoping gives

\[
\sum_{j=0}^{J-1}\psi(k/a_j)
=\phi(k/a_J)-\phi(k/a_0)
=\begin{cases}1,&g\le|k|\le6D,\\0,&k=0.
\end{cases}
\tag{6}
\]

The number of terms is at most a constant times \(L\). If there are no nonzero roots, \(R=P=0\) and all claims are immediate.

The fixed annular profiles

\[
f_{I J}(z)=\psi(z)\frac{z_Iz_J}{|z|^2},
\qquad
b_I(z)=\psi(z)\frac{z_I}{|z|^2}
\tag{7}
\]

are smooth and compactly supported away from zero. Their Fourier transforms have uniformly bounded \(L^1\) norms. For example, applying \((1-\Delta)^5\) gives
\(|\widehat f(\xi)|\le C(1+|\xi|^2)^{-5}\), which is integrable in dimension nine; the same argument applies to each \(b_I\).

For any such profile \(f\), the Schur multiplier
\(Y_{ab}\mapsto f((c_a-c_b)/a_j)Y_{ab}\)
is the Fourier integral of unitary conjugations

\[
\int_{\mathbb R^9}\widehat f(\xi)
U_{\xi,j}YU_{\xi,j}^*\,d\xi,
\qquad
U_{\xi,j}=\operatorname{diag}
\big(e^{i\xi\cdot c_a/a_j}\big),
\tag{8}
\]

with the Fourier normalization absorbed into \(\widehat f\). Its operator norm is therefore at most \(\|\widehat f\|_1\), independently of rank.

On the actual nonzero roots, the two exact symbols are

\[
\begin{aligned}
\frac{k_Ik_J}{|k|^2}
&=\sum_{j=0}^{J-1}f_{I J}(k/a_j),\\
\frac{k_I}{|k|^2}
&=\sum_{j=0}^{J-1}a_j^{-1}b_I(k/a_j).
\end{aligned}
\tag{9}
\]

Both sums vanish at \(k=0\). The first sum costs \(CJ\le CL\); the second costs
\(C\sum_ja_j^{-1}\le4C/g\).
These are respectively the symbols of the components of \(P\) and \(R\), up to harmless factors of \(i\) from the compact-generator convention. Summing over the nine input components proves (5).

In particular, the logarithm belongs to the order-zero projection, while the order-minus-one inverse gauge map has a geometric scale sum. Bounding both maps by the same worst-scale count would insert an unnecessary second logarithm into the nonlinear argument.

## Nonlinear gauge equation

For \(X=C+Y\), write \(y=M(Y)\). We seek \(w\in E\) and \(Z\in S\) such that

\[
\operatorname{Ad}(e^w)(C+Y)=C+Z.
\tag{10}
\]

Define the exact remainder

\[
N(w,Y)=
(e^{\operatorname{ad}w}-1-\operatorname{ad}w)C
+(e^{\operatorname{ad}w}-1)Y.
\tag{11}
\]

Then \(Z=Y+\mathcal G_Cw+N(w,Y)\), and the slice equation \(RZ=0\) is equivalent to

\[
w=-R\big[Y+N(w,Y)\big].
\tag{12}
\]

Use the anisotropic norm on \(E\)

\[
\|w\|_*=
\max\left\{\frac ga\|w\|_{\rm op},
\frac1B M(\mathcal G_Cw)\right\}.
\tag{13}
\]

Equation (5) says exactly \(\|RT\|_*\le M(T)\). This treats the inverse gauge coordinate and its orbit displacement at their different scales.

For compact generators, unitary conjugation is an isometry in \(M\), and

\[
\|e^{t\operatorname{ad}w}-1\|_{M\to M}
\le2t\|w\|_{\rm op}.
\tag{14}
\]

Consequently, on \(\|w\|_*\le2y\),

\[
\begin{aligned}
M(N(w,Y))
&\le\|w\|_{\rm op}
\big[M(\mathcal G_Cw)+2y\big]\\
&\le\frac{4a(B+1)y^2}{g}.
\end{aligned}
\tag{15}
\]

The same ball has the Lipschitz estimate

\[
\boxed{
M(N(w,Y)-N(v,Y))
\le\frac{a(4B+2)y}{g}\|w-v\|_*.}
\tag{16}
\]

For completeness, express the reference remainder as
\(\int_0^1(e^{t\operatorname{ad}w}-1)\mathcal G_Cw\,dt\).
In its difference, the change of the exponential contributes at most
\(2aBy\|w-v\|_*/g\), and the change of \(\mathcal G_Cw\) contributes the same amount. The \(Y\) term contributes at most \(2ay\|w-v\|_*/g\). These estimates use
\(\|\operatorname{Ad}(e^{tw})-\operatorname{Ad}(e^{tv})\|_{M\to M}
\le2t\|w-v\|_{\rm op}\), which follows by Duhamel's formula for the two unitary exponentials.

Assume

\[
\boxed{y\le y_0:=\frac{g}{64a(B+1)}.}
\tag{17}
\]

Then (15) is at most \(y/16\), so the right side of (12) maps the ball \(\|w\|_*\le2y\) into itself. Equation (16) and \(\|RT\|_*\le M(T)\) make it a contraction with factor at most \(1/16\). Iteration from zero converges to a unique fixed point in this ball.

The limit satisfies

\[
\boxed{
\|w\|_{\rm op}\le\frac{2ay}{g}\le\frac1{64},
\qquad
M(Z)\le(2B+17/16)y\le\frac g{32},
\qquad RZ=0.}
\tag{18}
\]

In the second estimate, use \(a\ge1\). Thus
\(C+Y=\operatorname{Ad}(e^{-w})(C+Z)\)
lies in the injective product chart with group radius \(1/32\) and slice width \(g/20\), as established in [spectral inertia partial chart](spectral-inertia-partial-chart.md).

We have therefore proved the ordinary image inclusion

\[
\boxed{
\{C+Y:M(Y)<c g/L\}
\subset
\{\operatorname{Ad}(e^w)(C+Z):
 w\in E,\ \|w\|_{\rm op}<1/32,
 Z\in S,\ M(Z)<g/20\},}
\tag{19}
\]

for a dimension-only \(c>0\). Gauge saturation is not needed for this inclusion.

## Inverse-map estimate

For any two inputs in the common ball \(M(Y),M(Y')\le y_0\), the fixed points also obey

\[
\boxed{
\begin{aligned}
\|w(Y)-w(Y')\|_{\rm op}
&\le\frac{16a}{15g}M(Y-Y'),\\
M(Z(Y)-Z(Y'))
&\le\frac{16(B+1)}{15}M(Y-Y').
\end{aligned}}
\tag{20}
\]

To see this, write \(H_Y(w)=Y+N(w,Y)\). At fixed \(w\), its input difference is \(\operatorname{Ad}(e^w)(Y-Y')\), which has norm \(M(Y-Y')\). The dependence on \(w\) has contraction bound \(1/16\). Equation (12) therefore gives
\(\|w(Y)-w(Y')\|_*\le(16/15)M(Y-Y')\), and
\(M(H_Y(w(Y))-H_{Y'}(w(Y')))\le(16/15)M(Y-Y')\).
Finally \(Z=(1-P)H_Y(w)\), and \(\|1-P\|_{M\to M}\le1+B\).

The gauge coordinate is uniformly Lipschitz at scale \(g^{-1}\). The slice coordinate has the single logarithmic loss expected from its linearization \(P_S\).

## Selected root extension

The same proof applies when the reference has nonzero weak roots, provided there is an empty annulus:

\[
|k_{ab}|\le g/2\quad\text{for every omitted root},
\qquad
|k_{ab}|\ge g\quad\text{for every selected root}.
\tag{21}
\]

Use the selected space \(E\), and define \(R\), \(P\), and \(S\) by (2). For weak roots, both terms on the right of the telescoping expression in (6) equal one, so the dyadic sum is exactly zero. For strong roots it is exactly one. Thus (9) still equals the intended selected inverse and projection on every actual root.

All subsequent steps use only \(R\mathcal G_C|_E=1\), the operator-norm bounds (5), and the Lie group exponential. No closure of \(E\) or its complement is needed. The result therefore supplies the same image radius and inverse bounds for this non-subgroup partial slice.

An arbitrary sharp threshold does not satisfy (21). If omitted root lengths approach \(g\) from below, the smooth dyadic symbols need not vanish on them. Replacing the sharp projection by that smooth multiplier would change the exact constraint and cannot be inserted into the proof without further work.

## Covering consequence and remaining operator task

The image loss is compatible with a thin residual cover. If a Hilbert–Schmidt residual ball has radius \(\sqrt N\,r_{\rm res}\), applying the [operator-norm entropy bound](hs-to-operator-cover.md) at mesh \(cg/L\) costs at most

\[
C\frac{N^2r_{\rm res}^2L^2}{g^2}
+C N\log(1+DL/g)+C
\tag{22}
\]

in the logarithm of the number of centers, whenever the references and their neighborhoods satisfy the present hypotheses. The corresponding outer [invariant IMS budget](operator-tube-ims-partition.md) has size at most \(CN^2L^2/g^2\). A polynomial smallness in \(r_{\rm res}/g\) can absorb these logarithmic factors.

These consequences are conditional on suitable separated or annular-gap references. The general operator-norm cover can select noncommuting references, and the present theorem does not turn those references into commuting ones. Nor does it prove that a dense cloud admits a selected-root split satisfying (21).

The exact partial-chart density and complete fermionic and auxiliary charge treatment remain those of [partial root Coulomb slice](partial-root-coulomb-slice.md). Equation (19) supplies an image estimate in the present setting. It does not by itself bound the orbit-averaged chart normalization ratio \(\mathcal B/\mathcal A\), and it does not compare the unchanged interacting slice potential with frozen oscillators. Those remain separate requirements for the physical heat theorem.
