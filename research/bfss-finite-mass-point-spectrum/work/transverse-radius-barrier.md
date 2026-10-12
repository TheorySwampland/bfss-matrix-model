# Transverse radius barrier

## Result

The whole low spectral subspace has an anisotropic inverse-radius bound. Choose an $m$-dimensional spatial subspace, $1\le m\le9$, and let $\rho_m$ be the trace radius of the matrix components in that subspace. Put

$$
r^2=\sum_{i=1}^9\operatorname{Tr}X_i^2,\qquad
F_m(X)=\rho_m(X)^2r(X),\qquad
d=N^2-1,
$$

$$
\kappa_N=4\sqrt{2Nd},\qquad
h_{N,m}=\frac{(md-2)^2}{8},\qquad
T_{N,m}=\frac{h_{N,m}}{\kappa_N}.
\tag{1}
$$

The spatial projection is orthogonal and fixed; it commutes with the gauge action, so every multiplier below preserves the physical Hilbert space. The constants are uniform over its orientation.

For the actual physical projection
$\Pi_{N,E_N}=\mathbf1_{[0,E_N]}(H_N)$, assume

$$
\frac{E_NT_{N,m}^{2/3}}{h_{N,m}}\longrightarrow0.
\tag{2}
$$

Every sequence $E_N=o(N^{7/3})$ satisfies (2), in particular the prescribed massive window $E_N=b/(2N)$. Then for each fixed $a\in(0,1)$ there are $c_a>0$ and $N_a$ such that

$$
\boxed{
\|\mathbf1_{\{F_m\le aT_{N,m}\}}\Pi_{N,E_N}\|^2
\le e^{-c_aN^2}\qquad(N\ge N_a).
}
\tag{3}
$$

For each fixed $p>0$ one also has

$$
\boxed{
\limsup_{N\to\infty}
T_{N,m}^{p}
\|F_m^{-p/2}\Pi_{N,E_N}\|^2\le1.
}
\tag{4}
$$

Since

$$
T_{N,m}
=\frac{m^2}{32\sqrt2}
\left(1-\frac{2}{md}\right)^2
\mathfrak s_N^3,\qquad
\mathfrak s_N=\sqrt d\,N^{-1/6},
\tag{5}
$$

the inverse product moment in (4) has order $N^{-5p/2}$. For $m=8$, the product is transverse radius squared times total radius and $T_{N,8}\sim\sqrt2\,N^{5/2}$. For $m=9$, $F_9=r^3$ and the limiting constant is $81/(32\sqrt2)$, recovering the sharp radius constant in the preceding [full-window radial bound](low-window-radial-bound.md).

This twenty-fifth-batch result applies to the ground state, continuous spectral packets and positive atoms, in all rotation types and both parities. It imposes no outer moment or eigenvector premise. It does not distinguish an atom from the continuum. The proof is a scalar IMS argument on the actual spectral subspace; it does not identify a physical vector with a product channel.

## Multiplier identity

The subsequent [optimized transverse barrier](optimized-transverse-radius-barrier.md) allows a configuration-dependent longitudinal axis and reaches the same leading eight-axis constant. It uses a global Hardy inequality for a smooth Gram-spectrum defect. The fixed-projection proof below remains useful for arbitrary $m$ and supplies its spectral norm iteration.

The accepted canonical Clifford estimate is

$$
H_N=-\tfrac12\Delta+V+F_{\rm Y},\qquad
V\ge0,\qquad \|F_{\rm Y}(X)\|\le\kappa_N r.
\tag{6}
$$

Here $F_{\rm Y}$ is the Yukawa matrix, distinct from the scalar product $F_m$. The kinetic energy in the $md$ coordinates defining $\rho_m$ satisfies Hardy's inequality

$$
\tfrac12\|\nabla_\perp v\|^2
\ge h_{N,m}\|\rho_m^{-1}v\|^2.
\tag{7}
$$

Write $\rho=\rho_m$, $F=F_m$, $h=h_{N,m}$, $\kappa=\kappa_N$ for the proof. Let $\chi(F)$ be a real scalar cutoff with $0\le\chi\le1$, supported on $F\le T$. Test the physical form with

$$
v=f\psi,\qquad f(X)=\rho(X)\chi(F(X)).
\tag{8}
$$

Because $\rho\le r$ and hence $\rho^3\le F$, this multiplier is bounded by $T^{1/3}$. Direct differentiation gives, almost everywhere,

$$
|\nabla\rho|\le1,\qquad
|\nabla F|\le3\rho r,\qquad
\rho|\nabla F|\le3F.
\tag{9}
$$

In particular $f$ has bounded gradient whenever $F\chi'(F)$ is bounded. The canonical scalar charge symbol makes $f$ a bounded multiplier of the physical charge form domain. No control of the total radius on the support is needed: $r$ may be arbitrarily large there.

For a compact physical core vector, (6)--(8) imply

$$
\boxed{
q_H[f\psi]\ge(h-\kappa T)\|\chi\psi\|^2.
}
\tag{10}
$$

Indeed, the transverse Hardy term is $h\|\chi\psi\|^2$, while
$\kappa r|f\psi|^2=\kappa F\chi^2|\psi|^2\le\kappa T\chi^2|\psi|^2$.
All other kinetic and bosonic potential terms are nonnegative. Approximate an ordinary form vector by the accepted physical core and use the bounded form multiplier $f$ to extend (10). The locally Lipschitz radius causes no domain problem; it can also be approximated in this scalar form calculation. This extension does not presuppose an unweighted global kinetic or positive-radius moment.

For $\psi\in D(H_N)$, scalar IMS is exactly

$$
q_H[f\psi]
=\operatorname{Re}\langle f^2\psi,H_N\psi\rangle
+\tfrac12\||\nabla f|\psi\|^2.
\tag{11}
$$

The identities therefore apply to every vector in a bounded spectral subspace.

## Spectral norm absorption

Let $\Pi=\Pi_{N,E}$ and set

$$
A(t)=\|\mathbf1_{\{F\le t\}}\Pi\|,
\qquad M_\chi=\|\chi(F)\Pi\|.
\tag{12}
$$

There is an essential spectral-subspace step in using (11). It is not valid to substitute a local pointwise inequality $H\psi\le E\psi$. Instead $H$ preserves $\operatorname{Ran}\Pi$, and for $\psi\in\operatorname{Ran}\Pi$,

$$
\begin{aligned}
|\langle f^2\psi,H\psi\rangle|
&=|\langle\rho\chi\psi,\rho\chi H\psi\rangle|\\
&\le T^{2/3}\|\chi\psi\|\|\chi H\psi\|\\
&\le ET^{2/3}M_\chi^2\|\psi\|^2.
\end{aligned}
\tag{13}
$$

Thus taking an operator norm after (10)--(11) retains the same unknown $M_\chi$ on both sides, where it can be absorbed. This is why the argument controls an entire spectral subspace and does not require an eigenvalue equation for each vector.

Fix $0<a<b<1$ and put $\lambda=b/a>1$. For any $t\le aT_{N,m}$, divide $[t,\lambda t]$ into $J$ equal pieces with endpoints $t_j$. Choose $\chi_j=1$ on $F\le t_j$, $\chi_j=0$ on $F\ge t_{j+1}$, and

$$
|\chi_j'|\le\frac{C J}{(\lambda-1)t}.
$$

Equations (8)--(9) give

$$
|\nabla(\rho\chi_j)|
\le C_\lambda J\,\mathbf1_{\{F\le t_{j+1}\}}
\qquad(J\ge1).
\tag{14}
$$

The constants here are independent of rank and of the total longitudinal radius. Since $t_{j+1}\le bT_{N,m}$, equations (10)--(14), followed by a supremum over unit vectors in $\operatorname{Ran}\Pi$, yield

$$
\left[(1-b)h-E(bT_{N,m})^{2/3}\right]M_{\chi_j}^2
\le C_\lambda J^2 A(t_{j+1})^2.
\tag{15}
$$

By (2), the bracket is at least $(1-b)h/2$ for sufficiently large $N$. Choose
$J=\lfloor c_{a,b}\sqrt h\rfloor$, with the fixed constant small enough that the ratio of the right coefficient to this bracket is at most $1/4$. For large rank $J\ge1$. As $A(t_j)\le M_{\chi_j}$, iteration gives

$$
\boxed{
A(t)^2\le4^{-J}A(\lambda t)^2
\qquad(0<t\le aT_{N,m}).
}
\tag{16}
$$

Taking $t=aT_{N,m}$ and $A(\lambda t)\le1$ proves (3), since
$\sqrt h\asymp N^2$.

The same contraction also gives a small-product power law. Put

$$
\beta_N=\frac{J\log4}{\log\lambda}\asymp N^2.
$$

For $0<t\le aT_{N,m}$, repeat (16) until the next interval crosses $aT_{N,m}$. The number of completed steps gives

$$
\boxed{
A(t)^2\le
\min\left\{4^{-J},
\left(\frac{t}{aT_{N,m}}\right)^{\beta_N}\right\}.
}
\tag{17}
$$

This derivation needs only bounded scalar multipliers at each step. It does not assume the singular moment which it is about to prove.

## Inverse product moment

For a normalized vector in $\operatorname{Ran}\Pi$, use the distribution of the nonnegative multiplication function $F$. Layer-cake integration of (17) gives, whenever $0<p<\beta_N$,

$$
\begin{aligned}
\langle F^{-p}\rangle
&\le(aT_{N,m})^{-p}
+p\int_0^{aT_{N,m}}t^{-p-1}A(t)^2\,dt\\
&\le(aT_{N,m})^{-p}
\left(1+\frac{p}{\beta_N-p}\right).
\end{aligned}
\tag{18}
$$

The estimate is uniform over the unit ball of the spectral subspace. It both establishes the singular multiplier domain and gives its operator norm. For fixed $a,b,p$, let $N\to\infty$; then let $a\uparrow1$, choosing $b\in(a,1)$ separately for each $a$. This proves (4). No limit with a rank-dependent $a$ is taken in the proof.

For example, with eight transverse directions and the actual mass window,

$$
\limsup_{N\to\infty}
N^{5p/2}
\|(\rho_8^2r)^{-p/2}\Pi_{N,b/(2N)}\|^2
\le2^{-p/2}.
\tag{19}
$$

The rate $e^{-c_aN^2}$ and the moment constants are not asserted to be sharp. The leading Hardy/Yukawa scale in (5) is explicit.

## Channel implication and limitation

Consider an actual physical child of size $k$, with one longitudinal spatial axis and eight transverse axes. Let a scalar channel observation be supported where its transverse radius obeys $\rho_{k,\perp}^2\le L^2$ and its full child radius obeys $r_k\le R$. Then

$$
\|\Gamma(\Pi_{k,b/(2k)}\otimes I)\|^2
\le
\|\mathbf1_{\{F_{k,8}\le L^2R\}}\Pi_{k,b/(2k)}\|^2.
\tag{20}
$$

Thus $L^2R\le aT_{k,8}$ gives exponential suppression in $k^2$, irrespective of the spectator coordinates. This remains an observation theorem for a physical child projection, not an assumed spectral decomposition of an interacting parent.

For a trace-restricted binary comparison with
$m_{\rm other}\rho_{k,\perp}^2\le Cg^2$, an additional observation restriction $g\le g_{\max}$ and $r_k\le R$ is suppressed if

$$
\frac{C g_{\max}^2R}{m_{\rm other}}\le aT_{k,8}
\asymp k^{5/2}.
\tag{21}
$$

This explains quantitatively how a thin transverse child requires a large total child radius. A wider band theorem need not impose this trace restriction, and (21) is not assigned to such a theorem.

The global inverse product bound is stronger than an inverse moment of $r$ alone: a long, nearly one-directional matrix configuration can have large $r$ but small $\rho_8^2r$. It is still compatible with genuinely low-energy valley packets, whose transverse quantum width can decrease as their longitudinal radius grows. The product bound constrains that decrease. It does not exclude those packets or an exact positive point state.
