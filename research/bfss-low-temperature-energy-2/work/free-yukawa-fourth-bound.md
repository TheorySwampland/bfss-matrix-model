# Uniform fourth Yukawa bound

The fourth connected Yukawa coefficient in the actual free BFSS singlet thermal trace has the required planar magnitude at fixed positive occupation:

\[
\boxed{
|a_{4,N}(\tau)|
\le C(\tau^2+\tau)(N^2-1),
\qquad N\ge2,\quad \tau\ge\log32.
}
\tag{1}
\]

The constant is independent of rank and oscillator inverse temperature in this range. The bound retains all fermions and the simultaneous boson–fermion gauge projection. It resolves the finite-occupation fourth-coefficient estimate left open in [fourth Yukawa coefficient](free-yukawa-fourth-coefficient.md).

The coefficient is for the pure Yukawa deformation \(H_0+\lambda F\). This is a bound on a trace derivative at \(\lambda=0\); it does not prove a rank limit of that derivative, a uniform interacting remainder, or the mixed quartic–Yukawa coefficient of the physical family \(H_0+\sqrt gF+gV\).

The [entry](../ENTRY.md) was read in full. This note collects the exact decomposition and the separate bounds proved in the sources below. The mathematical deductions await independent review.

## Exact coefficient

Put \(d=N^2-1\), let \(Q\) be boson occupation, and work throughout on the physical singlet space. Define

\[
H_0=Q+\frac92d,
\qquad C=\sum_{I,a}a_{Ia}B_{Ia},
\qquad F=\frac{C+C^\dagger}{\sqrt{2N}},
\]

\[
Z_Y(\lambda,\tau)
=\operatorname{Tr}_{\mathrm{phys}}
e^{-\tau(H_0+\lambda F)},
\qquad
a_{4,N}(\tau)
=\frac1{4!}\left.\partial_\lambda^4\log Z_Y(\lambda,\tau)\right|_{\lambda=0}.
\tag{2}
\]

For \(q=e^{-\tau}\), write \(\langle\cdot\rangle_q\) for the actual free physical expectation. Set

\[
D=[C,C^\dagger],
\qquad K=[C^\dagger,[C,D]].
\]

The [ordered thermal identity](free-yukawa-fourth-coefficient.md#exact-thermal-identity) is

\[
\boxed{
a_{4,N}(\tau)
=\frac{\tau^2\operatorname{Var}_q(D)-\tau\langle K\rangle_q}{8N^2}.
}
\tag{3}
\]

It includes the disconnected subtraction required by the logarithm. The existence of the finite-rank derivative and the operator-domain justification are given in that source.

## Full ladder variance

Write \(S_9=\sum_{I,a}B_{Ia}^2\) and \(C_{\mathrm F}=Q_{\mathrm F}^2\). The exact ladder algebra and free spatial-flavor reflection give

\[
D=S_9-C_{\mathrm F}+\mathcal R,
\qquad
\operatorname{Var}_q(D)
=\operatorname{Var}_q(S_9-C_{\mathrm F})
+\langle\mathcal R^2\rangle_q.
\tag{4}
\]

The reflection removes the cross covariance; it does not remove the nonnegative second term. Define the centered intermediate Casimir

\[
Z=C_++C_--\frac7{15}C_{\mathrm F}-\frac{32}{15}Nd.
\tag{5}
\]

The [fermion fluctuation identity](free-fermion-casimir-fluctuation.md) then gives

\[
\operatorname{Var}_q(S_9-C_{\mathrm F})
=54\langle Z^2\rangle_q
+\frac{64}{25}\operatorname{Var}_q(C_{\mathrm F}).
\tag{6}
\]

The three terms in (4)–(6) have separate actual-state estimates:

| Contribution | Uniform bound | Source |
| --- | --- | --- |
| Non-scalar flavor part | \(54\langle Z^2\rangle_q\le(2016/5)C_4N^2d\) | [Positive twisted Casimir identity](free-fermion-casimir-fluctuation.md#positive-twisted-identity) |
| Gauge Casimir | \(\operatorname{Var}_q(C_{\mathrm F})\le C_{\mathrm G}qN^4\) | [Free gauge Casimir variance](free-gauge-casimir-variance.md) |
| Bosonic-flavor remainder | \(\langle\mathcal R^2\rangle_q\le1728C_2N^2d\,q/(1-q)^2\) | [Free Yukawa flavor remainder](free-yukawa-flavor-remainder.md) |

Here \(C_2,C_4\) are the explicit rank-uniform inverse-cosine moment constants from [free holonomy antipodal moment](free-holonomy-antipodal-moment.md), valid for \(q\le1/4\). The gauge constant \(C_{\mathrm G}\) is explicit in its source and valid for \(q\le1/32\). Its proof uses the exact smooth bosonic insertion, conditional Brascamp–Lieb, and exponentially small noncluster probability to recover the full law. No boson–fermion factorization is used in any of the three rows.

Since \(N^4\le(4/3)N^2d\) for \(N\ge2\), define

\[
V(q)=\frac{2016}{5}C_4
+\frac{256}{75}C_{\mathrm G}q
+1728C_2\frac q{(1-q)^2}.
\tag{7}
\]

Equations (4)–(6) imply

\[
\boxed{
0\le\operatorname{Var}_q(D)\le N^2d\,V(q),
\qquad N\ge2,\quad0\le q\le1/32.
}
\tag{8}
\]

The upper bound is connected: it controls the actual variance, not merely the uncentered fourth moment of the Yukawa vertex.

## Full nested term

The [thermal nested bound](free-yukawa-thermal-nested-bound.md) proves

\[
\boxed{
\left|\langle K\rangle_q-\frac{5952}{5}N^2d\right|
\le C_{\mathrm K}qN^2d,
\qquad N\ge2,\quad0\le q\le1/4.
}
\tag{9}
\]

Its proof normal orders the full operator and expands its nested commutators into connected contractions of four cubic matrix vertices. Each connected color graph has at most four index loops after the compensating factors from every traceless covariance correction. Uniform fourth pair inverse moments control the remaining fermionic factors under the actual positive holonomy law. Every non-vacuum bosonic contraction supplies a factor \(q\).

The vacuum-compressed operator itself is evaluated in the current fermion marginal, including its charged sectors. Its exact flavor average differs from \((5952/5)N^2d\) by \(-(363/5)N\langle C_{\mathrm F}\rangle_q\); the existing first Casimir bound controls this additional term by \(O(qN^2d)\). Thus (9) concerns the full free ensemble at positive occupation.

## Coefficient bound and limitation

Substitution of (8)–(9) into (3) gives the explicit estimate

\[
\boxed{
|a_{4,N}(\tau)|
\le\frac d8
\left[
\tau^2 V(e^{-\tau})
+\tau\left(\frac{5952}{5}+C_{\mathrm K}e^{-\tau}\right)
\right],
\qquad \tau\ge\log32.
}
\tag{10}
\]

The function \(V\) is bounded on \([0,1/32]\), proving (1). Equivalently, the fourth derivative of \(N^{-2}\log Z_Y\) at zero is bounded uniformly in rank on every compact \(\tau\)-interval contained in \([\log32,\infty)\).

This establishes the planar magnitude of one additional connected coefficient. It does not show that the normalized coefficient converges along the full rank sequence. Nor does a bound for this derivative alone give a common nonzero domain of analyticity, control higher cumulants, justify an exchange of limits, or establish the original fixed-mass BFSS pressure and low-temperature energy coefficient.
