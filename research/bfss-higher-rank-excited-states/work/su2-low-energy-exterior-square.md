# SU(2) low-energy exterior square

Date: 2026-10-22. Batch: 075. Status: a selected squared-resolvent estimate for the actual full SU(2) exterior, with arbitrarily small power loss at zero. It uses a new all-angular subcritical free estimate and two different actual Schur inverse placements. The full-core extension is separate. The unit [ENTRY](../ENTRY.md) was read in full. The new deduction awaits independent review.

The physical input is the already constructed [SU(2) zero resolvent](su2-zero-resolvent.md), including its single full complementary inverse, global \(5/2\)-gain Schur remainder, and energy derivative with gain three. The radial input is [uniform free radial derivative](uniform-free-radial-derivative.md), equations (10), (13), (16) and (22), together with the [critical free derivative](complete-child-critical-free-derivative.md). None of their old coefficient calculations is rerun.

## Two weights

Fix

$$
0<\delta<\frac12,\qquad
b=2-\delta,\qquad a=\frac12+\delta,\qquad
a+b=\frac52.
\tag{1}
$$

On the retained exterior \(r=|y|>R\ge1\), write
\(\mathcal X_s=H^1_{s,0}\) and
\(\mathcal Y_s=(\mathcal X_{-s})^*\),
with the complete angular kinetic norm and physical finite fiber. Let

$$
G(z)=(T_D-z)^{-1},\qquad
T_D=-\frac12\Delta_D .
\tag{2}
$$

A free first-resolvent estimate useful below is

$$
\|G(z)\|_{\mathcal Y_q\to\mathcal X_{-p}}
\le C_{p,q,E_*}R^{2-p-q},
\qquad
p,q>\frac12,\quad p+q>2,\quad |z|\le E_* .
\tag{3}
$$

This follows directly from the accepted kernel bound \(|G_\nu(z;r,t)|\le2r_<\). The weighted Hilbert–Schmidt integral gives

$$
\|r^{-p}G_\nu(z)r^{-q}\|_{\rm HS}^2
\le
\frac{2R^{4-2p-2q}}{p+q-2}
\left(\frac1{2p-1}+\frac1{2q-1}\right).
\tag{4}
$$

The constant is independent of the angular degree. The massive inverse on either weighted endpoint, and
\(G=B^{-1}+cB^{-2}+c^2B^{-1}GB^{-1}\),
lift (4) to (3). Here \(B=T_D+\kappa\), \(c=z+\kappa\), and a fixed sufficiently large \(\kappa\) pays both weight derivatives. The first two terms have the smaller radius factor \(R^{-p-q}\); the last has (4)'s factor \(R^{2-p-q}\). This is the same weighted coercive calculation as the critical free form lift, with two different endpoint weights.

The two instances of (3) with \((p,q)=(a,b)\) and \((b,a)\) are both uniform through zero and have radius factor \(R^{-1/2}\).

## New free square bound

Use the radial component \(H_\nu\), \(\nu=n+1/2\), \(n=\ell+3\ge3\), and its phase-normalized outgoing Riccati–Hankel function \(u_n\). For real \(k>0\), \(\lambda=k^2/2\), set

$$
A_k(v,s)=\frac{u_n(kv)}{u_n(ks)},\qquad v\ge s .
\tag{5}
$$

The accepted positive polynomial \(P_n(x)=|u_n(x)|^2\) is decreasing in \(x\). Its displayed coefficient formula also gives
\(P_{n-1}(x)\le P_n(x)\):
for the common coefficient of \(x^{-2j}\), the ratio is
\((n+j)/(n-j)\ge1\), and \(P_n\) has one further positive coefficient. Hence

$$
|A_k(v,s)|\le1,\qquad
\left|\frac{u_{n-1}(kv)}{u_n(ks)}\right|\le1.
\tag{6}
$$

The exact quotient derivative from the accepted recurrence therefore has the high-frequency bound

$$
|\partial_\lambda A_k(v,s)|
\le\frac{v+s}{k}\le\frac{2v}{k}.
\tag{7}
$$

Insert (7) in the exact Green integral
\(G_\nu(\lambda;r,t)=2\int_R^{r_<}A_k(r,s)A_k(t,s)\,ds\).
Together with the old low-frequency bound this yields

$$
|G_\nu'(\lambda;r,t)|
\le
\min\left\{
\frac4{\sqrt6}r_<^2r_>,\
\frac8k r_<r_>
\right\}
\le
8r_<r_>\min\{r_<,k^{-1}\}.
\tag{8}
$$

Both estimates are uniform in all angular degrees. The minimum is the essential point: using only the low-frequency estimate would falsely retain the old strict weight-two restriction.

At weight \(b=2-\delta\), splitting the larger and smaller radial variables gives

$$
\begin{aligned}
\|r^{-b}G_\nu'(\lambda)r^{-b}\|_{\rm HS}^2
&\le
\frac{128}{1-2\delta}
\int_R^\infty
r^{-3+4\delta}\min\{r^2,k^{-2}\}\,dr\\
&\le
\frac{32}{\delta(1-2\delta)^2}k^{-4\delta}.
\end{aligned}
\tag{9}
$$

For the second line extend the first integral to zero, split at \(k^{-1}\), and use the two convergent powers \(r^{-1+4\delta}\) and \(r^{-3+4\delta}\). Thus one convenient recorded constant is

$$
\boxed{
\|r^{-b}(H_\nu-\lambda\mp i0)^{-2}r^{-b}\|
\le C_\delta\lambda^{-\delta},
\qquad
C_\delta=\frac8{\sqrt\delta(1-2\delta)} .
}
\tag{10}
$$

At a negative parameter \(-\mu\), interpolate the ordinary bound
\(\|(H_\nu+\mu)^{-2}\|\le\mu^{-2}\)
with the critical weight-two bound \(16/\sqrt6\). The analytic weight family
\(r^{-2w}(H_\nu+\mu)^{-2}r^{-2w}\)
at \(\operatorname{Re}w=0,1\) gives a bound
\((16/\sqrt6)^{b/2}\mu^{-\delta}\), which is smaller than the chosen constant in (10).

The same bound extends to either physical nonreal half-plane:

$$
\boxed{
\|r^{-b}(H_\nu-z)^{-2}r^{-b}\|
\le C_\delta|z|^{-\delta}.
}
\tag{11}
$$

Here is a way to justify the extension without an angular-uniform large-order asymptotic. Fix \(n\) and compactly supported scalar test vectors. Apply the maximum principle to their matrix element multiplied by the upper-half-plane branch of \(z^\delta\). On the real boundary use (10) and the negative bound. The small semicircle contributes zero in the limit, since the accepted derivative kernel has a finite zero limit on compact radial sets. On a large semicircle the fixed-\(n\) finite Jost expression and its derivative tend to zero after multiplication by \(z^\delta\); all exponential propagation lengths are nonnegative and \(\delta<1/2\). Let the two circle radii tend to zero and infinity. Density gives (11) for that angular component, with the uniform boundary constant \(C_\delta\). Taking the direct-sum supremum proves the all-angular statement. No interchange of a large-order asymptotic and an angular sum occurs.

For each compact positive energy interval the selected derivative is norm continuous in this placement. One can verify this directly from the same recurrence: since the two-lower-order quotient in the accepted second derivative formula also has modulus at most one,

$$
|G_\nu''(\lambda;r,t)|
\le C_I r_<r_>^2,\qquad \lambda\in I\Subset(0,\infty),
\tag{12}
$$

uniformly in \(n\). Interpolation with (8) gives a weighted Hilbert–Schmidt modulus for every
\(0<\alpha<b-3/2=1/2-\delta\).
The physical nonreal boundary follows from the corresponding analytic matrix elements and their uniform bounds, or their local Poisson representation. Thus the square in (10) is the actual selected derivative of the first boundary resolvent.

The fixed massive-resolvent identity used in the preceding batch now gives

$$
\boxed{
\|G'(z)\|_{\mathcal Y_b\to\mathcal X_{-b}}
\le C_{\delta,E_*}\bigl(1+|z|^{-\delta}\bigr),
\qquad 0<|z|\le E_*,
}
\tag{13}
$$

with the same selected positive boundary and local norm continuity. Its polynomial factors in \(E_*\) come only from the fixed massive identity; all physical angular degrees remain.

## Actual two-sided Schur inverse

Use exactly the actual exterior Schur family already constructed for SU(2),

$$
F(z)=T_D-z+V(z),\qquad
V(z):\mathcal X_q\to\mathcal Y_{q+5/2},
\qquad
V'(z):\mathcal X_q\to\mathcal Y_{q+3}.
\tag{14}
$$

Every prescribed fixed weight in this display is allowed. The complement is the single full physical minimal-form compression with its growing gap; it is not a collection of unrelated annular inverses.

Equation (3) and the two values of \(q\) in (14) show, after choosing one sufficiently large exterior radius,

$$
\begin{aligned}
\|G(z)V(z)\|_{\mathcal X_{-a}\to\mathcal X_{-a}}
&\le C_{\delta,E_*}R^{-1/2}<\frac12,\\
\|G(z)V(z)\|_{\mathcal X_{-b}\to\mathcal X_{-b}}
&\le C_{\delta,E_*}R^{-1/2}<\frac12.
\end{aligned}
\tag{15}
$$

The same physical \(V(z)\) is used in both equations. Its two target weights are respectively \(b=5/2-a\) and \(a=5/2-b\). This is why a strict \(0<\delta<1/2\) is useful.

Let \(N(z)=(I+G(z)V(z))^{-1}\) and
\(G_F(z)=N(z)G(z)\).
The two inverses agree on common data by uniqueness, or by the same Neumann series in their common distributional realization. They give the uniform actual first-response placements

$$
G_F(z):\mathcal Y_b\to\mathcal X_{-a},
\qquad
G_F(z):\mathcal Y_a\to\mathcal X_{-b}.
\tag{16}
$$

They are norm continuous on each physical side, including at zero in these asymmetric placements. For the free factor this also follows by interpolating the first two kernel bounds in the accepted radial calculation: choose an increment exponent smaller than \(\min\{\delta,1/4\}\), which leaves both endpoint exponents above \(1/2\) and their sum above \(2\).

In particular the actual effective source satisfies

$$
J_f(z):=f-V(z)G_F(z)f\in\mathcal Y_b,\qquad
\|J_f(z)\|_{\mathcal Y_b}\le C\|f\|_{\mathcal Y_b}.
\tag{17}
$$

No weighted boundedness of an unspecified source inverse is used here. The source placement follows from the light output \(-a\) in (16) and the actual gain \(5/2\).

## Divided response before differentiation

For two nonreal parameters, algebra of the actual inverses gives

$$
\begin{aligned}
G_F(z)-G_F(w)
={}&N(z)\bigl(G(z)-G(w)\bigr)
\bigl(I-V(w)G_F(w)\bigr)\\
&-G_F(z)\bigl(V(z)-V(w)\bigr)G_F(w).
\end{aligned}
\tag{18}
$$

For inputs in \(\mathcal Y_b\), the first bracketed source is in \(\mathcal Y_b\) by (17). Its free derivative lands in \(\mathcal X_{-b}\), where \(N(z)\) is uniformly bounded. For the second line, the light output of \(G_F(w)\) lies in \(\mathcal X_{-a}\), and \(V'\) sends it to
\(\mathcal Y_{3-a}=\mathcal Y_{b+1/2}\subset\mathcal Y_b\).
The remaining \(G_F(z)\) is bounded into the light output and hence into \(\mathcal X_{-b}\).

Divide (18) by \(z-w\) and use the proven norm continuities. This proves the actual derivative formula

$$
G_F'(z)
=N(z)G'(z)\bigl(I-V(z)G_F(z)\bigr)
-G_F(z)V'(z)G_F(z)
\tag{19}
$$

in the placement \(\mathcal Y_b\to\mathcal X_{-b}\), with

$$
\boxed{
\|G_F'(\lambda\pm i0)\|_{\mathcal Y_b\to\mathcal X_{-b}}
\le C_{\delta,E_*}\lambda^{-\delta},
\qquad 0<\lambda<\lambda_*.
}
\tag{20}
$$

The same bound with \(|z|^{-\delta}\) holds at nonreal \(z\) in the punctured small disk. The selected derivative is norm continuous on positive compact subintervals.

This argument does not differentiate \(N(z)\) as a bounded operator on all of \(\mathcal X_{-b}\). That would require applying the free square to the lighter source weight \(a\), which is not the estimate proved in (13). Equation (18) keeps the actual effective source in the stronger space before differentiating.

## Full physical exterior

Retain the actual block reconstruction and its original endpoint order,

$$
\mathscr R_{\rm ext}(z)
=R_Q(z)Q+\mathcal T(z)G_F(z)\mathcal E(z),
\qquad
\mathcal T=J-R_Q(z)M,\qquad
\mathcal E=J^*-M^*R_Q(z)Q .
\tag{21}
$$

Here \(M\) is the actual mixed Hamiltonian form map. The gapped inverse and its derivative are holomorphic with every fixed polynomial weight on the chosen disk. The accepted two-sided reconstruction estimates give
\(\mathcal T,\mathcal T':\mathcal X_q\to\mathcal D_q^{\rm ext}\)
and
\(\mathcal E,\mathcal E':\mathcal Y_q^{\rm ext}\to\mathcal Y_q\)
at the weights used above. These graph maps retain the complete fast complement and gauge reconstruction. Differentiating the gapped factor introduces a second gapped inverse, so it does not lose these fixed placements.

In the derivative of (21), only the term
\(\mathcal T G_F'\mathcal E\)
requires (20). The other product terms use the uniform first inverse (16) or the gapped inverse. Therefore the actual physical exterior has

$$
\boxed{
\|\mathscr R_{\rm ext}'(z)\|_{\mathcal Y_b^{\rm ext}\to
\mathcal D_{-b}^{\rm ext}}
\le C_\delta|z|^{-\delta},
\qquad b=2-\delta,\quad 0<\delta<\frac12,
}
\tag{22}
$$

with the selected positive boundary and local norm continuity. In particular this holds from weighted physical \(L^2_b\) to the weighted charge graph. It is the derivative of the actual exterior inverse; its artificial compact Dirichlet boundary has not been imposed on a full physical eigenvector.

## Scope

The gain is available for every fixed \(\delta>0\); its constants and admissible exterior radius are not uniform as \(\delta\downarrow0\). No critical \(\delta=0\) full interacting derivative is asserted.

The result uses the scalar SU(2) exterior with no internal child shift. It cannot be direct-integrated as a subcritical center-only estimate over an arbitrary continuous child spectrum: the factor would then be \(|z-a_{\rm child}|^{-\delta}\), which is not uniformly bounded near \(a_{\rm child}=\operatorname{Re}z\). The arbitrary-child critical theorem from batch 074 is different and remains valid.

The new actual exterior estimate supplies input for differentiating the already established compact-boundary and finite ground-shift reconstruction of \(H_2\). That full-core argument must retain its own source and boundary rows. It does not by itself prove a corresponding SU(3) or penalized-child derivative, nor close the all-rank spectral assertion.
