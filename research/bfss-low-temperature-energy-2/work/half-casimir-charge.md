# Finite-source half-Casimir charge comparison

The scalar half-Casimir source admits an exact finite-source charged comparison. For color rank \(n\ge2\), \(d=n^2-1\), and every real \(a\),

\[
\boxed{
\mathcal Z_0^+(a)\le\mathcal Z_{\mathrm{ad}}^+(a)
\le d\,\cosh[(9n-10)a]\,\mathcal Z_0^+(a).
}
\tag{1}
\]

Here \(\mathcal Z_\lambda^+(a)\) is the full fermion multiplicity trace of \(e^{aC_+}\), with \(C_+\) the gauge Casimir of eight real adjoint Majorana species inside the sixteen-species BFSS fermion space. In the source scaling \(a=u/n\), the adjoint and singlet planar pressures differ by a quantity tending uniformly to zero on every compact real \(u\)-interval. No Taylor expansion or cylindrical approximation is used.

More generally, if the gauge representation \(\lambda\) occurs in \(r\) fundamental or antifundamental tensor factors, its upper comparison costs at most \(e^{5|u|r}\) at \(a=u/n\), apart from the standard dimension factor \(d_\lambda\). The result supplies a charge-linear finite-source bound for this scalar reference. It is not a bound for the full nine-direction operator \(C=\sum_{I,a}B_{Ia}^2\).

The [entry](../ENTRY.md) was reread in full. The proof uses the weight and current method of [fermion–carrier coupling](fermion-carrier-coupling.md), the actual half-module fusion decomposition in [positive effective gauge reference](effective-gauge-positivity.md#charged-intermediate-casimir), and a Majorana CAR isometry. All new deductions await independent review.

## Half-module trace

Split the sixteen real Majorana species into two groups of eight. The two Clifford modules are isomorphic gauge representations

\[
\mathcal R_4=\Lambda(\mathbb C^4\otimes\mathfrak{sl}_n\mathbb C)
=\bigoplus_\mu\mathbb C^{h_\mu}\otimes V_\mu,
\qquad
\mathcal F\simeq\mathcal R_4\otimes\mathcal R_4.
\tag{2}
\]

Let \(C_\pm\) be their commuting gauge Casimirs, \(T=C_++C_-\), and \(G^2\) the total gauge Casimir. Use

\[
C_2(\mathrm{ad})=2n,\qquad
C_2(\mathbf n)=\frac{n^2-1}{n},
\qquad
c_\mu=C_2(\mu).
\tag{3}
\]

Write \(\mathcal F=\bigoplus_\lambda V_\lambda\otimes A_\lambda\), \(d_\lambda=\dim V_\lambda\), and let \(N_{\mu\nu}^{\lambda}\) be the ordinary tensor-product multiplicity. The exact trace is

\[
\mathcal Z_\lambda^+(a)
=\operatorname{Tr}_{A_\lambda}e^{aC_+}
=\sum_{\mu,\nu}
h_\mu h_\nu N_{\mu\nu}^{\lambda}e^{ac_\mu}.
\tag{4}
\]

All sums are finite. The half character is
\(\det(1+\operatorname{Ad}g)^4\), which is real, so \(h_{\mu^*}=h_\mu\). Consequently the weighted character

\[
\phi_t(g)=\sum_\mu h_\mu e^{tc_\mu}\chi_\mu(g)
\tag{5}
\]

is real for every real \(t\), even though it need not be pointwise nonnegative.

Symmetrizing the source between the two halves gives

\[
\begin{aligned}
\mathcal Y_\lambda(a)
&=\operatorname{Tr}_{A_\lambda}e^{aT/2}\\
&=\sum_{\mu,\nu}h_\mu h_\nu N_{\mu\nu}^{\lambda}
e^{a(c_\mu+c_\nu)/2}\\
&=\int_{SU(n)}\overline{\chi_\lambda(g)}\,
\phi_{a/2}(g)^2\,dg.
\end{aligned}
\tag{6}
\]

The squared real character is nonnegative. Character projection therefore gives, for every real source,

\[
0<\mathcal Y_\lambda(a)\le d_\lambda\mathcal Y_0(a)
\quad\text{whenever }A_\lambda\ne0,
\qquad
\mathcal Y_0(a)=\mathcal Z_0^+(a).
\tag{7}
\]

The last equality holds because singlet fusion pairs \(\nu=\mu^*\), with equal Casimirs.

## Rank-linear fusion band

Every half-module highest weight satisfies \(\mu\le8\rho\), where
\(\rho_i=(n+1-2i)/2\). In coordinates of zero sum this implies

\[
-4(n-1)\le\mu_i\le4(n-1).
\tag{8}
\]

One way to see the support bound is to write every weight of the four-complex-adjoint exterior module as a sum of roots with coefficients between \(-4\) and \(4\). Subtracting it from \(8\rho=4\sum_{\alpha>0}\alpha\) leaves a nonnegative combination of positive roots.

For a fundamental carrier, the one-box tensor rule gives the current-contraction eigenvalue

\[
\frac12\left[
C_2(\mu+\varepsilon_i)-C_2(\mu)-C_2(\mathbf n)
\right]=\mu_i-i+1,
\qquad
\varepsilon_i=e_i-\frac1n(1,\ldots,1).
\tag{9}
\]

Thus the half-current contraction with a fundamental or antifundamental carrier is bounded below by \(-5(n-1)\) and above by \(4(n-1)\). Adding \(r\) factor bounds and restricting to a carrier \(E\) inside their tensor product proves

\[
-5(n-1)r\,1
\le\sum_a F_a^{(+)}\otimes R_a^{(E)}
\le4(n-1)r\,1.
\tag{10}
\]

The factor contractions need not commute; their valid operator inequalities can still be added.

Suppose \(h_\mu h_\nu N_{\mu\nu}^{\lambda}>0\), and choose a realization of \(\lambda\) in \(r\) fundamental or antifundamental factors. Frobenius reciprocity gives

\[
V_{\nu^*}\subset V_\mu\otimes V_{\lambda^*},
\qquad
V_{\mu^*}\subset V_\nu\otimes V_{\lambda^*}.
\tag{11}
\]

The conjugate carrier has the same Casimir and carrier degree. Applying the lower bound in (10) to both containments yields

\[
c_\nu-c_\mu\ge c_\lambda-10(n-1)r,
\qquad
c_\mu-c_\nu\ge c_\lambda-10(n-1)r.
\]

Consequently

\[
\boxed{
|c_\mu-c_\nu|\le D_\lambda,
\qquad
D_\lambda=10(n-1)r-c_\lambda.
}
\tag{12}
\]

For any present \(\lambda\), these same inequalities imply \(D_\lambda\ge0\). For the adjoint, \(r=2\), \(c_\lambda=2n\), so

\[
\boxed{|c_\mu-c_\nu|\le18n-20
\quad\text{on adjoint fusion pairs}.}
\tag{13}
\]

Both half factors' weight support is used here. Applying a one-sided carrier bound without the second containment in (11) would give the weaker constant \(18n-16\).

## Symmetric-source upper bound

The fusion coefficient in (4) is symmetric in \(\mu,\nu\). Therefore

\[
\mathcal Z_\lambda^+(a)
=\sum_{\mu,\nu}h_\mu h_\nu N_{\mu\nu}^{\lambda}
e^{a(c_\mu+c_\nu)/2}
\cosh\left[\frac a2(c_\mu-c_\nu)\right].
\tag{14}
\]

All summands are nonnegative. Equations (7), (12), and (14) prove

\[
\boxed{
\mathcal Y_\lambda(a)
\le\mathcal Z_\lambda^+(a)
\le\cosh(aD_\lambda/2)\mathcal Y_\lambda(a)
\le d_\lambda\cosh(aD_\lambda/2)\mathcal Z_0^+(a).
}
\tag{15}
\]

In particular, at \(a=u/n\),

\[
\boxed{
\mathcal Z_\lambda^+(u/n)
\le d_\lambda e^{5|u|r}\mathcal Z_0^+(u/n).
}
\tag{16}
\]

This holds for every real \(u\) and every present charge with the stated carrier realization. A sequence with \(r=o(n^2)\) therefore has a subplanar upper comparison cost, uniformly for \(u\) in a compact interval. This is an exact finite-source statement for \(C_+\), not a conclusion from matching a finite list of cumulants.

## Exact adjoint lower bound

Fix one Majorana flavor \(\alpha\) in the minus half. Let \(P_0\) project onto the full gauge-singlet space. Gauge covariance and irreducibility of the real adjoint imply

\[
P_0\psi_\alpha^a\psi_\alpha^bP_0
=\frac{\delta_{ab}}2P_0.
\tag{17}
\]

Indeed the operator-valued two-index tensor is invariant under the adjoint action, so each matrix element between singlets is a scalar multiple of \(\delta_{ab}\). Its diagonal value is fixed by \((\psi_\alpha^a)^2=1/2\).

Hence the map

\[
\mathcal S_\alpha:
V_{\mathrm{ad}}\otimes A_0\longrightarrow\mathcal F,
\qquad
\mathcal S_\alpha(e_a\otimes v)=\sqrt2\,\psi_\alpha^a v
\tag{18}
\]

is a gauge-equivariant isometry. It induces an isometry \(S_\alpha:A_0\to A_{\mathrm{ad}}\). The plus Casimir is even and acts only on the other half, so \([C_+,\psi_\alpha^a]=0\). Thus

\[
C_{+,\mathrm{ad}}S_\alpha=S_\alpha C_{+,0}.
\tag{19}
\]

The entire singlet spectrum of \(C_+\), with multiplicities, embeds into its adjoint multiplicity spectrum. For every real \(a\),

\[
\boxed{\mathcal Z_{\mathrm{ad}}^+(a)\ge\mathcal Z_0^+(a).}
\tag{20}
\]

This uses one isometric copy; it does not assert that fixed-degree Majorana maps generate the complete adjoint sector. Combining (15), (13), and (20) proves (1).

## Uniform planar comparison

For every fixed \(U<\infty\), equations (1) and (20) give

\[
0\le
\log\frac{\mathcal Z_{\mathrm{ad}}^+(u/n)}
{\mathcal Z_0^+(u/n)}
\le\log d+\log\cosh[(9-10/n)u]
\le\log d+9U
\quad(|u|\le U).
\tag{21}
\]

Consequently

\[
\boxed{
\sup_{|u|\le U}
\left|
\frac1{n^2}\log
\frac{\mathcal Z_{\mathrm{ad}}^+(u/n)}
{d\,\mathcal Z_0^+(u/n)}
\right|
\le\frac{\log d+9U}{n^2}
\longrightarrow0.
}
\tag{22}
\]

The same conclusion holds without the dimension normalization. This compares the planar pressures directly; it does not require that either individual planar pressure limit already exist.

## One-direction consequence

For any actual gamma direction,

\[
C_I=2T-G^2.
\tag{23}
\]

Writing \(\mathcal Z_\lambda^{I}(a)=\operatorname{Tr}_{A_\lambda}e^{aC_I}\), the commuting Casimirs give

\[
\mathcal Z_\lambda^{I}(a)=e^{-ac_\lambda}\mathcal Y_\lambda(4a).
\]

The squared-character bound (7) retains an explicit charge penalty:

\[
\boxed{
\mathcal Z_\lambda^{I}(a)
\le d_\lambda e^{-ac_\lambda}\mathcal Z_0^{I}(a)
\qquad(a\in\mathbb R).
}
\tag{24}
\]

For the adjoint, (15) and (20) also give

\[
\boxed{
\frac{e^{-2na}}{\cosh[2a(18n-20)]}
\le
\frac{\mathcal Z_{\mathrm{ad}}^{I}(a)}
{\mathcal Z_0^{I}(a)}
\le d\,e^{-2na}.
}
\tag{25}
\]

Thus the one-direction reference also has adjoint-singlet planar equivalence at every finite source \(a=u/n\).

There is a corresponding refinement of the full nine-direction Jensen-gap criterion. With the notation \(J_{\lambda,1}\) of [positive effective gauge reference](effective-gauge-positivity.md#full-operator-gap), the reference is \(9C_I\). Equation (24) therefore strengthens its comparison to

\[
\boxed{
\log\frac{\mathcal Z_\lambda(a)}
{d_\lambda\mathcal Z_0(a)}
\le J_{0,1}(a)-J_{\lambda,1}(a)-9ac_\lambda,
\qquad a\ge0.
}
\tag{26}
\]

The additional adjoint penalty at \(a=u/n\) is exactly \(-18u\). The gap difference in (26) remains uncontrolled at a general nonzero source.

## Five-direction reference

The same finite-source planar equivalence holds for every positive reference with \(p\le5\) directions. Put \(C^{(p)}=\sum_{I=1}^p C_I\), \(A_p=(9/p)C^{(p)}\), and let \(z_{\lambda,p}(a)=\operatorname{Tr}_{A_\lambda}e^{aC^{(p)}}\). The established [Gaussian-product positivity theorem](effective-gauge-positivity.md#effective-five-direction-positivity) gives

\[
z_{\mathrm{ad},p}(a)\le d\,z_{0,p}(a)
\qquad(a\ge0,\ p\le5).
\tag{27}
\]

For the lower bound, use the gauge-equivariant isometries \(S_\alpha\) from (18), now for all sixteen real flavors. Their images need not be mutually orthogonal. The Clifford scalar part of \(C^{(p)}\) is \(4pnd\); its remaining part has degree four. Averaging conjugation by all \(16d\) normalized Majoranas therefore gives the exact singlet compression

\[
\frac1{16}\sum_{\alpha=1}^{16}
S_\alpha^\dagger C^{(p)}_{\mathrm{ad}}S_\alpha
=\left(1-\frac1{2d}\right)C^{(p)}_0+2pn.
\tag{28}
\]

Here conjugation averaging multiplies a degree-four Clifford monomial by \(1-8/(16d)\). Compression trace Jensen, followed by convexity of the trace exponential over the sixteen compressions, yields

\[
z_{\mathrm{ad},p}(a)
\ge e^{2pan}\,
z_{0,p}\left(a\left[1-\frac1{2d}\right]\right).
\tag{29}
\]

The half-current weight bound gives \(C_\pm\le C_2(8\rho)=\frac{20}{3}nd\), hence
\(0\le C^{(p)}\le\frac{80p}{3}nd\).
For \(a\ge0\), comparison of the two source parameters in (29) consequently gives

\[
\log\frac{z_{\mathrm{ad},p}(a)}{z_{0,p}(a)}
\ge-\frac{34p}{3}an.
\tag{30}
\]

At source \(u/n\) for \(A_p=(9/p)C^{(p)}\), the bounds become

\[
\boxed{
-102u
\le
\log
\frac{\operatorname{Tr}_{A_{\mathrm{ad}}}e^{(u/n)A_p}}
{\operatorname{Tr}_{A_0}e^{(u/n)A_p}}
\le\log d,
\qquad
u\ge0,\quad1\le p\le5.
}
\tag{31}
\]

After division by \(n^2\), both the dimension-normalized and unnormalized adjoint-singlet pressure differences therefore vanish uniformly on compact nonnegative \(u\)-intervals.

There is a one-sided finite-source constraint on the full-operator Jensen gaps. The CAR lower estimate (30) also applies at \(p=9\), giving
\(D_{\mathrm{full}}(u):=\log[\mathcal Z_{\mathrm{ad}}(u/n;C)/\mathcal Z_0(u/n;C)]\ge-102u\).
If \(D_{\mathrm{ref},p}(u)\) denotes the corresponding ratio for \(A_p\), then
\(J_{\mathrm{ad},p}(u/n)-J_{0,p}(u/n)=D_{\mathrm{ref},p}(u)-D_{\mathrm{full}}(u)\).
Thus (31) and the stronger one-axis upper bound (24) give

\[
\boxed{
\begin{aligned}
J_{\mathrm{ad},p}(u/n)-J_{0,p}(u/n)
&\le\log d+102u,\qquad 1\le p\le5,\\
J_{\mathrm{ad},1}(u/n)-J_{0,1}(u/n)
&\le\log d+84u,
\qquad u\ge0.
\end{aligned}
}
\tag{31a}
\]

These bounds are subplanar uniformly on compact source intervals. They bound the charged gap above by the singlet gap plus a small cost; the full charged upper comparison requires control in the opposite direction.

## Pressure limit transfer

The independently established [positive Casimir tilt](casimir-positive-tilt.md) proves

\[
h_{0,n}^+(u):=\frac1{n^2}
\log\frac{\mathcal Z_0^+(u/n)}{m_0}
\longrightarrow h^+(u)
\qquad(u\ge0),
\tag{32}
\]

uniformly on compact source intervals. The exact isometry and free character comparison give \(1\le m_{\mathrm{ad}}/m_0\le d\). Subtracting this zero-source normalization in (21) therefore transfers the limit:

\[
\boxed{
h_{\mathrm{ad},n}^+(u):=
\frac1{n^2}\log
\frac{\mathcal Z_{\mathrm{ad}}^+(u/n)}{m_{\mathrm{ad}}}
\longrightarrow h^+(u)
}
\tag{33}
\]

uniformly on every compact nonnegative \(u\)-interval. This is a full-sequence adjoint pressure limit, not only equality of possible subsequential limits.

The same limit holds with \(C_+\) replaced by \(T/2\). Indeed (15), (20), and (7) bound
\(\mathcal Y_{\mathrm{ad}}(u/n)/\mathcal Y_0(u/n)\)
between \(1/\cosh[(9-10/n)u]\) and \(d\), while
\(\mathcal Y_0=\mathcal Z_0^+\).
For \(A_1=9C_I=18T-9G^2\), it follows that

\[
\boxed{
\begin{aligned}
\frac1{n^2}\log
\frac{\operatorname{Tr}_{A_0}e^{(u/n)A_1}}{m_0}
&\longrightarrow h^+(36u),\\
\frac1{n^2}\log
\frac{\operatorname{Tr}_{A_{\mathrm{ad}}}e^{(u/n)A_1}}
{m_{\mathrm{ad}}}
&\longrightarrow h^+(36u).
\end{aligned}
}
\tag{34}
\]

The factor \(36\) is exact: on singlets \(T=2C_+\), while on the adjoint sector the additional factor \(e^{-18u}\) contributes only \(-18u/n^2\) to the normalized logarithm. Convergence in (34) is again uniform on compact nonnegative source intervals.

## Full-operator source dilation

There is also a weaker unconditional upper comparison for the full nine-direction operator. The operator \(C\) is the spatial average of \((9/5)C^{(5)}\), and \(C^{(5)}\le C\). Sector trace convexity, five-direction positivity, and trace-exponential monotonicity therefore give

\[
\begin{aligned}
\mathcal Z_\lambda(a;C)
&\le\mathcal Z_\lambda(9a/5;C^{(5)})\\
&\le d_\lambda\mathcal Z_0(9a/5;C^{(5)})\\
&\le d_\lambda\mathcal Z_0(9a/5;C),
\qquad a\ge0.
\end{aligned}
\tag{35}
\]

The last step uses eigenvalue monotonicity on the singlet space; it does not assume that the exponential is operator monotone. The source is enlarged by \(9/5\), so (35) is not a same-source charged-to-singlet comparison.

The full operator does retain the same-source adjoint lower bound: (28)–(30) remain valid at \(p=9\). Combining that bound with (35) gives

\[
\boxed{
e^{-102u}\mathcal Z_0(u/n;C)
\le\mathcal Z_{\mathrm{ad}}(u/n;C)
\le d\,\mathcal Z_0(9u/(5n);C),
\qquad u\ge0.
}
\tag{36}
\]

Only the upper comparison in (36) changes the source.

## Scope

Equations (16), (22), (25), and (31) are finite-source statements, not susceptibility expansions. The scalar half-Casimir has a charge-linear upper cost for arbitrary carriers and an exact adjoint lower embedding. The one- through five-direction references have adjoint-singlet planar equivalence at every fixed nonnegative source. Equations (33)–(34) additionally transfer the proved scalar pressure limit to the adjoint half-Casimir, symmetric-half, and one-direction references.

The full nine-direction operator is not a function of \(C_+\) alone and does not commute with the minus-half Majorana used in (19). It has the same-source adjoint lower bound in (36), while its upper comparison still retains either the Jensen-gap difference in (26) or the source dilation in (35). None of these auxiliary results by itself proves full effective twisted positivity, a same-source full BFSS charged-trace domination, or the prescribed low-temperature coefficient.
