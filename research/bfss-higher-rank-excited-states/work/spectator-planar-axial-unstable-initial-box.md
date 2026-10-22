# Spectator planar axial unstable initial box

Date: 2026-10-22. Batch: 078. Status: an explicit rigorous initial enclosure for the actual positive axial unstable branch, uniform over the accepted physical coefficient box. The unit [ENTRY](../ENTRY.md) was read fully. Inputs are the accepted coefficient intervals and the exact invariant axial system in [the nonlinear side-return note](spectator-planar-side-return.md). The [strong-exit gluing theorem](spectator-planar-strong-exit-gluing.md) identifies why this actual branch is the relevant limiting outgoing trajectory. No old trajectory, certificate, spectrum, or numerical integration is rerun. The new arithmetic below only evaluates the displayed exact inequalities and initial enclosure.

At \(r_0=10^{-2}\), the actual branch has the explicit enclosure

$$
\boxed{
\begin{aligned}
f_0:=\frac{a_0}{h r_0}&\in[3.000019,\ 3.000021],\\
a_0&\in[0.01678939578115360,\ 0.01678940697408673],\\
b_0&\in[0.55955903532550093,\ 0.55955903566378846].
\end{aligned}}
\tag{1}
$$

The endpoints in (1) are rounded outward. An exact zero-energy initializer should use the correlated formula (13) below, with \(f_0\) in its stated interval; the entire rectangular \((a_0,b_0)\) enclosure is not asserted to lie on the energy surface. This note supplies initial data for a new validated flight and does not certify any later flight or return parameter.

## Exact shape equation

Use the actual invariant axial equations

$$
\ddot x=-\kappa x^3+\beta xz^2,\qquad
\ddot z=\alpha z^3-\beta x^2z,
\qquad \alpha=3\mu^2,\quad \beta=18\mu^2=6\alpha.
\tag{2}
$$

On \(z>0\), define

$$
r=\frac{x}{z},\qquad a=\frac{\dot x}{z^2},\qquad
b=\frac{\dot z}{z^2},\qquad \frac{ds}{dt}=z,
\qquad h=\sqrt{\frac\alpha2}=\mu\sqrt{\frac32}.
$$

Here \(a,b\) are scalar velocity ratios; they are unrelated to the spin-one and perpendicular coordinate labels of the full Hamiltonian. Direct differentiation gives the exact system

$$
\begin{aligned}
r_s&=a-rb,\\
a_s&=r(\beta-\kappa r^2)-2ab,\\
b_s&=\alpha-\beta r^2-2b^2.
\end{aligned}
\tag{3}
$$

The normalized zero-energy equation is

$$
\mathcal E:=a^2-b^2+\frac\kappa2r^4-\beta r^2+\frac\alpha2=0.
\tag{4}
$$

Indeed \(\mathcal E_s=-4b\mathcal E\). At the planar equilibrium \(P_+=(0,0,h)\), the three eigenvalues are \(2h,-5h,-4h\), and the positive unstable tangent satisfies \(a=3hr\). The actual local unstable branch converges to \(P_+\) as \(s\to-\infty\); equation (4) therefore vanishes identically on that branch. Otherwise its nonzero solution would grow like \(e^{-4hs}\) backward and could not approach zero. The branch is thus the actual zero-energy branch, not a trajectory initialized only on its linear tangent.

Set

$$
k=\frac\kappa\alpha,\qquad
f=\frac{a}{hr},\qquad B=\frac bh,
\qquad \vartheta=hs.
$$

On the positive \(b\) root of (4), equations (3) become

$$
\boxed{
\begin{aligned}
B(r,f,k)&=\sqrt{1+(f^2-12)r^2+kr^4},\\
r_\vartheta&=r(f-B),\\
f_\vartheta&=12-f^2-fB-2kr^2.
\end{aligned}}
\tag{5}
$$

All square roots below have a positive argument. No term of the nonlinear shape equation is truncated.

## Parameter enclosure and tangent coefficient

The accepted physical coefficient box is

$$
\begin{aligned}
\mu&\in[0.4569465810434636,\ 0.4569465810454636],\\
\kappa&\in[0.7266024339374262,\ 0.7266024339394262].
\end{aligned}
\tag{6}
$$

Every finite decimal here denotes an exact rational endpoint. Direct rational cross multiplication in (6) gives

$$
\frac{23}{20}<k<\frac{117}{100},\qquad
\text{that is,}\qquad 1.15<k<1.17.
\tag{7}
$$

The exact symmetry \((r,a,b)\mapsto(-r,-a,b)\) preserves (3) and the one-dimensional unstable manifold. Its smooth local graph therefore has \(a(r)\) odd and \(b(r)\) even. Consequently

$$
f(r)=3+c_2r^2+O(r^4).
$$

Substitute this expression and \(B=1-\frac32r^2+O(r^4)\) into the exact invariance equation (5). Its left side is \(4c_2r^2+O(r^4)\), while its right side is \((\frac92-7c_2-2k)r^2+O(r^4)\). Hence

$$
\boxed{
c_2=\frac{\frac92-2k}{11}
\in\left[\frac{54}{275},\frac15\right]
\subset(0.19,0.21).
}
\tag{8}
$$

Equation (8) is used only to place the actual branch strictly inside the barriers sufficiently near zero. No unbounded Taylor remainder is used to transport the enclosure to \(r_0\).

## Nonlinear barrier

Consider

$$
\mathcal C=\left\{0<r\le\frac1{100},\quad
3+\frac{19}{100}r^2\le f\le3+\frac{21}{100}r^2\right\}.
\tag{9}
$$

Put \(t=r^2\), so \(0<t\le10^{-4}\). At a boundary \(f=3+ct\), where \(c=0.19\) or \(0.21\),

$$
B^2=1-3t+(6c+k)t^2+c^2t^3.
$$

For every intermediate \(c\in[0.19,0.21]\), (7) gives

$$
0.9998\le B\le1.
\tag{10}
$$

For the lower bound, \(B^2\ge1-3\cdot10^{-4}=0.9997>(0.9998)^2\). For the upper bound, the coefficient of \(t\) in \(B^2-1\) is at most \(-3+2.43\cdot10^{-4}+0.0441\cdot10^{-8}<0\).

The exact derivative relative to either curved boundary is

$$
\begin{aligned}
D_c&:=\frac{d}{d\vartheta}(f-3-cr^2),\\
\frac{D_c}{t}
&=\frac{3[3-(6c+k)t-c^2t^2]}{1+B}
-12c-2k+cB-3c^2t.
\end{aligned}
\tag{11}
$$

The division in (11) uses the exact identity
\((1-B)/t=[3-(6c+k)t-c^2t^2]/(1+B)\), so no cancellation estimate is implicit.

At the lower boundary \(c=0.19\), insert the adverse endpoints from (7), (10), and \(0\le t\le10^{-4}\). The positive numerator in the first term permits the bound \(1+B\le2\). This gives the exact rational lower estimate

$$
\begin{aligned}
\frac{D_{0.19}}t
&\ge\frac32\left[3-2.31\cdot10^{-4}-0.0361\cdot10^{-8}\right]
-2.28-2.34+0.19\cdot0.9998-0.1083\cdot10^{-4}\\
&=0.0696046694585>0.06.
\end{aligned}
$$

At the upper boundary \(c=0.21\), the first numerator is at most nine and its denominator is at least \(1.9998\). Dropping the final nonpositive term gives

$$
\frac{D_{0.21}}t
\le\frac9{1.9998}-2.52-2.30+0.21
<-0.10.
$$

The vector field thus points strictly into the cone at both curved boundaries. Equation (8) places the actual positive unstable branch in its interior for all sufficiently small positive \(r\). A first-exit argument proves the uniform actual-branch bound

$$
\boxed{
3+0.19r^2\le\frac{a(r)}{hr}\le3+0.21r^2,
\qquad 0<r\le10^{-2}.
}
\tag{12}
$$

Moreover \(r_\vartheta=r(f-B)\ge2r>0\) throughout the cone. The branch reaches \(r=10^{-2}\) in finite forward time from every smaller positive section, without losing the positive root or meeting a singularity. This verifies the existence of the enclosed initial point as well as its bounds.

## Correlated initializer

For any fixed \(0<r_0\le10^{-2}\), take

$$
\boxed{
\begin{aligned}
f_0&\in[3+0.19r_0^2,\ 3+0.21r_0^2],\\
a_0&=h r_0 f_0,\\
b_0&=\sqrt{h^2[1+(f_0^2-12)r_0^2]+\frac\kappa2r_0^4},
\qquad h=\mu\sqrt{\frac32}.
\end{aligned}}
\tag{13}
$$

This parameterized set contains the actual unstable initial point for every coefficient pair in (6), and every member has exact energy zero. It is an enclosing set, not an assertion that every allowed \(f_0\) belongs to the unstable manifold. Since \(1+(f_0^2-12)r_0^2>0\), both formulas in (13) increase in each of \(\mu,\kappa,f_0\) where that parameter occurs. Evaluating their extreme endpoints proves (1).

For a smaller optional starting section, the same argument gives

$$
\begin{aligned}
r_0&=10^{-3},\qquad f_0\in[3.00000019,\ 3.00000021],\\
a_0&\in[0.0016789290512308759,\ 0.0016789290624310841],\\
b_0&\in[0.55964214216844468,\ 0.55964214217092775].
\end{aligned}
\tag{14}
$$

For completeness the square-root enclosures in (1) and (14) were obtained with exact rational arithmetic. For a nonnegative rational \(x\), put \(D=10^{60}\) and

$$
n=\left\lfloor\sqrt{\left\lfloor D^2x\right\rfloor}\right\rfloor.
$$

Integer square root then gives \(n/D\le\sqrt x\le(n+1)/D\). Applying this to the endpoint formulas in (13), followed by outward decimal rounding, yields the displayed intervals. No floating-point orbit or tangent replacement enters the enclosure.

To initialize the physical two-coordinate system at any scale \(z_0>0\), set

$$
x_0=r_0z_0,\qquad
\dot x_0=a_0z_0^2,\qquad
\dot z_0=b_0z_0^2,
\qquad p_x=\dot x_0,\quad p_z=-\dot z_0.
\tag{15}
$$

For instance \(z_0=1\) uses (1) directly. The original cubic coordinate is \(c=\sqrt\mu\,z_0e_c\) and its canonical momentum is \(p_c=-b_0z_0^2e_c/\sqrt\mu\); all other axial-sector data have their exact fixed-space values. These are genuine full scalar zero-energy, zero-moment data in the invariant sector. A later validated flight must enclose the entire selected initial parameter set and retain its physical coefficient intervals. Neither the return-shape parameter nor its location relative to a later separatrix is decided by this initial enclosure alone.
