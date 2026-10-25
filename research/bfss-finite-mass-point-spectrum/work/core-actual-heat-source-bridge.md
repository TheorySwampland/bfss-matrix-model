# Actual Dirichlet heat after block-tube source depletion

Batch-97 update: the [almost-full block theorem](core-almost-full-block-source.md) calibrates shrinking tube widths with the full profile count and uses transition-weighted IMS to preserve the actual form source for $0<p<2$. The retained compression has rank $N-O(N/\log N)$; its low eigenvalues and true heat are preserved. The [finite operator certificate](core-retained-block-heat.md) then gives a source-preserving kinetic matrix and explicit capacity errors on the same domain. Neither result evaluates the remaining capacity.

## Result and scope

The paid flag-volume estimate yields an actual Dirichlet gap on a fixed thin neighborhood of every sufficiently split block profile. This is a statement about the original physical operator, including its kinetic energy and all fermions. It does not estimate a Golden--Thompson phase.

On the native radius and matrix cap two, one explicit union contains all repeated $2\times2$ Pauli block tuples and their stated fixed neighborhoods. Its physical Dirichlet operator has gap greater than $20$ for $N\ge8$. A nested localization argument gives exponential operator-norm depletion of that union on a low spectral window of an already bounded capped Dirichlet operator. An ordinary domain restriction then preserves its low eigenvalues up to an exponentially small error. At native time $t=2$, its full heat trace changes by a relative $o(1)$ and an additive term at most $e^{-3d}$.

There is also a direct global statement. If the observed set has fixed native radius, cap and block-distance margins inside the local gap domain, the global low spectral projection has exponentially small occupation there. The fixed cap margin gives Euclidean distance of order $N^{-1/2}$, so the global exponent is of order $N^{3/2}$, rather than $d=N^2-1$. A general returned source with only an $o(h)$ form-energy budget instead has the stated polynomial occupation bound. These source kinds are not interchanged.

The result supplies a justified source-avoidance mechanism for the Pauli neighborhoods responsible for the earlier comparison floors. It does not prove a small heat capacity on the remaining domain or remove all possible interacting wells. These batch-96 derivations await independent review.

## The original operator and block distance

Use the native variables and original physical form

$$
\begin{gathered}
d=N^2-1,\qquad h=d^{-1},\qquad n=9d,\\
L_N=-h^2\Delta+2U(y)+2\Phi(y)\ge0,\\
U\ge0,\qquad \|\Phi(y)\|\le4\sqrt2\,|y|,\qquad
\tau(y)=\left\|\sum_{i=1}^9y_i^2\right\|_{\mathrm{op}}^{1/2}.
\end{gathered}
\tag{1}
$$

The operator may also be restricted by a constant full-color Casimir projection. Its form remains nonnegative, and the displayed potential lower bound remains valid. Gauge-invariant scalar multipliers preserve that restriction, every rotation sector and both parities.

For a block profile $\boldsymbol n=(n_j)$, set $q(\boldsymbol n)=N^2-\sum_jn_j^2$. Let $e_{\boldsymbol n}(y)$ be the Euclidean distance to the orbit-saturated block-diagonal locus, including all relative block centers. Fix $0<\theta<1$ and define

$$
f_\theta(y)=
\min_{\boldsymbol n:\ q(\boldsymbol n)\ge\theta N^2}
\frac{N e_{\boldsymbol n}(y)}{\sqrt{q(\boldsymbol n)}},
\qquad
\operatorname{Lip}(f_\theta)\le\theta^{-1/2}.
\tag{2}
$$

Only the nonempty profile family is used. The function is gauge and orthogonal-rotation invariant. Each $e_{\boldsymbol n}$ is an actual Euclidean distance; $f_\theta$ is a minimum of their displayed rescalings, not an unscaled distance to one fixed linear space.

Let $D$ be a bounded gauge-invariant open domain contained in $\{|y|<R,\ \sqrt N\,\tau(y)<M\}$. For $b>0$ define the open local domain

$$
\mathcal O_b=D\cap\{f_\theta<b\}.
\tag{3}
$$

The same notation may use the full open capped ball in place of $D$. The Dirichlet operator on $\mathcal O_b$ is an ordinary restriction of the original physical form.

## From paid volume to an actual gap

The [complete flag-volume theorem](core-flag-tube-volume.md#summing-every-profile) gives, when $0<b\le M$ and $B_b=C_{\mathrm{flag}}(M/R)(b/R)^8<1$,

$$
\begin{gathered}
\frac{|\mathcal O_b|}{|B_n(R)|}
\le v_N:=
\min\{1,\ 2^{N-1}B_b^{\theta N^2}\},\\
C_{\mathrm{flag}}=64\pi(9/8)^9e^{9/2}.
\end{gathered}
\tag{4}
$$

All flag orientations and profiles are already paid in (4). The Fock dimension does not enter the following first-eigenvalue estimate.

For completeness, an elementary scalar Dirichlet estimate suffices. If $\Omega\subset\mathbb R^n$ has finite volume, domination by the free heat kernel gives, for every $s>0$,

$$
e^{-s\lambda_1(-\Delta_\Omega^D)}
\le\operatorname{Tr}e^{s\Delta_\Omega^D}
\le\frac{|\Omega|}{(4\pi s)^{n/2}}.
\tag{5}
$$

Optimizing the resulting lower bound at $s=e|\Omega|^{2/n}/(4\pi)$ yields $\lambda_1\ge(2\pi n/e)|\Omega|^{-2/n}$. Since $|B_n(R)|=\pi^{n/2}R^n/\Gamma(n/2+1)$ and $\Gamma(n/2+1)^{2/n}\ge n/(2e)$, equation (4) implies

$$
\boxed{
h^2\lambda_1(-\Delta_{\mathcal O_b}^D)
\ge\frac{81}{e^2R^2}\,v_N^{-2/(9d)}.
}
\tag{6}
$$

Apply this scalar inequality to every fermion component. Restricting to physical or constant-color subspaces can only increase the kinetic lower bound. Equation (1) now gives the actual operator inequality

$$
\boxed{
L_{\mathcal O_b}\ge g_N I,\qquad
g_N=
\frac{81}{e^2R^2}v_N^{-2/(9d)}
-8\sqrt2R.
}
\tag{7}
$$

A scalar potential floor $U\ge u_0$ adds $2u_0$ to $g_N$. The estimate uses only the free scalar heat domination in (5); no new isoperimetric theorem or assertion about a fermion heat phase is needed.

## A fixed union containing every repeated Pauli block

Take

$$
R=M=2,\qquad
\theta=\frac34,\qquad
\eta=\frac1{32},\qquad
b=2\eta=\frac1{16},\qquad
B_b=\frac{C_{\mathrm{flag}}}{32^8}.
\tag{8}
$$

For $N\ge8$, equation (7) gives

$$
\begin{aligned}
g_N
&\ge
\frac{81}{4e^2}
B_b^{-N^2/(6d)}
2^{-2(N-1)/(9d)}
-16\sqrt2\\
&\ge
\frac{81}{4e^2}
B_b^{-1/6}2^{-2/81}
-16\sqrt2
>20.
\end{aligned}
\tag{9}
$$

The last displayed expression is approximately $22.13689$; the limiting gap from the first line is approximately $22.90962$. A conservative exact check uses $\pi<22/7$, $e<11/4$, $\sqrt2<10/7$ and $2^{-2/81}>49/50$. The latter follows from $1+81/49+81\cdot80/(2\cdot49^2)>4$. With these substitutions, raising the positive kinetic coefficient to the twelfth power verifies by rational arithmetic that it exceeds $300/7$. Subtracting $160/7$ proves the strict gap $20$. Thus no rounded decimal is used to choose the spectral window below.

For even $N=2m$, every tuple obtained from

$$
y_1=\frac a{\sqrt N}\sigma_3\otimes I_m,\qquad
y_2=\frac b{\sqrt N}\sigma_1\otimes I_m
\tag{10}
$$

by gauge conjugation or rotation of its spatial two-plane has a profile of $m$ blocks of rank two. Its broken dimension is $q=N^2-2N\ge3N^2/4$ for $N\ge8$, and $f_\theta=0$. For a perturbation $z$ of any such center $y^0$,

$$
|z|\le\eta\frac{\sqrt{N^2-2N}}{N}
\quad\Longrightarrow\quad
f_\theta(y^0+z)\le\eta.
\tag{11}
$$

The uniform sufficient radius $\eta\sqrt\theta=\sqrt3/64$ is greater than $1/64$. This includes the smaller capped Pauli neighborhoods used in the previous comparison floors, whenever their points satisfy the radius and matrix caps. The cap requirement is retained: an unrestricted Euclidean ball around a center need not obey a fixed native matrix cap at every rank.

## A local spectral estimate from the actual gap

The next lemma uses only locality of the kinetic form. Let $L\ge0$ be either an already bounded capped Dirichlet realization or the full native canonical operator, and let $\Pi_E=\mathbf1_{[0,E]}(L)$. Suppose a local Dirichlet domain $\mathcal O$ has gap at least $g>E$. For a real Lipschitz cutoff $\chi$ supported in $\mathcal O$, the IMS identity gives

$$
q_L[\chi u]
=\operatorname{Re}\langle\chi^2u,Lu\rangle
+h^2\int|\nabla\chi|^2|u|^2.
\tag{12}
$$

The local form-domain multiplier property is understood in the canonical sense. On bounded capped sets the potential is bounded; standard compactly supported form approximation gives (12), also for the Lipschitz distance cutoffs below.

There is an operator-norm estimate despite the failure of $[\chi,\Pi_E]=0$. Choose a unit vector in $\operatorname{Ran}\Pi_E$ maximizing $\Pi_E\chi^2\Pi_E$. At that vector, $\operatorname{Re}\langle\chi^2u,Lu\rangle \le E\|\chi\Pi_E\|^2$. If the maximum is not attained, approximate the top of this bounded positive operator's spectrum; the error tends to zero because $\|L\Pi_E\|\le E$. Combining with the local gap gives

$$
\boxed{
(g-E)\|\chi\Pi_E\|^2
\le h^2\|(\nabla\chi)\Pi_E\|^2.
}
\tag{13}
$$

This argument works on the entire spectral window, without summing individual eigenfunctions or paying its multiplicity.

For an already bounded capped domain $D$, suppose $L_{\mathcal O_b}\ge g$. Put $a(r)=\|\mathbf1_{\{f_\theta\le r\}}\Pi_E(L_D)\|$. A cutoff equal to one below $r$, zero above $r+\delta<b$, and with gradient at most $1/(\sqrt\theta\delta)$ gives

$$
a(r)\le
\frac{h}{\sqrt\theta\,\delta\sqrt{g-E}}\,
a(r+\delta).
\tag{14}
$$

Use steps $\delta=e h/(\sqrt\theta\sqrt{g-E})$. After at most the integer part of $(b-r)/\delta$ steps, (14) proves

$$
\boxed{
\|\mathbf1_{\{f_\theta\le r\}}\Pi_E(L_D)\|
\le
\min\left\{1,\
e\exp\left[
-\frac{(b-r)\sqrt\theta\sqrt{g-E}}{e h}
\right]\right\},
\qquad r<b.
}
\tag{15}
$$

One may take a limit from smaller outer radii to handle equality at the final step. All cutoffs vanish at the original Dirichlet boundary because they multiply vectors in that original form domain. No additional radius or cap entry cutoff is used in this bounded-domain statement.

## Direct global occupation with the actual margins

For the full native operator, the local gap domain is

$$
\mathcal O=
\{|y|<R,\ \sqrt N\,\tau(y)<M,\ f_\theta(y)<b\}.
\tag{16}
$$

Assume (7) gives $L_{\mathcal O}\ge g>E$. Let $K$ be a closed invariant subset satisfying positive margins

$$
|y|\le R-\Delta_r,\qquad
\sqrt N\,\tau(y)\le M-\Delta_M,\qquad
f_\theta(y)\le b-\Delta_f
\quad(y\in K).
\tag{17}
$$

The row-operator norm representation of $\tau$ gives $|\tau(y)-\tau(z)|\le|y-z|$. Together with (2), this proves a genuine Euclidean separation from the complement:

$$
\operatorname{dist}(K,\mathcal O^c)
\ge\rho_N:=
\min\left\{\Delta_r,\
\frac{\Delta_M}{\sqrt N},\
\sqrt\theta\,\Delta_f\right\}.
\tag{18}
$$

The distance to $K$ is invariant and $1$-Lipschitz. Apply (13) to nested distance cutoffs supported in its $\rho_N$ neighborhood. The same recursion now gives directly for the global spectral projection

$$
\boxed{
\|\mathbf1_K\Pi_E(L_N)\|
\le
\min\left\{1,\
e\exp\left[-\frac{\rho_N\sqrt{g-E}}{e h}\right]
\right\}.
}
\tag{19}
$$

This is a direct use of the original global operator and the local Dirichlet gap. It is not a transfer of (15) through an unrecorded cap cutoff. With fixed positive native margins, $\rho_N$ is eventually $\Delta_M/\sqrt N$, and the exponent in (19) is of order $N^{3/2}$. If the cap margin or another margin shrinks, the exact quantity $\rho_N/h$ is the one that must diverge.

For the choices (8), take any $E<20$. All capped Pauli neighborhoods lying strictly inside the radius and matrix caps and inside $f_\theta<b$ satisfy (17) with their actual margins. Their occupation by the global low spectral window is therefore exponentially small at the rate in (19). No assumption that the global state already lies in a bounded Dirichlet domain is made.

## A returned source with only a form-energy budget

The spectral estimate does not turn a form-only source into an exponentially accurate spectral source. Let $T$ be a map into the physical Dirichlet form domain of $L_D$ satisfying

$$
\|T\|\le A_0,\qquad
q_{L_D}[Tu]\le e_N\|u\|^2.
\tag{20}
$$

Set the angle equal to zero at $f_\theta\le\eta$, equal to $\pi/2$ at $f_\theta\ge3\eta/2$, and linear in between. Define $\chi_{\mathrm b}=\cos\vartheta$ and $\chi_{\mathrm g}=\sin\vartheta$. Then

$$
\begin{gathered}
\chi_{\mathrm b}^2+\chi_{\mathrm g}^2=1,\qquad
\operatorname{supp}\chi_{\mathrm b}\subset\{f_\theta\le3\eta/2\}
\subset\mathcal O_{2\eta},\\
h^2\bigl(|\nabla\chi_{\mathrm b}|^2+
|\nabla\chi_{\mathrm g}|^2\bigr)
\le\Delta_N:=
\frac{\pi^2h^2}{\theta\eta^2}.
\end{gathered}
\tag{21}
$$

For the original domain $D$, the relevant target domains are $D_{\mathrm b}=D\cap\{f_\theta<3\eta/2\}$ and $D_{\mathrm g}=D\cap\{f_\theta>\eta\}$. The cutoffs vanish on their artificial boundaries, so they define ordinary Dirichlet target maps. The bad target inherits the gap $g$, while the good target remains nonnegative. Exact IMS and Gram identities imply

$$
\boxed{
\begin{aligned}
\|\chi_{\mathrm b}T\|^2
&\le\frac{e_N+\Delta_NA_0^2}{g},\\
T^*T-T^*\chi_{\mathrm g}^2T
&=T^*\chi_{\mathrm b}^2T,\\
q_{L_{D_{\mathrm g}}}[\chi_{\mathrm g}Tu]
&\le(e_N+\Delta_NA_0^2)\|u\|^2.
\end{aligned}
}
\tag{22}
$$

Thus $e_N=o(h)$ and fixed $\eta,\theta$ give an $o(h)$ Gram loss and an $o(h)$ total energy on the retained source. This is a polynomial estimate for the returned form source. Neither a pointwise scalar-potential condition nor a selected fermion sector replaces its original energy budget.

If one first performs the legitimate fixed spectral observation $S=\Pi_E(L_D)T$, its Gram loss is at most $e_N/E$ and its energy is at most $e_N$. Then (15) gives the stronger subsequent geometric loss. This separates the cost of entering the spectral window from the exponential depletion inside that window.

For a global form-only source and a set $K$ as in (17), the spectral theorem and (19) similarly give

$$
\|\mathbf1_KT\|
\le
\frac{\sqrt{e_N}}{\sqrt E}
+A_0
\min\left\{1,\
e\exp\left[-\frac{\rho_N\sqrt{g-E}}{e h}\right]
\right\}.
\tag{23}
$$

In particular the global form source has vanishing occupation there under the stated energy assumption, but not an exponential conclusion without the spectral premise.

## An ordinary domain restriction preserving the low spectrum

Return to a bounded capped $D$ and the explicit choices (8). Use the actual gap $g=20$ and the fixed window $E_*=10$. Equation (15) at $r=3\eta/2$ gives

$$
\begin{gathered}
\|\mathbf1_{\{f_\theta\le3\eta/2\}}\Pi_{E_*}(L_D)\|^2
\le\varepsilon_N:=
\min\{1,e^2e^{-\kappa_0d}\},\\
\kappa_0=\frac{\sqrt{30}}{64e},
\qquad
\Delta_N=\frac{4096\pi^2}{3d^2}.
\end{gathered}
\tag{24}
$$

Apply the partition (21) to any vector in that entire low spectral window. Its gradient support is also inside $\{f_\theta\le3\eta/2\}$. Consequently

$$
\boxed{
\begin{aligned}
\|\chi_{\mathrm g}u\|^2
&\ge(1-\varepsilon_N)\|u\|^2,\\
q_{L_{D_{\mathrm g}}}[\chi_{\mathrm g}u]
&\le q_{L_D}[u]
+\Delta_N\varepsilon_N\|u\|^2.
\end{aligned}
}
\tag{25}
$$

The kinetic correction is now exponentially small because the actual spectral vector is depleted on the transition support. The complete original interaction commutes with the scalar partition and contributes no additional error.

At each rank the bounded-domain Dirichlet realizations have compact resolvent. Denote their eigenvalues, with multiplicity, by $\lambda_j$ and $\lambda_j^{\mathrm g}$. Ordinary form restriction gives $\lambda_j\le\lambda_j^{\mathrm g}$. For every $\lambda_j\le E_*$, injectivity of $\chi_{\mathrm g}$ on the first $j$ eigenvectors and min--max give

$$
\boxed{
\lambda_j\le\lambda_j^{\mathrm g}
\le\lambda_j+\delta_N,
\qquad
\delta_N=
\frac{(E_*+\Delta_N)\varepsilon_N}
{1-\varepsilon_N},
}
\tag{26}
$$

once $\varepsilon_N<1$. This is an actual low-spectrum comparison between two ordinary physical Dirichlet operators, including any pre-existing constant color restriction. It is not a comparison of multiplication matrices or harmonic phase certificates.

## A full actual heat comparison

Let $Z_D(t)=\operatorname{Tr}_{\mathrm{phys}}e^{-tL_D/h}$, with the same notation for the good domain. Splitting at $E_*$, using (26) on the low part and the elementary exponential bound on the high part, gives for $t>s>0$

$$
\boxed{
Z_{D_{\mathrm g}}(t)
\le Z_D(t)
\le e^{t\delta_N/h}Z_{D_{\mathrm g}}(t)
+e^{-(t-s)E_*/h}Z_D(s).
}
\tag{27}
$$

The remaining short-time trace has a complete ambient bound. By (1), scalar Dirichlet heat domination and the full Fock rank,

$$
\begin{gathered}
Z_D(s)\le e^{C_s d},\\
C_s=
8\log2+8\sqrt2Rs
+\frac92\log\frac{eR^2}{18s}.
\end{gathered}
\tag{28}
$$

The physical or color-restricted trace is no larger than this full ambient trace. The ball-volume bound used in (6) supplies the displayed normalization without an extra uncontrolled rank factor.

For $R=2$, $s=1/10$ and $t=2$, $C_s=8\log2+(8\sqrt2/5)+(9/2)\log(20e/9)<16$. Since $(t-s)E_*=19$, (27) becomes the concrete actual heat bridge

$$
\boxed{
Z_{D_{\mathrm g}}(2)
\le Z_D(2)
\le
\bigl[1+O(de^{-\kappa_0d})\bigr]
Z_{D_{\mathrm g}}(2)
+e^{-3d}.
}
\tag{29}
$$

This holds for all sufficiently large $N$, on every bounded gauge-invariant $D$ inside the radius and native cap two, with any already imposed constant full-color projection. The same proof gives (27) at any other fixed pair of times satisfying $(t-s)E_*>C_s$.

## A necessary macroscopic block in the retained source

The new domain excludes a fixed neighborhood of all profiles with $q\ge3N^2/4$. In particular the repeated Pauli neighborhoods can be removed from the actual low-energy source and actual low-energy heat with the stated payments. This explains why a positive comparison phase there need not force appreciable physical source occupation.

The [adaptive hierarchy](core-adaptive-block-inertia.md) gives a concrete necessary geometry on this retained source. Set $\epsilon=\eta^4/(4M^2)$. If $f_\theta(y)>\eta$, every hierarchy at that parameter has $q<\theta N^2$. Writing its relative block ranks as $\alpha_j$, one has

$$
\sum_j\alpha_j^2>1-\theta,\qquad
\alpha_{\max}\ge\sum_j\alpha_j^2>1-\theta.
\tag{30}
$$

Thus there is an actual block compression $PY_iP$, with $Y_i=\sqrt N\,y_i$ and $\operatorname{rank}P>(1-\theta)N$, whose full traceless commutator gap is at least $\epsilon(1-\theta)^2$. Extra commutant zero modes are included in the definition of that gap. On traceless generators supported in this block, the diagonal commutators of the pinched tuple are orthogonal to the discarded off-block commutators of the original tuple. Interlacing therefore gives at least $(\operatorname{rank}P)^2-1$ eigenvalues of the original $N\Lambda_y$ above the same threshold.

For the explicit source restriction (8), these statements read

$$
\boxed{
\epsilon=2^{-24},\qquad
\operatorname{rank}P>N/4,\qquad
g(P)\ge2^{-28},\qquad
\#\{\lambda_j(N\Lambda_y)\ge2^{-28}\}>N^2/16-1.
}
\tag{31}
$$

The gap concerns the actual compressed matrices, and the eigenvalue count concerns the original full inertia. No global Loewner domination by a pinched operator is asserted. Together with (22), (25), or the global statement (19) on its explicit capped margins, this is a necessary macroscopic-block occupation condition for the corresponding low source. It is stronger than an integrated volume statement.

The complement is not assumed to be uniformly irreducible. Nearly full active blocks with small spectators remain possible, and the present argument does not exclude their interacting wells.

Nor does (29) bound the surviving heat trace below $256$. It replaces the original target by an ordinary smaller domain with a quantified actual comparison. Further source restrictions or a true heat estimate on that remaining domain are still needed. The original exact positive point-spectrum question remains unresolved.

## Provenance

The unit entry and published batch-95 report were read in full, and the own-unit worktree was clean at continuation. The accepted inputs are the original nonnegative physical Dirichlet form, its field norm bound, scalar heat-kernel domination, the complete flag-volume theorem and the adaptive block hierarchy. The volume-to-gap estimate, explicit union, maximizing-vector spectral localization, direct global margin theorem, source transfer, eigenvalue comparison and actual heat bridge are derived here.

Rational arithmetic checked the conservative gap $20$ from the elementary bounds stated after (9), and the short-time bound $C_{1/10}<16$ using a convergent logarithm series and $\sqrt2<99/70$. The decimal evaluations only illustrate the explicit formulas. The Markdown style skill remains applied. Only this research unit and temporary files were used, with no AGENTS2.md, other research unit, forum, shared metadata edit or commit.
