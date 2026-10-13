# Complex dilation obstruction

Date: 2026-10-12. Status: new derivation from the accepted scalar-center fast oscillator construction; not independently reviewed. This note excludes a simple absence proof, not positive BFSS eigenvalues.

Batch 034 continuation: after the [collision obstruction](balanced-dilation-collision.md), the [frozen-child obstruction](frozen-child-distortion.md) shows why an undeformed child throughout a relative binary cone also fails to clear the unrestricted real continuum. These two results require a genuinely recursive prescription; they do not rule one out.

Batch 035 continuation: [softened balanced dilation](softened-balanced-dilation.md) gives a global real deformation with gap-dependent normal contraction and a closed sectorial leading oscillator model. Its unbounded Jacobian prevents inferring an actual globally controlled distorted BFSS operator from those facts.

## Result

Write the physical BFSS Hamiltonian as $h=T+V+F$, with $T=-\Delta/2$, $V=V_4\ge0$ homogeneous of degree four, and the Hermitian fermion potential $F=V_F$ homogeneous of degree one. On the common gauge-invariant smooth compactly supported core define the polynomial differential expression

\[
h_\theta=e^{-2i\theta}T+e^{4i\theta}V+e^{i\theta}F,
\qquad \theta\in\mathbb R.
\]

For $N\ge2$, every angle with $\sin(3\theta)\ne0$ has

\[
\inf_{\substack{u\text{ in the physical core}\\\|u\|=1}}
\operatorname{Re}\bigl(e^{i\alpha}\langle u,h_\theta u\rangle\bigr)
=-\infty
\qquad\text{for every }\alpha\in\mathbb R.
\tag{1}
\]

Consequently the closure of the numerical range is $\mathbb C$. In particular, no closed realization containing this core can have its numerical range in a sector or even a half-plane. This is a statement about numerical range, not a claim that the spectrum equals $\mathbb C$.

The same fast vacuum sequence also shows that the expression $h_\theta$ is not a bounded form perturbation on the physical form domain of $h$ whenever $\cos(3\theta)\ne1$. Thus polynomial dependence of the coefficients on the dilation parameter does not supply a holomorphic family on that form domain.

## Supersymmetric expectation cone

Let $P$ be coordinate inversion, $(Pu)(X)=u(-X)$, without changing the fermionic fiber. It preserves the physical core and satisfies

\[
PhP=T+V-F\ge0.
\]

For the real unitary dilation $(D_su)(X)=s^{-D/2}u(X/s)$, $D=9(N^2-1)$, positivity of both signs gives, with $t=\langle T\rangle_u$, $v=\langle V\rangle_u$, $f=\langle F\rangle_u$,

\[
s^{-2}t+s^4v\pm sf\ge0\qquad(s>0).
\]

Dividing by $s$ and minimizing in $s^3$ proves the exact bound

\[
|f|\le2\sqrt{tv}.
\tag{2}
\]

For an arbitrary rotation of the complex form, set

\[
a=\cos(\alpha-2\theta),\qquad
b=\cos(\alpha+4\theta),\qquad
c=\cos(\alpha+\theta).
\]

Then

\[
\operatorname{Re}\bigl(e^{i\alpha}\langle h_\theta\rangle_u\bigr)
=at+bv+cf,
\qquad ab-c^2=-\sin^2(3\theta).
\tag{3}
\]

Thus the coefficient matrix always has negative determinant at a nontrivial angle. Inequality (2) cannot give a positive rotated form. The next construction shows that its dangerous boundary is actually approached by BFSS states, so this is not merely insufficient bookkeeping.

## Saturation in a separated singleton channel

Choose a smooth normalized slow function supported in a compact regular region of distinct scalar centers. Multiply it by the common normalized fast Gaussian and its fermionic ground line, use a smooth fast cutoff, and lift through the exact gauge slice. Then dilate the scalar centers to radius $R$. This is the construction in [singleton-threshold.md](singleton-threshold.md), based on the accepted [fast slice and scalar-center oscillator](../input/openai/threshold-bound-state/sections/04-fast-analysis.tex), especially `fast:neutral-square` and the following ground-energy calculation.

The slow physical scale is $R$ and the transverse physical scale is $R^{-1/2}$. For each real root plane of center separation $r$, the sixteen real transverse oscillator coordinates have bosonic ground energy $8r$, divided equally between kinetic and quadratic potential energy. Its neutral fermionic ground line has energy $-8r$. Consequently the normalized physical core packets $u_R$ have

\[
\begin{aligned}
\langle T\rangle_{u_R}&=\kappa R+o(R),\\
\langle V\rangle_{u_R}&=\kappa R+o(R),\\
\langle F\rangle_{u_R}&=-2\kappa R+o(R),
\end{aligned}
\qquad \kappa>0.
\tag{4}
\]

In an orthogonal normal slice one can take $\kappa=\int |f(b)|^2\,4\sum_{a<b}|b_a-b_b|\,db$, with the normalized slow measure understood. Only positivity and finiteness of this coefficient are needed. The leading kinetic and potential terms follow directly from the Gaussian virial equality. Cubic and quartic fast corrections, slow derivatives, gauge-slice density corrections, and the smooth fast cutoff are lower order than $R$ on compact regular slow support. The charge estimate of the cited construction gives the stronger cancellation

\[
\langle u_R,hu_R\rangle=O(R^{-2}).
\tag{5}
\]

The construction is available without choosing a Spin(9) type at every $N\ge2$; choose a nonzero slow spinor section on a local regular chart and extend by gauge equivariance and the finite Weyl action. No claim of occurrence of every rotation type at these ranks is needed.

## Full numerical range

For fixed $s>0$, apply $D_s$ to either $u_R$ or $Pu_R$. Equations (3) and (4) give

\[
\operatorname{Re}\bigl(e^{i\alpha}\langle D_su_R,h_\theta D_su_R\rangle\bigr)
=\kappa R\bigl(as^{-2}+bs^4-2cs\bigr)+o(R),
\tag{6}
\]

and inversion changes the sign of the last term. Choose the sign to obtain $-2|c|s$.

If $a<0$, sufficiently small fixed $s$ makes the coefficient negative. If $b<0$, sufficiently large fixed $s$ does so. If $a,b>0$, division by $s$ and minimization give

\[
\min_{s>0}\{as^{-3}+bs^3-2|c|\}
=2\sqrt{ab}-2|c|<0,
\]

by (3). If one of $a,b$ is zero and the other is nonnegative, then $|c|>0$ and the same infimum is $-2|c|<0$, approached at a suitable end of the $s$ range; a finite $s$ already makes it negative. This proves (1).

The numerical range on a linear operator core is convex. A proper closed convex subset of $\mathbb C$ lies in a half-plane, whereas (1) excludes every such half-plane. Hence its closure is all of $\mathbb C$.

The same construction also gives a sharp real statement. For real constants $a,b,c$, the physical core form $aT+bV+cF$ is nonnegative if and only if

\[
a\ge0,\qquad b\ge0,\qquad c^2\le ab.
\]

Sufficiency follows from (2) and the arithmetic-geometric mean inequality. Outside this cone, the fixed-squeeze and inversion argument in (6) makes its normalized expectation tend to $-\infty$. Thus this is the actual positivity cone for all constant homogeneous combinations, not merely a sufficient cone. In particular, writing the dilation commutator as $C=2T-4V-F$, the coefficients of $\alpha h+\beta C$ satisfy $ab-c^2=-9\beta^2$: every nontrivial commutator contribution leaves the cone. This classifies the boundary of constant-coefficient virial positivity without excluding a more selective conjugate operator.

## Failure of the physical form domain

On the undilated packet of (4),

\[
\langle u_R,h_\theta u_R\rangle
=2\kappa R e^{i\theta}\bigl(\cos(3\theta)-1\bigr)+o(R).
\tag{7}
\]

When $\cos(3\theta)\ne1$, this diverges in modulus, while (5) and $\|u_R\|=1$ keep the physical form norm bounded. Therefore no finite $C_\theta$ can satisfy

\[
|\langle u,h_\theta u\rangle|
\le C_\theta\bigl(\langle u,hu\rangle+\|u\|^2\bigr)
\]

on the common core. Any holomorphic closed-form construction with the physical form domain fixed would in particular require boundedness there, so the usual direct construction fails. This does not preclude a different operator domain, analytic distortion, or channel-dependent deformation.

## The tempting sixty-degree identity

At the exceptional angle $\theta=\pi/3$ there is an exact algebraic relation

\[
h_{\pi/3}=e^{-2\pi i/3}(T+V-F)
=e^{-2\pi i/3}PhP.
\tag{8}
\]

If a positive-energy eigenvector could be continued as a nonzero $L^2$ eigenvector with the same real eigenvalue all the way to this realization, (8) would be a contradiction: its spectrum lies on $e^{-2\pi i/3}[0,\infty)$. However, a Schwartz eigenfunction need not be an analytic vector for dilation, and even real analyticity of an elliptic eigenfunction does not control its $L^2$ norm on such a rotated contour. Equations (1) and (7) obstruct the simplest analytic-family argument.

A concrete counterexample to an argument based only on the homogeneities and supersymmetric square is the one-dimensional operator

\[
Q=\sigma_1p+\sigma_2x^2,
\qquad Q^2=p^2+x^4+2x\sigma_3.
\tag{9}
\]

It has exactly the same kinetic, quartic, and linear homogeneities and the same identity (8). Both scalar diagonal potentials $x^4\pm2x$ tend to infinity, so the resolvent is compact and its eigenfunctions are Schwartz. Positivity follows from $Q^2$; there is no zero vector because solving $Q\psi=0$ gives components proportional to $e^{\pm x^3/3}$, neither of which is square-integrable on the whole line. Thus (9) has infinitely many positive Schwartz eigenstates. The identity at $\pi/3$ cannot be reached by the asserted constant-eigenvalue $L^2$ continuation for these states. This is a direct check that Schwartz regularity plus a polynomial supersymmetric square is insufficient.

## Consequence for the absence route

The algebraic identity (8) remains a conditional absence mechanism, but the missing premise is a strong contour-continuation theorem for the eigenfunction, not ordinary rapid decay. Uniform complex dilation of all BFSS coordinates also destroys the valley cancellation at the level of the physical form domain and yields the full numerical range (1). An effective deformation would therefore need to treat slow escape coordinates and fast supersymmetric oscillators compatibly, with a separate domain and spectral analysis. No absence theorem follows from this note.

## Balanced deformation in a regular singleton cone

A concrete alternative can be identified in the exact scalar-block spectral slice, after its density normalization. For the physical charge set $h=1$, $m=0$, and $t=z$ in `fast:E-coordinate` and `fast:R-coordinate` of the [accepted slice formula](../input/openai/threshold-bound-state/sections/04-fast-analysis.tex). In a regular all-singleton cone, consider

\[
b\longmapsto\lambda b,\qquad z\longmapsto\lambda^{-1/2}z,
\qquad \lambda=e^{i\theta}.
\tag{10}
\]

The real version is a unitary anisotropic dilation in the flat slice measure. The formulas below concern its formal complexification on a regular conic chart; they do not assert a global BFSS analytic family. Since $w_A(b)=-K_e(b)^{-1}n_A$ has degree $-1$, the exact charge splits into three homogeneous pieces:

\[
Q_v=E_v+A_v+B_v,\qquad
(Q_v)_\theta=\lambda^{1/2}E_v+\lambda^{-1}A_v+\lambda^{-5/2}B_v.
\tag{11}
\]

Here $E_v$ is precisely the fast oscillator charge. The term $A_v$ contains the free slow charge, the $[z,z]$ multiplier, the $w_Azp_z$ term, the gauge-spin term proportional to $w_A$, and the density correction $\nabla_b\log j$. The extra term

\[
B_v=-\sum_{A,r}\theta_f^A(A_e)
\langle\Pi_0[w_A(b),z_r],p_{b_r}\rangle
\tag{12}
\]

is the mixed derivative from eliminating the longitudinal gauge momentum. Its degree is $-5/2$, not $-1$. Thus the exact squared charge has phases

\[
\begin{aligned}
((Q_v)_\theta)^2={}&\lambda E_v^2
+\lambda^{-1/2}\{E_v,A_v\}
+\lambda^{-2}\bigl(A_v^2+\{E_v,B_v\}\bigr)\\
&+\lambda^{-7/2}\{A_v,B_v\}
+\lambda^{-5}B_v^2.
\end{aligned}
\tag{13}
\]

This is an exact coefficient identity in the regular slice, including the omitted-by-naive-scaling gauge term. It agrees with the direct potential scaling: the quadratic fast bosonic potential and the scalar-center Yukawa term both have degree $+1$, the cubic $bz^3$ and fast Yukawa terms have degree $-1/2$, and $z^4$ has degree $-2$.

The constructive gain is that the leading model becomes

\[
H_{\mathrm{lead},\theta}
=e^{-2i\theta}T_b+e^{i\theta}H_{\mathrm f}(b),
\qquad T_b\ge0,\quad H_{\mathrm f}(b)=E_v(b)^2\ge0.
\tag{14}
\]

Both the fast bosonic energy and its cancelling fermionic energy have the same phase. Moreover, $r_{ab}(b)|z_{ab}|^2$ is invariant under (10), in the holomorphic quadratic expression and its natural branch. The Gaussian exponent and the spin ground line are preserved; the Gaussian normalization factor cancels the fast Jacobian in the real unitary pullback. The fast ground bundle therefore remains the zero bundle of the leading fast term.

For the leading quadratic form, rotation by $e^{i\theta/2}$ gives the exact coercive identity

\[
\operatorname{Re}\bigl(e^{i\theta/2}q_{\mathrm{lead},\theta}[u]\bigr)
=\cos(3\theta/2)\bigl(q_b[u]+q_{\mathrm f}[u]\bigr).
\tag{15}
\]

Consequently the leading model, on the intersection of the slow kinetic and nonnegative fiber-form domains, is a closed sectorial form family for $|\theta|<\pi/3$; its sector has angular width $3|\theta|<\pi$. This follows directly from the closedness of the sum of these two nonnegative forms. It is a genuine improvement over (1) for the leading channel operator.

The exact remainder still needs a separate estimate. On a regular valley packet with $|b|\asymp R$, $|z|\asymp R^{-1/2}$, and bounded oscillator moments, (12) has size $O(R^{-3/2}p_b)$, while the other non-slow terms in $A_v$ have size $O(R^{-1})$. These packet estimates do not give uniform form control on arbitrary fast excitations. A full construction must control (13) on a dense closed domain, implement an exterior transition to the undeformed compact region, and reconcile overlapping spectral slices. Near cluster collisions $K_e(b)^{-1}$ is singular and the singleton decomposition fails; nontrivial blocks require their own internal coordinates and compatible deformations. In fact, for $N\ge3$ the fixed center and normal weights of (10) admit no $C^1$ extension across every exterior collision, by the [commuting-curve obstruction](balanced-dilation-collision.md). The deformation must change its prescription there. These are the specific outstanding requirements for turning (10) into a BFSS spectral method. No absence conclusion is supplied by the sectorial leading model.
