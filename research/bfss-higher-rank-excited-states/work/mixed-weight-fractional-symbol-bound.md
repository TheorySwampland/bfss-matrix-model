# Mixed-weight fractional symbol bound

Date: 2026-10-20. Batch: 072. Status: an explicit sufficient Fourier-symbol criterion for a total negative-weight source map. It gives an alternative to the first-moment argument in [probe return first moment](su4-probe-return-first-moment.md). The needed zero-energy Hölder estimate for the actual dressed probe remains an input, not a conclusion. The [ENTRY](../ENTRY.md) was read in full.

## Statement

Let \(\mathcal K\) be the complete child source Hilbert space, including all proper and probe summands. Let \(R\ge1\) be its child-radius multiplication operator: \(R=\langle x\rangle\) on a proper source and \(R=1\) on a probe coordinate. For \(y,p\in\mathbb R^d\), define

$$
\varrho=(R^2+|y|^2)^{1/2},\qquad
\|u\|_{X_{-s}}=\|\varrho^{-s}u\|_{L^2_y(\mathcal K)},\qquad
\|c\|_{L^2_{-s}}=\|\langle y\rangle^{-s}c\|_{L^2_y(\mathbb C^m)}.
\tag{1}
$$

Let \(m(p):\mathbb C^m\to\mathcal K\) be an operator-valued symbol with

$$
\sup_p\|m(p)\|\le M_0,\qquad
\|R^{-\beta}(m(p)-m(q))\|
\le H_\alpha|p-q|^\alpha.
\tag{2}
$$

Assume

$$
0\le\beta\le s<\alpha\le1,\qquad 0<s<1.
\tag{3}
$$

Then its Fourier multiplier \(T_m=\mathcal F_y^{-1}m\mathcal F_y\) satisfies

$$
\boxed{
\|T_mc\|_{X_{-s}}
\le(M_0+C_{d,s,\alpha}H_\alpha)\|c\|_{L^2_{-s}},
\qquad
C_{d,s,\alpha}
=\frac{s\,2^{\alpha-1}
\Gamma((d+\alpha)/2)\Gamma((\alpha-s)/2)}
{\Gamma(d/2)\Gamma(1-s/2)}.
}
\tag{4}
$$

The total radius in (1) is part of the conclusion. The criterion neither replaces an inner weight by an outer weight nor claims the endpoint \(s=1\).

## Fractional commutator

Put \(J=(1-\Delta_p)^{1/2}\) and \(a=s/2\). The elementary gamma-integral identity gives

$$
J^s
=\frac{s}{2\Gamma(1-s/2)}
\int_0^\infty(1-e^{-t}e^{t\Delta_p})
\frac{dt}{t^{1+s/2}}.
\tag{5}
$$

It can first be verified on Fourier modes, where it is the scalar formula for \((1+|\xi|^2)^{s/2}\), then applied on Schwartz functions. The heat kernel is
\(k_t(h)=(4\pi t)^{-d/2}e^{-|h|^2/(4t)}\).
Consequently

$$
[m,J^s]v(p)
=\frac{s}{2\Gamma(1-s/2)}
\int_0^\infty e^{-t}\int_{\mathbb R^d}
k_t(p-q)(m(q)-m(p))v(q)\,dq\,
\frac{dt}{t^{1+s/2}}.
\tag{6}
$$

This formula maps the finite input fiber into the complete output fiber. The operator \(R\) acts only on the output. Since \(R^{\beta-s}\) is a contraction, (2) also bounds the difference after multiplication by \(R^{-s}\).

The Gaussian moment is exactly

$$
\int_{\mathbb R^d}k_t(h)|h|^\alpha\,dh
=2^\alpha t^{\alpha/2}
\frac{\Gamma((d+\alpha)/2)}{\Gamma(d/2)}.
\tag{7}
$$

Young's inequality in \(p\), followed by (7), gives

$$
\|R^{-s}[m,J^s]v\|_{L^2_p(\mathcal K)}
\le C_{d,s,\alpha}H_\alpha\|v\|_{L^2_p(\mathbb C^m)}.
\tag{8}
$$

The only singular integral is
\(\int_0^\infty e^{-t}t^{(\alpha-s)/2-1}\,dt\).
It is finite precisely under the strict inequality used here, \(\alpha>s\). Thus the proof does not silently use the endpoint \(\alpha=s\).

## Total-weight placement

For a smooth test input, write \(c=\langle y\rangle^sv\), where
\(\|v\|_2=\|c\|_{L^2_{-s}}\).
The exact multiplier identity is

$$
T_mc
=\langle y\rangle^sT_mv
+\mathcal F_y^{-1}[m,J^s]\mathcal F_yv.
\tag{9}
$$

On each source component,

$$
\varrho^{-s}\langle y\rangle^s\le1,\qquad
\varrho^{-s}\le R^{-s}.
\tag{10}
$$

The first term of (9) is therefore bounded by \(M_0\|v\|_2\). Apply the second inequality in (10), Plancherel and (8) to the other term. This proves (4). Density defines the map on the full negatively weighted input space.

No boundedness of a child spectral projection on weighted spaces was used. Any actual projection or dressing must already be incorporated into \(m\) when verifying (2).

## Boundary continuity

The same proof applies to differences of symbols. In particular, convergence in the two norms in (2) gives convergence in the norm in (4). A slightly weaker hypothesis is enough: suppose \(m_z\to m_0\) uniformly in the unweighted operator norm, while the weighted \(C^\alpha\) seminorm is uniformly bounded.

For \(\beta\le s<\alpha'<\alpha\), split the difference increment into its uniform bound and its \(C^\alpha\) bound. Taking the smaller gives the elementary interpolation estimate

$$
[R^{-\beta}(m_z-m_0)]_{C^{\alpha'}}
\le
2\,\|m_z-m_0\|_\infty^{\,1-\alpha'/\alpha}
(2H_\alpha)^{\alpha'/\alpha}.
\tag{11}
$$

The right side tends to zero. Applying (4) with exponent \(\alpha'\) proves the selected operator-norm boundary map on \(L^2_{-s}\to X_{-s}\). Quantitative uniform convergence similarly gives a possibly smaller Hölder exponent in the external parameter.

## Actual endpoint requirement

For the original parent problem \(d=9\). If the actual reduced zero-shifted probe symbol, with its literal \(Q_d^\#B_3\) endpoint and exact point subtraction, satisfies (2) with

$$
\alpha>\max\{\beta,1/2\},
\tag{12}
$$

one can choose \(\max\{\beta,1/2\}<s<\alpha\). Equation (4) then provides a total-weight map at an admissible reference weight \(s>1/2\), even if the critical first-moment map at \(s=1\) has not been proved.

This is only an endpoint criterion. A plain unweighted or weighted modulus with exponent at most \(1/2\) does not satisfy it. The exact zero Green operator, a sectorial bound, or strong boundary convergence alone does not establish (2) uniformly across the positive shifted-energy axis. Likewise, the factor \(h\ge B_3B_3^*\) controls the bare probe and cannot be substituted for an estimate on \(Q_d^\#B_3\).

Any use in the complete interface must retain the original point coordinates, the literal frame discrepancy, and the other source columns. The present lemma changes neither the physical reference nor those sources.

## Zero anchor and dyadic derivative

A second elementary criterion makes the required exponent explicit. In the operator norm \(\|R^{-\beta}\,\cdot\,\|_{\mathbb C^m\to\mathcal K}\), suppose an actual shifted-energy symbol can be written near zero as a fixed Lipschitz function plus \(r(\lambda)\), where \(r(0)=0\) and

$$
\|R^{-\beta}r(\lambda)\|\le C|\lambda|^a,\qquad
\|R^{-\beta}\partial_\lambda r(\lambda)\|
\le C|\lambda|^{-b},\qquad
a>0,\quad b\ge0,\quad a+b\ge1.
\tag{13}
$$

The estimates are required on both sides used by the cutoff, with a common zero limit. On the same side and at comparable distances \(|\lambda|\asymp|\mu|\asymp\epsilon\), the difference is bounded by
\(\min(C\epsilon^a,C|\lambda-\mu|\epsilon^{-b})\).
Splitting at \(\epsilon=|\lambda-\mu|^{1/(a+b)}\) gives exponent

$$
\alpha=\frac{a}{a+b}.
\tag{14}
$$

When the distances are not comparable, or the points are on opposite sides, each distance is at most a constant times \(|\lambda-\mu|\); the anchor bound suffices because \(a\ge\alpha\). The Lipschitz part also fits the same exponent. This proves a \(C^\alpha\) modulus with the actual weight \(R^{-\beta}\).

For a compact outer momentum cap, composition with \(\lambda=E-|p|^2/2\) preserves this Hölder exponent. Smooth dressing and cutoff factors must be included in the anchor and derivative estimates or treated by their exact product differences.

In particular, a linear zero anchor and a dyadic inverse-power derivative, \(a=b=1\), give only \(\alpha=1/2\). They do not meet (12). A stronger zero remainder after subtracting an actual Taylor term, or a smaller dyadic derivative loss, can change that conclusion. Establishing either improvement for the literal dressed probe is an additional physical estimate.

The [actual low-probe dyadic criterion](su4-low-probe-dyadic-criterion.md) gives a separate direct sufficient condition: a derivative loss \(|\lambda|^{-\kappa}\) with \(\kappa<\epsilon\), after the actual inner weight \(r_x^{-1+\epsilon}\), is integrable to exponent \(1-\kappa>1-\epsilon\). That rate remains unproved; the criterion retains both signs of the shifted energy and the full zero Schur source.
