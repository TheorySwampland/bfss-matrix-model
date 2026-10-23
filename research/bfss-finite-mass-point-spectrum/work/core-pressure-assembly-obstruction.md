# Complete pressure assembly obstruction and hard-direction coverage

Batch 81 continuation: the [conditional nonlinear component heat](core-spatial-component-heat-transfer.md) supplies an actual source comparison outside the window construction below, with its endpoint fiber and complete remaining heat retained. The [negative well in the capped scalar reference](core-scalar-balance-well.md) also identifies a structural loss after scalarization, beyond the particular certificate obstructions here. It is not a negative-energy statement about the true BFSS Hamiltonian.

## Result

The ball-wave source criterion from [the actual endpoint transfer](core-pressure-wave-source-transfer.md) cannot be closed by improving only its frozen pressure input. Even inserting the exact full-Fock pressure of the weakened oscillator leaves its displayed local upper-bound certificate positive at every set of parameters permitted by the propagation criterion. This conclusion retains the original quartic remainder and allows arbitrary center radius, heat time and stiffness weakening.

The exact Gaussian affine-shift gain does not repair that certificate on the scalar region $U\le4\sqrt2|y|$. The same conclusion holds for a direct replacement of the balls by the full matched Mehler ellipsoids, using their circumradius in the complete nonlinear error. A clipped native domain may have a smaller actual displacement radius; that distinct geometric possibility is not excluded by this calculation.

The broad-hard-axis alternative has a separate actual observation cost. A fixed ellipsoidal translation family with an extensive set of broad axes has exponentially small coverage when both input and allowed centers stay in bounded native radii. A proved volume estimate below quantifies that loss. These results identify changes needed in the local Hamiltonian comparison or in the source geometry; they are not lower bounds on the true heat and do not prove physical spectral exclusion.

This is a batch-80 internal derivation, pending independent review. The accepted interfaces are the actual [wave source transfer](core-pressure-wave-source-transfer.md), [anisotropic Mehler comparison](core-anisotropic-pressure-window.md), and [sharp universal pressure theorem](core-sharp-universal-pressure-deficit.md). The new arguments optimize the complete stated certificates and calculate the genuine ellipsoidal coverage. No unchanged proof or numerical certificate is rerun.

## Exact pressure in the ball certificate

Write

$$
d=N^2-1,\quad n=9d,\quad a_N=\frac d{N^2}\ge\frac34,
\quad h=d^{-1},\quad\beta=td,\quad x=|y|.
\tag{1}
$$

Let the center cap be $\tau(y)\le M_1/\sqrt N$ and the displacement cap be $\tau(z)\le C_{\rm disp}/\sqrt N$, with

$$
C_{\rm disp}\ge M_1\ge x.
\tag{2}
$$

This includes the actual family in the endpoint-transfer note: $M_1=M_0+12r$ and $C_{\rm disp}=2M_0+12r$. The last inequality in (2) follows from $x^2=\operatorname{Tr}\sum_i y_i^2\le N\tau(y)^2$.

Use a genuine outer ball of radius $\eta$, an inner ball of radius $r<\eta$, and $0<\varepsilon<1$. Define the exact weakened pressure

$$
\mathcal P_{c,\varepsilon}(y)
=\frac12\operatorname{Tr}\log\cosh(c|A_y|)
-\operatorname{Tr}\log\cosh
 \left(c\sqrt{1-\varepsilon}\sqrt{M_y}\right),
\quad c=t\sqrt{d/N}.
\tag{3}
$$

The actual local heat certificate, before estimating this pressure, is

$$
\begin{aligned}
\frac1d\log Z_{td}(y)\le\mathcal R
:={}&s-\log2+\frac{\mathcal P_{c,\varepsilon}(y)}d
+\frac{2a_NtC_{\rm disp}^2\eta^2}{\varepsilon}
+8\sqrt2t\eta,\\
&s=\frac{\eta^2}{t}.
\end{aligned}
\tag{4}
$$

The factor $a_N$ retains the exact finite-rank quartic coefficient; replacing it by one is the earlier valid, slightly larger certificate. There is no separate stiffness debit in (4), since the weakened pressure is kept exactly.

The trace identity $\operatorname{Tr}M_y=16N x^2$ and Cauchy–Schwarz on all $9d$ bosonic directions imply

$$
\delta\operatorname{Tr}\sqrt{M_y}\le12x,
\qquad \delta=(Nd)^{-1/2}.
\tag{5}
$$

The fermion term in (3) is nonnegative, and $\log\cosh q\le q$ for $q\ge0$. Consequently the exact possible pressure gain is bounded by

$$
-\frac{\mathcal P_{c,\varepsilon}(y)}d
\le12t\sqrt{1-\varepsilon}\,x.
\tag{6}
$$

This is an upper bound on the gain, not a claimed lower bound. In particular, no sharper lower estimate on the frozen pressure deficit can evade it.

Discard only the nonnegative last term of (4), use (2), and minimize the resulting quadratic polynomial in $x\ge0$. This gives

$$
\begin{aligned}
\mathcal R
&\ge s-\log2+t\left[
\frac{2a_N\eta^2x^2}{\varepsilon}
-12\sqrt{1-\varepsilon}\,x\right]\\
&\ge s-\log2-
\frac{18\varepsilon(1-\varepsilon)}{a_Ns}
\ge\boxed{s-\log2-\frac9{2a_Ns}}.
\end{aligned}
\tag{7}
$$

Put $\alpha=r/\eta$. The endpoint propagation condition requires

$$
s>\frac{9\log(1/\alpha)}{(1-\alpha)^2}>9,
\qquad 0<\alpha<1.
\tag{8}
$$

The last inequality follows from $-\log\alpha\ge1-\alpha$. Equations (7)–(8) therefore show

$$
\boxed{\mathcal R>9-\log2-\frac23>0.}
\tag{9}
$$

Thus this complete ball certificate cannot even certify a negative local rate at a time compatible with its propagation requirement. Its heat/overlap requirement, which asks for a still more negative local rate, certainly fails. The conclusion holds before paying the full-Clifford variation term, covering loss, or any auxiliary heat factor.

## The sharp cap deficit is much smaller

One may also inspect the published sharp cap bound directly. Its guaranteed gain satisfies

$$
G_{\rm cap}=4t^4f_0(6tM_1)U(y)
\le\frac{tU(y)}{54M_1^3}
\le\frac{tx}{54}.
\tag{10}
$$

Here $f_0(q)\le q^{-3}$, and the actual adjoint cap gives $U(y)\le a_NM_1^2x^2\le M_1^3x$. At $M_1=0$, the tuple and the gain are zero and the limiting statement is used.

With the accepted stiffness estimate $12\varepsilon x$, the complete certificate containing this guaranteed gain obeys

$$
\begin{aligned}
\mathcal R_{\rm cap}
&\ge s-\log2+t\left[
12\varepsilon x+
\frac{2a_Nx^2\eta^2}{\varepsilon}-\frac x{54}\right]\\
&\ge\boxed{s-\log2-
\frac1{102036672\,a_Ns}}.
\end{aligned}
\tag{11}
$$

For the second line, first minimize the quadratic polynomial in $x$. A negative minimum is possible only for $\varepsilon<1/648$. The remaining maximum of $\varepsilon(1/54-12\varepsilon)^2$ occurs at $\varepsilon=1/1944$. This exact calculation confirms that optimizing the sharp cap coefficient cannot approach the required wave rate. Equation (7) is stronger in scope because it allows the exact weakened pressure itself.

## Retaining the complete affine shift

For any positive diagonal Gaussian majorant in the oscillator eigenbasis, the one-mode shift factor has exponent $-\gamma p(y_j/2)^2/(\gamma+p)$, where $p=(\omega/h)\tanh(\beta h\omega)$. Since

$$
0\le\frac{\gamma p}{\gamma+p}\le p\le\beta\omega^2,
\qquad
\langle y,M_y y\rangle=\frac{8N}{d}U(y),
\tag{12}
$$

the possible affine gain in the rank-normalized exponent is at most

$$
0\le S\le2t(1-\varepsilon)U(y).
\tag{13}
$$

This includes both the original isotropic Gaussian and the exact frequency-matched weight. It preserves the original affine center; no recentering that changes the native displacement domain is used.

On the scalar region $U(y)\le c_0x$, equations (6) and (13) give

$$
-\frac{\mathcal P_{c,\varepsilon}}d+S
\le(12+2c_0)t\sqrt{1-\varepsilon}\,x.
\tag{14}
$$

The same minimization as in (7) now proves

$$
\boxed{
\mathcal R-S\ge
s-\log2-\frac{(12+2c_0)^2}{32a_Ns}.}
\tag{15}
$$

In particular, on $U\le4\sqrt2x$, this is strictly positive whenever (8) holds. Indeed $a_N\ge3/4$, $s>9$, and $(12+8\sqrt2)^2<544$ make its right side larger than $6-\log2$.

The region $U\le4\sqrt2x$ is the scalar allowed region associated with the full-Clifford bound $2\Phi(y)\ge-8\sqrt2x$. It is not asserted that an arbitrary native form vector is pointwise supported there. The conclusion is a certificate obstruction on that explicitly specified region, including the possible complete affine gain.

## Anisotropic ellipsoid with its full radius paid

The exact mode-dependent Gaussian weight does not repair this certificate when its full outer ellipsoid radius is used in the nonlinear remainder. This statement is narrower than a no-go theorem for clipped native domains: a shared boundary can give a smaller actual displacement radius, and that improved geometry is not replaced by the full ellipsoid radius below.

Fix a center with $x=|y|$ and suppose

$$
\tau(y)\le M_1/\sqrt N,\qquad
C\ge M_1,\qquad
U(y)\le c_0 x,\qquad 0\le c_0\le6.
\tag{16}
$$

The relevant scalar branch $c_0=4\sqrt2$ is included. The center cap gives $x\le M_1\le C$. Use the full anisotropic ellipsoid from the preceding note,

$$
\mathcal E=\{z:\langle z,C_\beta z\rangle<dL\},
\quad
C_\beta=\frac d tG,\quad
G=g(\Theta),\quad
g(\theta)=\frac{2\theta}{\sinh2\theta},
\quad
\Theta=t\sqrt{d/N}\sqrt{1-\varepsilon}\sqrt{M_y}.
\tag{17}
$$

Let $R$ be the full circumradius of this ellipsoid, $g_{\min}$ the least eigenvalue of $G$, and use the homothetic inner observation $\alpha\mathcal E$, $0<\alpha<1$. Define

$$
s=\frac{R^2}{t},\qquad z_0=tC,\qquad
a_N=\frac d{N^2}\ge\frac34.
\tag{18}
$$

Then $R^2=tL/g_{\min}$, so $L=s g_{\min}$. The center cap implies $\|\Theta\|\le6tM_1\le6z_0$. As $g$ is decreasing,

$$
L\ge s g(6z_0).
\tag{19}
$$

The homogeneous volume ratio is $\alpha^{-9d}$. If $r_{\mathrm{in}}$ is the inradius of $\mathcal E$, its exact Euclidean buffer is $(1-\alpha)r_{\mathrm{in}}\le(1-\alpha)R$. Consequently the sufficient wave condition already requires

$$
s>\frac{9\log(1/\alpha)}{(1-\alpha)^2}>18.
\tag{20}
$$

The last inequality follows from $\log(1/\alpha)\ge2(1-\alpha)/(1+\alpha)$. Differentiation proves this scalar inequality directly, with equality only at $\alpha=1$.

The affine term has a useful exact upper bound. Since

$$
G\tanh^2\Theta=\Theta^2 f(\Theta),
\qquad
f(\theta)=\frac{\tanh\theta\,\operatorname{sech}^2\theta}{\theta}
\le1,\qquad f(0)=1,
\tag{21}
$$

and $\langle y,M_y y\rangle=8NU(y)/d$, its retained gain obeys

$$
S_{\mathrm{aff}}
=\frac{\langle y,G\tanh^2\Theta\,y\rangle}{4t}
\le2t(1-\varepsilon)U(y).
\tag{22}
$$

Thus it can contribute at most the retained fraction of the center quartic energy. This bound retains every actual color and spatial direction.

Charge the nonlinear remainder using $|z|\le R$ and $\tau(z)\le C/\sqrt N$. Its quartic term is exactly bounded by $2a_N C^2R^2/\varepsilon$ in the chosen certificate. Combine this retained term with the unweakened pressure bound $-\mathcal P_c/d\le12tx$, stiffness loss $12t\varepsilon x$, and (22). With $k=12+2c_0\le24$, the complete numerical right side $F$ of the anisotropic local trace certificate satisfies

$$
F\ge
s g(6z_0)-\log2+
\frac{2a_Ns z_0^2}{\varepsilon}
-kz_0(1-\varepsilon).
\tag{23}
$$

The full-Clifford variation $8\sqrt2tR$ is nonnegative and has only been dropped in this lower bound on the certificate. Equation (23) does not lower-bound the actual heat trace.

In fact the right side of (23) is greater than one whenever (20) holds. Write

$$
Q=\frac{2a_Ns z_0^2}{\varepsilon}
-kz_0(1-\varepsilon).
\tag{24}
$$

If $0\le z_0\le1/3$, completing the square in $z_0$ and using $\max_{0\le\varepsilon\le1}\varepsilon(1-\varepsilon)^2=4/27$ gives

$$
Q\ge-\frac{k^2}{54a_Ns}\ge-\frac{64}{81}.
\tag{25}
$$

Also $g(6z_0)\ge g(2)=4/\sinh4>1/7$. Therefore

$$
F>
\frac{18}{7}-\log2-\frac{64}{81}>1.
\tag{26}
$$

The elementary bounds $\sinh4<28$ and $\log2<3/4$ suffice for the last strict inequality. They follow, for example, from the exponential power series.

If $z_0\ge1/3$, replacing $a_Ns$ by $27/2$ and $k$ by $24$ weakens $Q$ to $27z_0^2/\varepsilon-24z_0(1-\varepsilon)$. For each $\varepsilon\in(0,1)$ this is increasing for $z_0\ge1/3$, since its derivative is at least $18/\varepsilon-24+24\varepsilon>0$. Hence

$$
Q\ge\frac3{\varepsilon}-8+8\varepsilon
\ge4\sqrt6-8,
\qquad
F>4\sqrt6-8-\log2>1.
\tag{27}
$$

Here the positive term $s g(6z_0)$ was discarded. Again $\log2<3/4$ and $6>(39/16)^2$ give the stated strict bound.

Thus the pressure-matched ellipsoid, exact affine shift, actual quartic error at its full circumradius and homogeneous wave buffer cannot meet the negative-heat condition on (16). The obstruction uses the exact pressure upper envelope, not the smaller proved deficit, and includes every frequency and every null direction. It therefore cannot be removed merely by a sharper universal deficit coefficient.

A domain clipped by a shared native boundary is outside the last conclusion if its actual displacement radius is appreciably smaller than $R$. Such clipping might preserve a long wave buffer while reducing nonlinear excursions. To exploit that possibility one must establish the corresponding actual center coverage and overlap weights; the previous isotropic sphere argument does not provide them for moving anisotropic ellipsoids. The calculation above also does not address nonhomothetic inner observations, a better source-specific propagation remainder, or additional negative heat factors from already controlled ordinary components.

## Hard-direction coverage of a clipped ellipsoid

Clipping broad oscillator directions by a shared native boundary can reduce their actual nonlinear excursion. Such a clipping does not automatically supply a normalized translation observation. The following estimate records a concrete loss for a fixed ellipsoid and bounded allowed centers.

Let

$$
E=T B_1\subset\mathbb R^n,
\qquad T>0,
\qquad g_E(x)=\frac1{|E|}\int_Y\mathbf1_E(x-y)\,dy.
\tag{28}
$$

Suppose $|x|\le R_0$, $Y\subset B_{R_1}$, and at least an even number $k=2m$ of the semiaxes of $E$ are at least $R_{\rm hard}>0$. Then

$$
\boxed{
 g_E(x)\le\min\left\{1,
 \left[\frac{e n(R_0+R_1)^2}{kR_{\rm hard}^2}\right]^{k/2}\right\}.}
\tag{29}
$$

To prove this, write a uniform point of $E$ as $T\omega$, with $\omega$ uniform in $B_1$. If $x-T\omega\in Y$, then $|T\omega|\le R_0+R_1$. On the selected $k$ coordinate directions this implies $|P_k\omega|\le(R_0+R_1)/R_{\rm hard}$. Slicing the unit ball therefore gives

$$
\mathbb P\{|P_k\omega|\le b\}
\le\frac{|B_k||B_{n-k}|}{|B_n|}b^k
=\frac{\Gamma(n/2+1)}{m!\,\Gamma(n/2-m+1)}b^{2m}
\le\left(\frac{en}{k}\right)^{k/2}b^k.
\tag{30}
$$

For the last inequality, the gamma ratio is the finite product $\prod_{j=0}^{m-1}(n/2-j)\le(n/2)^m$, while $m!\ge(m/e)^m$. Thus no asymptotic volume formula is required. If the number of broad axes is odd, discard one of them before applying the result.

For the frequency-matched Mehler ellipsoid

$$
E=\{z:\langle z,g(\Theta)z\rangle<tL\},
\qquad g(q)=\frac{2q}{\sinh(2q)},
\tag{31}
$$

every mode with $\theta_j\ge T_0>0$ has semiaxis at least $\sqrt{tL/g(T_0)}$. If there are at least $k$ such directions, (29) becomes

$$
\boxed{
 g_E(x)\le\min\left\{1,
 \left[\frac{e n(R_0+R_1)^2g(T_0)}{ktL}\right]^{k/2}\right\}.}
\tag{32}
$$

Thus, if $k/n$ stays positive and the bracket is below one, the actual coverage is exponentially small in $n$. The broad-hard-direction limit responsible for a small effective soft count is therefore not free at the source interface. When the centers remain bounded, it can destroy the norm observation itself.

The exact analysis map with these raw translation windows has Gram $g_E$. Normalizing it to an isometry requires the actual factor $g_E(x)^{-1/2}$ on its positive support. Neither the heat comparison nor the propagation error can simply retain the constants of the unnormalized family after that replacement. If a smooth family is used instead, the normalization and derivative terms are the exact ones already retained in the anisotropic-window note. Equation (32) concerns fixed axes and a fixed translation measure; it is not asserted for an unproved adaptive family with a different label measure.

## Moving orientation and volume normalization

A weaker volume bound also applies when the axes rotate or change with the center. Let $E_y=\{z:\langle z,G_yz\rangle<tL\}$, with $G_y>0$, and use the actual raw family

$$
g(x)=\int_Y\frac{\mathbf1_{E_y}(x-y)}{|E_y|}\,dy,
\qquad
\boxed{g(x)\le
\left(\frac{R_1}{\sqrt{tL}}\right)^n
\sup_{y\in Y}\det(G_y)^{1/2}}
\quad\text{if }Y\subset B_{R_1}.
\tag{33}
$$

This follows simply from $g(x)\le |Y|\sup_y|E_y|^{-1}$ and the exact ellipsoid volume. It is a bound on the actual analysis Gram; no assumption that individually normalized moving windows form a norm frame is made.

For a family with common frequency spectrum, let $G=g(\Theta)$ be that spectrum. A constant rescaling intended to restore a fixed capture fraction must pay at least the positive part of $\log(|E|/|Y|)$, up to the prescribed fixed capture constant. The determinant-dependent term in this cost is $-\frac12\operatorname{Tr}\log G$. Its combination with the exact weakened pressure is

$$
\boxed{
\mathcal P_{c,\varepsilon}
-\frac12\operatorname{Tr}\log g(\Theta)
=\frac12\operatorname{Tr}\log\cosh(c|A_y|)
+\frac12\operatorname{Tr}\log\left(\frac{\tanh\Theta}{\Theta}\right).
}
\tag{34}
$$

The ratio on a zero mode is one. The identity uses $\sinh(2\Theta)=2\sinh\Theta\cosh\Theta$ and is exact mode by mode. Thus the bosonic linear zero-point suppression disappears from this part of the normalized certificate. At fixed finite rank, fixed nonzero center, fixed positive $L$ and fixed stiffness, its large-time behavior is

$$
\mathcal P_{c,\varepsilon}
-\frac12\operatorname{Tr}\log g(\Theta)
=\frac c2\operatorname{Tr}|A_y|
-\frac{\operatorname{rank}M_y}{2}\log t+O(1).
\tag{35}
$$

The remaining bounded-center volume factor contributes only a term of order $n\log t$ in this fixed-rank limit. In this particular common-spectrum scaling, paying for the lost center coverage therefore cancels the proposed large-time pressure advantage. This is not a theorem about every adaptive normalized family, a simultaneous rank/time limit, or a source-specific weighted observation that avoids the raw translation family.

## Direction

The old scalar-cap pressure formula, even strengthened to exact frozen pressure, has exhausted its use in the stated ball-wave assembly. Retaining its affine shift does not change that conclusion on the displayed scalar allowed region. Broadening hard axes must also pay actual center coverage, and the direct ellipsoidal replacement retains a nonlinear cost.

The remaining mechanisms must alter one of these interfaces: preserve more of the nonlinear potential in the local Hamiltonian, control the time-dependent fermion evolution and its rotation cost, exploit a genuinely captured native geometry with a smaller displacement budget, or construct an adaptive observation with its normalization proved. None of these possibilities is declared impossible by this note. The original increasing-rank finite-mass point-spectrum question remains unresolved.

The exact entry was reread in full. No forum, partner material, other research unit or AGENTS2.md was used. The new optimization and coverage bounds are analytic, and all new conclusions await independent review.
