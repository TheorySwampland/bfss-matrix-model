# Binary prepared good energy

Date: 2026-10-16. Batch: 052. Status: the same prepared outgoing coefficient has an $h$-scale energy nonconcentration bound. Its actual channel comparison agrees to $o(h^{13/3})$ after fiber normalization on a surviving set of measure at least $ch$, even after removing any additional set of measure $o(h)$. This uses the retained coefficient time graph and the existing $L^2$ comparison, with no semiclassically uniform physical LAP. Identification with the original nonzero stationary observation remains separate. The unit [entry](../ENTRY.md) was read in full. No unchanged certificate was rerun; these deductions were reviewed in this batch.

## Same preparation and denominator

Keep the exact comparison $K_h=A_h+p_y^2/2$, isometric binary wave operator $W_h$, and all four retained histories of [binary terminal channel completion](binary-terminal-channel-completion.md). For the original normalized captured input $f_h$, set

$$
a_h=a_{{\rm out},h}=f_h+\sum_{j=1}^4a_{j,h},
\qquad d_h=J_0(0)f_h,
\qquad m_h=\|a_h\|,
\qquad n_h=\|d_h\|.
\tag{1}
$$

Their exact endpoint identity and its accepted estimate are

$$
W_ha_h-d_h
=\frac ih\int_0^\infty e^{itH_h/h}\mathcal F_h^\sharp(t)\,dt,
\qquad
\|W_ha_h-d_h\|\le C_0h^5.
\tag{2}
$$

All physical source terms, including the noncompact terminal channel term, remain in $\mathcal F_h^\sharp$. Since $a_h=f_h+O(h)$ and $W_h$ is an isometry,

$$
m_h=1+O(h)\ge\frac12,
\qquad |n_h-m_h|\le C_0h^5.
\tag{3}
$$

No $O(h^2)$ improvement of the first denominator is assumed. Define the separately normalized vectors and their actual channel error by

$$
A_h^{\rm out}=a_h/m_h,
\qquad D_h=d_h/n_h,
\qquad e_h=A_h^{\rm out}-W_h^*D_h.
\tag{4}
$$

The normalization is exactly the one allowed in the original comparison. In particular,

$$
\boxed{\ \|e_h\|\le\frac{2C_0}{m_h}h^5.\ }
\tag{5}
$$

Indeed split $a_h/m_h-W_h^*d_h/n_h$ using $a_h-W_h^*d_h$ and retain $|m_h-n_h|$. Before this scalar normalization, its projection by any reducing channel projection $\Pi$ is exactly

$$
\Pi(a_h-W_h^*d_h)
=\frac ih\int_0^\infty e^{itK_h/h}\Pi W_h^*\mathcal F_h^\sharp(t)\,dt.
\tag{6}
$$

Thus the estimates below compare the same preparation and complete outgoing coefficient, rather than a newly filtered or independently chosen packet.

## Retained time graph

Choose one smooth radial vector field $b(p)$, equal to $p/|p|^2$ on a neighborhood of every outer-momentum plateau used in the finite construction, and smoothly cut off away from $p=0$. Let

$$
T_K=\frac12\bigl(y\cdot b(p_y)+b(p_y)\cdot y\bigr).
\tag{7}
$$

The same initial compact outer-position prefilters and smooth momentum filters give $\|T_Kf_h\|\le C$. This holds on the entire fixed seed class: the factor $yq(y)$ is bounded for its compact position prefilter $q$, and commuting $y$ through a smooth momentum factor costs $O(h)$. Exact child filters commute with these outer operations, so no regularity of a child spectral density is required.

The actual commutator estimate in [binary on-shell tail derivative](binary-on-shell-tail-derivative.md#retained-source-graph) gives

$$
\|r_i(t)\|\le Ch^2R_t^{-2},
\qquad
\|[T_K,r_i(t)]\|\le Ch^3R_t^{-2},
\qquad R_t=1+t.
\tag{8}
$$

These are the captured maps with their original left cutoffs. Put $U(t)=e^{-itK_h/h}$ and $\widetilde r_i(t)=U(-t)r_i(t)U(t)$. On the strict outer plateaux, $(T_K-t)U(t)=U(t)T_K$, so

$$
[T_K,\widetilde r_i(t)]
=U(-t)[T_K,r_i(t)]U(t).
\tag{9}
$$

The four ordered coefficient integrals therefore converge in the closed $T_K$ graph. Induction using (8), with the actual $h^{-1}$ Duhamel factor, gives

$$
\|a_{j,h}\|+\|T_Ka_{j,h}\|\le C_jh^j,
\qquad
\boxed{\ \|T_KA_h^{\rm out}\|\le C_T.\ }
\tag{10}
$$

No graph of $W_h^*$ on the physical comparison error is used. This is the already controlled graph of the retained coefficient itself.

## Exact energy representation

Use the complete child spectral measure, including all its labels, multiplicities, atoms and continuous parts. Let $\lambda$ denote its spectral parameter. The [exact binary coarea transform](energy-resolved-contact-observation.md#actual-energy-fiber) is

$$
(\mathscr U_ha)(E;\lambda,\omega)
=r^{7/2}\widehat a(\lambda,r\omega),
\qquad r=\sqrt{2(E-\lambda)}.
\tag{11}
$$

Here the outer Fourier transform is unitary, $\omega\in S^8$, and the center Clifford fiber is retained. Since $dp_y=r^7\,dE\,d\omega$, (11) is unitary. Embed its varying energy fibers into the fixed Hilbert space obtained by integrating all child fibers and $L^2(S^8)$ against the exact child measure; define the coefficient to be zero when $r$ is outside its actual annular momentum support.

On that support, the Fourier expression of (7) is

$$
T_K=ih\left(r^{-1}\partial_r+\frac7{2r^2}\right),
\qquad
\boxed{\ \mathscr U_hT_Ka=ih\partial_E\mathscr U_ha.\ }
\tag{12}
$$

Indeed $\partial_E=r^{-1}\partial_r$ at fixed $\lambda$, and differentiation of $r^{7/2}$ gives the second term. The original smooth outer filters vanish before the annular boundaries, so the zero extension has no distributional boundary term. A child energy derivative is never taken.

The whole reducing channel lies in the fixed positive rectangle

$$
I=\left[\frac{v_{\min}^2}{2},\,
\Lambda_c+\frac{v_{\max}^2}{2}\right],
\qquad L_I=|I|>0.
\tag{13}
$$

The largest fixed child and outer windows of the actual construction are included. The parameters in (13) are chosen before $h\to0$. No smaller neighborhood of a selected energy is substituted for this rectangle.

Define the actual profiles

$$
\beta_h(E)=(\mathscr U_hA_h^{\rm out})(E),
\qquad
\zeta_h(E)=(\mathscr U_hW_h^*D_h)(E),
\qquad
\epsilon_h(E)=\beta_h(E)-\zeta_h(E).
\tag{14}
$$

Equations (5), (10) and (12) imply

$$
\|\beta_h\|_{L^2(dE)}=1,
\qquad \|\partial_E\beta_h\|_{L^2(dE)}\le C_T/h,
\qquad \|\epsilon_h\|_{L^2(dE)}\le 2C_0h^5/m_h.
\tag{15}
$$

Only $\beta_h$ receives the derivative estimate.

## Energy nonconcentration

The Hilbert-valued one-dimensional Sobolev estimate gives

$$
\operatorname*{ess\,sup}_{E\in\mathbb R}\|\beta_h(E)\|^2
\le2\|\beta_h\|_2\|\partial_E\beta_h\|_2
\le\frac{D}{h},
\qquad D=2C_T.
\tag{16}
$$

Consequently every measurable $B\subset I$ satisfies

$$
\boxed{
\int_B\|\beta_h(E)\|^2\,dE\le D\frac{|B|}{h}.
}
\tag{17}
$$

A set carrying detector mass at least $c>0$ must therefore have measure at least $ch/D$. This is a mass nonconcentration theorem, stronger than a variance lower bound. It gives neither an interval of width $h$ carrying fixed mass nor a lower bound on the mass near an arbitrarily selected energy. A fixed finite isometric detector family with the same uniform graph estimate satisfies the corresponding operator inequality $\int_B\beta_h(E)^*\beta_h(E)dE\le(D|B|/h)I$.

## Surviving comparison set

Fix $0<\gamma<1/6$ and let $Z_h\subset I$ be any additional measurable bad set with $|Z_h|=o(h)$. It may, for example, be a set on which a separately controlled full stationary normalizer is unsuitable. Define

$$
\begin{aligned}
B_{{\rm err},h}
&=\{E\in I:\|\epsilon_h(E)\|>h^{13/3+\gamma}\},\\
B_h&=B_{{\rm err},h}\cup Z_h,
\qquad
\delta_h=D\left(\frac{4C_0^2}{m_h^2}h^{1/3-2\gamma}
+\frac{|Z_h|}{h}\right).
\end{aligned}
\tag{18}
$$

Chebyshev's inequality and (17) prove

$$
|B_{{\rm err},h}|\le\frac{4C_0^2}{m_h^2}h^{4/3-2\gamma}=o(h),
\qquad
\int_{B_h}\|\beta_h(E)\|^2dE\le\delta_h\longrightarrow0.
\tag{19}
$$

Now keep only energies where the actual coefficient also has a fixed pointwise normalization floor:

$$
G_h=\left\{E\in I\setminus B_h:
\|\beta_h(E)\|^2\ge\frac1{2L_I}\right\}.
\tag{20}
$$

The discarded low-density part carries at most $1/2$ of the norm. For sufficiently small $h$,

$$
\boxed{
\int_{G_h}\|\beta_h(E)\|^2dE\ge\frac14,
\qquad |G_h|\ge\frac{h}{4D}.
}
\tag{21}
$$

On this same set $\|\zeta_h(E)\|\ge(2L_I)^{-1/2}/2$ for small $h$. The elementary normalization inequality therefore gives

$$
\boxed{
\left\|
\frac{\beta_h(E)}{\|\beta_h(E)\|}
-\frac{\zeta_h(E)}{\|\zeta_h(E)\|}
\right\|
\le2\sqrt{2L_I}\,h^{13/3+\gamma}
=o(h^{13/3})
\quad\text{for almost every }E\in G_h.
}
\tag{22}
$$

Thus the actual same-preparation channel comparison has the desired smaller error on a surviving positive-measure set, without a global LAP rate or a derivative of that error. The set is selected from the actual coefficients. It need not contain a prescribed energy and need not be an interval.

## Selected channel denominator

Let $\Pi$ be any bounded orthogonal reducing channel projection and write its fiber projection as $\Pi(E)$. Keep the exact selected norm

$$
p_h=\|\Pi A_h^{\rm out}\|=\frac{\|\Pi a_h\|}{m_h},
\qquad 0\le p_h\le1.
\tag{23}
$$

No derivative of $\Pi(E)$ is needed: $\|\Pi(E)\beta_h(E)\|\le\|\beta_h(E)\|$ pointwise. If $p_h>0$, the normalized selected density consequently obeys

$$
\int_B\left\|\frac{\Pi(E)\beta_h(E)}{p_h}\right\|^2dE
\le\frac{D|B|}{hp_h^2}.
\tag{24}
$$

For the same bad set (18), suppose $\delta_h\le p_h^2/4$. The selected good set

$$
G_{\Pi,h}=\left\{E\in I\setminus B_h:
\|\Pi(E)\beta_h(E)\|^2\ge\frac{p_h^2}{2L_I}\right\}
\tag{25}
$$

then has selected mass at least $p_h^2/4$ and measure at least $hp_h^2/(4D)$. Wherever $h^{13/3+\gamma}\le p_h/(2\sqrt{2L_I})$, the normalized selected fibers satisfy

$$
\boxed{
\left\|
\frac{\Pi(E)\beta_h(E)}{\|\Pi(E)\beta_h(E)\|}
-\frac{\Pi(E)\zeta_h(E)}{\|\Pi(E)\zeta_h(E)\|}
\right\|
\le\frac{2\sqrt{2L_I}}{p_h}h^{13/3+\gamma}
\quad\text{a.e. on }G_{\Pi,h}.
}
\tag{26}
$$

Thus an $o(h^{13/3})$ conclusion for this selected normalization additionally requires $h^\gamma=o(p_h)$ and $\delta_h=o(p_h^2)$. For its separately normalized global coefficient vectors, if $q_h=\|\Pi W_h^*D_h\|$ and $p_h>2C_0h^5/m_h$, then $q_h>0$ and their $L^2$ comparison is at most $4C_0h^5/(m_hp_h)$. These denominators cannot be replaced by one when the selected channel has small mass. The unprojected conclusion (21)--(22) has $p_h=1$.

## Observation limitation

The energy rectangle in (13) is the whole fixed reducing-channel rectangle. The argument has not confined a fixed fraction of the prepared coefficient to an $h$-width or $\sqrt h$-width neighborhood of a chosen energy. It also has not identified the normalized fiber in (22) with the original stationary detector and its complete current-Gram source normalization.

One cannot retain an earlier tiny integrated observation merely by deleting the bad set. For example, the [energy-resolved packet observation](energy-resolved-contact-observation.md) has the form

$$
M_h=\int_I e^{-it_fE/h}\beta_h(E)^*\alpha_h(E)\,dE,
\qquad \|\alpha_h\|_2\le1.
\tag{27}
$$

From (17) alone, the discarded contribution is bounded only by

$$
\left\|\int_Be^{-it_fE/h}\beta_h(E)^*\alpha_h(E)\,dE\right\|
\le\sqrt{D|B|/h}.
\tag{28}
$$

Preserving an observation of size $A_h$ by this estimate would require $|B|=o(hA_h^2)$. For the existing $A_h=h^{25/6}$ packet signal this is $|B|=o(h^{28/3})$, far smaller than the sets in (19). Nonconcentration of $\beta_h$ gives no corresponding derivative or pointwise signal bound for $\alpha_h$.

The actual new result is (22), with the selected denominator version (26). To apply it to the nonzero $h^{13/3}$ stationary observation, one must still identify the same prepared energy fibers with that stationary family on a common set carrying nonvanishing detector mass, retain the full stationary normalizer, and include any channel-to-Cauchy realization norm. No source replacement, arbitrary energy selection, or deletion of a cancelling physical source is justified by the present good-set theorem.
