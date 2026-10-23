# Holonomy bridge coupling

Changing one holonomy eigenangle admits an exact coupling of the two normalized free bosonic path measures in which only one matrix row and column change. The coupled difference has rank at most two at every time and a Gaussian operator-norm tail with speed \(N\). On a bounded matrix-field region, its quartic and fermionic interaction costs are consequently proportional to \(N\), rather than \(N^2\).

This supplies a bosonic boundary-condition comparison for the [fermion monodromy deletion estimate](fermion-monodromy-holonomy-deletion.md). It does not establish an interacting outlier estimate or a uniform Taylor remainder: the comparison below uses fermion-factor moduli on a specified small-field event, and the complementary weighted field region remains uncontrolled.

The [entry](../ENTRY.md) was reread in full. The oscillator and interaction normalization is that of [second physical interaction coefficient](free-physical-second-coefficient.md). The Markdown style skill was applied. All formulas below are direct Gaussian or matrix calculations.

## Root bridge

Use the physical normalized matrix coordinate \(Y_I=y_I/\sqrt N\). In temporal gauge, a diagonal holonomy with eigenangles \(\theta_i\) imposes

\[
Y_{ij}(\tau)=z_{ij}Y_{ij}(0),\qquad
z_{ij}=e^{i(\theta_i-\theta_j)}.
\tag{1}
\]

For one off-diagonal complex entry \(w=Y_{ij}\), the free Euclidean action is

\[
N\int_0^\tau\left(|\dot w|^2+|w|^2\right)dt.
\tag{2}
\]

The factor \(N\), rather than \(N/2\), includes both Hermitian matrix entries. Let \(B_D\) be the centered complex Dirichlet oscillator bridge with endpoints zero and covariance

\[
\mathbb E B_D(t)\overline{B_D(s)}
=\frac{\sinh(\min\{t,s\})\sinh(\tau-\max\{t,s\})}
{N\sinh\tau}.
\tag{3}
\]

For \(z\in\mathbb T\), put

\[
h_z(t)=\frac{\sinh(\tau-t)+z\sinh t}{\sinh\tau},
\qquad
v_z=\frac{\sinh\tau}{2N(\cosh\tau-\operatorname{Re}z)}.
\tag{4}
\]

If \(\eta\) is a standard circular complex Gaussian, \(\mathbb E|\eta|^2=1\), independent of \(B_D\), then the exact normalized twisted Gaussian path is

\[
\boxed{
w_z(t)=B_D(t)+h_z(t)\sqrt{v_z}\,\eta.
}
\tag{5}
\]

Indeed, conditional on \(w(0)=\xi\), the minimizing path with \(w(\tau)=z\xi\) is \(h_z\xi\). Integration by parts makes it orthogonal in the quadratic action to the Dirichlet bridge. Its action is

\[
\frac{2N(\cosh\tau-\operatorname{Re}z)}{\sinh\tau}|\xi|^2,
\]

so the normalized endpoint variance is exactly \(v_z\). This proves (5), including its normalization. It can equivalently be obtained from the two-dimensional Mehler kernel.

## One-angle coupling

Let two holonomies differ only by changing one eigenangle, indexed by \(i\). A compensating common rotation may enforce determinant one; it does not change any adjoint root phase. All phases \(z_{jk}\) with \(j,k\ne i\) are unchanged.

For each spatial direction, use identical diagonal paths and identical off-diagonal paths away from row and column \(i\). For each affected root, couple its two paths by using the same \(B_D\) and the same \(\eta_{Ij}\) in (5). Denote the resulting matrices by \(Y_I^{\mathrm b}\) and \(Y_I^{\mathrm c}\), and put

\[
D_I(t)=Y_I^{\mathrm b}(t)-Y_I^{\mathrm c}(t).
\]

The difference has only row and column \(i\) nonzero, with its diagonal entry zero. Hence

\[
\boxed{
\operatorname{rank}D_I(t)\le2,\qquad
\|D_I(t)\|_1=2\|D_I(t)\|_{\mathrm{op}}.
}
\tag{6}
\]

Here \(\|\cdot\|_1\) is the matrix trace norm. Both marginals of this construction are the exact normalized free bosonic path measures at their respective holonomies. Traceless diagonal correlations cause no difficulty because those paths are coupled identically.

For \(\tau\ge\log32\), writing \(q=e^{-\tau}\),

\[
|h_z(t)|\le1,\qquad
v_z\le\frac{1+q}{2N(1-q)}\le\frac{33}{62N}=:v_{\max}.
\tag{7}
\]

The nonzero row vector of \(D_I\) therefore obeys

\[
\sup_{0\le t\le\tau}\|D_I(t)\|_{\mathrm{op}}
\le2\sqrt{v_{\max}}\left(\sum_{j\ne i}|\eta_{Ij}|^2\right)^{1/2}.
\tag{8}
\]

Define

\[
R_D^2=\sum_{I=1}^9\sup_{0\le t\le\tau}\|D_I(t)\|_{\mathrm{op}}^2.
\]

The sum of the \(9(N-1)\) independent variables \(|\eta_{Ij}|^2\) is Gamma distributed. Consequently, for \(0\le s<31/66\),

\[
\boxed{
\mathbb E e^{sNR_D^2}
\le\left(1-\frac{66s}{31}\right)^{-9(N-1)}.
}
\tag{9}
\]

In particular,

\[
\boxed{
\mathbb P(R_D>R_0)
\le\exp\left[N\left(9\log2-\frac{31R_0^2}{132}\right)\right].
}
\tag{10}
\]

This is a free coupled-path estimate. It is not a bound for the same event after inserting the interacting fermion factor.

## Quartic cost

The quartic potential is

\[
V(Y)=\frac N2\sum_{I<J}\|[Y_I,Y_J]\|_{\mathrm{HS}}^2.
\tag{11}
\]

Suppose both coupled paths satisfy

\[
\max_{I,t}\|Y_I^{\mathrm b}(t)\|_{\mathrm{op}},\quad
\max_{I,t}\|Y_I^{\mathrm c}(t)\|_{\mathrm{op}}\le R.
\tag{12}
\]

Their linear interpolation also stays in that operator-norm ball. Differentiating (11) along the interpolation and moving the commutator onto the bounded matrices gives

\[
\begin{aligned}
|V(Y^{\mathrm b})-V(Y^{\mathrm c})|
&\le32NR^3\sum_I\|D_I\|_1\\
&\le64NR^3\sum_I\|D_I\|_{\mathrm{op}}.
\end{aligned}
\tag{13}
\]

For the first inequality, each direction meets eight others, and
\(\|[Y_J,[Y_I,Y_J]]\|_{\mathrm{op}}\le4R^3\).
No Hilbert–Schmidt norm of an unrestricted \(N\times N\) matrix is substituted here. Equation (6) is what keeps the cost proportional to \(N\).

After time integration,

\[
\boxed{
g\left|\int_0^\tau V(Y^{\mathrm b})dt-
\int_0^\tau V(Y^{\mathrm c})dt\right|
\le192gN\tau R^3R_D.
}
\tag{14}
\]

## Fermionic cost

Let \(A_g(Y;t)\) be the one-particle Yukawa generator used in the monodromy note. Its normalization gives

\[
\|A_g(Y;t)\|_{\mathrm{op}}
\le2\sqrt g\sum_I\|Y_I(t)\|_{\mathrm{op}},
\]

\[
\|A_g(Y^{\mathrm b};t)-A_g(Y^{\mathrm c};t)\|_1
\le32N\sqrt g\sum_I\|D_I(t)\|_1.
\tag{15}
\]

The trace-norm estimate follows from
\(\|\operatorname{ad}D\|_1\le2N\|D\|_1\)
and the sixteen spin components. Restriction from all matrices to the traceless color space preserves this upper bound.

Thus the two path parameters appearing in the coupled-generator monodromy estimate satisfy

\[
\boxed{
M:=\int_0^\tau\max\{\|A_g(Y^{\mathrm b};t)\|,
\|A_g(Y^{\mathrm c};t)\|\}\,dt
\le18\tau R\sqrt g,
\qquad
L:=\int_0^\tau\|A_g(Y^{\mathrm b};t)-A_g(Y^{\mathrm c};t)\|_1dt
\le192N\tau\sqrt g\,R_D.
}
\tag{16}
\]

The monodromy note proves a bound proportional to \(ML+NM^2\), rather than \(L+NM\), because the trace of each first-order Yukawa insertion over spin is zero. For fixed \(\tau,R,R_D\), this is \(O(Ng)\).

More explicitly, let \(\gamma,\gamma_0>0\) be the good bulk and replacement-angle gaps from that note, and require

\[
g\le
\left[
\frac{\log(1+\min\{\gamma,\gamma_0\}/4)}{18\tau R}
\right]^2.
\tag{17}
\]

Its regularized root-factor comparison then applies to the coupled paths in (12). Combining that comparison with (14) bounds the absolute fermionic integrand times the quartic factor by the corresponding good-path modulus, the explicitly retained regularized antipodal root product, and

\[
\exp\!\left[O(NM^2+ML)+192gN\tau R^3R_D\right].
\tag{18}
\]

On \(R_D\le R_0\), the extra exponent is at most \(C_{\tau,R,R_0,\gamma,\gamma_0}Ng\). The statement is a finite-coupling estimate on the field event (12), with both free Gaussian marginals represented exactly.

## Remaining transfer

The coupling removes the need to compare two full \(N^2\)-dimensional Gaussian laws by a global entropy estimate. It also identifies a useful algebraic decomposition for further work. If \(Q\) denotes block-diagonal color matrices relative to the distinguished index and \(S\) denotes the corresponding off-diagonal row and column, then

\[
Q\,\operatorname{ad}(D_I)\,Q=0,
\qquad
S\,\operatorname{ad}(D_I)\,S=0.
\tag{19}
\]

Thus off-diagonal row fields couple these two color spaces without modifying the block-diagonal compression directly. An exact Euclidean Schur complement can exploit this fact, provided its determinant and thermal normalization are controlled.

Two steps still prevent (18) from being a theorem about the full singlet trace. First, (10) does not control its event after multiplication by the interacting insertion. Second, an estimate of a fermion-factor modulus cannot be substituted for a positive representation of the actual signed or complex path integral. A determinant forest expansion or another argument must retain those cancellations while treating the complementary field region. No interacting clustering theorem, nonzero-coupling pressure limit, or rank-uniform Taylor remainder is claimed here.
