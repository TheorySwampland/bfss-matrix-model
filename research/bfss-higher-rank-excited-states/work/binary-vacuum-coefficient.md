# Binary vacuum coefficient

Date: 2026-10-14. Status: direct Hamiltonian coefficient calculations at the scalar SU(3) $2+1$ center. The static order-$h^2/r^2$ coefficient cancels after the actual gauge kinetic ordering and the virtual Yukawa term are included. A radial order-$h^2p_c^2/r^3$ virtual coefficient is also identified, in the fixed physical center coordinate and the normalized band frame. It is removable by a further slow coordinate correction. These local coefficient calculations do not establish an operator-domain intertwiner uniform through noncommuting child configurations. The unit [ENTRY](../ENTRY.md) was read in full.

## Normalization

Use the trace metric, Hermitian matrices, $[X,Y]=(XY-YX)/i$, and

$$
H_h=-\frac{h^2}{2}\Delta+h^{-2}V_4+V_F,
\qquad V_4=\frac12\sum_{i<j}|[X_i,X_j]|^2.
$$

Set $C=\operatorname{diag}(1,1,-2)/\sqrt6$, write the scalar block center as $c e C$ with $|e|=1$, and put

$$
\kappa=\sqrt{3/2},\qquad r=\kappa c.
$$

Thus $c$ is the canonical center radius, while $r$ is either crossblock root separation. The fast space is $e^\perp\otimes\mathfrak n$, with $\dim\mathfrak n=4$ and $32$ real bosons. Its Gaussian has covariance $h^2/(2r)$ in an orthonormal real fast basis. All slow fermions, including the complete SU(2) child module, are retained.

For a trace-orthonormal basis $q$ of $\mathfrak k_0=\mathfrak{su}(2)\oplus\mathbb RC$, let $K_q=\operatorname{ad}(q)|_{\mathfrak n}$ and

$$
I_q=\operatorname{Tr}_{\mathfrak n}(K_q^*K_q).
$$

The center has $I_C=6$, each of the three internal colors has $I_q=2$, and $\sum_qI_q=12$.

## Static coefficient

The scalar vacuum coefficient has four contributions at order $h^2/r^2$.

* The full Born–Huang term is $54h^2/r^2$.
* The fast quartic vacuum expectation is $42h^2/r^2$.
* The net gauge kinetic and density contribution is zero at this order.
* The virtual fast-linear Yukawa term is $-96h^2/r^2$.

Consequently their sum vanishes. The cancellation is a statement about the complete scalar coefficient at $B=0$ and zero slow momentum, rather than about any one summand.

### Born–Huang term

In the fixed-$e$ spectral slice, changing a slow color $q$ parallel to $e$ changes the Gaussian frequency and gives

$$
\|\partial_{b_e^q}\chi\|^2=I_q/r^2.
$$

Changing it in any one transverse spatial direction rotates the filled fast fermion projector and gives the same norm. For example, in complex color notation the negative spin projector is $(1-\gamma_e)/2$; the corresponding Slater determinant quantum metric is $\frac12\operatorname{Tr}(\partial P)^2=I_q/r^2$. The bosonic derivative in this transverse direction vanishes at the scalar point. The Berry form is zero there. Summing all nine spatial directions and four slow colors therefore yields

$$
\frac{h^2}{2}\sum_{i,q}\|\partial_{b_i^q}\chi\|^2
=\frac{9h^2}{2r^2}\sum_qI_q
=54h^2/r^2.
$$

### Quartic term

For each of the eight transverse directions write

$$
Y_i=\begin{pmatrix}0_2&z_i\\z_i^\dagger&0\end{pmatrix},
\qquad z_i\in\mathbb C^2,
\qquad
\mathbb E[z_{ia}\overline{z_{jb}}]
=\sigma\delta_{ij}\delta_{ab},\quad \sigma=\frac{h^2}{2r}.
$$

For independent $z,w$,

$$
|[Y(z),Y(w)]|^2
=2|z|^2|w|^2+2|z^\dagger w|^2
-4\operatorname{Re}(z^\dagger w)^2,
$$

whose mean is $12\sigma^2$. There are $28$ spatial pairs, hence

$$
\langle h^{-2}V_4(Y)\rangle
=h^{-2}\frac{28}{2}\,12\sigma^2
=42h^2/r^2.
$$

There is no pure-fast bosonic cubic term for this binary splitting: $[\mathfrak k_0,\mathfrak n]\subset\mathfrak n$, $[\mathfrak n,\mathfrak n]\subset\mathfrak k_0$, and the trace metric makes the two spaces orthogonal.

### Gauge kinetic term

The fixed-$e$ slice density is $j=|\det_{\mathfrak n}K_e|$. Its positive square root is the determinant of the two-by-two crossblock separation matrix. At the scalar point its Laplacian in the four slow $e$-colors vanishes: the center second derivative is $2\kappa^2=3$, while the sum of the three internal second derivatives is $-3$. Thus the density conjugation potential $\frac{h^2}{2}j^{-1/2}\Delta j^{1/2}$ vanishes.

The eliminated longitudinal momentum contains the orbital generator and the fermion gauge generator. Locally its orbital part has the schematic exact linear expression

$$
L_A^{\rm orb}=\sum_{i\perp e,q,F}f_{AqF}
\left(b_i^q p_{Y_i^F}-Y_i^F p_{b_i^q}\right).
$$

At $B=0$, squaring this expression must precede evaluating its coefficients. The derivative of $b_i^q$ contributes $iY_i^Fp_{Y_i^F}$, whose vacuum mean is $-1/2$. Summing the eight spatial directions and the color contractions gives $-4\sum_qI_q=-48$. The longitudinal kinetic prefactor is $h^2/(2r^2)$, so this contribution is $-24h^2/r^2$.

The fast-vacuum expectation of the squared fermion gauge generator is $4\sum_qI_q=48$, giving $+24h^2/r^2$. The potentially nonscalar covariance contracts a color trace of a commutator and vanishes because the crossblock complex structure commutes with the $\mathfrak u(2)$ representation. The two terms cancel. Substituting $B=0$ before squaring the orbital generator would incorrectly omit the negative term.

### Virtual Yukawa term

Let $W$ be the fast-linear, slow-fast-fermion Yukawa operator. Its image on the vacuum has one bosonic and one fermionic excitation, of total fast energy $2r$. Gaussian and Clifford contraction gives

$$
P W^2P=\frac{16h^2}{r}\sum_qI_q\,P
=192h^2r^{-1}P.
$$

The fast fermion covariance part involving the crossblock complex structure again vanishes by the color commutator trace. Therefore

$$
-P W(H_f|_{P^\perp})^{-1}WP
=-96h^2r^{-2}P.
$$

This is the Hamiltonian virtual coefficient. It is not obtained by discarding complementary outputs in a charge square. The cancellation agrees with the free leading asymptotic Hamiltonian found for fully separated commuting centers by [Konechny, equations (24)–(26)](https://arxiv.org/pdf/hep-th/9805046); that different all-root regime is not a uniform binary-child theorem.

## Radial momentum coefficient

Keep the canonical center coordinate $c$, with direction $e$ fixed. The normalized scalar fast section obeys

$$
\partial_c\chi
=\left(\frac8c-\frac{r|Y|^2}{2h^2c}\right)\chi,
\qquad \|\partial_c\chi\|^2=\frac4{c^2}.
$$

This derivative is a pure two-boson breathing excitation, hence

$$
\left\langle\partial_c\chi,
(H_f|_{P^\perp})^{-1}\partial_c\chi\right\rangle
=\frac2{rc^2}=\frac3{r^3}.
$$

The radial mixed kinetic symbol is $-ih\xi_c\partial_c\chi$. Its normalized second-order virtual contribution is therefore

$$
\boxed{-3h^2\xi_c^2/r^3.}
$$

There is no direct radial metric correction to this monomial: the intrinsic radial vector $eC$ is exactly orthogonal to the fast, internal slow, and gauge-orbit directions. The static Yukawa source has different fast fermion parity from the radial breathing source and does not cross with it. Common center kinetic energy cancels in the fiber Sylvester denominator, as in [the local virtual coefficient](local-virtual-band-coefficient.md).

This coefficient is tied to the indicated frame and coordinate. For radial motion the kinetic coefficient is $\frac12-2h^2/(\kappa c^3)$. The near-identity change

$$
s=c-\frac{h^2}{\kappa c^2}
$$

flattens its principal radial coefficient through order $h^2$. The corresponding half-density transformation must accompany it. Thus this term requires an explicit correction if the target generator is the unmodified product Hamiltonian, but does not obstruct a general corrected reconstruction.

## Noncommuting child limitation

The quadratic potential also contains $h^{-2}\langle[B_i,B_j],[Y_i,Y_j]\rangle$. Vacuum scaling makes its mixed norm proportional to $\|[B,B]f\|/r$; its virtual form naturally has scale $\|[B,B]f\|^2/r^3$. Bounded child energy alone does not bound the child kinetic and quartic forms uniformly, because the negative Yukawa term grows with $|B|$. The prepared trajectory in [binary phase space capture](binary-phase-space-capture.md#moment-consequence) supplies only the stated bound by $C(1+t)$ for those forms, giving the scale $h^2(1+t)/r^3$ for this class.

The calculations above neither prove cancellation of that noncommuting coefficient nor control the higher child graph norms required when the actual Hamiltonian acts on a dressed vacuum. A uniform binary intertwining estimate therefore needs additional work beyond the scalar static cancellation.
