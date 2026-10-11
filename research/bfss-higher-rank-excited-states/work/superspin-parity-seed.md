# Superspin parity seed

Date: 2026-10-12. Status: new exact representation construction, not independently reviewed. This note supplies both prescribed color-conjugation signs for the sharp high-weight internal trial construction. It does not construct a full SU(3) eigenstate.

## Result

Let $\lambda$ be a dominant Spin(9) weight with $\lambda_3\geq1$. For each $\chi=\pm1$, there is a physical internal SU(2) type $\mu$ such that

$$
V_\lambda\subset V_\mu\otimes\mathcal H_\ell,
\qquad (-1)^\ell=\chi,
\qquad
\mu=(\lambda_2,\lambda_3,\lambda_4,0)+O(1).
\tag{1}
$$

Here $\mathcal H_\ell=V_{(\ell,0,0,0)}$ is the scalar harmonic representation, and the $O(1)$ bound is absolute. Each internal highest vector is the existing scalar highest polynomial $P_{(a,b,c)}$ multiplied by a constant gauge-invariant fermion highest vector. Thus the [semiclassical scalar trial](su2-semiclassical-trial.md) extends to these choices without a leading kinetic cost.

For integral $\lambda_4\geq1$ and for every half-integral $\lambda$, one internal type works for both signs. For integral $\lambda_4=0$, two internal types with different constant fermion seeds realize the two signs.

The missing constant four-form seed is a genuine obstruction to that particular shortcut: the coordinate-independent gauge-invariant fermion space has no $(1,1,1,1)$ representation. It does contain $(2,1,1,1)$ and $(3,1,0,0)$, each once. These slightly larger fixed seeds suffice.

## Constant fermion seed

Write $\mathcal F$ for the $2^{24}$-dimensional module of the 48 real SU(2) fermions, and $\mathcal F_0=\mathcal F^{\mathrm{SU}(2)}$. Let $S$ be the Spin(9) spinor $16$, and let $F=44\oplus84\oplus128$ be the single-color Clifford module. A color-axis polarization gives the exact character identity

$$
\operatorname{ch}\mathcal F_0
=\operatorname{ch}F\left(
\operatorname{ch}\Lambda^8S-\operatorname{ch}\Lambda^7S
\right).
\tag{2}
$$

Indeed, the two transverse colors give sixteen complex creation operators transforming as $S$. Their occupation degree $p$ has color Cartan weight $8-p$. The remaining color supplies $F$. The SU(2) singlet multiplicity is the color weight-zero character minus the color weight-one character, giving (2).

This is also equation (2.15), with $n=0$, in [Y. Michishita, *Counting SO(9)×SU(2) representations in coordinate independent state space of SU(2) Matrix Theory*, arXiv:1009.3256v2](https://arxiv.org/html/1009.3256#S2). Table 1 gives the required rows:

| Orthogonal highest weight | Dynkin label | Dimension | SU(2)-singlet multiplicity |
| --- | --- | ---: | ---: |
| $(0,0,0,0)$ | $[0000]$ | $1$ | $1$ |
| $(1,1,1,1)$ | $[0002]$ | $126$ | $0$ |
| $(2,1,1,1)$ | $[1002]$ | $924$ | $1$ |
| $(3,1,0,0)$ | $[2100]$ | $910$ | $1$ |
| $(\tfrac32,\tfrac12,\tfrac12,\tfrac12)$ | $[1001]$ | $128$ | $1$ |

Choose normalized highest vectors

$$
t_A\in\mathcal F_0[(2,1,1,1)],
\qquad
t_B\in\mathcal F_0[(3,1,0,0)],
\qquad
t_C\in\mathcal F_0[(\tfrac32,\tfrac12,\tfrac12,\tfrac12)].
\tag{3}
$$

Their nonvanishing follows from the positive exact multiplicities, not from an unverified application of a Clifford operator to the singlet. If a canonical finite-dimensional construction is desired, fix any orthonormal Fock basis and apply the SU(2) Haar projector followed by the Spin(9) highest-line matrix-coefficient projector. For each representation in (3), the resulting projector has rank one. Its first nonzero projected basis vector, normalized, defines the seed exactly. These vectors are independent of the bosonic coordinate and of the large weight parameter.

For an independently reproducible finite certificate, [fermion-seed-character.py](fermion-seed-character.py) forms (2) using integer weight multiplicities. With doubled Spin(9) weights, let $G(v)$ be the coefficient of $v$ in (2) and $2\rho=(7,5,3,1)$. The multiplicity of $\sigma$ is

$$
m_\sigma
=\sum_{w\in W(B_4)}\det(w)\,
G\bigl(2\sigma+2\rho-w(2\rho)\bigr).
\tag{4}
$$

The positive and negative Weyl sums in (4) are respectively $5845-5844=1$ for the scalar, $1446-1446=0$ for $(1,1,1,1)$, $482-481=1$ for $t_A$, $204-203=1$ for $t_B$, and $1723-1722=1$ for $t_C$. The total dimension from (2) is $366080=256\bigl(\binom{16}{8}-\binom{16}{7}\bigr)$.

## Antipodal pairing

Put $G=\operatorname{Spin}(9)$ and $K=\operatorname{Spin}(8)$, with $K$ fixing $e_9$. Frobenius reciprocity identifies the finite multiplicity space

$$
\operatorname{Hom}_G
\bigl(V_\lambda,V_\mu\otimes L^2(S^8)\bigr)
\simeq
\operatorname{Hom}_K(V_\lambda,V_\mu).
\tag{5}
$$

Choose a lift $r\in G$ of the half-turn in the $(e_8,e_9)$ plane. It normalizes $K$ and sends $e_9$ to $-e_9$. Under (5), antipodal pullback acts by

$$
\mathscr A(T)=U_\mu(r)\,T\,U_\lambda(r)^{-1}.
\tag{6}
$$

For example, the intertwiner associated with $T$ sends $v\in V_\lambda$ to the section

$$
gK\longmapsto U_\mu(g)T U_\lambda(g)^{-1}v;
$$

its value at $grK$ gives (6). Although $r^2=-1$ in Spin(9), $\mathscr A^2=1$ because $\lambda$ and $\mu$ have the same integral or half-integral central character.

The automorphism of $K$ induced by $r$ sends a highest weight

$$
(\nu_1,\nu_2,\nu_3,\nu_4)
\longmapsto
(\nu_1,\nu_2,\nu_3,-\nu_4).
$$

Spin(9) restriction to $K$ is multiplicity free. Consequently, if both $\lambda$ and $\mu$ contain $\nu$ with $\nu_4\ne0$, they also contain its distinct partner $\nu^-$. The two corresponding one-dimensional summands in (5) are exchanged by (6). An involution exchanging two lines has one $+1$ and one $-1$ eigenline. Hence

$$
\boxed{\text{A common Spin(8) type with }\nu_4\ne0
\text{ supplies both harmonic parities.}}
\tag{7}
$$

This uses the action of the normalizer, rather than treating an ungraded common restriction as a parity statement. Replacing the lift $r$ by $-r$ leaves (6) unchanged because the central characters cancel; changing either intertwiner's phase merely changes the matrix basis of the same involution. Thus the existence of both signs has no lift or phase ambiguity. The decomposition $L^2(S^8)=\bigoplus_{\ell\ge0}\mathcal H_\ell$ has antipodal eigenvalue $(-1)^\ell$. Since the multiplicity space in (5) is finite dimensional, each nonzero sign subspace contains an actual finite-degree harmonic occurrence.

## Parity when the fourth row vanishes

For integral $\lambda$ and $\mu$ with $\lambda_4=\mu_4=0$, every nonzero coupling satisfies

$$
V_\lambda\subset V_\mu\otimes\mathcal H_\ell
\quad\Longrightarrow\quad
(-1)^\ell=(-1)^{|\lambda|+|\mu|},
\qquad |\lambda|=\sum_i\lambda_i.
\tag{8}
$$

One direct tensor proof is enough here. Realize $V_\lambda$ and $V_\mu$ as traceless Young tensors with at most three rows, and $\mathcal H_\ell$ as a symmetric traceless tensor. An SO(9)-invariant contraction is a sum of contractions made with the metric and the nine-index volume tensor; pairs of volume tensors reduce to metrics. A surviving single volume tensor could take at most three antisymmetrized slots from either Young tensor and at most one from the symmetric tensor. These total only seven, so every such volume-tensor term vanishes. Only metric contractions remain, forcing $|\lambda|+|\mu|+\ell$ to be even. This proves (8).

Thus a common $K$ type guarantees some harmonic coupling, and (8) determines its sign. No choice of an uncomputed harmonic degree is needed.

## Integral positive fourth row

Assume $\lambda$ is integral and $\lambda_4\ge1$. For an integer $b$, write $\lceil x\rceil_b$ for the smallest integer at least $x$ congruent to $b$ modulo two. Set

$$
b=\lambda_3-1,
\qquad
c=\lceil\lambda_4-1\rceil_b,
\qquad
a=\lceil\max\{b,\lambda_2-2\}\rceil_b.
\tag{9}
$$

Then $a\ge b\ge c\ge0$ and $a,b,c$ have the same parity. The scalar polynomial $P_{(a,b,c)}$ from the semiclassical note exists and is harmonic. Its product with $t_A$ is a nonzero physical highest vector of weight

$$
\mu=(a+2,b+1,c+1,1).
\tag{10}
$$

Both $\lambda$ and $\mu$ restrict to

$$
\nu_\pm=(\lambda_2,\lambda_3,\lambda_4,\pm1).
\tag{11}
$$

For $\mu$, the required interlacing is

$$
a+2\ge\lambda_2\ge b+1=\lambda_3
\ge c+1\ge\lambda_4\ge1.
$$

The rounding in (9) ensures this chain, including $c+1\le\lambda_3$. Equation (7) gives both signs using the same $\mu$. Moreover,

$$
0\le\mu_1-\lambda_2\le1,
\qquad \mu_2=\lambda_3,
\qquad 0\le\mu_3-\lambda_4\le1,
\qquad \mu_4=1.
$$

For the rectangular family $\lambda=(k,k,k,k)$, the formula reduces to

$$
P_{(k-1,k-1,k-1)}t_A=D^{k-1}t_A,
\qquad \mu=(k+1,k,k,1).
\tag{12}
$$

The common types are $(k,k,k,\pm1)$, so both conjugation signs have the same internal variational upper bound. The scalar-only $D^k s$ construction does not have this property.

## Integral zero fourth row

Assume $\lambda$ is integral, $\lambda_4=0$, and $\lambda_3\ge1$. First use the constant scalar seed $s$, with

$$
b_0=\lambda_3,
\qquad c_0=b_0\bmod2\in\{0,1\},
\qquad a_0=\lceil\lambda_2\rceil_{b_0},
\qquad \mu^{(0)}=(a_0,b_0,c_0,0).
\tag{13}
$$

Next use $t_B$, with

$$
b_1=\lambda_3-1,
\qquad c_1=b_1\bmod2,
\qquad a_1=\lceil\max\{b_1,\lambda_2-3\}\rceil_{b_1},
\qquad \mu^{(1)}=(a_1+3,b_1+1,c_1,0).
\tag{14}
$$

The corresponding nonzero physical highest vectors are $P_{(a_0,b_0,c_0)}s$ and $P_{(a_1,b_1,c_1)}t_B$. Both internal types share $(\lambda_2,\lambda_3,0,0)$ with $\lambda$ upon restriction to $K$. Since $a_j,b_j,c_j$ have the same parity,

$$
|\mu^{(0)}|\equiv\lambda_3,
\qquad
|\mu^{(1)}|\equiv\lambda_3-1
\pmod2.
$$

Equation (8) therefore gives respectively

$$
\chi_0=(-1)^{\lambda_1+\lambda_2},
\qquad \chi_1=-\chi_0.
\tag{15}
$$

Both choices differ by a bounded amount from $(\lambda_2,\lambda_3,0,0)$; the first coordinate differs by at most two, and the third is at most one.

## Half-integral weight

Let $\lambda$ be half-integral. Use

$$
b=\lambda_3-\tfrac12,
\qquad
c=\lceil\lambda_4-\tfrac12\rceil_b,
\qquad
a=\lceil\lambda_2-\tfrac12\rceil_b.
\tag{16}
$$

One option is the known nonzero highest spinor polynomial $O_{\mathrm{hw}}(X)s$, which gives

$$
P_{(a,b,c)}O_{\mathrm{hw}}(X)s,
\qquad
\mu=(a+\tfrac12,b+\tfrac12,c+\tfrac12,\tfrac12).
\tag{17}
$$

Both $\lambda$ and $\mu$ contain $(\lambda_2,\lambda_3,\lambda_4,\pm\tfrac12)$ on restriction to $K$. Equation (7) supplies both signs. The first three entries of $\mu$ differ from the three dropped target rows by at most one.

A simpler alternative uses the constant vector-spinor $t_C$. Keep $b,c$ as in (16), but set

$$
\widetilde a=\lceil\max\{b,\lambda_2-\tfrac32\}\rceil_b.
$$

Then

$$
P_{(\widetilde a,b,c)}t_C,
\qquad
\widetilde\mu=(\widetilde a+\tfrac32,b+\tfrac12,c+\tfrac12,\tfrac12)
\tag{17a}
$$

is a nonzero physical highest vector, has the same two common $K$ constituents, and again has a bounded displacement from the dropped target rows. This realizes the entire result using only constant seeds. The linear-spinor construction remains an alternative requiring no new constant-fermion representation beyond the scalar.

## Semiclassical consequence

For a constant normalized seed $t$ in (3), replacing the scalar singlet by $t$ leaves the scalar trial norm and kinetic identity unchanged. Its finite-matrix Yukawa norm is $O(|X|)$; at $X=k^{1/3}Y$ on the fixed scaled support it contributes at most $O(k^{1/3})=o(k^{4/3})$. In fact its pointwise expectation still vanishes because $t$ is a gauge singlet and a color-adjoint expectation must vanish. The optional linear spinor seed in (17) is treated by the weighted harmonic identity in [superspin-threshold-asymptotic.md](superspin-threshold-asymptotic.md).

Consequently, for any high-weight sequence $\lambda^{(k)}/k\to\Lambda$ with $\Lambda_3>0$, and either prescribed conjugation sign, these internal choices give the sharp upper coefficient

$$
\limsup_{k\to\infty}
\frac{\tau^W_{\lambda^{(k)},\chi}}{k^{4/3}}
\le F(\Lambda_2,\Lambda_3,\Lambda_4).
\tag{18}
$$

The branch $\lambda_4=0$ causes no loss when mixed with positive or half-integral fourth coordinates along the sequence: each branch has the same bounded weight displacement and the same scalar leading trial estimate. The [exact superspin exterior threshold](superspin-exterior-threshold.md) transfers the channel statement to the actual essential threshold whenever $\lambda_3>2$.
