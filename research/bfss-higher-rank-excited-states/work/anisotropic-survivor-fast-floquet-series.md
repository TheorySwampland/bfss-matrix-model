# Fast Floquet series along the periodic child

Date: 2026-10-23. Batch: 079. The unit [ENTRY](/Users/Reiko/Project/Research/Topic/bfss-matrix-model/research/bfss-higher-rank-excited-states/ENTRY.md) was read in full.

## Result

For the frozen binary child with \(u=0\), constant \(m=\sqrt{3}e>0\), and a fixed periodic quartic orbit

\[
 w''=-4w^3,\qquad (w')^2+2w^4=2a^4,
\]

the supplied physical crossblock spectrum gives the formal, unwrapped positive-frequency zero-point quasienergy

\[
 \boxed{\Delta=12\nu_0+2\nu_-+2\nu_+-8m-8\mu
 =-\frac{50a^8}{3m^7}+O_{\mathrm{formal}}(m^{-9}).}
\]

The coefficients at orders \(m^{-1}\), \(m^{-3}\), and \(m^{-5}\) vanish after averaging over the orbit. This statement includes Floquet transport corrections; replacing each Floquet frequency by the average instantaneous square root gives a different answer.

This is an algebraic large-\(m\) expansion at fixed orbit amplitude and fixed period. It does not establish a uniform exact quasienergy expansion across high-order parametric resonances, rule out narrow spectral gaps, or control a nonautonomous problem with \(m\sim\log t\) over arbitrarily long times.

## Input

The physical bosonic frequencies and multiplicities are derived in [Full bosonic normal mode along the survivor](/Users/Reiko/Project/Research/Topic/bfss-matrix-model/research/bfss-higher-rank-excited-states/work/anisotropic-survivor-full-bosonic-normal.md). Convention reference: [Hasler–Hoppe, hep-th/0206043](https://arxiv.org/abs/hep-th/0206043), equations (8)–(11), checked in the parent batch. The Floquet expansion below is an original algebraic calculation.

Put \(v=w'\), \(A=a^4\), and \(H=\langle w^2\rangle\), where brackets denote the time average over one period. The bosonic Hill equations have

\[
\begin{aligned}
 \Omega_0^2&=m^2+2w^2,\\
 \Omega_-^2&=m^2-2w^2,\\
 \Omega_+^2&=m^2+2w^2+
 \frac{4m^2w^2}{m^2+2w^2}+
 \frac{6m^2v^2}{(m^2+2w^2)^2}.
\end{aligned}
\]

Their complex multiplicities are respectively \(12,2,2\). The supplied 32-complex-dimensional fermionic crossblock decomposes into eigenvalues \(+m,-m\), each with multiplicity eight, and eight copies of the time-dependent two-level equation

\[
 i\psi'=M\psi,\qquad M=m\sigma_3+2w\sigma_1.
\]

Thus the fermionic zero-point subtraction is \(8m+8\mu\), where \(\mu\sim m\) is the positive unwrapped quasienergy of one two-level copy. Its scalar reduction is explicit: since \(M^2=(m^2+4w^2)I\) and \(M'=2v\sigma_1\),

\[
 \psi''+(m^2+4w^2)\psi+2iv\sigma_1\psi=0.
\]

Projecting on a constant eigenvector of \(\sigma_1\) gives either scalar Hill equation

\[
 y''+(m^2+4w^2\pm2iv)y=0.
\]

For \(m>0\), the other component is reconstructed from the original first-order equation, so this projection preserves the two-level Floquet multipliers.

The two signs have the same Floquet spectrum because a half-period shift sends \(w\mapsto-w\), \(v\mapsto-v\).

The nonzero coefficients in \(\Omega_+^2=m^2+b_0+m^{-2}b_2+m^{-4}b_4+m^{-6}b_6+\cdots\) are

\[
\begin{aligned}
 b_0&=6w^2,\\
 b_2&=-8w^4+6v^2,\\
 b_4&=16w^6-24w^2v^2,\\
 b_6&=-32w^8+72w^4v^2.
\end{aligned}
\]

For the other channels only \(b_0\) is nonzero: \(2w^2\), \(-2w^2\), and \(4w^2+2iv\), respectively.

## Derivation

For \(y''+(m^2+B)y=0\), write \(y=\exp(i\int p\,dt)\). Then

\[
 p^2-ip'=m^2+B,\qquad
 p=m+\sum_{n\geq1}p_nm^{-n}.
\]

If \(B=\sum_{n\geq0}b_nm^{-n}\), set \(p_0=0\). Direct coefficient comparison gives

\[
 p_{n+1}=\frac12\left(
 b_n+ip_n'-\sum_{j=1}^{n-1}p_jp_{n-j}\right).
\]

The formal Floquet frequency is \(\nu=\langle p\rangle\), with the branch chosen by \(\nu\sim m\). Periodic integration by parts gives the reusable formula

\[
\begin{aligned}
 \nu={}&m+\frac{\langle B\rangle}{2m}
 -\frac{\langle B^2\rangle}{8m^3}
 +\frac{\langle2B^3-(B')^2\rangle}{32m^5}\\
 &+\frac{\langle-5B^4+10B(B')^2-(B'')^2\rangle}{128m^7}
 +O_{\mathrm{formal}}(m^{-9}).
\end{aligned}
\]

Here \(B\) may itself depend on \(m\) through its displayed even-power expansion. In particular the coefficient at order \(m^{-7}\) is

\[
\begin{aligned}
 c_7={}&\frac{\langle b_6\rangle}{2}
 -\frac{\langle b_0b_4\rangle}{4}
 -\frac{\langle b_2^2\rangle}{8}
 +\frac{3\langle b_0^2b_2\rangle}{16}
 -\frac{\langle b_0'b_2'\rangle}{16}\\
 &-\frac{5\langle b_0^4\rangle}{128}
 +\frac{5\langle b_0(b_0')^2\rangle}{64}
 -\frac{\langle(b_0'')^2\rangle}{128}.
\end{aligned}
\]

The orbit identities reduce all needed averages to \(A,H\). Indeed,

\[
 D=v\partial_w-4w^3\partial_v,\qquad v^2=2A-2w^4,
\]

and \(\langle D(w^{k+1}v)\rangle=0\) implies

\[
 \langle w^{k+4}\rangle
 =\frac{k+1}{k+3}A\langle w^k\rangle.
\]

Thus

\[
 \langle w^4\rangle=\frac A3,\qquad
 \langle w^6\rangle=\frac{3AH}{5},\qquad
 \langle w^8\rangle=\frac{5A^2}{21}.
\]

A polynomial odd in \(w\) averages to zero by half-period symmetry; a term \(v f(w)\) integrates to zero as a total derivative. Applying the recurrence gives:

| Frequency | \(m^{-1}\) coefficient | \(m^{-3}\) coefficient | \(m^{-5}\) coefficient | \(m^{-7}\) coefficient |
| --- | ---: | ---: | ---: | ---: |
| \(\nu_0\) | \(H\) | \(-A/6\) | \(-AH/10\) | \(-41A^2/168\) |
| \(\nu_-\) | \(-H\) | \(-A/6\) | \(-7AH/10\) | \(-67A^2/56\) |
| \(\nu_+\) | \(3H\) | \(7A/6\) | \(-3AH/10\) | \(-211A^2/56\) |
| \(\mu\) | \(2H\) | \(0\) | \(-2AH/5\) | \(10A^2/21\) |

Every frequency also has leading term \(m\). All even inverse-power coefficients through this order have zero average. The multiplicity-weighted coefficients consequently obey

\[
\begin{aligned}
 c_1(\Delta)&=(12-2+6-16)H=0,\\
 c_3(\Delta)&=(-12-2+14)A/6=0,\\
 c_5(\Delta)&=(-12-14-6+32)AH/10=0,\\
 c_7(\Delta)&=
 \left(-\frac{41}{14}-\frac{67}{28}
 -\frac{211}{28}-\frac{80}{21}\right)A^2
 =-\frac{50}{3}A^2.
\end{aligned}
\]

There is also a useful pointwise record of the odd-order cancellations. Let \(P_n=12p_{0,n}+2p_{-,n}+2p_{+,n}-8p_{F,n}\), using the plus sign in the fermionic scalar equation. Reducing by \(v^2=2A-2w^4\), the real parts are

\[
\begin{aligned}
 \operatorname{Re}P_1&=0,\\
 \operatorname{Re}P_3&=2D(wv),\\
 \operatorname{Re}P_5&=-10D(w^3v),\\
 \operatorname{Re}P_7&=-\frac{50}{3}A^2+
 D\left(\frac{55}{3}Awv-148w^5v\right).
\end{aligned}
\]

The imaginary parts are total derivatives as well. In particular the order \(m^{-3}\) transport term is exactly the supplied \(2(ww')'\), and the order \(m^{-5}\) term is another periodic boundary term. At order \(m^{-7}\), the constant remainder survives.

## Scope

The calculation uses only the supplied Hill equations and multiplicities; it does not rederive the physical constraint reduction. The periodic Riccati calculation is formal, with a branch unwrapped relative to \(\nu\sim m\); quasienergies modulo the drive frequency alone would not specify this branch. No estimate for the exact monodromy remainder, resonance exclusion, slowly varying \(m\), nonperiodic child motion, or full normal backreaction is included. Those are separate inputs required before this negative coefficient can be used in a global survivor argument.
