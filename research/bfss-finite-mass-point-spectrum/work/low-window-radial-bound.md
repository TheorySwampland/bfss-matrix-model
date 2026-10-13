# Radial control of the full low spectral window

The fortieth-batch [balanced charge barrier](core-balanced-barrier.md) enlarges the unconditional turning radius below by $2^{1/3}$. It gives a full physical Dirichlet gap and exponential observation bound for the entire global low window inside every fixed radius below $(81/(16\sqrt2))^{1/3}\mathfrak s_N$. The general low-window bounds in this note remain available outside that enlarged forbidden core.

## Result

The inverse-radius estimate used for the zero state in [Selected ground energy equivalence](selected-ground-equivalence.md) extends to the entire physical low spectral subspace, including continuous spectral packets. It also gives weighted potential and radial derivative bounds without an outer-radius moment or an eigenvector premise.

Write

$$
d=N^2-1,\qquad D=9d,\qquad
\mathfrak s_N=\sqrt d\,N^{-1/6},\qquad
E_N=\frac b{2N},\qquad
\Pi_{N,b}=\mathbf1_{[0,E_N]}(H_N),\qquad b>0.
\tag{1}
$$

Let $V$ be the scalar quartic potential, $\mathscr T=\partial_r+(D-1)/(2r)$, and $C_\alpha=\sqrt2c_\alpha/r$ the actual radial Clifford multiplier. For every fixed $p>0$ and all sufficiently large $N$,

$$
\boxed{\quad
\|r^{-p/2}\Pi_{N,b}\|^2
\le C_{b,p}\mathfrak s_N^{-p}.
\quad}
\tag{2}
$$

The sufficiently large rank condition ensures local integrability of the requested singular power. In particular it covers $p=1,2,4$ for the following consequences:

$$
\boxed{\begin{aligned}
\|r^{-1}V^{1/2}\Pi_{N,b}\|^2&\le C_bN^{2/3},\\
\|\mathscr T\Pi_{N,b}\|^2
+\max_\alpha\|H_N^{1/2}C_\alpha\Pi_{N,b}\|^2
&\le C_bN^{1/3}.
\end{aligned}}
\tag{3}
$$

All maps in (2)--(3) have their actual closed multiplication, distributional derivative or physical form-domain meaning. No ground-state projection or Spin(9) singlet restriction is imposed. There is no commutation of a position weight with the spectral projection.

There is a useful asymptotic constant in (2). Put

$$
c_* =\left(\frac{81}{32\sqrt2}\right)^{1/3}.
\tag{4}
$$

Then for every fixed $b,p>0$,

$$
\boxed{\quad
\limsup_{N\to\infty}
\mathfrak s_N^p\|r^{-p/2}\Pi_{N,b}\|^2
\le c_*^{-p}.
\quad}
\tag{5}
$$

This is a bound from the comparison barrier, not an asserted sharp constant for the BFSS operator. The derivative bound in (3) has exponent $1/3$, far above the required $-1$ trial-energy exponent. It constrains all low spectral states without distinguishing atoms from continuum. These are new twenty-third-batch derivations, pending independent review.

## Spectral small-ball comparison

The [radial barrier](radial-barrier.md#elliptic-extension-of-a-spectral-vector) already provides an operator estimate by extending a spectral vector to one additional Euclidean coordinate. For a normalized $\psi\in\operatorname{Ran}\Pi_{N,b}$, set

$$
\Psi(X,t)=\cosh(t\sqrt{2H_N})\psi(X).
\tag{6}
$$

The bounded energy support makes this locally smooth and gives the exact elliptic equation in $D+1$ variables. Use the proved sharp fermion bound

$$
F(X)\ge-\kappa_Nr,
\qquad \kappa_N=4\sqrt{2Nd},
\qquad \kappa_N\mathfrak s_N^3=4\sqrt2\,d^2.
\tag{7}
$$

The proof of the barrier applies with this coefficient in place of its original coarse one. Choose fixed numbers

$$
0<c<C_0<c_*,\qquad 1<\alpha<C_0/c,
\qquad R=C_0\mathfrak s_N,\qquad r_0=c\mathfrak s_N.
\tag{8}
$$

For $0<r\le r_0$, take the intermediate comparison radius $s=\alpha r$. The cylinder height in the barrier proof is

$$
\ell=a_\alpha r,
\qquad a_\alpha=\sqrt{\frac{(1+\alpha)^2}{4}-1}>0.
\tag{9}
$$

Equation (12) of that proof gives

$$
\begin{aligned}
p_\psi(r):=\|\mathbf1_{\{|X|\le r\}}\psi\|^2
\le{}&2R\left[
\frac{a_\alpha^{-1}+4a_\alpha/(\alpha-1)^2}{r}
+2\alpha a_\alpha\kappa_N r^2\right]\\
&\times e^{2R\sqrt{2E_N}}
\left(\frac{\alpha r}{R}\right)^{\beta_N},\\
\beta_N={}&2+
\sqrt{(9d-1)^2-32\sqrt2 C_0^3d^2}.
\end{aligned}
\tag{10}
$$

The discriminant is positive for all sufficiently large $N$ by (8). The choice $D+1$ in (6) is responsible for $9d-1$ in (10); the exact-eigenvector comparison in $D$ dimensions has a different lower-order term.

On $0<r\le r_0$, each of the two prefactor terms in (10) is at most its value at $r_0$ times $r_0/r$. Therefore

$$
\boxed{\quad
p_\psi(r)\le A_N\left(\frac r{r_0}\right)^{\gamma_N},
\qquad \gamma_N=\beta_N-1,
\quad}
\tag{11}
$$

where a constant depending only on $c,C_0,\alpha$ gives

$$
\begin{aligned}
A_N&\le C(1+d^2)
\exp\left\{2C_0\sqrt b\,\sqrt d\,N^{-2/3}
+\beta_N\log\left(\frac{\alpha c}{C_0}\right)\right\},\\
\gamma_N&=d\sqrt{81-32\sqrt2 C_0^3}+O(1).
\end{aligned}
\tag{12}
$$

Since $\alpha c/C_0<1$, one has $A_N\le\exp\{-aN^2+O_b(N^{1/3}+\log N)\}$ for a fixed $a>0$. Every estimate is uniform over the unit sphere of the physical spectral subspace. In particular it does not substitute an eigenvalue equation for a spectral packet.

## Singular observable

For $0<p<\gamma_N$, integrate (11) against the radial probability measure. The outer contribution and the boundary term of the inner integration combine to give

$$
\begin{aligned}
\langle r^{-p}\rangle_\psi
&\le r_0^{-p}+p\int_0^{r_0}r^{-p-1}p_\psi(r)\,dr\\
&\le r_0^{-p}\left(1+\frac{pA_N}{\gamma_N-p}\right).
\end{aligned}
\tag{13}
$$

This both proves that the singular multiplier is defined on the entire spectral range and bounds its operator norm there. Taking the supremum over normalized $\psi$ proves (2). Equations (12)--(13) give

$$
\limsup_{N\to\infty}
\mathfrak s_N^p\|r^{-p/2}\Pi_{N,b}\|^2\le c^{-p}
\quad\text{for every }c<c_*.
\tag{14}
$$

Letting $c\uparrow c_*$ proves (5). No assertion at a singular power comparable to or exceeding the ambient dimension is needed. The explicit restriction $p<\gamma_N$ keeps the finite-rank integrability condition visible.

## Weighted physical potential

The spectral vector belongs to $D(H_N)$ and satisfies $\|H_N\psi\|\le E_N$. For a smooth scalar compact cutoff $w$, the actual scalar localization identity is

$$
\frac12\|\nabla(w\psi)\|^2+\langle w^2V\rangle_\psi
=\operatorname{Re}\langle w^2\psi,H_N\psi\rangle
-\langle w^2F\rangle_\psi
+\frac12\|dw\,\psi\|^2.
\tag{15}
$$

Take $w=\chi_{\delta,L}/r$, with an inner and outer cutoff exhausting $(0,\infty)$. The moments with $p=1,2,4$ from (13) justify the negative Yukawa integral, the pairing with $H_N\psi$, and all derivative errors. In particular the inner transition is bounded by a constant times $\delta^{-4}p_\psi(2\delta)\to0$, while the outer transition has a vanishing inverse power of $L$. Fatou's lemma gives the actual weighted gradient and potential integrability. Writing $M_{-p}(\psi)=\langle r^{-p}\rangle_\psi$, one obtains

$$
\boxed{\quad
\left\langle\frac V{r^2}\right\rangle_\psi
\le\kappa_N M_{-1}(\psi)
+E_N M_{-4}(\psi)^{1/2}
+\frac12M_{-4}(\psi).
\quad}
\tag{16}
$$

The Hamiltonian pairing is bounded by $E_N\|r^{-2}\psi\|$; it is not replaced by the generally false local inequality $\operatorname{Re}\langle\psi(X),H_N\psi(X)\rangle\le E_N|\psi(X)|^2$.

Since $\kappa_N/\mathfrak s_N=4\sqrt2N^{2/3}$, equations (2) and (16) prove the first bound in (3). The weighted kinetic norm $\|\nabla(r^{-1}\psi)\|$ has the same squared upper bound. The smaller Hamiltonian term has order $E_N\mathfrak s_N^{-2}=O_b(N^{-8/3})$.

## Radial Clifford form domain

Use the actual physical identities from [the radial spinor energy calculation](radial-spinor-energy.md#local-domain-and-response-identity):

$$
[H_N,c_\alpha]=-iQ_\alpha+3iB_\alpha,
\qquad
\{Q_\alpha,C_\alpha\}=-i\sqrt2\mathscr T,
\qquad
c_\alpha^2=r^2/2,
\qquad B_\alpha^2=V.
\tag{17}
$$

These are physical local operator identities. The displayed same-charge anticommutator holds before imposing the zero-charge equation; its use here retains $Q_\alpha\psi$. Also $\{c_\alpha,B_\alpha\}=0$, so

$$
\|ic_\alpha B_\alpha\|=r\sqrt{V/2}.
\tag{18}
$$

For a real compact annular cutoff $\chi$, apply scalar localization to $c_\alpha\psi$ with multiplier $\sqrt2\chi/r$. The commutator in (17) gives the exact identity

$$
\begin{aligned}
q_H[\chi C_\alpha\psi]
={}&\operatorname{Re}\langle\chi^2\psi,H_N\psi\rangle
-2\operatorname{Re}\left\langle\frac{\chi^2}{r^2}c_\alpha\psi,
iQ_\alpha\psi\right\rangle\\
&+6\operatorname{Re}\int\frac{\chi^2}{r^2}
\langle\psi,ic_\alpha B_\alpha\psi\rangle\,dX
+\frac12\|(\chi'-\chi/r)\psi\|^2.
\end{aligned}
\tag{19}
$$

Its right side is uniformly bounded along the exhausting cutoffs by (13), (16), and $\|Q_\alpha\psi\|^2=q_H[\psi]\le E_N$. The compact products converge to $C_\alpha\psi$ in $L^2$. Weak compactness in the closed form graph therefore places $C_\alpha\psi$ in the physical form domain, without an assumption that $r\psi$ or $r^2\psi$ is square integrable. This uses only compact instances of (19); no uncut vector $c_\alpha\psi$ is assigned an operator domain.

Put $A_\psi=\langle V/r^2\rangle_\psi$. Taking the limit and using (18) gives, separately for every charge index,

$$
\boxed{\quad
q_H[C_\alpha\psi]
\le E_N+\sqrt{2E_N M_{-2}(\psi)}
+3\sqrt2\sqrt{A_\psi}
+\frac12M_{-2}(\psi).
\quad}
\tag{20}
$$

For the charge term in (19), its norm is at most $\sqrt2\|\chi\psi/r\|\|\chi Q_\alpha\psi\|$. For the potential term, (18) and Cauchy--Schwarz give $3\sqrt2\sqrt{A_\psi}$ after normalization. The scalar cutoff derivative terms vanish by (11). These estimates retain the nonzero charge of a general low spectral state.

## Radial derivative

The second identity in (17), now between actual closed-domain vectors, proves that $\mathscr T\psi\in L^2$ and

$$
\sqrt2\|\mathscr T\psi\|
\le\|Q_\alpha C_\alpha\psi\|+\|C_\alpha Q_\alpha\psi\|
\le\sqrt{q_H[C_\alpha\psi]}+\sqrt{E_N}.
\tag{21}
$$

Equations (16) and (20) show that the right-hand squared charge energy is $O_b(N^{1/3})$, uniformly over the normalized spectral range. This proves the remaining assertions in (3). In particular the full radial half-density derivative is controlled; it is not replaced by the derivative of the scalar radial probability density.

The argument works on the complete physical Hilbert space and retains all Spin(9) types and both parities. It neither assumes nor derives that a low spectral vector is an eigenvector. The sharper ground-state weighted virial in [Radial negative weight](radial-negative-weight.md) uses stationarity to improve constants; that extra step is not applied to arbitrary packets here.

## Scope

Equations (2) and (5) quantify how singular interior observables act on the entire massive-window spectral range. They can be inserted into a genuine child spectral projection without requiring an internal eigenstate. Equation (16) supplies a weighted physical form budget in the same scope, and (3) controls radial Clifford trial images of all such vectors.

The bounds allow radius of order $\mathfrak s_N$ or larger and do not supply an outer moment. Their uniformity in the original massive window does not turn their derivative exponent $N^{1/3}$ into the desired $N^{-1}$. Since both the zero state and low-energy continuum satisfy the same estimates, the inequalities alone provide no positive point-spectrum exclusion or existence claim.
