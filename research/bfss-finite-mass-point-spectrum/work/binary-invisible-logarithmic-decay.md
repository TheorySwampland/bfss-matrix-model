# Quantitative decay of the invisible rank-two kernel

Batch 86 continuation: [actual exponential transfer](binary-invisible-exponential-transfer.md) proves every strict subcritical native weight $e^{a r^{3/2}}$, $0<a<2k/3$, on the complete invisible kernel, with $k=2\cdot2^{1/4}$. Its invisible Dirichlet poles obey the corresponding exponential upper bound. The inverse-weighted boundary residue and amplitude injectivity remain unresolved.

Batch 81 continuation: the [formal completion](binary-evanescent-formal-completion.md) extends the separately constructed evanescent branch through every order without logarithms and realizes it by an actual physical section with a flat charge residual. Its radial-cutoff energy cost is asymptotic to $2\sqrt2\,R_0$; exact exterior existence and global matching remain open.

**Batch 80 update.** The [actual sixteen-charge evanescent first jet](binary-evanescent-common-charge.md) is Weyl even and has explicit nonzero open-fast feedback while retaining exponential radial decay and zero algebraic amplitude. It is an exterior test section with a quantified residual, not an exact common zero mode. Compatibility through this first transport does not remove the exact boundary-matching obstruction below.

## Result

The zero-amplitude conclusion in [rank-two reconstruction](binary-rank-two-collar-transfer.md) can be made quantitative without iterating constants that depend on the moment exponent. There is a fixed $\alpha_*>0$ such that

$$
\boxed{
\|e^{\alpha(\log\langle\rho\rangle)^2/2}\Omega\|
\le C_\alpha\|\Omega\|,
\qquad \Omega\in\ker A_2,\quad0<\alpha<\alpha_*.
}
\tag{1}
$$

Here $\rho$ is the native physical rank-two radius, $A_2$ is the actual intrinsic binary amplitude map, and its kernel is taken within the complete physical zero-mode kernel. The norm includes the full physical state and its normal component. The constant and permitted exponent are fixed-rank quantities. The conclusion is stronger than all finite polynomial position moments.

Every fixed ordinary derivative and polynomial coordinate multiplier obeys the same type of estimate with a possibly smaller positive exponent. Thus a zero-amplitude state is a Schwartz function in the ambient physical coordinates, with a quantitative logarithmic weight. This does not prove that it vanishes. The actual normal inner-boundary response remains in the equation and is compatible with this decay.

## Actual shell input

Use disjoint physical dyadic shells $A_j=\{2^j\le\rho<2^{j+1}\}$ and write

$$
M_j=\|\mathbf1_{A_j}\Omega\|^2.
\tag{2}
$$

Each source or capture estimate uses a fixed enlargement of its shell. Increase one fixed integer $L_0$ so all those enlargements are contained in the union of shells $A_k$ with $|k-j|\le L_0$. Initial bounded radii can be increased without changing $L_0$.

The exact physical rank-two coefficient has the singlet form

$$
a(r\omega)=u(r)Y_*(\omega),
\qquad t=\log r,\qquad b(t)=r^9u(r).
\tag{3}
$$

The coefficient and physical radii are comparable on the original gated tube. Every coordinate, density, fermion and honest Weyl identification remains the one used in the accepted intrinsic coefficient; no alternate extraction is introduced.

For a fixed $2<s<9/4$, equations (10) and (22)–(24) of [rank-two reconstruction](binary-rank-two-collar-transfer.md) give, after increasing fixed enlargement integers,

$$
\begin{aligned}
M_j&\le C\sum_{|k-j|\le L_0}C_k
+C2^{-3j}\sum_{|k-j|\le L_0}M_k,\\
h_j^2&\le C2^{(9-2s)j}\sum_{|k-j|\le L_0}M_k,
\qquad h_j=\|b'\|_{H^{-1}(I_j^+)},\\
C_j&=\|\mathbf1_{\{2^j\le r<2^{j+1}\}}a\|^2
\asymp2^{-9j}\|b\|_{L^2(I_j)}^2.
\end{aligned}
\tag{4}
$$

Here $I_j=[j\log2,(j+1)\log2]$ and $I_j^+$ is its fixed enlargement. The little-$o$ source factor in the earlier estimate is bounded by one after a sufficiently large starting radius; the constants may initially depend on the chosen zero vector. The logarithmic quadratic coefficient obtained below does not depend on that starting radius or those constants.

The first line of (4) is actual whole-state reconstruction, including physical mass outside the tube and its original normal discard. The second is the actual one-test-derivative source bound before inserting a parent moment. Neither line replaces a normal Schur inverse with a fiberwise inverse.

## Fixed-weight radial inversion

Fix one number $p>9$. The preceding zero-amplitude bootstrap already proves

$$
F_j:=\sum_{k\ge j}2^{pk}M_k<\infty
\qquad(\Omega\in\ker A_2).
\tag{5}
$$

Only this one moment is used below. No growing list of moment constants is iterated.

The one-dimensional negative-Sobolev Poincaré inequality bounds $b$ minus its mean on $I_j$ by $Ch_j$, and bounds adjacent means' difference by $C(h_j+h_{j+1})$. Enlarged intervals are used to compare those means. Their limit is the actual amplitude $A_2$. If $A_2=0$, each mean is the negative sum of its future increments. Therefore

$$
\|b\|_{L^2(I_j)}
\le C\left(h_j+\sum_{k\ge j}(h_k+h_{k+1})\right),
\tag{6}
$$

with a fixed shift of the starting index if required by the chosen interval cover. The sum is finite: (4) and the fixed $p$ moment in (5) give it by Cauchy–Schwarz. This inversion keeps the actual constant at infinity; it does not impose zero inner-boundary data.

Multiply (6) by $2^{(p-9)j/2}$. The future-sum operator is convolution with the summable geometric sequence $2^{-(p-9)k/2}$. Weighted discrete Young's inequality, including the harmless fixed shift, yields

$$
\sum_{i\ge j}2^{(p-9)i}\|b\|_{L^2(I_i)}^2
\le C_p\sum_{i\ge j-L_1}2^{(p-9)i}h_i^2.
\tag{7}
$$

Using the second and third lines of (4), finite shell overlap, and $i\ge j-L_1$, we obtain a one-sided coefficient-tail estimate

$$
\boxed{
\sum_{i\ge j}2^{pi}C_i
\le C2^{-2sj}F_{j-L_2}.
}
\tag{8}
$$

All indices displaced toward smaller radii are displayed in a fixed integer $L_2$. None grows with $j$.

## Physical tail recurrence

Sum the first line of (4) with weight $2^{pj}$ from an index $j$ to infinity, and insert (8). Increasing one fixed integer $L\ge1$ absorbs every enlargement and fixed interval shift. Since $2s>4>3$, the resulting estimate is

$$
\boxed{F_j\le C2^{-3j}F_{j-L},\qquad j\ge j_0.}
\tag{9}
$$

The exponent three is the normal reconstruction gain. It is the limiting exponent in this argument; the radial coefficient has the stronger gain $2s$.

Let $m=\lfloor(j-j_0)/L\rfloor$. Iterating (9) exactly gives

$$
F_j
\le C^m2^{-3\{mj-Lm(m-1)/2\}}F_{j-mL}.
\tag{10}
$$

The final index lies in a fixed finite interval. Consequently there are constants $B,C_0$ such that

$$
\boxed{
F_j\le C_0\exp\!\left[
-\frac{3\log2}{2L}j^2+Bj\right].
}
\tag{11}
$$

The coefficient of $j^2$ depends only on the fixed shell enlargement. In particular, the argument does not infer any quantitative growth law for the previous all-moment constants.

On $A_j$, $\log\langle\rho\rangle=(j+O(1))\log2$ and $M_j\le2^{-pj}F_j$. Summing (11) therefore proves (1) for every

$$
0<\alpha<\alpha_*:=\frac{3}{2L\log2}.
\tag{12}
$$

The value is a conservative certificate determined by an admissible fixed enlargement; no optimal exponent is claimed. Uniformity over $\ker A_2$ follows after the argument is applied to a finite basis of that space. Its finite-dimensionality was established in [the full-kernel observation](binary-full-kernel-observation.md). Taking one common $\alpha$ in (12) and summing the finitely many basis norms gives the operator bound (1). This does not assume a uniform relative little-$o$ estimate on shells whose mass may vanish.

## Native derivative and collar consequence

In the original ambient coordinates, the fixed-rank physical Hamiltonian is a matrix Schrödinger operator

$$
H_2=-\frac12\Delta+V(X),
\qquad \|\partial^\beta V(X)\|
\le C_\beta\langle X\rangle^4
\quad(|\beta|\le4),
\tag{13}
$$

and higher derivatives of $V$ vanish. The finite fermion dimension is fixed. Local elliptic regularity first makes a distributional zero mode smooth. Interior elliptic estimates on unit balls, the equation $\Delta\Omega=2V\Omega$, and induction over derivative order give, for every integer $k\ge0$, finite constants $b_k,C_k$ such that

$$
\|\nabla^k\Omega\|_{A_j}
\le C_k2^{b_kj}
\|\Omega\|_{\bigcup_{|i-j|\le L_k}A_i}
\tag{14}
$$

at large $j$, with a fixed enlargement $L_k$. A bounded-overlap unit-ball cover proves the same estimate on the whole shell; the cover does not introduce a factor equal to the number of balls. One may obtain nonoptimal $b_k$ by repeatedly applying the local $H^{k+2}$ estimate to $2V\Omega$. The argument requires only polynomial coefficient growth, so no rank-uniform elliptic constant is asserted.

Equations (11) and (14) imply that, for every fixed multi-index $\beta$, polynomial $P(X)$ and $0<\alpha<\alpha_*$,

$$
\boxed{
\|e^{\alpha(\log\langle X\rangle)^2/2}
P(X)\partial^\beta\Omega\|
\le C_{\alpha,P,\beta}\|\Omega\|,
\qquad\Omega\in\ker A_2.
}
\tag{15}
$$

Polynomial growth and a fixed shell shift only alter the linear term in $j$, so the strict inequality in (12) pays them. Local Sobolev embedding then gives ordinary Schwartz regularity. Equation (15), however, is the useful quantitative norm statement; it does not claim analyticity or an exponential position weight.

For an actual compact shell multiplier $\chi_R$, every fixed finite differential word with polynomially bounded coefficients therefore has

$$
\|W\chi_R\Omega\|
\le C_{W,\alpha}\exp[-\alpha(\log R)^2/2],
\qquad\Omega\in\ker A_2,\quad\|\Omega\|=1,
\tag{16}
$$

after decreasing $\alpha$ if needed to pay the derivatives of the cutoff. Thus any raw physical moving-collar test on an invisible rank-two child, built from finitely many such words and a polynomial center normalization, is summable against an $L^2$ parent shell sequence. This is stronger than the previously required inequality $p_0+2s>12$. It applies to the actual finite-word collar construction, with its derivatives and coordinate transport estimates retained. A full nonlocal normal inverse is not a finite differential word, and (16) is not commuted through it.

## Why the boundary problem remains

For the actual localized normal realization, retain $x=\chi\Omega$, $h=E^*x$, $\mathsf Q=1-EE^*$, $\mathsf D=\mathsf QH_2\mathsf Q$, $\mathsf B=\mathsf QH_2E$ and the complete cutoff source $g=[H_2,\chi]\Omega$. The exact reconstruction remains

$$
\mathsf Qx=-\mathsf D^{-1}\mathsf B h
+\mathsf D^{-1}\mathsf Qg,
\qquad
\mathsf Fh=\Gamma^*g.
\tag{17}
$$

The condition $A_2=0$ removes the homogeneous constant in (6). It does not make $g$ zero or remove its response in (17). In particular the accepted [normal Agmon estimate](binary-effective-channel-transport.md#agmon-逆与慢边界) allows decay of order $e^{-cR^{3/2}}$ for a separated normal response. Such decay is faster than (1), so (1) supplies no contradiction to that mechanism. This comparison does not construct a nonzero global common-zero state with vanishing amplitude; it identifies why decay alone has not proved its absence.

A quantitative observation of the complete boundary data by $A_2$, or a uniqueness theorem for the full coupled common-charge system with this decay, is still needed for injectivity. No nonzero amplitude or finite-mass point-spectrum conclusion is asserted.

## Provenance

The own-unit entry was reread in full for batch 79. A focused helper derived the one-fixed-weight tail recurrence (9), its exact iteration and whole-kernel uniformity; the route lead added the native derivative and physical collar consequences. The earlier actual shell reconstruction and one-derivative source interface are used at their stated scope, without re-audit or new spectral computation. A bounded primary-literature search did not provide a missing injectivity premise and is not used in the proof. Only this unit and temporary resources were used; no forum, partner, other unit or AGENTS2.md was consulted. The Markdown style skill is applied. This is new exploration pending independent review; no shared metadata or commit is changed by this route.
