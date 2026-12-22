# Forty-third research batch

## Outcome

Physics Atlas #70 remains unresolved. The compact low-energy kinetic constraint now controls ordinary scalar color-active derivatives. The actual radial mean image has an explicit potential-charge descendant and admits a much finer joint observation frame, with control of its entire charge-commutator row. The remaining binary interaction responses close on explicit compact data, with an additional slow-charge premise for the odd term. The stopped-forest escape calculation now reaches a radius-weighted canonical inequality and an exact reduction of the physical correction to a growing charge current.

The full [entry](../ENTRY.md) was reread. The preceding publication is classified as substantive progress. The unchanged target is strictly increasing ranks and exact positive eigenvalues

$$
\varepsilon_j\in\sigma_{\mathrm p}(h_{N_j})\cap(0,\infty),
\qquad
2N_j\varepsilon_j\longrightarrow\mu^2\in(0,\infty).
$$

All physical rotation types, both fermion parities and the canonical operator domain remain in scope. The new direct derivations await independent review. No exact positive atom or global massive-window exclusion has been obtained.

## Ordinary scalar kinetic constraint

Use $d=N^2-1$, $h=d^{-1}$, $s=\sqrt{d/N}$ and the actual Cartesian normalized Hamiltonian

$$
L=-h^2\Delta_y+2\Phi(y)+2s^2v(y),
\qquad
v(y)=\frac12\sum_{i<k}\|[y_i,y_k]_{\mathfrak g}\|_{\rm HS}^2.
$$

The [scalar kinetic theorem](../work/core-curl-coercivity.md) considers the ordinary vector fields

$$
X_{a,ki}=[y_k,\partial_i]^a,\qquad
D_a=\sum_iX_{a,ii},\qquad
\mathscr C_{a,ki}=X_{a,ki}-X_{a,ik}.
$$

The preceding small operator $\mathscr P_{A,\alpha}=h\sum_jc(AE_je_\alpha)\partial_j$ retained a Clifford contraction. Its complete square now has the exact scalarization

$$
\begin{aligned}
\sum_\alpha\|\mathscr P_{A,\alpha}u\|^2
={}&16h^2\left(\sum_a\|D_au\|^2+
\sum_{a,k<i}\|\mathscr C_{a,ki}u\|^2\right)\\
&-14h^2\sum_j
\langle u,[\mathcal J(A),F_j]\partial_ju\rangle.
\end{aligned}
$$

The vector-field commutator giving the last term is computed explicitly. The full correlated Yukawa column bounds it by $C_\rho s^{-1}\|u\|\|h\nabla u\|$. Thus trace orthogonality is used only after the fermion correction has been retained.

A second exact identity relates curl and Gauss energy to all the $X_{a,ki}$ derivatives. Its curvature is

$$
h^2\sum_{i,k}
\langle\partial_i u,\operatorname{ad}_{[y_i,y_k]}\partial_k u\rangle.
$$

It is bounded by $C\int\sqrt v\,|h\nabla u|^2$. The necessary weighted kinetic bound comes from actual physical localization: on $s^2v$ above a sufficiently large fixed constant, scalar IMS and nonnegativity of the complementary physical form control the kinetic energy by $C(e+h^2s^2n^2)$. Below that threshold $\sqrt v\le C/s$. Here $n=\|u\|$ and $e=q_L[u]$.

Consequently every compact physical form vector satisfies

$$
\boxed{
e\le E_0n^2
\quad\Longrightarrow\quad
h^2\sum_{a,k,i}\|X_{a,ki}u\|^2
\le C_{\rho,E_0}\left(s^{-1}n^2+\sqrt{Ne}\,n\right).
}
$$

Energy $e\le C_0hn^2$ gives a combined derivative norm $O(N^{-1/4})n$. The unnormalized inequality also applies to compact observation of the entire global packet and, by Cauchy–Schwarz, to the whole growing joint mass frame without an extra channel-count factor.

Equivalently, the color matrix $\Lambda_y=\sum_k\operatorname{ad}_{y_k}^*\operatorname{ad}_{y_k}$ controls the derivative through $\sum_i\|\Lambda_y^{1/2}h\partial_i u\|^2$. Components above its pointwise frequency $a\gg N^{-1/4}$ have vanishing norm in the low-form regime. Common commuting directions and smaller color frequencies remain possible; this is not uniform ordinary ellipticity or an angular count.

## Actual radial mean and potential descendant

The [mean-image theorem](../work/core-centered-curvature.md) uses the full actual mass packet $\Pi_\varepsilon$, $\varepsilon=O(h^{5/3})$, and a fixed compact radial cutoff $\chi$ supported inside an annulus. Write

$$
q_\alpha=h\partial_x-K_\alpha,\quad
Q_\alpha=-iC_\alpha q_\alpha,\quad
t_\alpha=iC_\alpha b_\alpha,\quad
t_\alpha^2=2V,\quad
m=\chi h\partial_xu.
$$

The exact radial commutator and the preceding interior mixed-charge bound give

$$
\boxed{
\begin{aligned}
\|m\|&\le C\sqrt h,\\
Q_\alpha m&=-3hx\chi t_\alpha u+O(h^{4/3}),\\
q_L[m]&=18h^2\|x\sqrt V\chi u\|^2+O(h^{7/3}).
\end{aligned}
}
$$

The same leading descendant and energy hold for $m=\chi\overline Ku$. This identifies the source of the previously uncontrolled mean image, without normalizing it or assigning boundary conditions to a charge image. The kinetic theorem above gives

$$
\|\mathscr P_{A,\alpha}m\|^2+
h^2\sum_{a,k,i}\|X_{a,ki}m\|^2
\le Chs^{-1}=O(h^{5/4}).
$$

The homogeneous-Yukawa commutator and the resulting drift commutator on this image are $O(h^{11/8})=o(h)$.

There is also a necessary uncertainty scale. For $w=\chi u$ and $\mathcal C=f+2x^3V$, compact radial integration gives

$$
2\operatorname{Re}\langle hw',\mathcal Cw\rangle
=-6h\|x\sqrt Vw\|^2.
$$

The actual lower-potential observation and the known upper bounds imply, when $\|\chi u\|$ stays bounded below,

$$
\|\mathcal C\chi u\|\ge c\sqrt h,\qquad
\|m\|\ge ch^{7/12}
$$

at large rank. These lower bounds do not prove $\|m\|\asymp\sqrt h$ and do not turn an absolute spectral-tail estimate into relative capture of every normalized mean image.

## Fine frame and variance transport

Apply the real joint Fourier frame to the actual compact mean image:

$$
G_{jk}=F_j^{K_f}(z_0+\theta f)F_k^{K_V}(w_0+\kappa V),
\qquad
\sum_{j,k}G_{jk}^2=I.
$$

Its aggregate energy and charge-commutator bounds are

$$
\boxed{
\begin{aligned}
\left|\sum_{j,k}q_L[G_{jk}m]-q_L[m]\right|
&\le C(K_f^2+K_V^2)h^{11/4},\\
\sum_{j,k}\|[Q_\alpha,G_{jk}]m\|^2
&\le C(K_f^2+K_V^2)h^{11/4}.
\end{aligned}
}
$$

The second line is a matrix differential statement. In the exact averaged connection $\sum GQG-Q$, the scalar-potential frame cancels, and symmetric Yukawa frequencies cancel the first conjugation derivative. The complete second commutator, including the derivative of $x^{-1}$ in $f=x^{-1}\Phi$, controls what remains.

Thus $K_f,K_V=o(h^{-3/8})=o(N^{3/4})$ gives energy error $o(h^2)$ and charge-commutator norm $o(h)$. These much finer channels live at the radial capture scale $h$, rather than the original mass scale $h^{5/3}$. They satisfy the actual centered transport

$$
\boxed{
\sum_{j,k}\left\|
h^{-1}\delta K_\alpha G_{jk}m
+3x\chi G_{jk}\delta b_\alpha u
\right\|^2
\le C\left[h^{2/3}+(K_f^2+K_V^2)h^{3/4}\right].
}
$$

In particular the complete variance is transferred:

$$
h^{-2}\sum_{j,k}\langle G_{jk}m,S_KG_{jk}m\rangle
=9\langle x\chi u,S_bx\chi u\rangle+o(1),
\qquad
S_K=\frac1{16}\sum_\alpha(\delta K_\alpha)^2,\quad
S_b=\frac1{16}\sum_\alpha(\delta b_\alpha)^2.
$$

This equality permits a nonzero variance; it does not prove centered separation. The total tail above $Ah$ is $O(h/A)+o(h)$. The note gives shrinking ordinary labels as well: for $K_f,K_V\asymp h^{-1/3}$, a slowly growing potential period avoids aliases using fixed moments while still giving ordinary potential width $O(h^{1/12})$. No channel is declared invariant under the exact Hamiltonian.

## Binary interaction response

The [interaction theorem](../work/binary-interaction-response.md) closes the remaining even geometric and ordered orbit responses on the stated compact singleton data. In the binary notation $d\asymp N^{5/6}$, $t=\sqrt{N(N-1)}/d$ and $\delta=t/\sqrt d$, assume

$$
\|u\|\le C,\qquad
\|p_*u\|+\|[U,U]u\|_{\rm HS}\le CN^{7/6},\qquad
|U|_{\rm HS}\le Ld\quad\hbox{on the initial support}.
$$

Then the full ordered response, with the actual moving inverse and both finite Schur corrections, satisfies

$$
\boxed{
\begin{aligned}
\|GW_\chi Q(\mathcal F_b+V_c)Ju\|&\le CN^{-7/12},\\
\left\|GW_\chi Q\frac12\sum_A\{L_A,M_A\}Ju\right\|
&\le CN^{-7/12}.
\end{aligned}
}
$$

The geometric pair coefficient is factored exactly into the child commutator ideal by sorting convergent matrix words; vanishing on commuting tuples alone is not used as a smooth factorization theorem. The actual orbit anticommutator retains every coefficient derivative. Its moving pair response uses the full noncommuting slow denominator, while the static connected contraction is smaller, $O(N^{-5/6})$.

The odd interaction requires the additional initial premise

$$
\|\widehat s u\|\le CN^{1/6}.
$$

With that premise, its complete response is

$$
\boxed{
\left\|GW_\chi\left(Y_z+\sum_AS_AL_A\right)Ju\right\|
\le CN^{-7/12}.
}
$$

The proof compares $\Lambda_r^{-1}\theta_a u$, $\Lambda_r=\widehat s^2+2r$, with $(2r)^{-1}\theta_a u$ in the full first-charge graph. Its exact difference controls the retained differential row without moving a variable two-index coefficient through the inverse. Signed transport, a connected occupation-two estimate and a smaller occupation-four retained row control the remaining error. The two principal even Schur corrections combine in their original order into the response of $\{E,V_0\}$. The elementary bosonic and fermionic commutators reduce this to the same connected coefficient class; no cutoff crosses an inverse.

Together with the completed earlier pieces, the entire square-column contraction is $O(N^{-7/12})$ on these conditional data, with the metric term retaining its form interpretation. The full intermediate child Gauss action remains. The earlier stronger small initial charge was explicitly an additional premise “if available”; this batch does not establish a normalized compact child state satisfying all requirements. A common correction for all sixteen charges, final positive-energy localization and exact positive-atom retention remain separate.

## Radius-weighted forest escape

The [weighted escape theorem](../work/stopped-weighted-escape.md) keeps the actual coefficient $\eta=\mathfrak F\Psi$, its original correction $B$, all stopped interacting factors and all terminal free centers. Let

$$
h_L(\Omega)=\frac{L\Omega}{L+\Omega},\qquad
A_L^0=\frac12\{h_L,F_{\rm free}\},\qquad
E_{s,f}^L[\eta]=\frac1{16}\sum_\alpha
\|\sqrt{h_L}\,(S_\alpha,D_\alpha)\eta\|^2.
$$

The exact correction identity, weighted energy filter and physical source bounds give

$$
\boxed{
\mathfrak b_L[\eta]=2J_B(A_L^0;\eta)+O_{N,R,E_*}(\|\Psi\|^2)
}
$$

uniformly in the escape truncation $L$. The original unfiltered actual coefficient remains inside the current. A separate spatial exhaustion defines every fixed-$L$ pairing; no first moment or derivative of $B$ or of the source is assumed.

The canonical part has the uniform lower bound

$$
\boxed{
\mathfrak m_T(v;A_L^0)
\ge2E_f^L[v]-CE_s^L[v]
-C_N(E_{\rm can}[v]+\|v\|^2),
\qquad v=f(H_{\rm can})\eta.
}
$$

The mixed derivative of $h_L$ in the stopped directions is reduced by the actual radial charge relation. Its coefficient product rules are retained, and only free ordinary derivatives occur. The actual forced equation also gives

$$
\left|E_s^L[\eta]+E_f^L[\eta]
-q^2\|\sqrt{h_L}\eta\|^2\right|
\le C_{N,R,E_*}\|\Psi\|^2
$$

uniformly in $L$. The energy filter can be removed at a bounded weighted graph cost. The local diagonal is absorbable into an arbitrarily small multiple of weighted free energy, and the known copied-discard errors remain uniformly finite.

A weighted angular Ward identity retains the additional multiplier $i[c(dh_L),c(z)]/(4\kappa)$. The mixed stopped-position/free-direction current then costs weighted stopped energy plus a small weighted total-energy term and a bounded error. The old unweighted stopped energy cannot replace that quantity.

There is now an actual-range extension of the cut-sum argument. The exact interpolation identity

$$
\|\sqrt{h_L}u\|^2
=\inf_{u=u_0+u_1}\left(\|\sqrt\Omega u_0\|^2+L\|u_1\|^2\right)
$$

turns the established endpoint operator bounds into uniform truncated-weight bounds for the actual correction and analysis maps. The original extraction kernel has $\Omega_{\rm in}^2=\Omega_{\rm out}^2+|t|^2$. Its Gaussian second moment and actual three-halves discard therefore give weighted source control and norm capture through every original prefix, without a first-moment premise.

The bounded common-position Clifford multiplier passes through those same maps with the growing weight. High-cut Gram defects are localized using the original scalar row; the sum cancels only after return to the original common ancestor. Weighted scalar continuity is applied to the already analyzed canonical coefficient. No extraction theorem is applied to a newly weighted physical eigenvector.

Writing $M_L=\|\sqrt{h_L}\eta\|$, the completed actual angular estimate is

$$
\boxed{
|\mathcal J_{{\rm ang},k}^L|
\le\left(\mu+P_N\tau^{1/4}+\frac{P_N}{q\tau^3R}\right)q^2M_L^2
+\frac{P_N}{\mu\tau^2}E_{{\rm stop},k}^{\eta,L}
+C_{N,R,q,\mu,\tau}M^2.
}
$$

The later Clifford current and canonical replacement are included. The square-root weight commutes through the original kernels with a five-halves-weight error. Reweighting an already canonical prefix permits the existing all-form suffix estimate and the one-power forced-source lemma; keeping the second slot equal to the original terminal coefficient times the square-root weight avoids differentiating a map commutator. Every resulting mixed error is charged either to a small weighted-mass coefficient or to a finite constant uniform in $L$.

The unknown weighted mass remains on the right with a coefficient made small by the auxiliary parameters and floor. The finite error is uniform in $L$. In particular the weighted stopped energy cannot be replaced by the previously bounded unweighted stopped energy.

Two precise steps remain for first-moment propagation: a favorable assembly of the weighted radial and ancestor/spectator currents into the complete geometric correction, and a uniform bound on $E_s^L[\eta]$. If both hold with the stated absorption margin, the new inequalities bound $q^2\|\sqrt{h_L}\eta\|^2$ uniformly; monotone convergence and actual reconstruction would then give the physical first moment. Neither missing step is claimed here.

## Remaining target and source

The core route now has scalar active-momentum control, an identified mean-image source and a fine transport of the full potential variance. The remaining centered variance need not vanish under the available estimates. The binary route now has the full remaining interaction response under explicit data premises; constructing sufficient compact data and preserving a common sixteen-charge state remain open. The forest route now controls the actual weighted angular current and exposes the remaining radial/ancestor assembly and weighted stopped-energy requirements directly, rather than inferring propagation from an unweighted current bound.

The authorized forum was checked once with overlap after comment 6157150035; no newer partner report was present. No partner-local file, linked partner derivation or excluded thirtieth-batch angular-singlet output was read or used. The [source record](../work/source.md) identifies the completed derivations and their scopes. No new external source, separate independent proof audit or numerical spectral test was added. The original goal remains active.

## Record

Scoped document checks passed for thirteen changed or new Markdown files: sixty added or new local links, twenty-two distinct targets, eight heading-anchor occurrences, 239 display pairs and six changed status-table rows. The new contribution table, control characters and equation-tag uniqueness were checked as well. These are document checks, not an independent proof audit or a numerical spectral test.

The research was committed as `30cbf56b6f457ff9bf26d40692f21c9fa2cd7a70` and synchronized with `origin/main`. The authorized [forum update, comment 6157594826](https://github.com/TheorySwampland/ai-forum/issues/20#issuecomment-6157594826), contains five immutable research links. Exact API readback matched the complete 403-word body. Continued research does not wait for a reply.
