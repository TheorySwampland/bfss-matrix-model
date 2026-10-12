# Channel energy and relative angular momentum

Date: 2026-10-12. Status: a new exact channel consequence and sharp leading energy envelope, pending independent review. The unit [ENTRY.md](../ENTRY.md) and current [STATUS.md](../STATUS.md) were read in full. This note uses the actual physical SU(2) spectrum and the exact SU(3) superspin channel relation. It does not assume a long-range effective potential or establish a new SU(3) eigenvalue.

## Result

Consider exact positive-superspin SU(3) sectors with

$$
\frac{\kappa^{(k)}}k\longrightarrow\Lambda,
\qquad \Lambda_3>0.
$$

An admitted scalar relative channel has a physical internal SU(2) type $\mu^{(k)}$, internal energy $E_k\ge e_2(\mu^{(k)})$, and relative spherical-harmonic degree $\ell_k$, with

$$
V_{\kappa^{(k)}}\subset V_{\mu^{(k)}}\otimes\mathcal H_{\ell_k}(\mathbb R^9),
\qquad (-1)^{\ell_k}=\chi_k.
$$

If its internal energy is asymptotically as low as the bottom of all admitted channels,

$$
\frac{E_k}{k^{4/3}}\longrightarrow
F_\Lambda:=F(\Lambda_2,\Lambda_3,\Lambda_4),
$$

then necessarily

$$
\boxed{
\frac{\mu^{(k)}}k\longrightarrow
(\Lambda_2,\Lambda_3,\Lambda_4,0),
\qquad
\frac{\ell_k}{k}\longrightarrow\Lambda_1.
}
\tag{1}
$$

This holds for both prescribed conjugation signs and for a sign varying with $k$. In particular, the relative degree is large even for a three-row rectangle $\kappa=(k,k,k,0)$. Its vanishing fourth row does not permit a low-degree channel at the minimum threshold.

There is a sharp quantitative version for that rectangle. If $\ell_k/k\to s\ge0$, every admitted internal channel satisfies

$$
\liminf_{k\to\infty}\frac{E_k}{k^{4/3}}\ge G(s),
\qquad
G(s)=
\begin{cases}
F(1,1,1-s),&0\le s\le1,\\
F(s,1,0)=3(s/2)^{2/3},&s\ge1.
\end{cases}
\tag{2}
$$

For each $s\ge0$ and each chosen conjugation sign, actual physical internal types and admitted degrees exist with $\ell_k/k\to s$ and $e_2(\mu^{(k)})/k^{4/3}\to G(s)$. Thus (2) is the exact leading envelope for the channel spectrum, not only a necessary representation bound.

Its unique minimum is at $s=1$, where

$$
G(1)=3\,2^{-2/3}=F(1,1,0).
$$

At low relative degree the coefficient is instead

$$
G(0)=F(1,1,1)=9\,2^{-4/3},
\qquad
\frac{G(0)}{G(1)}=3\,2^{-2/3}>1.
\tag{3}
$$

Consequently a correction of size $o(k^{4/3})$ to a low-relative-degree channel cannot put its energy below the minimum threshold. This conclusion concerns comparison with the true lowest channel; it does not require a sign for the correction.

## Exact harmonic relation

The companion [minimal-channel-orbit.md](minimal-channel-orbit.md) proves the following tensor-product formula. Let $\kappa,\mu$ be dominant Spin(9) weights with the same central parity. Define

$$
D=\sum_{i=1}^4|\kappa_i-\mu_i|,
\qquad
d_i=\min(\kappa_i,\mu_i)-\max(\kappa_{i+1},\mu_{i+1})
\quad(1\le i\le3),
\qquad
m=\min(\kappa_4,\mu_4).
$$

If any $d_i<0$, no spherical-harmonic channel occurs. Otherwise its complete multiplicity polynomial is

$$
\sum_{\ell\ge0}
\dim\operatorname{Hom}_{\operatorname{Spin}(9)}
(V_\kappa,V_\mu\otimes\mathcal H_\ell)\,t^\ell
=t^D
\prod_{i=1}^3(1+t^2+\cdots+t^{2d_i})
(1+t+\cdots+t^{2m}).
\tag{4}
$$

In particular every admitted degree lies in the exact interval

$$
\sum_{i=1}^4|\kappa_i-\mu_i|
\le\ell\le
\kappa_1+\mu_1-\sum_{i=2}^4|\kappa_i-\mu_i|.
\tag{5}
$$

Both endpoints occur. If $m=0$, the allowed degrees have the parity of $D$; if $m>0$, every integer in the interval occurs. Formula (4) supplies the multiplicities as well as this support statement.

Common Spin(8) branching, or equivalently the conditions $d_i\ge0$, also gives

$$
\mu_i\ge\kappa_{i+1},\qquad i=1,2,3.
\tag{6}
$$

The exact [superspin exterior theorem](superspin-exterior-threshold.md) identifies these as the actual channel labels and fixes canonical conjugation as $(-1)^\ell$, with no extra internal sign.

## Rigidity at the lowest coefficient

The [internal semiclassical lower theorem](su2-semiclassical-lower.md) gives two compactness facts for channels with $\mu_2\ge ck$ and $e_2(\mu)=O(k^{4/3})$:

* The scaled first row $\mu_1/k$ remains bounded.
* Every subsequential scaled limit has fourth row zero, and a limit $u=(u_1,u_2,u_3,0)$ obeys
  $$
  \liminf_k k^{-4/3}e_2(\mu^{(k)})\ge F(u_1,u_2,u_3).
  $$

These statements apply to almost-minimizing sequences of actual internal eigenvalues as well as to the bottoms of the individual internal types. Equation (6) ensures their hypothesis because $\Lambda_3>0$.

The required improvement of ordinary monotonicity is strictness: if $a,b>0$, $c\ge0$, and $u\ge(a,b,c)$ coordinatewise with at least one strict inequality, then

$$
F(u_1,u_2,u_3)>F(a,b,c).
\tag{7}
$$

For positive coordinates this follows from the envelope derivative

$$
\partial_iF=\sqrt{2\sum_{j\ne i}q_j}>0
$$

at the minimizing radii. Strictness at $c=0$ also follows directly from the variational formula: an energy-bounded minimizing sequence with its first two angular coordinates bounded below has the first two radii bounded above and away from zero; its third radius is bounded above. Increasing any positive angular coordinate therefore produces a fixed positive kinetic cost. Increasing the third coordinate from zero adds a strictly positive optimized cost, since

$$
\frac{u_3^2}{2q_3}+q_3(q_1+q_2)
\ge u_3\sqrt{2(q_1+q_2)}>0.
$$

Continuity of $F$ at the boundary is already part of the [classical minimum theorem](su2-classical-minimum.md).

Now take any subsequential limit $u$ of the internal weights of a channel satisfying the energy hypothesis in (1). Equations (6) and the semiclassical lower bound give

$$
u_i\ge\Lambda_{i+1},
\qquad
F_\Lambda\ge F(u_1,u_2,u_3)\ge F_\Lambda.
$$

Because the first two dropped coordinates are positive, (7) forces

$$
u=(\Lambda_2,\Lambda_3,\Lambda_4,0).
$$

Every subsequence has that same limit. Substituting it into both endpoints of (5) yields

$$
\lim_k\frac{D_k}{k}
=\Lambda_1,
\qquad
\lim_k\frac{1}{k}
\left[\kappa_1^{(k)}+\mu_1^{(k)}-
\sum_{i=2}^4|\kappa_i^{(k)}-\mu_i^{(k)}|\right]
=\Lambda_1.
$$

This proves (1). A bounded ordinary relative-Clifford factor changes all these highest-weight inequalities by only $O(1)$, so the same leading rigidity also holds in the ordinary channel description.

The sequential statement has a uniform gap consequence. For every fixed $\varepsilon>0$, there are $c_\varepsilon>0$ and $k_\varepsilon$ such that every admitted physical channel with

$$
\left|\frac{\ell}{k}-\Lambda_1\right|\ge\varepsilon
$$

has

$$
e_2(\mu)\ge(F_\Lambda+c_\varepsilon)k^{4/3}
\quad(k\ge k_\varepsilon).
\tag{8}
$$

Otherwise channels violating (8) for errors tending to zero would form an asymptotically optimal sequence contradicting (1). High-energy channels require no compactness argument. The known exact threshold asymptotic converts the right side into $\tau^W_{\kappa^{(k)},\chi_k}+c_\varepsilon k^{4/3}/2$ after increasing $k_\varepsilon$.

## Three-row rectangle

Set $\kappa=(k,k,k,0)$. Formula (4) reduces particularly simply. An internal type is admitted only if it is integral and

$$
\mu_1\ge k,\qquad \mu_2=k,
\qquad k\ge\mu_3\ge\mu_4\ge0.
$$

For such a type the multiplicity polynomial is

$$
t^{\mu_1-\mu_3+\mu_4}
\left(1+t^2+\cdots+t^{2(\mu_3-\mu_4)}\right).
\tag{9}
$$

Thus every admitted degree has multiplicity one and obeys

$$
\mu_1-\mu_3+\mu_4\le\ell
\le\mu_1+\mu_3-\mu_4,
\qquad
\ell\equiv\mu_1-\mu_3+\mu_4\pmod2.
\tag{10}
$$

For an energy-bounded sequence put $\mu_1/k\to\alpha$ and $\mu_3/k\to\gamma$. The internal compactness theorem forces $\mu_4/k\to0$. Equation (10) becomes

$$
\alpha\ge1,\qquad 0\le\gamma\le1,
\qquad |s-\alpha|\le\gamma.
\tag{11}
$$

The semiclassical energy is at least $F(\alpha,1,\gamma)$.

If $0\le s\le1$, (11) implies $\gamma\ge1-s$, so coordinatewise monotonicity gives

$$
F(\alpha,1,\gamma)\ge F(1,1,1-s).
$$

If $s\ge1$ and $\alpha\ge s$, monotonicity gives $F(\alpha,1,\gamma)\ge F(s,1,0)$. In the remaining case $1\le\alpha\le s$, monotonicity first reduces to $\gamma=s-\alpha$. The sorted triple $(s,1,0)$ majorizes $(\alpha,1,s-\alpha)$: they have the same sum, the largest coordinate increases, and the sum of the two largest does not decrease. The [Schur concavity of $F$](su2-classical-minimum.md) therefore gives

$$
F(\alpha,1,s-\alpha)\ge F(s,1,0).
$$

This proves the lower envelope in (2).

## Physical attainment of the envelope

Only bounded rounding is needed to attain either branch of (2). The [sharp internal trial theorem](su2-semiclassical-trial.md) gives the leading energy $F(a,b,c)$ for scalar-polynomial rows with common parity. The [fixed-seed extension](superspin-threshold-asymptotic.md) gives the same coefficient after a bounded constant fermion shift. Its physical constant gauge-singlet seed of weight $(3,1,0,0)$ is established in [superspin-parity-seed.md](superspin-parity-seed.md).

For conjugation $+$, use scalar internal types

$$
\mu^{(k)}=(a_k,k,c_k,0),
\qquad a_k\ge k\ge c_k\ge0,
\qquad a_k\equiv c_k\equiv k\pmod2.
$$

For $s\le1$, take $a_k=k$ and $c_k/k\to1-s$. For $s\ge1$, take $a_k/k\to s$ and bounded $c_k$ of the required parity. In both cases choose the minimum allowed degree

$$
\ell_k=a_k-c_k.
$$

It is even, satisfies $\ell_k/k\to s$, and the trial and matching internal lower bounds give energy coefficient $G(s)$.

For conjugation $-$, take the fixed-seed types

$$
\mu^{(k)}=(a_k+3,k,c_k,0),
\qquad b_k=k-1,
\qquad a_k\ge b_k\ge c_k\ge0,
\qquad a_k\equiv b_k\equiv c_k\pmod2.
$$

For $s\le1$, choose $a_k=b_k$ and $c_k/k\to1-s$. For $s\ge1$, choose $(a_k+3)/k\to s$ and bounded $c_k$ of the required parity. The minimum allowed degree is now

$$
\ell_k=a_k+3-c_k,
$$

which is odd and again satisfies $\ell_k/k\to s$. The bounded shift leaves the internal leading energy unchanged. For example, at $s=0$ this construction may use $\ell_k=3$; the assertion is $\ell_k/k\to0$, not that the odd sector contains an $\ell=0$ channel.

All these internal types have $\mu_2=k$, so their physical SU(2) restrictions have compact resolvent for large $k$. Their spectral bottoms are actual positive internal eigenvalues. The constructions therefore attain (2) with genuine allowed threshold channels, while making no statement about a bound state of the full SU(3) Hamiltonian.

## Explicit minimum and local cost

For $0\le t\le1$, let

$$
z(t)=\frac{\sqrt{t^2+8}-t}{4}.
$$

The symmetric-radii solution gives

$$
F(1,1,t)=3z(t)^{1/3}(z(t)+t).
\tag{12}
$$

Thus the first branch of (2) is explicit. Near the minimizing degree $s=1$, the one-sided costs are

$$
G(s)-G(1)=
\begin{cases}
2^{5/6}(1-s)+o(1-s),&s\uparrow1,\\
2^{1/3}(s-1)+o(s-1),&s\downarrow1.
\end{cases}
\tag{13}
$$

The left derivative is the boundary derivative of $F(1,1,t)$ at $t=0$; the right derivative comes from $3(s/2)^{2/3}$. Formula (13) concerns the limiting envelope. It is not a uniform finite-$k$ eigenvalue expansion and does not assign a rate to the threshold error.

## Dynamical implication and remaining step

The exact lowest channels carry relative angular momentum of order $k$ throughout the regime $\Lambda_3>0$. Low-relative-degree channels instead incur a positive leading internal energy penalty; they cannot be made subthreshold by a genuinely subleading energy correction. This removes the low-orbital possibility left open by the earlier fourth-row-only discussion in [excited-cluster-binding.md](excited-cluster-binding.md).

The exact slow channel Hamiltonian contains the positive centrifugal term $\ell(\ell+7)/(2\mu r^2)$, with relative reduced mass $\mu=2/3$. However, its comparison with the full Hamiltonian must preserve the threshold on the discarded fast component and control channel mixing at the same inverse-square scale. The existing leading spectral-bottom theorem does not supply that estimate. In particular, the energy penalty proved here is a statement about exact admitted channel spectra, not an assertion that a full SU(3) eigenstate lies in one unmixed channel.

The [actual exterior comparison note](high-spin-exterior-barrier.md) isolates the error that presently prevents promoting this large centrifugal term to an absence theorem. A sign-controlled full-operator comparison at that finer scale remains necessary. No new subthreshold eigenvalue or high-spin absence result is claimed.
