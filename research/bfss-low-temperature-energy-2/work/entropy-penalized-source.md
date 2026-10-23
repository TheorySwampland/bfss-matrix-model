# Entropy penalized source

Weighting the centroid penalty by block entropy gives an actual rank-uniform source comparator using only the normalized color second moment. No fixed-size cover of an unbounded eigenvalue cloud and no one-particle fourth-moment assumption is needed. The penalty still separates every active atom's distinct centers and suppresses the full Gaussian contact at coincidence.

The [entry](../ENTRY.md) was read in full. This modifies the penalty in [penalized centroid source](penalized-centroid-source.md), while retaining its conditional-expectation projections and normalized Moreau construction. The complete current is transferred through [orthogonal source Gibbs transfer](orthogonal-source-gibbs-transfer.md). No estimate of the retained source's entire current is asserted.

## Entropy envelope

For an orthogonal color decomposition \(\mathcal P=(P_1,\ldots,P_k)\), let \(n_p=\operatorname{rank}P_p\), \(\omega_p=n_p/N\), and

\[
\mathsf H(\mathcal P)=-\sum_p\omega_p\log\omega_p,
\qquad
(\Pi_{\mathcal P}X)_I
=\sum_p\frac{\operatorname{Tr}(P_pX_I)}{n_p}P_p.
\tag{1}
\]

Use natural logarithms. Define

\[
\Phi_\kappa(Z)
=\sup_{\mathcal P}
\left\{\frac12|\Pi_{\mathcal P}Z|^2
-\kappa N\mathsf H(\mathcal P)\right\},
\qquad \kappa>0.
\tag{2}
\]

At each finite rank this is a maximum over finitely many rank patterns and compact unitary families. It is finite, convex, even, gauge invariant and spatially invariant, with \(0\le\Phi_\kappa\le|Z|^2/2\). The one-block projection gives its zero branch.

Fix \(\lambda>0\), set

\[
Z=\operatorname{prox}_{\lambda\Phi_\kappa}(X),
\qquad q=\nabla(\Phi_\kappa)_\lambda(X),
\qquad X=Z+\lambda q,
\qquad B=(1+\lambda)q,
\tag{3}
\]

and write \(\mathsf L=(1+\lambda)/\lambda\). Then \(B\) is a global odd equivariant convex gradient, \(B(0)=0\), and \(0\le DB\le\mathsf L I\) almost everywhere.

Every active centroid \(C=\Pi_{\mathcal P}Z\) satisfies \(Z\cdot C=|C|^2\). The source-budget proof for the count penalty uses only this identity and nonnegativity of the penalty, so it gives, for every comparison partition \(\mathcal P_0\),

\[
\boxed{
\begin{aligned}
0\le|X-B|^2
&\le X\cdot(X-B)\\
&\le|X-\Pi_{\mathcal P_0}X|^2
+2(1+\lambda)\kappa N
\left[\mathsf H(\mathcal P_0)
-\mathbb E_{\rm act}\mathsf H(\mathcal P)\right]\\
&\le|X-\Pi_{\mathcal P_0}X|^2
+2(1+\lambda)\kappa N\mathsf H(\mathcal P_0).
\end{aligned}
}
\tag{4}
\]

The active expectation is at the proximal point. This formula includes all active mixtures. On a single-active smooth branch, \(B=\Pi_{\mathcal P}X\) is the actual block centroid and the first inequality is an equality.

## Comparator from the second moment

Choose any nearest commuting tuple \(C\) to the original \(X\), with joint eigenvalue vectors \(c_i\in\mathbb R^9\). Let

\[
w(X)=\frac{|X|^2}{2N},
\qquad
e(X)=\frac{d_{\mathcal M}(X)^2}{2N}.
\tag{5}
\]

Orthogonality to the diagonal tuple space gives \(|C|^2\le|X|^2\). Partition the \(c_i\) by cubes of side \(L>0\), centered at \(Lk\), \(k\in\mathbb Z^9\). Let \(\pi_k\) be the fraction of colors in cube \(k\), and use their actual centroids to define \(\Pi_{\mathcal P_0}X\). Then

\[
\frac{|X-\Pi_{\mathcal P_0}X|^2}{2N}
\le e(X)+\frac98L^2.
\tag{6}
\]

This uses the coordinate variance bound \(L^2/4\) in each cube and the orthogonality of \(X-C\) to all diagonal tuples.

The label distribution has the elementary moment bound

\[
M_2:=\sum_k\pi_k|k|^2
\le\frac{2}{NL^2}\sum_i|c_i|^2+\frac92
\le\frac{4w(X)}{L^2}+\frac92.
\tag{7}
\]

For \(0<t\le1\), compare \(\pi\) to the discrete Gaussian proportional to \(e^{-t|k|^2}\). Nonnegativity of relative entropy and
\(\sum_{m\in\mathbb Z}e^{-tm^2}\le1+\sqrt{\pi/t}\)
give

\[
\mathsf H(\pi)
\le tM_2+9\log(1+\sqrt\pi)+\frac92\log(1/t).
\tag{8}
\]

Take \(t=(1+M_2)^{-1}\). Absorbing fixed numerical factors from (7) yields the dimension-nine entropy bound

\[
\boxed{
\mathsf H(\mathcal P_0)=\mathsf H(\pi)
\le C_9+\frac92\log\left(1+\frac{w(X)}{L^2}\right).
}
\tag{9}
\]

The number of occupied cubes may depend on \(N\) and may be as large as \(N\). Its entropy cost is nevertheless bounded by (9). This is why sparse far-out colors do not require an additional tail assumption in this construction.

Set \(L^2=\kappa\) in (6)–(9). The comparison budget (4) becomes the pointwise, rank-uniform result

\[
\boxed{
\frac{|X-B(X)|^2}{2N}
\le\frac{X\cdot(X-B(X))}{2N}
\le e(X)+C_\lambda\kappa
\left[1+\log\left(1+\frac{w(X)}\kappa\right)\right].
}
\tag{10}
\]

This bound uses the actual radius of the original configuration, not a bound on the maximum joint eigenvalue.

## Gaussian and actual current transfer

Smooth \(B\) with covariance \(a_0I/(2N)\), and denote the result by \(\overline B\). Hold the comparator from (6) fixed while averaging at each original \(X\). The Gaussian source calculation in the preceding note gives

\[
\boxed{
\max\left\{
\frac{|X-\overline B|^2}{2N},
\frac{|X\cdot(X-\overline B)|}{2N}
\right\}
\le e(X)+C_\lambda\kappa
\left[1+\log\left(1+\frac{w(X)}\kappa\right)\right]
+C_\lambda a_0.
}
\tag{11}
\]

In the actual physical Gibbs state, Jensen's inequality for the logarithm therefore bounds both the squared source norm \(d_E^2\) and \(|q_E|\) by

\[
\mathcal E_{\kappa,a_0}
:=\langle e\rangle+C_\lambda\kappa
\left[1+\log\left(1+\frac{\langle w\rangle}\kappa\right)\right]
+C_\lambda a_0.
\tag{12}
\]

Using the complete arithmetic–Duhamel Ward comparison gives the genuine actual-state inequality

\[
\boxed{
\frac{|k_N(X)-k_N(\overline B)|}{s}
\le\beta\mathcal E_{\kappa,a_0}
+\frac{\beta^2}{2}\mathfrak r_N
\sqrt{\mathcal E_{\kappa,a_0}},
\qquad
\mathfrak r_N\le\sqrt{t_N}+2\sqrt{v_N}.
}
\tag{13}
\]

Every partition boundary remains in this complete current. No derivative of the comparison partition has been introduced.

The established actual estimates are

\[
\langle e\rangle\le C_I s^{-1+\varepsilon}\ell(s)^{1-\varepsilon},
\qquad
\langle w\rangle\le C_I\frac{\ell(s)}s,
\qquad
\mathfrak r_N\le C_I s^{-1/4}\ell(s)^{1/4},
\quad \varepsilon=\frac1{8748}.
\tag{14}
\]

Thus \(\kappa=s^{-\delta}\), \(a_0=s^{-\eta}\), with
\(0\le\eta<\delta<1\), make the right side of (13) integrable in \(s\) near zero, uniformly in rank on compact positive inverse-temperature intervals. In particular,

\[
\mathcal E_{\kappa,a_0}
\le C_I\left[
s^{-1+\varepsilon}\ell(s)^{1-\varepsilon}
+s^{-\delta}\ell(s)+s^{-\eta}\right]
=o(s^{-1}).
\tag{15}
\]

This closes the actual comparator problem for the entropy penalty. It does not retroactively supply a fixed-center-count comparator for the different penalty \(\kappa N(k-1)\).

## Active separation

For an active partition at the proximal input, merge two blocks of ranks \(n_p,n_q\), and put \(r=n_p/(n_p+n_q)\). The penalty decrease is
\(\kappa(n_p+n_q)h(r)\), where
\(h(r)=-r\log r-(1-r)\log(1-r)\).
The projection energy loss is \(n_pn_q|c_p-c_q|^2/[2(n_p+n_q)]\). Active optimality proves

\[
\boxed{
|c_p-c_q|^2
\ge\frac{2\kappa h(r)}{r(1-r)}
\ge4\kappa.
}
\tag{16}
\]

The last inequality follows from \(-\log r\ge1-r\) and its counterpart. The stronger constant \(8\kappa\log2\) is available, but is unnecessary here. Every active atom has this positive gap; its scaled output atom has a gap multiplied by \(1+\lambda\). An active mixture need not be commuting, and no corresponding gap is asserted for that mixture.

## Coincident plateau

Write \(m_p=(\operatorname{Tr}(P_pY_I)/n_p)_I\) and \(M_Y^2=\sum_I\|Y_I\|_{\rm op}^2\). Since \(\sum_p\omega_pm_p=0\),

\[
\begin{aligned}
\frac{|\Pi_{\mathcal P}Y|^2}{N}
&=\frac12\sum_{p,q}\omega_p\omega_q|m_p-m_q|^2\\
&\le2M_Y^2\left(1-\sum_p\omega_p^2\right)
\le2M_Y^2\mathsf H(\mathcal P).
\end{aligned}
\tag{17}
\]

The final inequality again uses \(-\log x\ge1-x\). Consequently every nonzero branch of (2) is negative whenever \(M_Y^2<\kappa\), and

\[
\boxed{
\sum_I\|Y_I\|_{\rm op}^2<\kappa
\quad\Longrightarrow\quad
\Phi_\kappa(Y)=0,\qquad B(Y)=0.
}
\tag{18}
\]

The Gaussian net and Stein argument from the count-penalty note now applies with this threshold. It gives universal positive constants \(c,C\) such that

\[
\boxed{
\frac{\operatorname{Tr}D\overline B(0)}{N^2}
\le C_\lambda\exp\left(-cN\frac\kappa{a_0}\right)
\qquad\text{if }\kappa/a_0\ge C.
}
\tag{19}
\]

This is the full Gaussian contact at the coincident tuple. It uses all Gaussian directions, including noncommuting ones. The choices following (14) satisfy \(\kappa/a_0\to\infty\).

## Scope

Equations (10)–(15) provide the previously missing rank-uniform actual comparator and a complete current replacement with integrable error. Equations (16) and (19) retain active-atom separation and the coincident Gaussian plateau. They do not prove that the retained current is small, that its signed temperature difference has the required limit, or that every moving-block contact is small. The remaining task is the actual complete current of this entropy-penalized source, including active partition transitions and the width-scale cancellation identified in the centroid example.
