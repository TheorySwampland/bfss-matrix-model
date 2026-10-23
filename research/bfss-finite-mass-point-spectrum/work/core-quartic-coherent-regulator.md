# Coherent-state cost of removing the quartic regulator

**Batch 79 update.** The [heat sharpness theorem](core-quartic-heat-sharpness.md) combines the genuine lower trace here with a Gaussian classical lower bound, giving the matching rank-uniform time exponent and exact fixed-rank coefficient. The [soft-spectrum reduction](core-quartic-soft-spectrum.md) rewrites regulator removal through the actual eight-matrix determinant-weighted marginal.

The explicit uniform quantum partition bound does not, through its direct coherent-state lower comparison, control the unregulated classical quartic free energy. The comparison produces a harmonic regulator whose removal has a quantified cost. Optimizing the coherent width and the heat time still leaves exactly the same regulator power as the elementary Gaussian bound obtained by discarding the quartic potential.

This is a focused batch-78 extension of [the joint quartic Gibbs calculation](core-child-quartic-gibbs.md). It records the genuine lower-trace relation and isolates an additional uniform radius estimate that would suffice to close its remaining free-energy constant. The unit entry was read in full for this batch. No forum, other research unit, partner unit, or `AGENTS2.md` was accessed.

## Exact coherent expectation

Keep

$$
d=k^2-1,\qquad n=9d,\qquad h=d^{-1},\qquad
H_B=-h^2\Delta+V(x),\qquad
V(x)=\frac dk\sum_{i<j}\|[x_i,x_j]\|^2.
\tag{R1}
$$

For $\sigma>0$, use the normalized coherent state

$$
\psi_{x,p,\sigma}(z)
=(\pi\sigma^2)^{-n/4}
\exp\left[-\frac{|z-x|^2}{2\sigma^2}+\frac{i p\cdot z}{h}\right].
\tag{R2}
$$

Its coordinate variance is $v=\sigma^2/2$ in each Cartesian direction. In a trace-orthonormal color basis, the adjoint Casimir identity is $\sum_a\|[X,t^a]\|^2=2k\|X\|^2$. Independent centered Gaussian increments in the nine matrices therefore give

$$
\mathbb E\sum_{i<j}\|[x_i+\eta_i,x_j+\eta_j]\|^2
=\sum_{i<j}\|[x_i,x_j]\|^2+16kv|x|^2+72kdv^2.
\tag{R3}
$$

There are eight linear fluctuation contributions containing each fixed spatial matrix and thirty-six quadratic pairs. Odd mixed terms vanish. It follows that

$$
\boxed{\quad
\langle\psi,H_B\psi\rangle
=p^2+\frac{nh^2}{2\sigma^2}+V(x)
+8d\sigma^2|x|^2+18d^2\sigma^4.
\quad}
\tag{R4}
$$

The quadratic correction is present even along a commuting classical valley where $V(x)=0$. It cannot be bounded uniformly by a fixed multiple of $V(x)$ plus a rank-only constant.

## Genuine lower trace

The coherent states resolve the identity with measure $dx\,dp/(2\pi h)^n$. Scalar spectral Jensen gives $\langle\psi,e^{-tH_B}\psi\rangle\ge e^{-t\langle\psi,H_B\psi\rangle}$. Integrating this inequality and doing the momentum Gaussian integral proves

$$
\boxed{\quad
Z_{B,k}(t)\ge
(4\pi th^2)^{-n/2}
e^{-tnh^2/(2\sigma^2)-18td^2\sigma^4}
\int e^{-tV(x)-8td\sigma^2|x|^2}\,dx.
\quad}
\tag{R5}
$$

This is a lower bound on the quantum trace. No reversal of Golden–Thompson is used.

Define

$$
A_k(\varepsilon)=
\left(\frac d{4\pi}\right)^{n/2}
\int e^{-dV(x)-8d\varepsilon|x|^2}\,dx.
\tag{R6}
$$

Quartic homogeneity shows that $A_k(0)$ is exactly the constant $A_k$ of the Gibbs note. Its finiteness at each rank is supplied by the bosonic matrix-integral convergence theorem already cited there. At $t=d$, put $u=d\sigma^2$. Combining (R5) with the proved uniform quantum estimate $Z_{B,k}(t)\le(\sqrt\pi k)^9(d/t)^{27d/2}$ gives

$$
\boxed{\qquad
A_k(u)\le(\sqrt\pi k)^9
\exp\left[d\left(\frac9{2u}+18u^2\right)\right].
\qquad}
\tag{R7}
$$

The kinetic cost diverges as the regulator is removed by $u\downarrow0$.

## Joint width and time optimization

Allowing arbitrary time gives a sharper expression for the remaining loss. Write $t=ad$ and $u=d\sigma^2$. Under $x=a^{-1/4}z$, the regulator in (R6) is $\varepsilon=u\sqrt a$. The lower trace and the same quantum upper bound imply

$$
\log A_k(\varepsilon)
\le9\log(\sqrt\pi k)
+d\left[18\varepsilon^2+
\frac{9a^{3/2}}{2\varepsilon}-\frac{27}{4}\log a\right].
\tag{R8}
$$

The optimal time parameter satisfies $a^{3/2}=\varepsilon$. Thus

$$
\boxed{\qquad
A_k(\varepsilon)\le
(\sqrt\pi k)^9
e^{d(9/2+18\varepsilon^2)}\varepsilon^{-9d/2}.
\qquad}
\tag{R9}
$$

The exponent $9d/2$ is the ordinary coordinate-volume cost. In fact the elementary estimate obtained directly from (R6), by discarding $V\ge0$, is

$$
A_k(\varepsilon)\le(32\varepsilon)^{-9d/2}.
\tag{R10}
$$

It already has the same regulator power and a smaller constant. The optimized coherent comparison therefore does not produce the needed uniform control of the unregulated commuting tail.

## Exact missing removal estimate

Let $\mathbb E_\varepsilon$ denote expectation under the normalized classical density in (R6). Differentiation for $\varepsilon>0$ and then monotone passage to zero give

$$
\boxed{\qquad
\log\frac{A_k(0)}{A_k(\varepsilon)}
=8d\int_0^\varepsilon\mathbb E_v[|x|^2]\,dv.
\qquad}
\tag{R11}
$$

Consequently, for one fixed $\varepsilon_0>0$, the additional estimate

$$
\sup_{k\ge2}\int_0^{\varepsilon_0}
\mathbb E_v[|x|^2]\,dv<\infty
\tag{R12}
$$

would combine with (R7) or (R10) to prove $A_k(0)\le e^{Cd}$. A uniform bound on the unregulated normalized second moment would suffice as a stronger premise. The quantum partition estimate alone supplies neither (R12) nor an equivalent classical tail estimate.

The conclusion is limited to this concrete coherent-state route. It does not disprove a uniform classical free-energy bound. It identifies the precise additional radius information required before the quartic coefficient improvement in the preceding Gibbs note can have a uniform order-$N^2$ remainder.
