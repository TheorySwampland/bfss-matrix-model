# Common free branch and full outgoing variance

## Result

The common free angular kernel has a useful dual polynomial description. Its positive endpoint is the common kernel of the sixteen free derivatives; its negative endpoint is the common kernel of the sixteen harmonic-projected coordinate Clifford multipliers. Both rows are nilpotent and anticommute internally. This characterization does not classify their multiplicities or identify all common solutions with the holomorphic construction.

Two variance conclusions go beyond the previously evaluated holomorphic positive family.

* On the entire degree-zero physical fermion space, the full centered potential variance has a uniform positive spherical average. With $d=N^2-1$, its lower bound is at least $(4/31)\,4N/(9d+2)$. This includes arbitrary constant gauge-singlet fermions, rather than only the selected highest-weight vacuum.
* Every common-color invariant harmonic spinor section of degree $\ell$ has scalar-potential expectation at least $4N/(9d+2\ell+2)$. In particular the explicitly constructed common negative family has a two-sided scalar moment of order $N/d$ when $\ell=O(d)$. For its fixed-degree projection, the complete retained outgoing variance is exactly twice that moment times $r^4$, even though its full centered potential variance remains unevaluated.

These are thirty-eighth-batch derivations, pending independent review. The fixed-degree statements do not control cancellation with other degrees in an actual low BFSS state. They do not supply a finite-mass spectral count.

## Dual endpoint description

Put $D=9d$, $a=(D-1)/2$, and let $\mathcal H_\ell$ be the vector-valued homogeneous harmonic polynomials of degree $\ell$, with their Fischer inner product. The fermion coefficients and free derivatives are those in [Actual angular mean](core-angular-mean.md#exact-mean):

$$
D_\alpha=\sum_{i,b}\Gamma_{ib}^\alpha\partial_{x_i^b},
\qquad X_\alpha=\sum_{i,b}\Gamma_{ib}^\alpha x_i^b,
\qquad
\{D_\alpha,D_\beta\}=2\delta_{\alpha\beta}\Delta.
\tag{1}
$$

Write $\pi_\ell$ for harmonic projection of homogeneous degree $\ell$ and define the raising row

$$
E_\alpha:\mathcal H_\ell\longrightarrow\mathcal H_{\ell+1},
\qquad
E_\alpha p=\pi_{\ell+1}(X_\alpha p)
=X_\alpha p-\frac{r^2}{D+2\ell-2}D_\alpha p.
\tag{2}
$$

The denominator is positive here since $D\ge27$. The explicit projection follows from $\Delta(X_\alpha p)=2D_\alpha p$ and $\Delta(r^2D_\alpha p)=2(D+2\ell-2)D_\alpha p$. Fischer adjointness gives $E_\alpha^*=D_\alpha$ between the indicated degrees. On harmonic polynomials,

$$
D_\alpha D_\beta+D_\beta D_\alpha=0,
\qquad
E_\alpha E_\beta+E_\beta E_\alpha=0.
\tag{3}
$$

For the second equality, an intermediate harmonic projection changes a polynomial only by a multiple of $r^2$, which the final projection removes; then use $\{X_\alpha,X_\beta\}=2\delta_{\alpha\beta}r^2$. In particular every individual $D_\alpha$ and $E_\alpha$ squares to zero on the harmonic direct sum.

For $p\in\mathcal H_\ell$, put $\tau=a+\ell$. The existing polar identity is $A_\alpha=\tau-X_\alpha D_\alpha$. Since $D_\alpha p$ is monogenic for that label, $E_\alpha D_\alpha p=X_\alpha D_\alpha p$. Also $\{D_\alpha,X_\alpha\}=2\mathsf E+D$ gives

$$
\begin{aligned}
D_\alpha^*D_\alpha&=\tau-A_\alpha,\\
E_\alpha^*E_\alpha
&=\frac{D+2\ell}{D+2\ell-2}
\bigl(\tau-1+A_\alpha\bigr).
\end{aligned}
\tag{4}
$$

Consequently the two endpoint spaces have the exact descriptions

$$
\boxed{
\begin{aligned}
\mathcal C_\ell^+
&=\{p:A_\alpha p=\tau p\ \forall\alpha\}
=\bigcap_\alpha\ker D_\alpha,\\
\mathcal C_\ell^-
&=\{p:A_\alpha p=(1-\tau)p\ \forall\alpha\}
=\bigcap_\alpha\ker E_\alpha.
\end{aligned}}
\tag{5}
$$

All spaces may be restricted to the physical gauge-invariant subspace because the maps commute with the combined gauge action. The second equality in (5) is equivalently the polynomial divisibility equation

$$
(D+2\ell-2)X_\alpha p=r^2D_\alpha p
\qquad(\alpha=1,\ldots,16).
\tag{6}
$$

This formulation is useful for studying the negative branch, but internal anticommutation alone does not prove that every negative vector is produced by the sixteen-derivative Kelvin map. No such completeness claim is made.

## Entire constant physical space

Every constant fermion vector is killed by every $D_\alpha$. Its gauge-invariant part therefore lies in $\mathcal C_0^+$. The companion [constant variance calculation](core-constant-variance-detail.md) proves, for every such vector $u$,

$$
\begin{gathered}
\mu_N=\int_{S^{D-1}}v\,d\sigma=\frac{4N}{9d+2},
\qquad
c_d=\frac{32d+78}{3(9d+4)}\le\frac{58}{31},\\
\boxed{
\int\|\overline B(n)u\|^2\,d\sigma
\le c_d\mu_N\|u\|^2,
\qquad
\int\langle u,S_B(n)u\rangle\,d\sigma
\ge(2-c_d)\mu_N\|u\|^2
\ge\frac4{31}\mu_N\|u\|^2.
}
\tag{7}
\end{gathered}
$$

The proof expands the actual cubic Clifford coefficient into the color-skew/spatial-vector and color-symmetric/spatial-three-form terms, bounds their Gaussian covariances, and uses the gauge-singlet condition to control the adjoint-current contribution. The full derivation, including all normalizations and the elementary Casimir bounds, is in that companion note. It treats either fermion parity. Since the centered free row vanishes, (7) gives a centered full radial variance of order $N^{7/3}$ at a fixed natural radius on the entire constant physical space.

## Harmonic Gram-minor bound

The next estimate does not assume any free-charge equation. Let $H$ be an arbitrary fermion-valued homogeneous harmonic polynomial of degree $\ell$. Use Gaussian measure with density proportional to $e^{-|X|^2}$, and let $\mathbb E_H$ denote expectation weighted by $\|H(X)\|^2$. Define

$$
Q(X)=\sum_{i<j}\left(|X_i|^2|X_j|^2-(X_i\cdot X_j)^2\right)
=\sum_{\substack{i<j\\ b<c}}
\left(x_i^b x_j^c-x_i^c x_j^b\right)^2.
\tag{8}
$$

Then

$$
\boxed{\mathbb E_H Q\ge(d-1)(9d+2\ell).}
\tag{9}
$$

Here is a direct oscillator proof which also accounts for possible cancellations between components of $H$. The normalized state $\psi(X)=H(X)e^{-|X|^2/2}$ belongs to the oscillator level of total occupation $\ell$, because harmonicity and homogeneity give $(-\Delta+|X|^2)\psi=(D+2\ell)\psi$. Put $a_t=(x_t+\partial_{x_t})/\sqrt2$, $a_t^*=(x_t-\partial_{x_t})/\sqrt2$, and $n_t=a_t^*a_t$, with $t=(i,b)$.

For each $i<j$, $b<c$, define

$$
T_{ijbc}=x_i^b x_j^c-x_i^c x_j^b,
\qquad
C_{ijbc}=a_{ib}a_{jc}-a_{ic}a_{jb}.
\tag{10}
$$

The component of $T_{ijbc}\psi$ at occupation $\ell+2$ is exactly $C_{ijbc}^*\psi/2$. Orthogonality of oscillator levels and the fact that its four coordinate labels are distinct give

$$
\begin{aligned}
\|T_{ijbc}\psi\|^2
&\ge\frac14\|C_{ijbc}^*\psi\|^2,\\
\|C_{ijbc}^*\psi\|^2
&=\|C_{ijbc}\psi\|^2
+\langle\psi,(n_{ib}+n_{jc}+n_{ic}+n_{jb}+2)\psi\rangle.
\end{aligned}
\tag{11}
$$

There are $36\binom d2$ minors, and each coordinate occupation appears in exactly $8(d-1)$ of them. Summing (11), discarding only nonnegative squared norms, and using $\sum_tn_t\psi=\ell\psi$ gives

$$
\mathbb E_H Q
\ge\frac14\left(36d(d-1)+8(d-1)\ell\right),
\tag{12}
$$

which is (9). No positivity of a normal-ordered scalar symbol is assumed.

Because $Q$ is homogeneous of degree four, polar separation with $\|H\|^2$ gives $\mathbb E_Hr^4=(D+2\ell)(D+2\ell+2)/4$. Thus the normalized angular section $h=H|_{S^{D-1}}$ satisfies the universal shape bound

$$
\boxed{
\int Q(n)\|h(n)\|^2\,d\sigma
\ge\frac{4(d-1)}{D+2\ell+2}\|h\|^2.
}
\tag{13}
$$

## Negative-family potential moment

Now suppose that $\|h(n)\|^2$ is invariant under a common $SO(d)$ rotation of the nine color vectors. The established actual color average is

$$
\int_{SO(d)}v(Rn)\,dR=\frac N{d-1}Q(n).
\tag{14}
$$

Using that invariance in (13) proves

$$
\boxed{
\langle h,vh\rangle\ge\frac{4N}{9d+2\ell+2}\|h\|^2.
}
\tag{15}
$$

This applies in particular to every vector of the [explicit common negative family](core-angular-mean.md#common-negative-construction). There $\ell=2k+16$, and the scalar compression is $\mu^-_{k,N}I$ by Spin(9) irreducibility. Combining (15) with the earlier Gram upper bound gives the new two-sided estimate

$$
\boxed{
\frac{4N}{9d+4k+34}
\le\mu^-_{k,N}\le\frac{4N}{9(d-1)}.
}
\tag{16}
$$

Both bounds have order $N/d$ for $k/d$ in any fixed bounded interval. Equation (15) applies to any harmonic space on which every vector has the stated invariant norm density, including reducible spaces; polarization gives its compressed quadratic-form inequality. It does not apply to an arbitrary high-color common-free vector, whose norm density need not have this invariance.

## Complete outgoing coefficient

Let $P$ be any angular projection contained in one ordinary harmonic degree and one common free endpoint, with $A_\alpha P=\lambda P$ for every label. The potential coefficient $B_\alpha(n)$ is odd under $n\mapsto-n$. Therefore

$$
PB_\alpha P=0,
\qquad P\overline M(r)P=\frac\lambda rP,
\qquad M_\alpha(r)=\frac{A_\alpha}{r}+r^2B_\alpha.
\tag{17}
$$

The complete retained variance, including all images outside $P$, is

$$
\begin{aligned}
J_P(r)&=\frac1{16}\sum_\alpha
P\left(M_\alpha-\frac\lambda r\right)^2P\\
&=r^4\frac1{16}\sum_\alpha PB_\alpha^2P
=\boxed{2r^4PvP}.
\end{aligned}
\tag{18}
$$

Its exact split into centered variance and outgoing mean energy is

$$
J_P(r)=r^4PS_BP+r^4P\overline B^2P.
\tag{19}
$$

Thus for the negative family, (16) proves

$$
\boxed{
J_{\mathcal U_k^-}(r)
\ge\frac{8Nr^4}{9d+4k+34}P_{\mathcal U_k^-}.
}
\tag{20}
$$

This is a bound for the complete outgoing quantity. It does not assert the same lower bound for $r^4S_B$ alone; (19) makes explicit where a still-unknown outgoing mean contribution may occur.

For a radial function with values in this fixed angular space, the actual Hamiltonian form is

$$
q_H[\Phi]=\frac12\int\|\Phi'\|^2\,dr
+\int\left[
\frac{\tau(\tau-1)}{2r^2}+\mu^-_{k,N}r^4
\right]\|\Phi\|^2\,dr,
\qquad \tau=a+2k+16.
\tag{21}
$$

Indeed the Yukawa diagonal compression vanishes by parity, and either root $\lambda=\tau$ or $1-\tau$ has $\lambda(\lambda-1)=\tau(\tau-1)$. Minimization over $r>0$ gives

$$
q_H[\Phi]\ge
\frac3{2^{4/3}}[\tau(\tau-1)]^{2/3}
\left(\frac{4N}{9d+4k+34}\right)^{1/3}\|\Phi\|^2.
\tag{22}
$$

In particular this is of order $N^{7/3}$ for $k=O(d)$, without restricting to a fixed annulus. The matching upper order follows from the upper bound in (16) and a radial test at the natural scale. More generally the displayed lower bound has order $N^{1/3}(d+k)$, with absolute comparison constants, throughout $N\ge2$, $k\ge0$.

## Boundary of the result

The full centered variance bound has now been extended from the chosen holomorphic vacuum to every constant gauge-singlet fermion, but it has not been extended to all nonconstant common positive solutions. The negative-family scalar moment and complete retained variance are uniformly positive, while its separate $PS_BP$ and $P\overline B^2P$ remain unevaluated. The dual raising-row description is exact, but it does not classify its kernel or prove Kelvin completeness.

Finally, the fixed-degree calculation (18) loses its parity simplification once an angular projection includes both parities. An actual low vector may involve many degrees and may cancel their kinetic and potential images. None of the bounds above supplies a dimension estimate for that simultaneous small-singular-value space. No excluded thirtieth-batch angular-singlet output or partner derivation is used here.
