# Binary point spectrum aperture

Date: 2026-10-25. Batch: 107. The [entry](../ENTRY.md) was read fully, together with the current result and next step 2. This note upgrades the outgoing packet comparison to an operator estimate on arbitrary coefficient inputs. Both time directions cover every angular sector at nonzero center velocity. The velocity cutoff may decrease as $R^{-\kappa}$ for any fixed $\kappa<1$. Thus an arbitrary parent singular-spectrum vector has a small extracted coefficient on this entire annular aperture.

The accepted inputs are the complete finite-reference time-integral estimate and physical transfer in [outgoing center collar](binary-outgoing-center-collar.md), and the actual global columns in [positive exterior column](binary-positive-exterior-column.md) and [global ground column](binary-global-ground-column.md). The new argument proves uniformity over the whole input Hilbert space, including the physical order of the position and momentum cutoffs. It does not assume that a candidate eigenvector is a prepared packet. The deductions await independent review.

## Actual column and target

Use the finite reference and actual exterior isometry

$$
h_R=T_C+E+V_R(C),\qquad T_C=-\tfrac12\Delta_C,
\qquad
\mathcal I_R:L^2(\{|C|>R\};\mathfrak h)\longrightarrow\mathscr H_{\rm phys}.
\tag{PA1}
$$

The fixed finite matrices and potential satisfy (OC2) of the accepted center theorem. In particular the actual exterior potential is $a_RM$, with inner smoothing and $a_R=m^{-5}$ outside. The column is in the genuine physical Hamiltonian domain on exterior smooth inputs and has the full source estimate

$$
\|(H_{\rm phys}\mathcal I_R-\mathcal I_Rh_R)g\|
\le C\sum_{|\beta|\le J}\|r^{-\gamma}p_C^\beta g\|,
\qquad \gamma>2,\quad J\ge2.
\tag{PA2}
$$

There is no projection on the physical output. The entire fast and child complement is present. All constants below may depend on this fixed column construction and finite window.

Let $\eta\in C_c^\infty(\mathbb R^9)$ have support in
$\{8<|x|<B\}$ for a fixed $B$, and let $\theta_{\rm hi}\in C_c^\infty(\mathbb R^9)$ be a fixed center momentum cap. Choose a fixed radial $\theta_{\rm lo}$, equal to one on the unit ball and zero outside the ball of radius two. For fixed $0<\kappa<1$, put

$$
\eta_R(C)=\eta(C/R),\qquad v_R=R^{-\kappa},\qquad
b_R(\xi)=\theta_{\rm hi}(\xi)
\bigl(1-\theta_{\rm lo}(\xi/v_R)\bigr).
\tag{PA3}
$$

Write $P_{\rm sing}=1-P_{\rm ac}(H_{\rm phys})$, including both point and singular continuous spectrum. The result is

$$
\boxed{
\|P_{\rm sing}\mathcal I_R\eta_R b_R(p_C)\|
\le C_\kappa\bigl(R^{-2}+R^{2-\gamma}\bigr).
}
\tag{PA4}
$$

The norm is an operator norm from the entire coefficient $L^2$ space to the entire physical Hilbert space. The exterior map is applied after the compact position multiplier, so (PA4) is defined without a support convention for a nonlocal momentum multiplier.

Let $\widetilde{\mathcal I_R^*}$ denote the adjoint coefficient extended by zero from $r>R$. Adjunction gives the equivalent extraction estimate

$$
\boxed{
\|b_R(p_C)^*\eta_R^*\widetilde{\mathcal I_R^*}P_{\rm sing}\|
\le C_\kappa\bigl(R^{-2}+R^{2-\gamma}\bigr).
}
\tag{PA5}
$$

For the actual columns $\gamma>5$, this is $O(R^{-2})$. A fixed smooth velocity annulus away from zero is included by the same proof with $v_R$ a fixed positive constant. The endpoint $\kappa=1$, the center momenta above the fixed upper cap, and the complementary physical channels are not included.

## One escaping product support

Fix a unit vector $n$, a time sign $\sigma\in\{+1,-1\}$, and fixed scalar functions $a,c\in C_c^\infty(\mathbb R^9)$ such that

$$
a=1\ \text{on a fixed neighborhood of }\operatorname{supp}c,
\qquad
\operatorname{supp}a\Subset\{x:n\cdot x>4\}.
\tag{PA6}
$$

Let $b^{\rm esc}_R$ have fixed bounded momentum support and satisfy

$$
\operatorname{supp}b^{\rm esc}_R
\subset\{\xi:\sigma n\cdot\xi\ge c_0v_R\},\qquad
\|\partial_\xi^\alpha b^{\rm esc}_R\|_\infty
\le C_\alpha v_R^{-|\alpha|}.
\tag{PA7}
$$

The positive constant $c_0$ is fixed. Define the actual supported preparation

$$
A_R=a(C/R)b^{\rm esc}_R(p_C)c(C/R).
\tag{PA8}
$$

It maps arbitrary $L^2$ inputs to smooth coefficients supported outside $r>4R$. With $w_R=\langle C/R\rangle^{-2}$,

$$
\sum_{|\beta|\le J}\|w_R^{-1}p_C^\beta A_R f\|
\le C_J\|f\|.
\tag{PA9}
$$

Indeed output derivatives act either on $a(C/R)$ or on the bounded momentum multiplier $p^\beta b^{\rm esc}_R(p)$. No derivative of the input is required. The output position weight is bounded on the fixed scaled support of $a$. The bound is uniform as $v_R\downarrow0$.

The difference from the simpler right-position product is
$(a(C/R)-1)b^{\rm esc}_R(p_C)c(C/R)$. Its two spatial supports are separated by a fixed positive multiple of $R$. Fourier integration by parts gives, for every fixed $\beta$ and integer $M$,

$$
|\partial_z^\beta k_R(z)|
\le C_{\beta,M}v_R^{-M}\langle z\rangle^{-M},
\qquad
k_R=\mathcal F^{-1}b^{\rm esc}_R.
$$

On the separated support the output weight obeys
$w_R(C)^{-1}\le C\langle(C-Y)/R\rangle^2$ because $Y/R$ belongs to a fixed compact set. The two Schur integrals then give

$$
\sum_{|\beta|\le J}
\|w_R^{-1}p_C^\beta(A_R-b^{\rm esc}_R(p_C)c(C/R))\|
\le C_{J,M}R^9(Rv_R)^{-M}.
\tag{PA10}
$$

Increasing $M$ makes this $O(R^{-L})$ for any prescribed $L$, since $\kappa<1$. This is a weighted Sobolev operator estimate, not just a norm bound for one profile.

## Free inner return

Put $h_0=T_C+E$ and take $t\ge0$. For the simpler product in (PA10), the free scalar kernel, apart from the unitary finite matrix factor, is

$$
(2\pi)^{-9}c(Y/R)
\int e^{i(C-Y)\cdot\xi-i\sigma t|\xi|^2/2}
b^{\rm esc}_R(\xi)\,d\xi.
\tag{PA11}
$$

If $|C|\le2R$, $Y/R\in\operatorname{supp}c$ and $\xi$ is in (PA7), its phase satisfies

$$
n\cdot\partial_\xi\Phi
=n\cdot(C-Y)-\sigma t\,n\cdot\xi
\le-c_1(R+tv_R).
\tag{PA12}
$$

Every inverse phase derivative is controlled because
$t/(R+tv_R)\le v_R^{-1}$. Integrating $N$ times in the $\xi_n$ direction therefore bounds the kernel by
$C_N[v_R(R+tv_R)]^{-N}$. Output momentum derivatives insert a fixed polynomial in the bounded variable $\xi$, with the same estimate.

Both the output ball and the supported input region have volume $O(R^9)$. The Hilbert–Schmidt bound, followed by the exact time integral, gives

$$
\begin{aligned}
&\sum_{|\beta|\le J}\int_0^\infty
\|\mathbf1_{\{|C|\le2R\}}p_C^\beta
e^{-i\sigma th_0}b^{\rm esc}_R(p_C)c(C/R)\|\,dt\\
&\hspace{25mm}\le C_{J,N}R^{10-N}v_R^{-N-1}
=C_{J,N}R^{10+\kappa-N(1-\kappa)}.
\end{aligned}
\tag{PA13}
$$

This estimate is valid at small and large times without joining two time asymptotics. For every requested inverse power, one fixed finite $N$ suffices when $\kappa<1$.

The remainder in (PA10) has arbitrarily small initial weighted Sobolev operator norm. For each derivative, the free weighted kernel (OC6) directly bounds its inner return operator by $Ck_R(t)\|w_R^{-1}p_C^\beta(A_R-b_R^{\rm esc}(p_C)c(C/R))\|$. Its time integral is $CR^2$ times that initial norm. Consequently

$$
\boxed{
\sum_{|\beta|\le J}\int_0^\infty
\|\mathbf1_{\{|C|\le2R\}}p_C^\beta
e^{-i\sigma th_0}A_R\|\,dt
\le C_{J,L,\kappa}R^{-L}.
}
\tag{PA14}
$$

This displayed norm is an operator norm inside the time integral. The weaker uniform vector version would already suffice for the physical application.

## Complete finite potential and physical return

The accepted estimate (OC4), with time reversed when $\sigma=-1$, and (PA9) give

$$
\sum_{|\beta|\le J}\int_0^\infty
\|w_Rp_C^\beta(e^{-i\sigma th_R}-e^{-i\sigma th_0})A_R f\|\,dt
\le C_JR^{-1}\|f\|.
\tag{PA15}
$$

This is a bound for every input, uniform in its unit ball. No interchange of a vector supremum and the time integral is used for the interacting term.

For the actual radial cutoff $\chi_R$ from the preceding center theorem, both terms of
$[T_C,\chi_R]=-\nabla\chi_R\cdot\nabla-\tfrac12\Delta\chi_R$ are retained. Equations (PA14)–(PA15) give

$$
\int_0^\infty
\|[T_C,\chi_R]e^{-i\sigma th_R}A_Rf\|\,dt
\le C_\kappa R^{-2}\|f\|.
\tag{PA16}
$$

The complete physical bulk source in (PA2) has time integral at most
$CR^{2-\gamma}\|f\|$, by (OC22) and (PA9). The same domain and local-decay argument as in the accepted transfer therefore gives both actual isometric wave operators

$$
\Omega_R^\sigma
=\operatorname*{s-lim}_{t\to\infty}
e^{i\sigma tH_{\rm phys}}\mathcal I_R\chi_Re^{-i\sigma th_R},
\qquad
\operatorname{Ran}\Omega_R^\sigma\subset\mathscr H_{\rm ac}(H_{\rm phys}),
$$

and the uniform comparison

$$
\boxed{
\|(\mathcal I_R-\Omega_R^\sigma)A_R\|
\le C_\kappa(R^{-2}+R^{2-\gamma}).
}
\tag{PA17}
$$

It also holds for the corresponding finite-time difference uniformly over that time half-line. Since $P_{\rm sing}\Omega_R^\sigma=0$, (PA17) bounds the entire singular projection of the escaping product. The time sign is chosen for its support; no common time sign is asserted for arbitrary data in the full annulus.

## Full angular coverage

For a scaled point $x$ with $|x|>8$ and a nonzero momentum $\xi$, choose $\sigma$ so that
$\sigma x\cdot\xi\ge0$ and put

$$
n=\frac{x/|x|+\sigma\xi/|\xi|}
{|x/|x|+\sigma\xi/|\xi||}.
$$

Then

$$
n\cdot x\ge |x|/\sqrt2>4,\qquad
\sigma n\cdot\xi\ge|\xi|/\sqrt2.
\tag{PA18}
$$

The inequalities persist on open product neighborhoods of the position direction and momentum direction. A finite compactness argument on
$\operatorname{supp}\eta\times S^8$ therefore supplies a fixed finite product cover with these strict margins. More explicitly, refine to finitely many position sets on each of which finitely many momentum-direction sets cover $S^8$; choose a position partition and, for each of its members, a subordinate momentum-direction partition.

After multiplying by the two radial caps in (PA3), this gives the exact scalar symbol identity

$$
\eta(x)b_R(\xi)=\sum_{\ell,j}c_\ell(x)b_{\ell j,R}(\xi).
\tag{PA19}
$$

Each product has one fixed $n_{\ell j}$ and $\sigma_{\ell j}$ satisfying (PA6)–(PA7). The number of products does not increase when $v_R$ decreases. Smooth momentum-direction cutoffs have derivatives bounded by powers of $v_R^{-1}$ on the remaining momentum support, so they obey exactly (PA7).

This also covers tangential center momenta. The two time directions, rather than an omitted glancing sector, are what permit (PA18). It still says nothing about the unresolved $|p_C|\lesssim R^{-1}$ scale.

## Actual cutoff order

The operator in (PA4) has the left-position order
$\eta_R b_R(p_C)=\sum_{\ell,j}c_{\ell,R}b_{\ell j,R}(p_C)$.
It is not silently replaced by the right-position product used in (PA11).

For any one summand, Taylor expansion of $c_{\ell,R}(C)$ about the kernel input $Y$ gives the exact finite expansion

$$
c_{\ell,R}b_{\ell j,R}(p_C)
=\sum_{|\alpha|<N}\frac{i^{|\alpha|}}{\alpha!}
(\partial_\xi^\alpha b_{\ell j,R})(p_C)
(\partial_C^\alpha c_{\ell,R})(C)
+\mathcal R_{N,R}.
\tag{PA20}
$$

The sign follows from
$z^\alpha\mathcal F^{-1}b=i^{|\alpha|}\mathcal F^{-1}(\partial_\xi^\alpha b)$.
The integral remainder kernel contains $R^{-N}|C-Y|^N$ times a derivative of the fixed compact position function at an intermediate point. Whenever that derivative is nonzero,
$w_R(C)^{-1}\le C\langle C-Y\rangle^2$.
Using $N+12$ integrations by parts in the bounded momentum kernel gives, for every fixed output derivative order $J$,

$$
\sum_{|\beta|\le J}\|w_R^{-1}p_C^\beta\mathcal R_{N,R}\|
\le C_{N,J}R^{-N}v_R^{-N-12}.
\tag{PA21}
$$

The number $12$ is a sufficient fixed loss in dimension nine, paying two weight powers and an integrable kernel. Output derivatives change the constants and polynomial kernel moments, not the negative power of $R$; the differentiated integral remainder still has its $R^{-N}$ factor. Thus (PA21) is smaller than any prescribed inverse power of $R$ after a fixed sufficiently large $N$ is chosen for $\kappa<1$.

For each term of (PA20), normalize the momentum derivative by $v_R^{|\alpha|}$ and the position derivative by $R^{|\alpha|}$. The normalized factors retain the same escaping supports and satisfy (PA6)–(PA7). Their coefficient is $(Rv_R)^{-|\alpha|}\le1$. Insert an output plateau $a_{\ell j}$ equal to one near the position support. The separated error is arbitrarily small by (PA10).

To apply the physical column, multiply these right-position expressions by the actual exterior cutoff $\chi_R$. The original left-position product is unchanged because its support is outside $8R$. Replacing $\chi_R$ by $a_{\ell j}$ on each right-position term has another separated error of the form (PA10). The remainder is applied through the contraction $\mathcal I_R\chi_R$, so its ordinary operator norm already suffices.

The finite number of terms, (PA17), (PA19)–(PA21), and
$\sum_{|\alpha|<N}(Rv_R)^{-|\alpha|}\le C_N$
now prove (PA4). Adjunction proves (PA5).

## Spectral scope

For every normalized parent eigenvector $\Psi$, with no assumed center regularity of its extracted coefficient, (PA5) gives

$$
\|b_R(p_C)^*\eta_R^*\widetilde{\mathcal I_R^*}\Psi\|
\le C_\kappa R^{-2}
\qquad(\gamma>5).
\tag{PA22}
$$

The same inequality holds uniformly over the whole parent singular spectral subspace. The complete physical column and all complementary returns are retained in the proof. In particular this is not a statement only about one chosen collection of input profiles.

The remaining center region has momenta at or below the inverse-radius scale, up to the strict exponent margin in (PA3), or above the fixed cap. Actual stationary energy localization can remove further pieces when the parent energy is separated from the child thresholds; that requires its own full source-domain argument. The theorem does not assume such localization.

The maps in (PA22) are the actual family $\mathcal I_R$. A fixed-map weighted conclusion for $\mathcal I_{R_*}^*\Psi$ would require a separate comparison between the two global maps, or a stationary estimate for that fixed map. No coherence assertion of this kind is inferred from the annular aperture alone.

Neither the aperture nor the two isometric wave operators prove asymptotic completeness. The untouched child window, genuine fast complement and possible threshold coefficients remain. No new positive eigenvalue or complete point exclusion is obtained.
