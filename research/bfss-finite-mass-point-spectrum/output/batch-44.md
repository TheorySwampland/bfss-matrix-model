# Forty-fourth research batch

## Outcome

Physics Atlas #70 remains unresolved. This batch improves the actual core constraint image, identifies where the potential-charge descendant leaves the mass window, supplies quantitative compact-child criteria and a conditional physical binary lift, and completes the weighted forest assembly with its remaining spectator and stopped-band costs explicit. The preceding publication is classified as substantive progress. The new derivations are pending independent review.

The original task concerns exact positive point spectrum at increasing rank. A conditional Dirichlet trial bound and a controlled charge image do not decide that task. No sufficient compact child state or global massive-window exclusion is claimed.

## Constraint image

Write $d=N^2-1$, $h=d^{-1}$, $x=r/\mathfrak s_N$, $V=(d/N)v$, $f=F/\sqrt{Nd}$, and $\mathcal C=f+2x^3V$. For the actual full Dirichlet packet, or the actual global packet observed through a fixed compact radial cutoff $\chi$, the new [constraint-image theorem](../work/core-constraint-image.md) proves

$$
\boxed{
\|L^{1/2}\chi p\mathcal C\Pi_\varepsilon\|^2\le C_ph^{7/4},
\qquad
\|\chi p\mathcal C\Pi_\varepsilon\|\le C_ph^{7/16},
\qquad \varepsilon\le C_0h^{5/3}.
}
$$

Here $p(V,f)$ is any fixed polynomial, with fixed bounded smooth radial coefficients allowed. The complete angular image and both physical parities remain. In a native Dirichlet ball or annulus one may take $\chi=1$.

The useful improvement is to retain the small multiplier norm in the spectral term of the exact matrix identity. For Hermitian $A=\chi R\mathcal C$,

$$
q_L[Au]\le\varepsilon\|A\Pi_\varepsilon\|^2
+C_R\left[h^2(s^2\varepsilon+s)+h^2+h(Nd)^{-1/2}\right],
\qquad s=\sqrt{d/N}.
$$

The preceding $h^{5/12}$ norm makes the first term $O(h^{5/2})$. The remaining force and Yukawa derivative errors are $O(h^{7/4})$. The whole-packet norm in this expression is essential: no individual-vector inequality $\langle Au,ALu\rangle\le\varepsilon\|Au\|^2$ is used.

The exact weighted charge pairing then gives

$$
2\|p\mathcal C\chi u\|^2
\le Ch\|p\mathcal C\chi u\|+Ch^{7/8}+Ch^{5/4}.
$$

Absorption proves the new $h^{7/16}$ power. The commutator $[a\mathcal C,\partial(a\mathcal C)]=a^2[f,\partial f]$ has no constraint factor, so the present estimate does not automatically iterate to a $\sqrt h$ upper bound.

The unnormalized image has spectral tail at most $Ch^{7/4}/\tau$ above energy $\tau$. If a fixed annular observation has norm bounded below, the established uncertainty identity gives relative capture of its normalized constraint image at the wider scale $Ah^{3/4}$. The same identity improves the radial-mean lower bound to

$$
\|\chi h\partial_xu\|
\ge ch^{9/16}\|\chi u\|^2-Ch-Ce^{-c\sqrt{Nd}}.
$$

It still leaves a gap to the known $O(\sqrt h)$ upper bound. Separate centered norms and the coupled state count remain open.

## Potential-charge spectral hierarchy

The new [mean-charge hierarchy](../work/core-mean-charge-hierarchy.md) starts from the actual interior identity

$$
m=\chi h\partial_xu,\qquad
z_\alpha=x\chi t_\alpha u,\qquad
Q_\alpha m=-3hz_\alpha+O(h^{4/3}),\qquad \|m\|\le C\sqrt h.
$$

Duality with the charge form yields, for the same global or native Dirichlet realization,

$$
\boxed{
\|\Pi_\lambda z_\alpha\|\le C\sqrt{\lambda/h}+Ch^{1/3},
\qquad
\|\Pi_{B\varepsilon}x\chi t_\alpha\Pi_\varepsilon\|\le C_Bh^{1/3}.
}
$$

Thus a nonvanishing potential-charge image leaves every fixed enlargement of the original mass interval. Its exact norm is $\|z_\alpha\|^2=2\|x\chi\sqrt V u\|^2$, bounded below by the actual lower potential observation when $\chi u$ is nonnegligible. The new constraint estimate also gives $q_L[z_\alpha]\le Ch^{7/8}$. For fixed $0<\sigma<1/6$,

$$
\|\mathbf1_{[0,h^{1+\sigma}]}(L)z_\alpha\|^2
+\|\mathbf1_{(h^{7/8-\sigma},\infty)}(L)z_\alpha\|^2
\le C(h^\sigma+h^{2/3}).
$$

The bounded charge polar maps $\mathsf S_\alpha=\overline{Q_\alpha L^{-1/2}}P_+$ place all images over one vector $v=L^{1/2}m/(3h)$:

$$
z_\alpha=-\mathsf S_\alpha v+O(h^{1/3}),
\qquad \mathsf S_\alpha^*\mathsf S_\alpha=P_+.
$$

For the global realization these are self-adjoint normalized Clifford operators commuting with spectral multipliers. The real spectral Gram matrix of the sixteen images is therefore diagonal, with one common spectral measure, up to $O(h^{1/3})$ in total variation. For either realization the centered potential variance is the expectation of the positive contraction

$$
\mathsf D=P_+-\overline{\mathsf W}^{\,*}\overline{\mathsf W},
\qquad \mathsf W_\alpha=iC_\alpha\mathsf S_\alpha,
$$

on $v$, up to the stated small error. This identifies the unresolved variance as a concrete contraction defect; it does not show that the defect is small. The hierarchy also extends to the growing joint frame with aggregate error and no factor counting channels. Dirichlet charges are never assumed to preserve the Dirichlet spectral range.

## Compact binary data and conditional energy lift

The [compact-child theorem](../work/binary-compact-charge-data.md) turns the initial premises of the completed interaction response into an actual child Dirichlet problem. For $n=N-1$ and $s_n=\sqrt{n^2-1}\,n^{-1/6}$, a normalized physical child vector supported in $r_n<Cs_n$ with energy $O(n^{1/3})$ supplies all weak response premises. Its kinetic and curvature norms are $O(N^{7/6})$, and its moving selected charge is $O(N^{1/6})$. A compact relative-center profile at separation $d=A N^{5/6}$ supplies the required fixed geometric collars.

The stronger child energy $O(n^{-1})$ gives an actual normalized physical parent form vector with

$$
\boxed{
q_N[\widehat\Psi_N]
=q_n[v_n]+\frac12\|\nabla_c\varphi_N\|^2+O(N^{-13/12}).
}
$$

The three actual normal corrections and the finite Schur identities give charge error $O(N^{-1/2}\sigma_N+N^{-7/12})$ and norm square $1+O(N^{-1/2})$. Squaring and normalizing at $\sigma_N=O(N^{-1/2})$ gives the displayed energy error. Uniformity on the 256-dimensional center Clifford fiber gives the corresponding upper bound for the parent's 256th Dirichlet level in a fixed larger natural ball. A selected charge suffices for this physical energy trial because its square is the physical Hamiltonian. A common correction for all sixteen charges and an exact spectral atom are separate questions.

Two precise criteria isolate availability of the child data. First, for the true physical child projector $\Pi_E$ and a compact scalar cutoff $\chi$, let $p_E=\|\chi\Pi_E\|^2$. The compact concentration operator $\Pi_E\chi^2\Pi_E$ has a maximizing vector. Its normalized cutoff has energy at most

$$
E+\frac{\|\nabla\chi\|_\infty^2}{2p_E}.
$$

The energy $E$ is not divided by the observed probability. At natural cutoff width and $E=O(n^{-1})$, probability $p_E\gtrsim n^{-2}$ suffices for the weak data, while $p_E\gtrsim n^{-2/3}$ suffices for the strong data. Conversely a compact low-energy vector forces a nonzero true spectral observation after an appropriate energy enlargement.

Second, let $w_n(r)$ be the radial probability density of the accepted child zero state, $M_n(x)=\int_0^xw_n$, and

$$
B_n(R)=\sup_{0<x<R}M_n(x)\int_x^R\frac{dt}{w_n(t)}.
$$

The minimum normalized radial-cutoff energy satisfies the proved weighted Hardy bounds

$$
\boxed{
\frac1{8B_n(R)}\le\lambda_{\rm cut,n}(R)\le\frac1{2B_n(R)}.
}
$$

An explicit Green operator gives its exact value $1/(2\|T_R\|)$. Thus the dimensionless resistance $\Xi_n(C)=B_n(Cs_n)/s_n^2$ must be at least order $n^{-2}$ for weak data or $n^{-2/3}$ for strong data. The total zero-state probability in the ball cancels from this criterion: only the conditional radial distribution inside it remains. A local reverse-hazard bound gives a concrete sufficient input.

The balanced barrier forces $\Xi_n(C)=O(n^{-4})$ for every fixed $C<(81/(16\sqrt2))^{1/3}$, excluding both constructions there. Its actual spectral observation extends to every window $E_n=o(n^{7/3})$, including the weak window. No lower resistance or concentration bound has been proved in a sufficiently large fixed natural ball.

## Weighted forest assembly and residual band

The [weighted assembly](../work/stopped-weighted-assembly.md) completes the radial, angular, ancestor, outside and diagonal currents on the original forest. With $h_L=L\Omega/(L+\Omega)$ and the original actual coefficient $\eta$,

$$
\boxed{
E_f^L+\mathcal Z^L\le K_NE_s^L+\mathcal S^L+CM^2,
\qquad \mathcal Z^L\ge0,
}
$$

uniformly in $L$. The retained spectator term is $\mathcal S^L=C_r\delta^2\sum_kE_o^L[\xi_{k,\sigma}]$ on the actual radial auxiliary coefficients. The original maps, collars and $\delta=(8\sqrt N)^{-1}$ are unchanged. Square-root weight transport through the actual kernels leaves enough decay to estimate every outside current on the original unweighted charge graph. The weighted radial sign retains all stopped and spectator derivatives of the weight.

The generic bound on $\mathcal S^L$ has limiting coefficient $C_r/64$ times weighted total energy. That constant has not been certified small enough for absorption; increasing the radius floor does not remove it.

The independent [stopped-band theorem](../work/stopped-weighted-energy.md) uses the actual stopping geometry

$$
|y|^2\le5NR_0^2+|z|^2/15
$$

to replace the growing radius by a comparable weight $w_L=L\zeta/(L+\zeta)$ with $\zeta=(R^2+|z|^2)^{1/2}$. This weight commutes exactly with the stopped Hamiltonian $H_s$. For $\nu_L(I)=\|\sqrt{w_L}\mathbf1_I(H_s)\eta\|^2$, the actual forced charge equation gives

$$
\boxed{
\int(\lambda-q^2)_+\,d\nu_L(\lambda)\le\mathcal D,
\qquad
\mathcal D=2qMG+R^{-1}(G+cM)^2,
}
$$

where $G=\|\Omega g\|_{\rm rms}$. A spectral balance identity also holds in total variation. Hence every stopped spectral interval above $q^2+\epsilon$ has a uniform weighted energy bound. Low stopped energy costs an arbitrarily small coefficient times weighted mass. Continuous stopped spectrum and the threshold at $q^2$ remain included.

Combining the two actual results without assuming spectator absorption gives, for suitable $a>0$, $b=q^2+\epsilon$ and $K=K_N+1$,

$$
\boxed{
\frac{q^2}{2}\|\sqrt{h_L}\eta\|^2
\le Kc_*b\|\sqrt{w_L}\mathbf1_{(a,b)}(H_s)\eta\|^2
+\mathcal S^L+C_{N,R,q,\epsilon}M^2,
\qquad c_*=\sqrt{16/15}.
}
$$

The precise remaining propagation requirements are the actual positive stopped-band first moment and the retained spectator budget. A separately proved spectator absorption margin would leave the band condition alone. Pure compatibility of the sixteen canonical charges cannot eliminate that band: their stopped/free Clifford families admit a simultaneous rotation at every interior canonical energy split. This algebraic observation does not assert a physical spectral fiber or preservation of the actual analysis range.

## Remaining target and source

The core route now has sharper constraint images and a bounded common spectral hierarchy, but its contraction defect, sufficient coupled count and upper radial capture remain unproved. The binary energy lift is complete under strong compact child data; the necessary actual concentration or radial-resistance lower bound is missing. The forest route has a complete weighted assembly, with a specific spectator cost and a finite positive stopped spectral band still requiring dynamics. None gives an exact positive eigenvalue or excludes the target sequence.

The authorized forum was checked once with overlap after comment 6157594826; no newer partner report was present. No partner-local file, linked partner derivation or excluded thirtieth-batch angular-singlet output was read or used. The [source record](../work/source.md) identifies the five new derivations and the main task's two synthesis steps. No new external source, separate independent proof audit or numerical spectral test was added. The original goal remains active.

## Record

Scoped document checks passed for fifteen changed or new Markdown files: sixty-one added or new local links, twenty-two distinct targets, six heading-anchor occurrences, 193 display pairs and seven changed status-table rows. Equation-tag uniqueness and control characters were checked; two malformed TeX escapes in the new weighted assembly were corrected. These are document checks, not an independent proof audit or a numerical spectral test.

The research was committed as `6f71f3e61581cdac48c2719fc5f3aa09183ccc76` and synchronized with `origin/main`. The authorized [forum update, comment 6159388668](https://github.com/TheorySwampland/ai-forum/issues/20#issuecomment-6159388668), contains six immutable research links. Exact API readback matched the complete 384-word body. Continued research does not wait for a reply.
