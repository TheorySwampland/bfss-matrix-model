# Fast angular radial recursion obstruction

Date: 2026-10-16. Batch: 051. Status: a concrete fast-angular sideband disproves a uniform small-gain estimate for the naive radial transport recursion on the previously admitted entry-transient class. It does not prove that this sideband has a nonzero coefficient in the actual BFSS packet, and it does not obstruct a different prepared construction. The deduction awaits independent review.

The unit [ENTRY](../ENTRY.md) was read in full. The relevant accepted input is the differentiated entry-transient estimate in [periodic metaplectic flux transport](periodic-metaplectic-flux-transport.md). That estimate proves that one uncorrected transient is an admissible small physical residual. Repeatedly inverting its first-order radial transport introduces an additional parameter which is large on the accepted entry scale.

## Exact collar computation

Write $h=\varepsilon^3$, $r_0=\varepsilon L$, and consider the leading fast characteristic operator and the longitudinal second-derivative remainder after division by the first-order transport coefficient:

$$
\mathcal D_0=r\partial_r+\frac A r\partial_\theta,
\qquad
\mathcal B=\lambda h r^{-1}\partial_r^2,
\qquad A\ne0,\quad\lambda\ne0.
\tag{1}
$$

The nonzero constants include the central angular velocity and radial kinetic coefficient; harmless factors of $i$ may be included in $\lambda$. Let $\mathcal S$ be the zero-entry right inverse of $\mathcal D_0$, obtained by integrating along its characteristics with measure $ds/s$.

For a fixed nonzero integer $m$, the phase

$$
\psi(\theta,r)=\theta+A(1/r-1/r_0)
\tag{2}
$$

satisfies $\mathcal D_0\psi=0$. Put $t=r/r_0$ and define $V_kf(t)=\int_1^t s^{-k}f(s)\,ds$. Direct differentiation gives the exact identity

$$
\mathcal S\mathcal B[e^{im\psi}g(t)]
=e^{im\psi}\lambda\Lambda\left[
-m^2A^2V_6g
+r_0(-2imA V_4g'+2imA V_5g)
+r_0^2V_2g''\right],
\qquad \Lambda=\frac h{r_0^5}.
\tag{3}
$$

For each fixed integer $n\ge1$ and each fixed finite $t$-derivative order, (3) implies uniformly on a fixed collar $1\le t\le2$ that

$$
(\mathcal S\mathcal B)^n[a_0e^{im\psi}]
=a_0e^{im\psi}(-\lambda m^2A^2\Lambda)^n
\frac1{n!}\left(\frac{1-t^{-5}}5\right)^n
+O(a_0\Lambda^n r_0).
\tag{4}
$$

The proof is finite composition of the exact operator (3). Its leading term uses $V_6^n1=(V_61)^n/n!$; each other term carries at least one extra factor $r_0$. In particular, the leading term has a lower norm bound on any fixed subcollar away from $t=1$. There is no appeal to convergence of an infinite series.

## Admitted entry size

The full flat-sector entry discrepancy in the periodic transport estimate is bounded by

$$
a_0=\frac{r_0^3}{\varepsilon}=\varepsilon^2L^3.
\tag{5}
$$

The class described by that bound and its fixed angular derivatives admits a single Fourier sideband of size (5). On that class, (4) gives first and second correction sizes

$$
a_0\Lambda=L^{-2},\qquad
a_0\Lambda^2=\varepsilon^{-2}L^{-7}.
\tag{6}
$$

For $L=h^{-1/30}=\varepsilon^{-1/10}$, the second is $\varepsilon^{-13/10}$ and diverges. The first correction is small in amplitude, but its new second-derivative residual is not small. With the physical flux measure comparable to $\varepsilon r^{-2}dr$, its original-energy residual on the entry collar has size

$$
L^{-3/2}\Lambda
=\varepsilon^{-2}L^{-13/2}.
\tag{7}
$$

By contrast, the corresponding residual of the uncorrected transient is only $O(L^{-3/2})$, as already proved in the periodic transport note. Thus this computation leaves that accepted one-step estimate intact. It invalidates the inference that applying the same radial inverse repeatedly must improve it.

The actual radial Hessian has $\partial_{p_r}^2p=1/2+O(r)$, so the principal term responsible for (3) is nonzero. On $e^{im\psi}$ it gives the $m^2A^2r^{-4}$ factor. The longitudinal cross term with the fast action has at most $r^{-2}$ on this sideband; the pure action term has no such radial factor. Smooth local canonical connections alter the leading coefficient by a bounded nonzero factor or contribute lower radial powers. They do not cancel this principal second-derivative term.

The conclusion is a failure of a uniform estimate on the admitted transient class. The existing upper bound (5) alone does not establish that an actual nonzero Fourier coefficient of this size is present, so no lower bound for the actual physical residual follows from (7).

## Separate scale condition

Even boundedness of the iteration parameter requires

$$
\Lambda\lesssim1
\quad\Longrightarrow\quad
r_0\gtrsim h^{1/5},\qquad L\gtrsim h^{-2/15}.
\tag{8}
$$

A claimed gain $\Lambda\lesssim L^{-1/2}$ would require $L\gtrsim h^{-4/27}$. Neither condition holds in the previously proved growing-entry range.

There is also a distinct obstruction to applying a radial outgoing-root factorization directly at the original entry. Its near-central characteristic cone requires $|\delta J|\lesssim r_0^4$. A fixed nonzero fast Fourier mode has $\delta J=hm$, so small norm by itself does not place that mode in the cone. For $L=h^{-\alpha}$,

$$
\frac h{r_0^4}=h^{-1/3+4\alpha}\longrightarrow0
\quad\text{only if}\quad\alpha>\frac1{12}.
\tag{9}
$$

The symbol factorization parameter $h/r_0^4$ and the moment-recursion parameter $h/r_0^5$ are different. Both are large on the old entry scale.

## Preparation route

A useful replacement must remove the freely transported fast sideband from the entry data or treat it through the fast-angular operator itself. The separate [prepared inner construction](prepared-inner-finite-transport.md) averages the fast angle, uses radial transport inversion only on its zero mode, and uses the local inverse of $\Omega D_\theta$ on the nonzero modes. Its later [outer switch](finite-outgoing-root-transport.md) enters the genuine outgoing-root cone. Those finite constructions retain the complete Clifford mean and flat coupling, prove the required fixed derivative and moment bounds, and estimate the actual physical operator remainder. Their combined conclusion is [the target-height response](target-height-compact-core-response.md). Equations (3)–(9) explain why that different construction cannot be replaced by a generic radial Neumann claim.
