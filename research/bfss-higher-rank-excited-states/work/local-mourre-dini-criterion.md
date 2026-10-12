# Local Mourre criterion from a Dini current

This note proves an abstract limiting absorption principle from Dini regularity of a doubly energy-localized first commutator. The full first commutator must be bounded, but its full orbit need not be Dini continuous. The argument does not assume or conclude that a compactly supported function of the Hamiltonian belongs to \(C^{1+0}(A)\).

The result supplies a conditional propagation step for the current construction in this research unit. Establishing its localized Dini hypothesis for the assembled BFSS current is a separate application problem. No BFSS limiting absorption principle is asserted here.

## Convention

Let \(\mathcal H\) be a complex Hilbert space. Inner products are antilinear in the first argument. For self-adjoint \(A\), write

\[
\tau_t(T)=e^{itA}Te^{-itA},
\qquad
\langle A\rangle=(1+A^2)^{1/2}.
\]

A bounded operator is of class \(C^1(A)\) when its orbit is strongly continuously differentiable. For a self-adjoint, possibly unbounded \(H\), the assertion \(H\in C^1(A)\) means that one, and hence every, nonreal resolvent belongs to \(C^1(A)\). The first commutator is initially interpreted as a form on the usual common domain. The hypothesis below requires that this form have a bounded extension to \(\mathcal H\):

\[
B=i[H,A]\in\mathcal B(\mathcal H).
\tag{1}
\]

Thus \(B=B^*\) and \([A,H]=iB\). All commutator identities involving an unbounded operator below are understood through their bounded resolvent extensions.

## Theorem

Let \(H,A\) be self-adjoint operators on \(\mathcal H\), suppose \(H\in C^1(A)\), and suppose (1) holds. Let \(J\subset\mathbb R\) be an open interval on which there is a strict Mourre estimate

\[
E_J(H)BE_J(H)\ge c E_J(H),
\qquad c>0.
\tag{2}
\]

Fix a compact set \(K\Subset J\). Suppose there is a real \(\eta\in C_c^\infty(\mathbb R)\), equal to \(1\) on an open neighborhood of \(K\), such that

\[
M=\eta(H)B\eta(H),
\qquad
\int_0^1\|\tau_t(M)-M\|\,\frac{dt}{t}<\infty.
\tag{3}
\]

Then, for every \(s>1/2\),

\[
\sup_{\lambda\in K,\;0<|\mu|\le1}
\bigl\|
\langle A\rangle^{-s}(H-\lambda-i\mu)^{-1}
\langle A\rangle^{-s}
\bigr\|<\infty.
\tag{4}
\]

Moreover, each of the two weighted resolvent functions extends in operator norm continuously to the corresponding closed strip \(K\pm i[0,1]\). In particular, the boundary values in (4) exist in operator norm, uniformly for \(\lambda\in K\), and are norm continuous in \(\lambda\).

No semiboundedness assumption on \(H\) is needed. No Dini regularity of \(B\) outside the localized expression (3) is needed. Boundedness of the full \(B\) in (1) is used in the exterior-energy estimate and cannot simply be omitted from this proof.

## Proof

### First-order functional calculus

The assumptions imply

\[
[A,(H-z)^{-1}]
=-i(H-z)^{-1}B(H-z)^{-1},
\qquad z\notin\mathbb R.
\tag{5}
\]

For every \(q\in C_c^\infty(\mathbb R)\), the ordinary first-order functional calculus therefore gives \(q(H)\in C^1(A)\). For completeness, insert (5) into an almost analytic resolvent formula for \(q(H)\). Its commutator integral converges in norm because the two resolvent factors cost at most \(|\operatorname{Im}z|^{-2}\), while the almost analytic extension may be chosen to vanish to arbitrarily high order in \(\operatorname{Im}z\). This proves boundedness of \([A,q(H)]\) and the asserted \(C^1(A)\) property.

The strong integral identity for a bounded \(C^1(A)\) operator yields

\[
\|\tau_t(q(H))-q(H)\|
\le |t|\,\|[A,q(H)]\|.
\tag{6}
\]

Only this first-order statement is used; no \(C^{1+0}(A)\) functional calculus is invoked.

### Positive localized current

Choose an open neighborhood \(U\) of \(K\) on which \(\eta=1\), and choose a real function

\[
0\le\chi\le1,
\qquad
\chi\in C_c^\infty(J\cap U),
\qquad
\chi=1\text{ near }K.
\]

Abbreviate \(\chi(H)\) by \(\chi\). Define

\[
N=\chi B\chi=\chi M\chi.
\tag{7}
\]

By (2),

\[
N\ge c\chi^2\ge0.
\tag{8}
\]

By (6) and the product rule for the orbit,

\[
\|\tau_t(N)-N\|
\le C\|\tau_t(M)-M\|+C|t|.
\tag{9}
\]

Consequently \(N\) satisfies the Dini condition (3).

We will use the supremum modulus

\[
\omega(r)=\sup_{|t|\le r}\|\tau_t(N)-N\|.
\tag{10}
\]

Its Dini integrability follows from the integral condition already proved, rather than being an extra assumption. Indeed, put \(m(t)=\|\tau_t(N)-N\|\). The isometry of \(\tau_t\) makes \(m\) even and subadditive. For \(0\le a\le r\) and \(r\le t\le2r\),

\[
m(a)\le m(t)+m(t-a).
\]

Integration in \(t\) gives

\[
\omega(r)\le\frac2r\int_0^{2r}m(t)\,dt.
\tag{11}
\]

In particular \(\omega(r)\to0\): the right side is at most \(4\int_0^{2r}m(t)\,dt/t\). Also, for \(0<r_0<1/2\), Tonelli's theorem gives

\[
\int_0^{r_0}\omega(r)\,\frac{dr}{r}
\le4\int_0^{2r_0}m(t)\,\frac{dt}{t}<\infty.
\tag{12}
\]

Thus the orbit of \(N\) is norm continuous and its supremum modulus is Dini integrable.

### Positive smoothing

Fix \(\varphi\in C_c^\infty((-1,1))\) with \(\varphi\ge0\) and \(\int\varphi=1\). For \(\varepsilon>0\), set

\[
N_\varepsilon
=\int_{\mathbb R}\varphi(t)\tau_{\varepsilon t}(N)\,dt.
\tag{13}
\]

This is a norm Bochner integral. Each \(N_\varepsilon\) is positive, self-adjoint, uniformly bounded, and of class \(C^\infty(A)\). The map \(\varepsilon\mapsto N_\varepsilon\) is norm smooth for \(\varepsilon>0\).

Changing variables in the convolution and differentiating its kernel gives

\[
\varepsilon N_\varepsilon'
=-\int
\bigl(\varphi(t)+t\varphi'(t)\bigr)
\bigl(\tau_{\varepsilon t}(N)-N\bigr)\,dt,
\tag{14}
\]

where the constant term cancels because \(\int(\varphi+t\varphi')=0\). Similarly, differentiation of the translated convolution kernel gives

\[
\varepsilon[A,N_\varepsilon]
=i\int\varphi'(t)
\bigl(\tau_{\varepsilon t}(N)-N\bigr)\,dt.
\tag{15}
\]

These formulas do not presuppose differentiability of the unsmoothed orbit. Equations (10), (13), (14), and (15) imply

\[
\|N_\varepsilon-N\|
+\varepsilon\|N_\varepsilon'\|
+\varepsilon\|[A,N_\varepsilon]\|
\le C\omega(\varepsilon).
\tag{16}
\]

The smoothing preserves positivity, although it need not preserve the original spectral support.

### Closed-strip invertibility

Write \(z=\lambda+i\mu\), with \(\lambda\in K\) and \(0\le\mu\le1\), and define

\[
T_\varepsilon(z)=H-z-i\varepsilon N_\varepsilon,
\qquad
D(T_\varepsilon(z))=D(H).
\tag{17}
\]

This is a closed operator, since the perturbation of \(H\) is bounded. Its adjoint is

\[
T_\varepsilon(z)^*=H-\overline z+i\varepsilon N_\varepsilon
\]

on the same domain.

Because \(\chi=1\) on a fixed neighborhood of \(K\), spectral calculus defines

\[
S(z)=\frac{1-\chi(H)}{H-z}
\tag{18}
\]

as a uniformly bounded operator throughout this closed strip, including \(\mu=0\). At real spectral points where the displayed quotient would be undefined, the scalar multiplier is defined to be zero; its numerator vanishes on a neighborhood of those points.

Let \(v\in D(H)\), and put \(u=T_\varepsilon(z)v\). The equation \((H-z)v=u+i\varepsilon N_\varepsilon v\), multiplied by \(S(z)\), gives

\[
\|(1-\chi)v\|
\le C\bigl(\|u\|+\varepsilon\|v\|\bigr).
\tag{19}
\]

On the other hand, (8) and (16) give

\[
c\|\chi v\|^2
\le\langle v,N_\varepsilon v\rangle
+C\omega(\varepsilon)\|v\|^2.
\tag{20}
\]

Positivity of \(N_\varepsilon\) and the imaginary part of the equation give

\[
\mu\|v\|^2+\varepsilon\langle v,N_\varepsilon v\rangle
=-\operatorname{Im}\langle v,u\rangle
\le|\langle v,u\rangle|.
\tag{21}
\]

Use \(v=\chi v+(1-\chi)v\), square (19), and combine with (20) and (21). For all sufficiently small \(\varepsilon\), the terms \(C(\omega(\varepsilon)+\varepsilon^2)\|v\|^2\) can be absorbed uniformly in \(z\). Hence

\[
\|v\|^2
\le C\left(
\varepsilon^{-1}|\langle v,u\rangle|+\|u\|^2
\right).
\tag{22}
\]

In particular,

\[
\|v\|\le C\varepsilon^{-1}\|T_\varepsilon(z)v\|.
\tag{23}
\]

The same argument applies to \(T_\varepsilon(z)^*\), with the sign of the imaginary part reversed. Thus \(T_\varepsilon(z)\) has closed range and trivial kernel, and its adjoint has trivial kernel. Its range is consequently both closed and dense, hence all of \(\mathcal H\).

Fix \(\varepsilon_0>0\) sufficiently small for the preceding absorption. For \(0<\varepsilon\le\varepsilon_0\), the inverse

\[
G_\varepsilon(z)=T_\varepsilon(z)^{-1}
\tag{24}
\]

exists throughout \(K+i[0,1]\) and satisfies

\[
\|G_\varepsilon(z)\|\le C\varepsilon^{-1}.
\tag{25}
\]

All constants are independent of \(z\) in this closed strip. When \(\mu>0\), (21) also gives the useful bound \(\|G_\varepsilon(z)\|\le\mu^{-1}\).

### Regularized weight

It suffices first to treat \(1/2<s\le1\). Define

\[
W_\varepsilon
=\langle A\rangle^{-s}\langle\varepsilon A\rangle^{s-1},
\qquad
F_\varepsilon(z)=W_\varepsilon G_\varepsilon(z)W_\varepsilon,
\qquad
f_\varepsilon(z)=\|F_\varepsilon(z)\|.
\tag{26}
\]

The scalar multiplier

\[
w_\varepsilon(a)
=(1+a^2)^{-s/2}(1+\varepsilon^2a^2)^{(s-1)/2}
\]

shows that \(W_\varepsilon\) maps \(\mathcal H\) into \(D(A)\), that it is norm differentiable for \(\varepsilon>0\), and that

\[
\|W_\varepsilon\|\le1,
\qquad
\|AW_\varepsilon\|+\|W_\varepsilon'\|
\le C\varepsilon^{s-1}.
\tag{27}
\]

For the derivative bound, use

\[
\partial_\varepsilon w_\varepsilon(a)
=(s-1)\varepsilon a^2(1+a^2)^{-s/2}
(1+\varepsilon^2a^2)^{(s-3)/2}.
\]

After putting \(r=\varepsilon|a|\), its absolute value is bounded by \(C\varepsilon^{s-1}r^{2-s}(1+r^2)^{(s-3)/2}\), whose remaining factor is bounded. The estimate for \(AW_\varepsilon\) follows by splitting at \(|a|=\varepsilon^{-1}\). When \(s=1\), \(W_\varepsilon'=0\).

The same split also gives

\[
W_\varepsilon\longrightarrow W_0=\langle A\rangle^{-s}
\quad\text{in norm as }\varepsilon\downarrow0.
\tag{28}
\]

For \(s<1\), the norm difference is at most \(C\varepsilon^s\); for \(s=1\), it vanishes identically.

Apply (22) to \(v=G_\varepsilon W_\varepsilon h\) and \(u=W_\varepsilon h\). The inner product in (22) is bounded in absolute value by \(f_\varepsilon\|h\|^2\). Apply the adjoint version in the same way, noting that \(\|W_\varepsilon G_\varepsilon^*W_\varepsilon\|=f_\varepsilon\). It follows that

\[
Y_\varepsilon
:=\|G_\varepsilon W_\varepsilon\|
+\|G_\varepsilon^*W_\varepsilon\|
\le C\left(\varepsilon^{-1/2}f_\varepsilon^{1/2}+1\right).
\tag{29}
\]

Equation (19), now applied to these weighted resolvents, gives

\[
\|(1-\chi)G_\varepsilon W_\varepsilon\|
+\|W_\varepsilon G_\varepsilon(1-\chi)\|
\le C(1+\varepsilon Y_\varepsilon).
\tag{30}
\]

For the second summand, apply the adjoint version of (19) and then take adjoints.

### Exact derivative identity

For each fixed \(\varepsilon>0\), \(G_\varepsilon(z)\in C^1(A)\). To justify this without a domain invariance assumption, put \(R=(H-i)^{-1}\) and factor

\[
T_\varepsilon(z)=D_\varepsilon(z)(H-i),
\qquad
D_\varepsilon(z)=1-(z-i+i\varepsilon N_\varepsilon)R.
\]

The bounded operator \(D_\varepsilon(z)\) belongs to \(C^1(A)\). It has the bounded inverse

\[
D_\varepsilon(z)^{-1}
=(H-i)G_\varepsilon(z)
=1+(z-i+i\varepsilon N_\varepsilon)G_\varepsilon(z).
\]

For any invertible bounded \(D\in C^1(A)\), differentiation of \(\tau_t(D^{-1})=\tau_t(D)^{-1}\) in the strong topology gives \(D^{-1}\in C^1(A)\) and \([A,D^{-1}]=-D^{-1}[A,D]D^{-1}\). Applying this to the displayed factorization proves the claim. Formula (5) and this inverse rule then give

\[
[A,G_\varepsilon]
=-iG_\varepsilon B G_\varepsilon
+i\varepsilon G_\varepsilon[A,N_\varepsilon]G_\varepsilon.
\tag{31}
\]

Differentiating the bounded-perturbation resolvent in \(\varepsilon\) gives

\[
G_\varepsilon'
=iG_\varepsilon(N_\varepsilon+\varepsilon N_\varepsilon')G_\varepsilon.
\]

Combining this with (31) yields the exact identity

\[
G_\varepsilon'
=-[A,G_\varepsilon]
+iG_\varepsilon
\left(
N_\varepsilon-B+\varepsilon N_\varepsilon'
+\varepsilon[A,N_\varepsilon]
\right)G_\varepsilon.
\tag{32}
\]

This identity uses the convention \(B=i[H,A]\) from (1).

### Exterior-energy error

The difference between the full current and the localized current factors as

\[
N-B=-(1-\chi)B\chi-B(1-\chi).
\tag{33}
\]

Each summand has an exterior spectral factor, so (29), (30), and boundedness of the full \(B\) imply

\[
\begin{aligned}
\|W_\varepsilon G_\varepsilon(N-B)G_\varepsilon W_\varepsilon\|
&\le C Y_\varepsilon(1+\varepsilon Y_\varepsilon)\\
&\le C\left(
\varepsilon^{-1/2}f_\varepsilon^{1/2}+f_\varepsilon+1
\right).
\end{aligned}
\tag{34}
\]

This is the step that replaces global Dini regularity. The exterior part costs only an integrable \(\varepsilon^{-1/2}\) factor, not an uncontrolled \(\varepsilon^{-1}\) factor.

### Differential inequality

Differentiate (26) and use (32). Since \(W_\varepsilon\) commutes with \(A\), the terms involving the weight derivative and \([A,G_\varepsilon]\) have norm at most

\[
\left(\|W_\varepsilon'\|+\|AW_\varepsilon\|\right)Y_\varepsilon
\le C\varepsilon^{s-3/2}(1+f_\varepsilon).
\tag{35}
\]

Here \(W_\varepsilon[A,G_\varepsilon]W_\varepsilon\) is written as the difference of \((AW_\varepsilon)G_\varepsilon W_\varepsilon\) and \(W_\varepsilon G_\varepsilon(AW_\varepsilon)\); all displayed products are bounded.

By (16), the remaining smoothing error

\[
E_\varepsilon
=N_\varepsilon-N+\varepsilon N_\varepsilon'
+\varepsilon[A,N_\varepsilon]
\]

satisfies \(\|E_\varepsilon\|\le C\omega(\varepsilon)\). Thus (29) gives

\[
\|W_\varepsilon G_\varepsilon E_\varepsilon G_\varepsilon W_\varepsilon\|
\le C\frac{\omega(\varepsilon)}{\varepsilon}(1+f_\varepsilon).
\tag{36}
\]

Combine (34), (35), and (36). Since \(1/2<s\le1\), the \(\varepsilon^{-1/2}\) factor in (34) is bounded by \(\varepsilon^{s-3/2}\) for \(0<\varepsilon\le1\). Consequently,

\[
\boxed{
\|F_\varepsilon'(z)\|
\le C\left(
\varepsilon^{s-3/2}+1+
\frac{\omega(\varepsilon)}{\varepsilon}
\right)(1+\|F_\varepsilon(z)\|).
}
\tag{37}
\]

The coefficient

\[
k(\varepsilon)
=C\left(
\varepsilon^{s-3/2}+1+
\frac{\omega(\varepsilon)}{\varepsilon}
\right)
\tag{38}
\]

belongs to \(L^1((0,\varepsilon_0))\) by \(s>1/2\) and (12). This integrability, rather than the existence of a globally bounded second commutator, is the regularity input to the argument.

### Uniform bound and boundary value

At the fixed endpoint \(\varepsilon_0\), (25) gives a bound on \(F_{\varepsilon_0}(z)\) uniform in the whole closed strip. Integrating (37) backwards gives

\[
1+f_\varepsilon(z)
\le1+f_{\varepsilon_0}(z)
+\int_\varepsilon^{\varepsilon_0}
k(r)(1+f_r(z))\,dr.
\]

Backward Gronwall therefore gives

\[
\sup_{z\in K+i[0,1],\;0<\varepsilon\le\varepsilon_0}
\|F_\varepsilon(z)\|<\infty.
\tag{39}
\]

Putting (39) back into (37), for \(0<\varepsilon<\delta\le\varepsilon_0\) one obtains

\[
\sup_{z\in K+i[0,1]}
\|F_\delta(z)-F_\varepsilon(z)\|
\le C\int_\varepsilon^\delta k(r)\,dr.
\tag{40}
\]

Thus \(F_\varepsilon\) converges uniformly in operator norm on the closed strip to a bounded function \(F_0\). For fixed \(\varepsilon>0\), the resolvent identity and (25) give

\[
\|G_\varepsilon(z)-G_\varepsilon(w)\|
\le C\varepsilon^{-2}|z-w|,
\qquad z,w\in K+i[0,1].
\]

Hence each \(F_\varepsilon\) is norm continuous there, and so is the uniform limit \(F_0\).

It remains to identify this limit with the original weighted resolvent in the open strip. For any fixed \(z=\lambda+i\mu\) with \(\mu>0\), use \(\|G_\varepsilon(z)\|\le\mu^{-1}\), the corresponding self-adjoint resolvent bound, and the resolvent identity to obtain

\[
\|G_\varepsilon(z)-(H-z)^{-1}\|
\le\varepsilon\mu^{-2}\|N_\varepsilon\|
\longrightarrow0.
\tag{41}
\]

Equations (28) and (41) imply

\[
F_0(z)
=\langle A\rangle^{-s}(H-z)^{-1}\langle A\rangle^{-s},
\qquad \operatorname{Im}z>0.
\tag{42}
\]

The norm-continuous function \(F_0\) on the closed strip is therefore the claimed continuous extension. Since the closed strip is compact, its continuity is uniform; in particular the limit as \(\mu\downarrow0\) is uniform in \(\lambda\in K\).

The lower boundary follows by taking adjoints. If \(s>1\), apply the already proved case \(s=1\) and multiply on both sides by the bounded operator \(\langle A\rangle^{-(s-1)}\). This proves (4) and the boundary-value assertion for every \(s>1/2\). \(\square\)

## Relation to local functional calculus

The source theorem most directly associated with local Mourre regularity is Jaouad Sahbani, [The conjugate operator method for locally regular Hamiltonians](https://jot.theta.ro/jot/archive/1997-038-002/1997-038-002-005.pdf), *Journal of Operator Theory* **38** (1997), 297–322.

On p. 298, Sahbani defines local \(C^{1+0}(A)\) regularity by requiring \(\varphi(H)\in C^{1+0}(A)\) for every compactly supported smooth \(\varphi\) in the relevant open set. Theorem 0.1 on p. 299 uses this local regularity together with strict conjugacy. It is therefore not a direct citation for the hypothesis (3) alone.

The dissipative-resolvent estimates in Sahbani's Lemma 5.1, Lemma 5.5, and Proposition 5.6, pp. 314 and 317–318, provide the related method. The theorem in this note is proved directly above. Its additional simplification is the global boundedness of \(B\), which makes the exterior-energy error (33) controllable without any higher regularity of \(B\) there.

In particular, a failure of Dini regularity for the full first resolvent commutator does not invalidate this criterion. Conversely, this criterion does not establish local \(C^{1+0}(A)\) functional calculus. Its conclusion follows from the localized current, the bounded exterior current, and the explicit differential inequality (37).
