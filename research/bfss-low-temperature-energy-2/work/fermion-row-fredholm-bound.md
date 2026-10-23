# Fermion row Fredholm bound

At a clustered holonomy with fermion gap \(\gamma>0\), the exact fermion factor has a quadratic Gaussian majorant on the entire boson path space, integrable for \(0\le g<\gamma^2/(16\tau)\), independently of rank; see (26)–(27). Conditional on a small block-diagonal background, a sharper comparison controls the full quartic-plus-fermion weight for an arbitrarily large off-diagonal color row and gives an interaction-weighted \(e^{-cN/g}\) row tail at fixed \(\tau\). These bounds use the actual unnormalized fermion trace, including its zeros. They do not yet control the remaining complex bulk integral or give a Taylor remainder for the singlet pressure.

The [entry](../ENTRY.md) was read in full. The normalization is that of the [specified problem](../input/21-bfss-low-temperature-energy.md), after the oscillator dilation
\[
H_{N,m}\simeq m\bigl(H_N^{\mathrm{osc}}+\sqrt gF_N+gV_N\bigr),
\qquad g=m^{-3},\qquad \tau=\beta m.
\]
The finite-dimensional trace identity is [Klich, arXiv:1403.7824v2, equations (6) and (27)](https://arxiv.org/pdf/1403.7824). The regularized determinant normalization needed here is derived below directly from the associated first-order differential equation. The construction complements the [small-field holonomy estimate](fermion-monodromy-holonomy-deletion.md) and the [exact Gaussian bridge coupling](holonomy-bridge-coupling.md). These new deductions have not undergone independent review.

## Conditional weighted estimate

Fix a color label \(i\). Write
\[
Y_I(t)=Y_I^0(t)+D_I(t),
\qquad I=1,\ldots,9,
\]
where each \(Y_I^0\) is block diagonal for
\(\mathbb C^N=\mathbb Ce_i\oplus e_i^\perp\), and each \(D_I\) has only off-diagonal entries in row or column \(i\). The paths are in a common periodic gauge frame. In particular \(D_I\) has rank at most two and is traceless.

Let \(U_{\mathrm c}\) be a diagonal holonomy in a cluster, and let \(U_{\mathrm b}\) differ by changing only the \(i\)-th angle by a real lift \(\eta\), up to a common scalar shift. On the Majorana one-particle space
\[
\mathcal H_1=\mathbb C^{16}\otimes\mathfrak{sl}_N(\mathbb C),
\]
put \(R_{\mathrm c}=1_{16}\otimes\operatorname{Ad}U_{\mathrm c}\), and assume
\[
\gamma=s_{\min}(1+R_{\mathrm c})>0.
\]
The one-particle Yukawa generator is, up to an irrelevant sign convention,
\[
A_g(Y)=\sqrt g\sum_I\Gamma^I\otimes\operatorname{ad}Y_I.
\]
Define
\[
M_0=\int_0^\tau\|A_g(Y^0(t))\|\,dt,
\qquad
\delta_0=e^{M_0}-1,
\qquad
\kappa=\frac{e^{2M_0}}{\gamma-\delta_0},
\]
and assume \(\delta_0<\gamma\). Also suppose
\[
\sup_{I,t}\|Y_I^0(t)\|_{\mathrm{op}}\le R.
\]
There is no amplitude restriction on \(D_I\).

For the actual fermion factor \(\mathcal W(U,Y)\), define its quartic-weighted version
\[
\mathfrak W(U,Y)
=
\exp\left[-g\int_0^\tau V_N(Y(t))\,dt\right]\mathcal W(U,Y).
\]
Set
\[
\begin{aligned}
r&=32(N-1),&
Q(D)&=\int_0^\tau\sum_I\|D_I(t)\|_{\mathrm{HS}}^2\,dt,\\
c_\eta&=\frac{\kappa|\eta|}{2}
+\frac{\kappa^2\eta^2}{4},&
a&=8\tau\kappa^2+16R^2.
\end{aligned}
\]
Then
\[
\boxed{
|\mathfrak W(U_{\mathrm b},Y^0+D)|
\le
|\mathfrak W(U_{\mathrm c},Y^0)|
\exp\left[rc_\eta+gNa\,Q(D)\right].
}
\tag{1}
\]
The reference factor is nonzero by the assumed monodromy gap. Its phase need not be positive. If the holonomy is unchanged, \(\eta=0\) and the rank-proportional constant \(rc_\eta\) vanishes.

## Exact thermal determinant normalization

Let \(A_0(t)\) and \(V(t)\) be continuous complex skew-symmetric matrices of finite dimension \(d_1\), and let
\[
\dot E_\lambda(t)=[A_0(t)+\lambda V(t)]E_\lambda(t),
\qquad E_\lambda(0)=1.
\]
Assume \(1+E_0(\tau)\) is invertible. On
\(L^2([0,\tau];\mathbb C^{d_1})\), let
\[
\mathcal D_0=\partial_t-A_0(t),
\qquad
f(\tau)=-f(0),
\qquad
G_0=\mathcal D_0^{-1}.
\]
With \(B_0=(1+E_0(\tau))^{-1}\), the inverse kernel is
\[
G_0(t,s)=
\begin{cases}
E_0(t)B_0E_0(s)^{-1},&s<t,\\
-E_0(t)B_0E_0(\tau)E_0(s)^{-1},&t<s.
\end{cases}
\tag{2}
\]
Its diagonal value below is the average of the two one-sided limits:
\[
G_0(t,t)_{\mathrm{mid}}
=E_0(t)\left[\frac12-B_0E_0(\tau)\right]E_0(t)^{-1}.
\tag{3}
\]
The operator \(\mathsf K=G_0V\) is Hilbert–Schmidt; its kernel is
\(G_0(t,s)V(s)\). Define
\[
c=-\int_0^\tau
\operatorname{tr}\bigl[G_0(t,t)_{\mathrm{mid}}V(t)\bigr]\,dt.
\]
The exact identity is
\[
\boxed{
\frac{\det(1+E_\lambda(\tau))}
{\det(1+E_0(\tau))}
=e^{\lambda c}\det\nolimits_2(1-\lambda\mathsf K).
}
\tag{4}
\]

To prove it, first take \(\lambda\) close enough to zero that the differential operator and its monodromy determinant are invertible. Duhamel differentiation of the finite matrix \(E_\lambda(\tau)\) gives
\[
\frac{d}{d\lambda}\log\det(1+E_\lambda(\tau))
=
\frac12\int_0^\tau\operatorname{tr}V(t)\,dt
-
\int_0^\tau
\operatorname{tr}\bigl[G_\lambda(t,t)_{\mathrm{mid}}V(t)\bigr]\,dt.
\tag{5}
\]
The first term vanishes because \(V(t)\) is skew-symmetric and hence traceless. This is the normalization term which would have to be retained for a general number-conserving matrix equation with nonzero one-particle trace.

The resolvent identity implies
\[
G_\lambda-G_0
=\lambda(1-\lambda G_0V)^{-1}G_0VG_0.
\]
The product \((G_\lambda-G_0)V\) is trace class. Therefore the derivative of the logarithm of the left side of (4), after subtracting \(c\), is
\[
-\lambda\operatorname{Tr}
\left[(1-\lambda\mathsf K)^{-1}\mathsf K^2\right].
\tag{6}
\]
This is exactly the logarithmic derivative of \(\det_2(1-\lambda\mathsf K)\). Both sides of (4) equal one at \(\lambda=0\), so they agree near zero. Both are entire functions of \(\lambda\), and the identity theorem proves (4) for all \(\lambda\), including values where the actual fermion trace vanishes.

For the spin lift relevant to the canonical Majorana fermions,
\(\mathcal W_\lambda^2=\det(1+E_\lambda(\tau))\). Taking absolute values in (4) at \(\lambda=1\) gives
\[
\frac{|\mathcal W_1|}{|\mathcal W_0|}
\le
\exp\left[\frac{|c|}{2}
+\frac{\|\mathsf K\|_{\mathrm{HS}}^2}{4}\right].
\tag{7}
\]
Here the Carleman bound
\[
|\det\nolimits_2(1-\mathsf K)|
\le \exp\left(\frac12\|\mathsf K\|_{\mathrm{HS}}^2\right)
\tag{8}
\]
can be obtained directly from finite matrices. The scalar inequality
\(\log|1-z|+\operatorname{Re}z\le|z|^2/2\), followed by the Schur bound
\(\sum|\lambda_j(\mathsf K)|^2\le\|\mathsf K\|_{\mathrm{HS}}^2\), proves (8) for finite rank. Hilbert–Schmidt approximation and continuity of \(\det_2\) give the stated result. Thus (7) requires no inverse at the perturbed large-row configuration.

## Background kernel bound

Apply (4) with
\[
A_0(t)=K_{\mathrm c}+A_g(Y^0(t)),
\qquad e^{\tau K_{\mathrm c}}=R_{\mathrm c},
\]
where \(K_{\mathrm c}\) is anti-Hermitian. Its interaction-picture evolution \(T_0\) satisfies
\[
\|T_0(\tau)-1\|\le\delta_0.
\]
Hence
\[
\|(1+E_0(\tau))^{-1}\|
\le(\gamma-\delta_0)^{-1}.
\]
The norm of every forward or backward evolution segment contributed by the interaction is at most \(e^{M_0}\); the free gauge evolution is unitary. Each branch of (2) therefore obeys
\[
\boxed{\quad
\sup_{t\ne s}\|G_0(t,s)\|\le\kappa,
\qquad
\sup_t\|G_0(t,t)_{\mathrm{mid}}\|\le\kappa.
\quad}
\tag{9}
\]
For the second branch, use
\(\|E_0(\tau)E_0(s)^{-1}\|\le e^{M_0}\).
The midpoint bound follows by averaging the two diagonal limits.

## Color row estimate

Decompose the color space into
\[
\begin{aligned}
Q_{\mathrm{col}}&=
\{\text{block-diagonal traceless matrices}\},\\
S_{\mathrm{col}}&=
\operatorname{span}\{e_{ij},e_{ji}:j\ne i\}.
\end{aligned}
\]
After adding the sixteen spin components, \(\dim S=r=32(N-1)\).
The background \(Y^0\) and the gauge generator preserve \(Q\oplus S\), so \(G_0\) is block diagonal in this decomposition. For an off-diagonal row matrix \(D_I\),
\[
Q\,\operatorname{ad}(D_I)\,Q=0,
\qquad
S\,\operatorname{ad}(D_I)\,S=0.
\tag{10}
\]
Thus the row Yukawa generator is block off-diagonal.

The full perturbation from the good background to the arbitrary row and arbitrary outlier angle is
\[
V(t)=\Delta K+A_g(D(t)),
\qquad
\Delta K=
\frac{i\eta}{\tau}
1_{16}\otimes\operatorname{ad}(P_i).
\]
The gauge difference is supported on \(S\), with
\[
\|\Delta K\|_1=\frac{r|\eta|}{\tau},
\qquad
\|\Delta K\|_{\mathrm{HS}}^2=\frac{r\eta^2}{\tau^2}.
\tag{11}
\]
The linear trace term in (4) receives no row contribution, because \(G_0\) is block diagonal and \(A_g(D)\) is block off-diagonal. Consequently
\[
|c|\le r\kappa|\eta|.
\tag{12}
\]
The same block parity makes the Hilbert–Schmidt cross term vanish:
\[
\|G_0V\|_{\mathrm{HS}}^2
=\|G_0\Delta K\|_{\mathrm{HS}}^2
+\|G_0A_g(D)\|_{\mathrm{HS}}^2.
\tag{13}
\]

For traceless Hermitian \(D\),
\[
\|\operatorname{ad}D\|_{\mathrm{HS}}^2
=\sum_{a,b}|\lambda_a(D)-\lambda_b(D)|^2
=2N\|D\|_{\mathrm{HS}}^2.
\]
Using \(\operatorname{tr}_{16}(\Gamma^I\Gamma^J)=16\delta_{IJ}\) gives
\[
\|A_g(D(t))\|_{\mathrm{HS}}^2
=32gN\sum_I\|D_I(t)\|_{\mathrm{HS}}^2.
\tag{14}
\]
Equation (9) then implies
\[
\|G_0V\|_{\mathrm{HS}}^2
\le r\kappa^2\eta^2
+32gN\tau\kappa^2Q(D).
\tag{15}
\]
Substitution into (7) proves the fermionic part of (1):
\[
\boxed{
|\mathcal W(U_{\mathrm b},Y^0+D)|
\le
|\mathcal W(U_{\mathrm c},Y^0)|
\exp\left[
rc_\eta+8gN\tau\kappa^2Q(D)
\right].
}
\tag{16}
\]
No row amplitude cutoff or smallness assumption on \(gQ(D)\) occurs in (16).

## Quartic row lower bound

The prescribed quartic in these variables is
\[
V_N(Y)=\frac N4\sum_{I,J}
\|[Y_I,Y_J]\|_{\mathrm{HS}}^2.
\]
For each ordered pair \(I,J\), write
\[
A=[Y_I^0,Y_J^0],
\qquad
B=[Y_I^0,D_J]+[D_I,Y_J^0],
\qquad
C=[D_I,D_J].
\]
The matrices \(A,C\) are block diagonal, while \(B\) is block off-diagonal. Therefore
\[
\|A+B+C\|_{\mathrm{HS}}^2
=\|A+C\|_{\mathrm{HS}}^2+\|B\|_{\mathrm{HS}}^2
\ge\|A\|_{\mathrm{HS}}^2+2\operatorname{Re}\operatorname{Tr}(A^\dagger C).
\]
The background norm bound gives
\[
|2\operatorname{Tr}(A^\dagger[D_I,D_J])|
\le8R^2\|D_I\|_{\mathrm{HS}}\|D_J\|_{\mathrm{HS}}.
\]
The terms with \(I=J\) vanish. Since there are nine flavors,
\[
\sum_{I\ne J}
\|D_I\|_{\mathrm{HS}}\|D_J\|_{\mathrm{HS}}
\le8\sum_I\|D_I\|_{\mathrm{HS}}^2.
\]
It follows that
\[
\boxed{
V_N(Y^0+D)
\ge V_N(Y^0)
-16NR^2\sum_I\|D_I\|_{\mathrm{HS}}^2.
}
\tag{17}
\]
Combining (17) with the exact fermion estimate (16) proves (1). In particular, dropping the full quartic without compensating for the background quartic is unnecessary.

## Gaussian integration and tail

At fixed holonomy \(U_{\mathrm b}\), the free off-diagonal row is independent of the block-diagonal Gaussian field. Let \(C_{\mathrm b,S}\) be its covariance on the real Hilbert space of the nine row paths. The oscillator mass is one, so
\[
0\le C_{\mathrm b,S}\le\frac1N,
\qquad
\operatorname{Tr}C_{\mathrm b,S}
\le
b_\tau\frac{N-1}{N},
\qquad
b_\tau=9\tau\coth(\tau/2).
\tag{18}
\]
The operator bound follows from the covariant kinetic form plus the mass term. For the trace, each of the \(18(N-1)\) real color-flavor components is bounded by the untwisted oscillator value \(\tau\coth(\tau/2)/(2N)\). The explicit shifted frequency sum, or the root covariance in the bridge coupling, gives this bound uniformly in the holonomy.

Write \(c=ga\). For every \(0\le c<1/2\), the normalized Gaussian expectation satisfies
\[
\begin{aligned}
\mathbb E_{\mathrm b,S}e^{NcQ(D)}
&=\det(1-2NcC_{\mathrm b,S})^{-1/2}\\
&\le
\exp\left[
b_\tau\frac{c}{1-2c}(N-1)
\right].
\end{aligned}
\tag{19}
\]
Thus (1) is integrable on the explicit conditional interval
\[
\boxed{\quad
0\le g<
\frac1{2a}
=\frac1{16\tau\kappa^2+32R^2}.
\quad}
\tag{20}
\]
The background monodromy condition must also hold. The displayed interval is uniform in rank when \(\gamma,M_0,R,\tau\) are uniformly controlled.

For any \(s>0\) with \(c+s<1/2\), Chernoff's bound gives
\[
\boxed{
\begin{aligned}
&\mathbb E_{\mathrm b,S}
\left[
|\mathfrak W(U_{\mathrm b},Y^0+D)|
\mathbf1_{\{Q(D)\ge L\}}
\right]\\
&\quad\le
|\mathfrak W(U_{\mathrm c},Y^0)|
\exp\left[
-NsL+(N-1)
\left(
32c_\eta+
b_\tau\frac{c+s}{1-2(c+s)}
\right)
\right].
\end{aligned}
}
\tag{21}
\]
For example, if \(ga\le1/8\), take \(s=1/8\). Then
\[
\mathbb E_{\mathrm b,S}
\left[
|\mathfrak W(U_{\mathrm b},Y^0+D)|
\mathbf1_{\{Q(D)\ge L\}}
\right]
\le
|\mathfrak W(U_{\mathrm c},Y^0)|
\exp\left[
-\frac{NL}{8}
+(N-1)\left(32c_\eta+\frac{b_\tau}{2}\right)
\right].
\tag{22}
\]
This is a bound for the interaction-weighted row tail, rather than only for its free Gaussian probability.

The row contribution to the monodromy norm satisfies
\[
\int_0^\tau\|A_g(D(t))\|\,dt
\le6\sqrt{g\tau Q(D)}.
\tag{23}
\]
If \(M_0\le m_*/2\), the sufficient small-monodromy sector
\(M_0+\int\|A_g(D)\|\le m_*\) therefore contains all rows with
\[
Q(D)\le L_g:=\frac{m_*^2}{144g\tau}.
\tag{24}
\]
The complement of this sufficient sector is controlled by (22) with \(L=L_g\):
\[
\exp\left[
-\frac{Nm_*^2}{1152g\tau}
+(N-1)\left(32c_\eta+\frac{b_\tau}{2}\right)
\right].
\tag{25}
\]
At fixed \(\tau,\gamma,R,m_*\), and a uniform small-background bound, this is \(e^{-cN/g}\) for sufficiently small positive \(g\). On the physical curve \(g=m^{-3}\), \(\tau=\beta m\), the negative term has order \(Nm^2/\beta\), whereas \(b_\tau\) has order \(\beta m\); the constants must still be fixed uniformly through the background condition.

## Clustered holonomy majorant

The exact determinant identity also gives a bound on the full boson path at a fixed clustered holonomy, without any small-field restriction. Take the free base \(Y^0=0\), keep the same holonomy, and let
\(V(t)=A_g(Y(t))\) contain all color components. Then
\(\kappa=1/\gamma\), and the linear midpoint trace term vanishes because the free Green kernel is scalar in spin while \(\operatorname{tr}_{16}\Gamma^I=0\). Equation (14) holds for general traceless Hermitian \(Y_I\), so (7) gives
\[
\boxed{
|\mathcal W(U,Y)|
\le
\chi_F(U)\,
\exp\left[
\frac{8gN\tau}{\gamma^2}
\int_0^\tau\sum_I\|Y_I(t)\|_{\mathrm{HS}}^2\,dt
\right],
\qquad
\gamma=s_{\min}(1+R_U)>0.
}
\tag{26}
\]
This controls the actual determinant through its pathwise zeros; it is not a bound on a globally defined fermion logarithm. The right side is integrable under the entire normalized free boson Gaussian measure when
\[
0\le g<\frac{\gamma^2}{16\tau}.
\tag{27}
\]
The nonnegative quartic only decreases this absolute majorant. Thus a determinant-based constructive expansion inside the clustered holonomy region need not assume that every boson path has a nonvanishing fermion determinant. Equation (26) alone does not control connected logarithms, holonomy outliers, or cancellation in the integrated trace.

## Remaining limit

The estimate controls arbitrary off-diagonal row amplitudes conditional on a small block-diagonal background, including the quartic weight and the actual fermion trace. It supplies the row large-field estimate missing from a purely small-field monodromy argument.

The reference on the right side of (1) or (21) is a modulus of a background fermion trace. Integrating this bound over the remaining background does not identify that integral with the signed or complex physical bulk trace. A construction which preserves that remaining cancellation, controls the bulk large-field sector, and produces a connected logarithm is still required. No full-rank interacting pressure remainder or planar limit is inferred here.
