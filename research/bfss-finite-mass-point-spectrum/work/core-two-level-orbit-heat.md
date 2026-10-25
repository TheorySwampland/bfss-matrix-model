# Two-level orbit heat comparison

## Result and scope

A two-level Hermitian matrix admits a finite-rank hypergeometric upper comparison for its full bosonic displacement integral. It is exact at the rank-one projection endpoint and strictly strengthens the simpler largest-inertia Ward comparison through an explicit exponential bound. Generalized Hölder carries the same comparison to the actual two-component Pauli tuple at its original displacement coefficient.

The proof uses projector algebra and the trace-metric normalization in the [full-displacement Ward note](core-orbit-ward-character.md#metric-and-positive-commutator-map). No Jacobi density or HCIZ formula is required. The hypergeometric function evaluates the comparison distribution; except at the stated endpoint, it is not asserted to equal the actual orbital integral.

The result is an upper bound on a group factor. It supplies no lower bound, no negative complete spatial phase, no strict summed capacity below $256$, and no positive point-spectrum conclusion. The thermal Hölder option below keeps the same covariance and Yukawa time, but its loss is explicit. It is complementary to the direct joint Ward estimate, not a replacement for it. New batch-94 conclusions await independent review.

## Parameter and normalization

Let $N\ge2$ be an integer and let $P$ be a Hermitian projection of rank $k$, where

$$
1\le k\le\lfloor N/2\rfloor,\qquad
c\in\mathbb R,\qquad q\ge0,\qquad
z=c(P-kI/N).
\tag{1}
$$

Every nonzero traceless Hermitian matrix with exactly two eigenvalues has this form after possibly replacing $P$ by $I-P$ and $c$ by $-c$. This replacement allows the rank restriction in (1) without changing $z$. Set

$$
p=k(N-k),\qquad
r_z^2=\operatorname{Tr}z^2=\frac{c^2p}{N},\qquad
t=2qc^2,\qquad
\mathscr D_z(q)=\int_{SU(N)}e^{-q\|z-gzg^\dagger\|_{\rm HS}^2}\,dg.
\tag{2}
$$

Haar measure is normalized to one. The same integral over $U(N)$ agrees because the integrand is unchanged by scalar phases. The cases $c=0$ or $q=0$ have $\mathscr D_z(q)=1$ and correspond to $t=0$ below. Ranks zero and $N$ give $z=0$ and are covered separately by this convention.

Use the nonpositive Laplacian $\Delta$ and trace metric of the Ward note, whose adjoint Casimir is $2N$. For

$$
Q=gPg^\dagger,\qquad
H=P(I-Q)P\big|_{\operatorname{ran}P},\qquad
X=\operatorname{Tr}_{\operatorname{ran}P}H,
\tag{3}
$$

one has $0\preceq H\preceq I_k$, $0\le X\le k$, and

$$
\frac12\|z-gzg^\dagger\|_{\rm HS}^2=c^2X,\qquad
\Delta X=2(p-NX),\qquad
|\nabla X|^2=2\operatorname{Tr}(H-H^2).
\tag{4}
$$

For the Laplacian identity, $X=k-\operatorname{Tr}(PQ)$ and the traceless part of $P$ is an adjoint matrix coefficient. Equivalently apply $\Delta h=2N(r_z^2-h)$ to $h=c^2X$. The identity for $X$ is independent of $c$, including at $c=0$.

For the gradient identity, write $Q$ in blocks relative to $\operatorname{ran}P\oplus\ker P$, with upper-left block $C=PQP$ and off-diagonal block $B$. The projection identity $Q^2=Q$ gives $BB^\dagger=C-C^2$. Consequently

$$
\|[P,Q]\|_{\rm HS}^2
=2\operatorname{Tr}(C-C^2)
=2\operatorname{Tr}(H-H^2).
\tag{5}
$$

Differentiation along the trace-orthonormal generators identifies $\nabla X$, up to sign, with $i[P,Q]$. This proves the remaining assertion of (4).

## Tilted identity and hypergeometric comparison

Define the entire function and tilted expectation

$$
Z(t)=\int e^{-tX(g)}\,dg,\qquad
\mathbb E_t f=\frac{\int f(g)e^{-tX(g)}\,dg}{Z(t)},\qquad
\mathscr D_z(q)=Z(2qc^2).
\tag{6}
$$

For real $t\ge0$, $Z(t)>0$. All derivatives under the integral are justified by $0\le X\le k$. Integrating $\Delta e^{-tX}$ over the compact group and using (4), for $t>0$ one obtains

$$
\boxed{
p=(N+t)\mathbb E_tX-t\mathbb E_t\operatorname{Tr}H^2.
}
\tag{7}
$$

At $t=0$ the same identity holds by continuity. Indeed $\int Q\,dg=(k/N)I$ gives $\mathbb E_0X=p/N$.

The pointwise inequality $\operatorname{Tr}H^2\ge X^2/k$ retains the fluctuation of $X$. Since $-Z'/Z=\mathbb E_tX$ and $Z''/Z=\mathbb E_tX^2$, equation (7) implies

$$
tZ''(t)+k(N+t)Z'(t)+kpZ(t)\le0,\qquad
Z(0)=1,\qquad Z'(0)=-p/N.
\tag{8}
$$

Define

$$
\begin{aligned}
F_{N,k}(t)
&={}_1F_1(p;kN;-kt)\\
&=\frac{\Gamma(kN)}{\Gamma(p)\Gamma(k^2)}
\int_0^1e^{-ktv}v^{p-1}(1-v)^{k^2-1}\,dv.
\end{aligned}
\tag{9}
$$

The equality in (9) can be taken as an integral definition: expansion of the exponential gives the entire hypergeometric series, since the beta moment is $(p)_j/(kN)_j$. Here $(a)_j=a(a+1)\cdots(a+j-1)$ and $(a)_0=1$. Both beta parameters are positive for every rank in (1), and $p+k^2=kN$.

Termwise differentiation of that series, or integration by parts in the positive beta integral, gives

$$
tF_{N,k}''+k(N+t)F_{N,k}'+kpF_{N,k}=0,\qquad
F_{N,k}(0)=1,\qquad F_{N,k}'(0)=-p/N.
\tag{10}
$$

The beta representation shows $F_{N,k}(t)>0$ on $[0,\infty)$. Put $w(t)=Z(t)/F_{N,k}(t)$. Substituting (10) into (8) yields, for $t>0$,

$$
\left(\mu(t)w'(t)\right)'\le0,\qquad
\mu(t)=F_{N,k}(t)^2t^{kN}e^{kt}.
\tag{11}
$$

The endpoint at zero is regular despite the factor $t^{kN}$. Both $Z$ and $F_{N,k}$ are analytic at zero, $F_{N,k}(0)=1$, and their first derivatives agree; hence $w(0)=1$ and $w'(0)=0$. In particular $w'$ is bounded near zero and $\mu(t)w'(t)\to0$ as $t\downarrow0$. Integrating (11) first from $\epsilon$ to $t$ and then taking $\epsilon\downarrow0$ gives $\mu(t)w'(t)\le0$. Thus $w'\le0$ and $w(t)\le1$.

This proves the main finite-rank result:

$$
\boxed{
\mathscr D_z(q)
\le F_{N,k}(2qc^2)
={}_1F_1\!\left(k(N-k);kN;-2qkc^2\right),
\qquad N,k,c,q\ \text{as in (1)}.
}
\tag{12}
$$

No asymptotic limit or spectral-gap assumption is used.

## Explicit exponential consequence

Write $m_t=\mathbb E_tX$. Applying Jensen after $\operatorname{Tr}H^2\ge X^2/k$ in (7) gives

$$
p\le(N+t)m_t-\frac tk m_t^2.
\tag{13}
$$

For $t>0$, this forces $m_t$ to lie between the roots of the displayed concave quadratic. In particular

$$
\begin{aligned}
m_t&\ge m_-(t),\\
m_-(t)
&=\frac{k\left[N+t-\sqrt{(N+t)^2-4t(N-k)}\right]}{2t}\\
&=\frac{2p}{N+t+\sqrt{(N+t)^2-4t(N-k)}},
\qquad m_-(0)=p/N.
\end{aligned}
\tag{14}
$$

The rationalized last expression is regular at zero. Its discriminant equals $(t+2k-N)^2+4k(N-k)>0$. Integration of $-(\log Z)'=m_t$ gives $Z(t)\le\exp[-\int_0^t m_-(u)\,du]$.

The beta comparison in (12) is at least as strong as this explicit exponential. Indeed its equality equation (10) gives $p=(N+t)\mathbb E_t^{\rm beta}(kV)-(t/k)\mathbb E_t^{\rm beta}[(kV)^2]$; the same Jensen argument applies. Thus

$$
\boxed{
Z(t)\le F_{N,k}(t)
\le\exp\!\left[-\int_0^t m_-(u)\,du\right]
\le(1+t/N)^{-p}.
}
\tag{15}
$$

For the last comparison, the square root in (14) is smaller than $N+t$ when $t>0$, so $m_-(t)>p/(N+t)$. The last upper bound is the two-level specialization of the simpler Ward estimate. Its improvement in (15) is strict for $t>0$.

When $N$ is even and $k=N/2$, set

$$
\tau=\frac tN=\frac{8qr_z^2}{N^2},\qquad
G(\tau)=1+\tau-\sqrt{1+\tau^2}
+\log\frac{1+\sqrt{1+\tau^2}}2.
\tag{16}
$$

The continuous value is $G(0)=0$. Direct differentiation gives $G'(\tau)=(1+\tau-\sqrt{1+\tau^2})/\tau$ for $\tau>0$, with $G'(0)=1$. This integrates (14) exactly:

$$
\boxed{
\mathscr D_z(q)
\le {}_1F_1\!\left(\frac{N^2}{4};\frac{N^2}{2};-4qr_z^2\right)
\le\exp\!\left[-\frac{N^2}{4}G\!\left(\frac{8qr_z^2}{N^2}\right)\right].
}
\tag{17}
$$

In particular $G(\tau)>\log(1+\tau)$ for $\tau>0$, by the strict last comparison in (15). Its useful expansions are

$$
G(\tau)=\tau-\frac{\tau^2}{4}+O(\tau^4)
\quad(\tau\downarrow0),\qquad
G(\tau)=\log\tau+1-\log2+o(1)
\quad(\tau\to\infty).
\tag{18}
$$

For $q=\kappa N^2$ with fixed $\kappa,r_z>0$, (17) gives the positive extensive upper deficit $N^2G(8\kappa r_z^2)/4$. This is a guaranteed deficit of an upper bound, not a claim that it is the exact large-rank orbital rate.

## Rank-one endpoint

At $k=1$, $H$ is a scalar, so $\operatorname{Tr}H^2=X^2$ and (8) is equality. More concretely, for $P=|e_1\rangle\langle e_1|$,

$$
X=1-|g_{11}|^2,\qquad
X\sim{\rm Beta}(N-1,1),\qquad
Z(t)=(N-1)\int_0^1u^{N-2}e^{-tu}\,du=F_{N,1}(t).
\tag{19}
$$

The beta law follows by normalizing a complex Gaussian column to obtain a Haar unitary column; the modulus law is unchanged for $SU(N)$. Thus the comparison is exact for every $q\ge0$ at this endpoint.

For $t>0$, repeated integration by parts also gives

$$
F_{N,1}(t)
=\Gamma(N)t^{-(N-1)}
\left[1-e^{-t}\sum_{j=0}^{N-2}\frac{t^j}{j!}\right],
\qquad F_{N,1}(0)=1.
\tag{20}
$$

The positive integral in (19), or the entire series in (9), supplies the regular expression near zero. The subtractive expression in (20) need not be used there. In particular no apparent $t^{-(N-1)}$ singularity is assigned to the endpoint.

The finite-rank identity also identifies the limitation of a radius-only displacement claim: for fixed radius and $q$ of order $N^2$, this rank-one orbit has only the nonextensive suppression already described in the Ward note. No new lower estimate is needed for the comparisons in this note.

## Balanced tuple and actual Pauli specialization

Let $N$ be even and let $y=(y_1,\ldots,y_\ell)$ be any finite Hermitian tuple whose nonzero components have the form

$$
y_i=c_i(P_i-I/2),\qquad
\operatorname{rank}P_i=N/2,\qquad
r_i^2=\operatorname{Tr}y_i^2,\qquad
r^2=\sum_i r_i^2.
\tag{21}
$$

The projections need not commute or have any specified relative eigenspace position. Define

$$
D_y(g)=\sum_i\|y_i-gy_ig^\dagger\|_{\rm HS}^2,\qquad
\mathcal B_N(v)={}_1F_1\!\left(\frac{N^2}{4};\frac{N^2}{2};-4v\right),
\quad v\ge0.
\tag{22}
$$

If $r>0$, omit zero components and choose Hölder weights $\theta_i=r_i^2/r^2$. They are positive and sum to one. Applying (17) to the component integrals gives

$$
\begin{aligned}
\int e^{-qD_y(g)}\,dg
&\le\prod_i
\left(\int e^{-(q/\theta_i)\|y_i-gy_ig^\dagger\|_{\rm HS}^2}\,dg\right)^{\theta_i}\\
&\le\prod_i\mathcal B_N(qr_i^2/\theta_i)^{\theta_i}
=\mathcal B_N(qr^2).
\end{aligned}
\tag{23}
$$

Therefore

$$
\boxed{
\int e^{-qD_y(g)}\,dg
\le\mathcal B_N(qr^2)
\le\exp\!\left[-\frac{N^2}{4}G\!\left(\frac{8qr^2}{N^2}\right)\right],
\qquad q\ge0.
}
\tag{24}
$$

For $r=0$, both sides equal one. The comparison retains the full coefficient $q$. It does discard information about the relative positions of the component eigenspaces through Hölder.

The [actual Pauli tuple](core-gauge-diagonal-fiber.md#pauli-tuple-and-complete-one-particle-module) has

$$
N=2m,\qquad
y_1=\frac a{\sqrt N}\sigma_3\otimes I_m,\qquad
y_2=\frac b{\sqrt N}\sigma_1\otimes I_m,\qquad
y_i=0\ (i\ge3),\qquad r^2=a^2+b^2.
\tag{25}
$$

Each nonzero component is balanced two-level, with $c_1=2a/\sqrt N$ and $c_2=2b/\sqrt N$ after choosing the corresponding Pauli spectral projections. Thus (24) applies for the actual amplitudes, including their continuous zero limits. In this two-component family the largest inertia is $4r^2/N$, so the Ward note gives $(1+8qr^2/N^2)^{-N^2/4}$. Equation (24) strictly improves that particular comparison for $qr^2>0$. The Pauli stabilizer is not removed and no lower inertia gap is inferred.

## Thermal Hölder option at unchanged time

Let $K$ be the actual full Gaussian thermal covariance at the chosen interaction time, and write

$$
\chi_K(g)=\operatorname{Tr}(\rho_KU_g),\qquad
\mathcal H_u(K)=\int|\chi_K(g)|^u\,dg,\qquad
\mathcal G(q;y,K)=\int e^{-qD_y(g)}|\chi_K(g)|\,dg.
\tag{26}
$$

For a balanced tuple as in (21) and $0<\eta<1$, one more Hölder application yields

$$
\boxed{
\mathcal G(q;y,K)
\le
\mathcal H_{1/\eta}(K)^\eta
\mathcal B_N\!\left(\frac{qr^2}{1-\eta}\right)^{1-\eta}
\le
\mathcal H_{1/\eta}(K)^\eta
\exp\!\left[-\frac{(1-\eta)N^2}{4}
G\!\left(\frac{8qr^2}{(1-\eta)N^2}\right)\right].
}
\tag{27}
$$

Any valid bound for $\mathcal H_{1/\eta}(K)$ from the [thermal invariant-moment comparison](core-thermal-invariant-moment.md#the-actual-gaussian-character-and-spectral-clipping) may be inserted. The power $1/\eta$ is taken after the character of the same density has been formed; it is not a replacement of $K$ by a covariance at a different Yukawa time.

The endpoint options are separately valid: $\eta=0$ uses $|\chi_K|\le1$ and (24), while $\eta=1$ uses $e^{-qD_y}\le1$ and $\mathcal H_1(K)$. They can be compared with all interior choices and with the direct joint estimate in the Ward note. No multiplication of independently averaged penalties is asserted without this displayed Hölder step.

In the physical interface one may set $q=\ell d/(4t_{\rm phys}\sinh\ell)$ with its continuous value at $\ell=0$, and keep $K=K_y$ at the original $\beta=t_{\rm phys}d$. Equation (27) changes neither the quartic phase nor the scalar heat normalization. Whether the resulting complete heat exponent has the required sign remains a separate problem.

## Provenance

The full unit entry, current invariant-moment and determinant-refinement notes, the new Ward note, and the actual Pauli normalization were read for this continuation. The Markdown style skill is applied. The only input to the new differential proof is the metric and Casimir normalization derived in the Ward note; projector algebra, the beta integral, the integrating-factor comparison and Hölder are written out above. No new external source is needed.

The local checks are limited to the hypergeometric coefficient recurrence, its rank-one specialization, the explicit balanced function, consecutive equation tags, display delimiters and local links. They are not an independent mathematical review or a BFSS spectral computation. No other research unit, forum, AGENTS2.md, repository metadata or commit is used or changed.
