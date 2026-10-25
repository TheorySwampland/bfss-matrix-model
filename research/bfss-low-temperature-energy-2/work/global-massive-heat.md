# Global massive heat

The entire massive BFSS operator has a physical heat upper bound whose infrared mass power is \(9(n-1)\). A countable radial IMS isometry transfers the full-space form to bounded Dirichlet annuli, and their original mass floors make the sum converge. The rank cost remains \(Cn^2\log(\mathrm e+n)\).

The [entry](../ENTRY.md) was read in full, and the Markdown style skill was applied. The analytic input is [global Dirichlet ball heat](global-dirichlet-ball-heat.md). The scalar regulator is the original \(H(m^2)=H_0+m^2W\), \(W=n|X|^2/2\), as defined in [scalar mass Laplace](scalar-mass-laplace.md). This is a new full-space form comparison, not an inference from a heat trace with a spatial cutoff. These deductions have not undergone independent review.

## Full-space theorem

Let \(n\ge2\), \(m>0\), and \(\beta\ge\beta_0>0\). On the full configuration space
\(\mathcal V_n=\operatorname{Herm}_0(n)^9\), retain the original operator

\[
H_{n,m}=H_{n,0}+V_m,
\qquad
V_m(X)=\frac{nm^2}{2}|X|^2,
\qquad
H_{n,0}\succeq0.
\tag{1}
\]

The massless operator includes all nine momenta, the quartic potential, and the complete original fermion module \(\mathscr F_n\). No additive energy subtraction is made.

Let \(\mathscr V\) be any unitary \(SU(n)\)-module, and let \(\mathsf A\ge0\) have spectral projections commuting with that representation and finite \(\operatorname{Tr}_{\mathscr V}e^{-\beta\mathsf A}\). Put \(q_n=9(n-1)\). Then

\[
\boxed{
\operatorname{Tr}_{(L^2(\mathcal V_n)\otimes\mathscr F_n\otimes\mathscr V)^{SU(n)}}
e^{-\beta(H_{n,m}\otimes I+I\otimes\mathsf A)}
\le
e^{C_{\beta_0}n^2\log(\mathrm e+n)}
(1+m^{-1})^{q_n}
\operatorname{Tr}_{\mathscr V}e^{-\beta\mathsf A}.
}
\tag{2}
\]

For \(0<m\le1\), changing only the constant gives

\[
\boxed{
Z_{n,m,\mathrm{phys}}(\beta;\mathsf A)
\le
e^{C_{\beta_0}n^2\log(\mathrm e+n)}
m^{-9(n-1)}
\operatorname{Tr}_{\mathscr V}e^{-\beta\mathsf A}.
}
\tag{3}
\]

The constants are independent of \(n,m,\beta\ge\beta_0\), and the auxiliary representation. The auxiliary thermal weight remains at its original \(\beta\).

## Radial partition

Use the normalized radius \(\rho(X)=|X|/\sqrt n\). Choose a fixed smooth nondecreasing function \(\theta:[0,1]\to[0,\pi/2]\), equal to \(0\) near \(0\) and to \(\pi/2\) near \(1\).

For \(\rho\le1\), set \(\chi_0=1\) and all other \(\chi_j=0\). On each interval \(2^k\le\rho\le2^{k+1}\), \(k\ge0\), put

\[
t=\log_2\rho-k,
\qquad
\chi_k=\cos\theta(t),
\qquad
\chi_{k+1}=\sin\theta(t),
\qquad
\chi_j=0\quad(j\ne k,k+1).
\tag{4}
\]

The endpoint plateaus make these globally smooth radial functions, including at the origin. They form a locally finite partition with

\[
\sum_{j\ge0}\chi_j^2=1,
\qquad
\sum_{j\ge0}|\nabla_X\chi_j|^2
\le\frac{C}{n}\mathbf1_{\{\rho\ge1\}}.
\tag{5}
\]

Indeed, inside a transition interval the gradient sum is exactly
\(\theta'(t)^2/[n\rho^2(\log2)^2]\). Every \(\chi_j\) is gauge invariant. Its support is compactly contained in the following invariant open region:

\[
\Omega_0=\{\rho<2\},
\qquad
\Omega_j=\{2^{j-1}<\rho<2^{j+1}\},\quad j\ge1.
\tag{6}
\]

Thus multiplication by \(\chi_j\) puts compactly supported smooth source vectors in the Dirichlet form core of \(\Omega_j\). The map
\[
U\Psi=(\chi_j\Psi)_{j\ge0}
\]
is an isometry into the Hilbert direct sum of the corresponding joint physical spaces. It preserves the full \(SU(n)\) constraint.

## Temperature and form comparison

The original nonnegative massless operator permits the form inequality

\[
\beta(H_{n,m}\otimes I+I\otimes\mathsf A)
\succeq
\beta_0H_{n,0}\otimes I
+\beta V_m\otimes I+I\otimes\beta\mathsf A.
\tag{7}
\]

Warm only \(H_{n,0}\) in this step. In particular, both the mass coefficient and the auxiliary factor still carry \(\beta\).

On \(\Omega_j\), the original scalar mass has lower floor

\[
\mu_0=0,
\qquad
\mu_j=\frac{n^2m^2}{8}4^j\quad(j\ge1).
\tag{8}
\]

Let
\[
D_j=\beta_0H_{n,0}^{\Omega_j,\mathrm{Dir}}\otimes I
+\beta\mu_j I+I\otimes\beta\mathsf A,
\qquad
D_{\oplus}=\bigoplus_{j\ge0}D_j,
\]
on the joint physical subspaces. The ordinary kinetic coefficient is \(1/(2n)\). Therefore the IMS identity, (5), and the unchanged multiplicative potentials give

\[
\boxed{
\beta(H_{n,m}\otimes I+I\otimes\mathsf A)
\succeq U^*D_{\oplus}U-\varepsilon_n I,
\qquad
0\le\varepsilon_n\le C\beta_0/n^2.
}
\tag{9}
\]

This is a comparison of quadratic forms under an isometry, not a claim that the range of \(U\) reduces \(D_{\oplus}\).

For completeness, first apply the identity on compactly supported smooth vectors, where only finitely many \(\chi_j\) occur. The nonnegative massless form is the average of the complete supercharge norms. The product rule for each supercharge, \(\sum_j\chi_j\nabla\chi_j=0\), and (5) give the same finite IMS identity and uniform error there. Approximate a vector in the source form domain by this core. The uniform derivative bound and the nonnegative local forms show that \(U\) maps the closed source form domain into the direct-sum form domain and that (9) persists on the closure. The mass and auxiliary terms split exactly because \(\sum_j\chi_j^2=1\).

## Dirichlet sum and spectral comparison

Apply the ball theorem at inverse temperature \(\beta_0\) with auxiliary operator \((\beta/\beta_0)\mathsf A\). Region \(\Omega_0\) is contained in the radius-\(2\) normalized ball, and \(\Omega_j\) is contained in the radius-\(2^{j+1}\) ball. Hence, with \(q=q_n\),

\[
\begin{aligned}
\operatorname{Tr}e^{-D_{\oplus}}
&=\sum_{j\ge0}\operatorname{Tr}e^{-D_j}\\
&\le
e^{C_{\beta_0}n^2\log(\mathrm e+n)}C_1^q
\left[
1+\sum_{j\ge1}2^{qj}
\exp\!\left(-\frac{\beta n^2m^2}{8}4^j\right)
\right]
\operatorname{Tr}_{\mathscr V}e^{-\beta\mathsf A},
\end{aligned}
\tag{10}
\]

where \(C_1\) is universal. The mass floor in (8) belongs to the actual annular Dirichlet source. No mass estimate is imposed on an enlarged ball.

The series in (10) is finite, as quantified below. It follows that \(D_{\oplus}\) has compact resolvent. Equation (9) then gives the heat trace comparison

\[
Z_{n,m,\mathrm{phys}}(\beta;\mathsf A)
\le e^{\varepsilon_n}\operatorname{Tr}e^{-D_{\oplus}}.
\tag{11}
\]

This implication can be justified without presupposing full-space heat finiteness. For every finite-dimensional source subspace, \(U\) preserves dimension and norm, and (9) bounds its Rayleigh quotients below by those of \(D_{\oplus}\), minus \(\varepsilon_n\). The variational spectral counting principle therefore bounds the source counting function by that of \(D_{\oplus}\) shifted by \(\varepsilon_n\). In particular, its counting function is finite at each energy, its resolvent is compact, and the eigenvalue-by-eigenvalue comparison gives (11). This also handles an infinite-dimensional auxiliary space with finite thermal trace.

## Dyadic Gaussian estimate

Let \(q\ge9\) and \(a>0\). The function
\[
f(t)=e^{qt-ae^{2t}}
\]
is unimodal. Comparing its values on the lattice \(t=j\log2\) to its integral on the two monotone sides gives

\[
\begin{aligned}
\sum_{j\ge1}2^{qj}e^{-a4^j}
&\le 2\sup_{t\in\mathbb R}f(t)
+\frac1{\log2}\int_{\mathbb R}f(t)\,dt\\
&=
a^{-q/2}
\left[
2\left(\frac{q}{2\mathrm e}\right)^{q/2}
+\frac{\Gamma(q/2)}{2\log2}
\right]\\
&\le (Cq/a)^{q/2}.
\end{aligned}
\tag{12}
\]

The integral uses the substitution \(u=ae^{2t}\). The final elementary Gamma estimate follows, for \(s=q/2\ge1\), by bounding \(u^{s-1}e^{-u/2}\) by its maximum and integrating the remaining \(e^{-u/2}\). The constants are absolute.

Set \(a=\beta n^2m^2/8\). Since \(q=9(n-1)\le9n\) and \(\beta\ge\beta_0\), equation (12) yields

\[
\sum_{j\ge1}2^{qj}e^{-a4^j}
\le
\left(\frac{C\sqrt q}{\sqrt\beta\,n\,m}\right)^q
\le (C_{\beta_0}/m)^q.
\tag{13}
\]

Increase \(C_{\beta_0}\) to be at least one. For every \(m>0\) and \(q\ge1\),

\[
1+(C_{\beta_0}/m)^q
\le (1+C_{\beta_0}/m)^q
\le C_{\beta_0}^q(1+m^{-1})^q.
\tag{14}
\]

Combining (10)–(14), and absorbing \(C^q\) and \(e^{\varepsilon_n}\) into the rank term, proves (2). For \(0<m\le1\), one may instead use
\[
1+(C_{\beta_0}/m)^q\le2C_{\beta_0}^q m^{-q},
\]
which proves (3).

## Comparison with the existing mass bound

At every fixed positive mass, the earlier bound already had an extensive \(n^2\) rank cost. For example, [scalar mass Laplace](scalar-mass-laplace.md), equation (24), with \(\varepsilon=1/2\), gives without an auxiliary factor

\[
\log Z_{n,m,\mathrm{phys}}(\beta)
\le
8d\log2+\frac{240\beta d}{m^2}
-\frac{9\beta dm}{2}
-9d\log(1-e^{-\beta m/2}),
\qquad d=n^2-1.
\tag{15}
\]

Here the fermion-singlet multiplicity was bounded by the full dimension \(2^{8d}\). Thus (15) is \(C_{\beta,m}n^2\) at fixed \(m>0\). The new theorem does not improve that rank dependence.

Its new content is the fixed-rank infrared upper power. As \(m\downarrow0\), (3) grows at most as \(m^{-9(n-1)}\) times a mass-independent factor. The earlier comparison paid an exponential \(e^{C\beta n^2/m^2}\) and an oscillator mass power \(9(n^2-1)\). The new exponent is the dimension of the commuting tracefree diagonal configuration space. No matching lower bound or exact mass asymptotic is asserted.

The comparison is for the actual full-space massive operator and the original joint physical trace. The remaining \(n^2\log n\) rank loss prevents an extensive planar conclusion from this estimate alone.
